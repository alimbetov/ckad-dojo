"""MOT-R2: frozen daily missions and weekly goals over the existing study plan.

Java personal practice only. No score, mastery, XP or adaptive scheduler writes.
Day membership is by finalized server timestamp in a pinned IANA calendar.
"""
import json
from datetime import datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo
from learning import revision
from knowledge import configuration
from study import study_plan
from motivation_adapters import PRACTICE_FORMS

VERSION="MOT-R2-v1"
KINDS=("NEW","REVIEW","TRANSFER")
CORE=("NEW","REVIEW")

def local_date(ts,zone):
    return datetime.fromtimestamp(ts,timezone.utc).astimezone(zone).date()

def midnight(day,zone):
    return datetime.combine(day,time.min,tzinfo=zone).timestamp()

def encode(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"))

def definition(plan,pairs):
    goals={k:[] for k in KINDS}
    for row in plan["selected"]:
        q=row["question"]
        kind="NEW" if row["priority"]=="P4" else "REVIEW"
        goals[kind].append(dict(id=q["id"],revision=revision(q)))
    for row in plan["pairs"]:
        if row["active"]:continue
        p=pairs[row["id"]]
        goals["TRANSFER"].append(dict(id=p["id"],revision=revision(p["variant"]),configuration=configuration(p)))
    return goals

def progress(snapshot,history,now):
    """Count distinct frozen targets from finalized sessions started after plan creation.
    An answered but incorrect item counts as practice, never as mastery.
    """
    results=[]
    start=snapshot["created"];end=snapshot["end"]
    evidence={k:{} for k in KINDS}
    goals=snapshot["goals"]
    keys={k:{(r["id"],r["revision"]):r for r in goals[k]} for k in KINDS}
    for a in sorted(history,key=lambda a:(a["finished"] if a["finished"] is not None else float("inf"),a["started"],a["id"])):
        if a["finished"] is None or not start<=a["started"]<=a["finished"]<end or a["finished"]>now:
            continue
        possible=("TRANSFER",) if a["form"]==30 else CORE if a["form"] in PRACTICE_FORMS else ()
        for i,q in enumerate(a["questions"]):
            chosen=a["answers"].get(str(i),[])
            # Require a complete selection, not a blank or partial multi-select.
            if not chosen or len(chosen)!=len(q["correct"]) or len(set(chosen))!=len(chosen) or not set(chosen)<=set(q["options"]):continue
            key=(q["id"],revision(q))
            for k in possible:
                target=keys[k].get(key)
                if target is None or key in evidence[k]:continue
                if k=="TRANSFER" and (len(a["questions"])!=1 or a.get("generation")!=target["configuration"]):continue
                ok=set(chosen)==set(q["correct"])
                evidence[k][key]=dict(id=q["id"],revision=key[1],attempt=a["id"],
                    correct=ok,confirmed=ok and a.get("confidence",{}).get(str(i))=="SURE")
    for k in KINDS:
        target=len(goals[k]);done=len(evidence[k]);closed=now>=end
        state="NOT_APPLICABLE" if not target else "COMPLETED" if done==target else "PARTIAL" if done or closed else "PLANNED"
        results.append(dict(kind=k,target=target,achieved=done,status=state,optional=k=="TRANSFER",
                            correct=sum(x["correct"] for x in evidence[k].values()),
                            confirmed=sum(x["confirmed"] for x in evidence[k].values()),
                            evidence=list(evidence[k].values())))
    # Optional transfer is never required to complete a core training day.
    applicable=[r for r in results if not r["optional"] and r["target"]]
    return dict(day=snapshot["day"],created=start,end=end,goals=results,
                completed=bool(applicable) and all(r["status"]=="COMPLETED" for r in applicable),
                applicable=bool(applicable))

class Missions:
    def __init__(self,motivation,learning,*,size=10):
        if size not in (10,20):raise ValueError("Mission size must be 10 or 20")
        self.motivation=motivation;self.learning=learning;self.db=motivation.db;self.size=size
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS motivation_rest_day(
          day TEXT PRIMARY KEY, planned_at REAL NOT NULL, timezone TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS motivation_mission_calendar(
          id INTEGER PRIMARY KEY CHECK(id=1), timezone TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS motivation_mission_day(
          day TEXT PRIMARY KEY, created REAL NOT NULL, end_at REAL NOT NULL,
          timezone TEXT NOT NULL, policy TEXT NOT NULL, size INTEGER NOT NULL,
          goals_json TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS motivation_mission_week(
          week TEXT PRIMARY KEY, created REAL NOT NULL, end_at REAL NOT NULL,
          timezone TEXT NOT NULL, policy TEXT NOT NULL, targets_json TEXT NOT NULL);
        """)
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO motivation_mission_calendar VALUES(1,?)",(motivation.zone.key,))
        self.campaign_budget=None
        self.zone=ZoneInfo(self.db.execute("SELECT timezone FROM motivation_mission_calendar WHERE id=1").fetchone()[0])
    def is_rest(self,day):
        key=day.isoformat()
        row=self.db.execute("SELECT planned_at,timezone FROM motivation_rest_day WHERE day=?",(key,)).fetchone()
        return bool(row and row["timezone"]==self.zone.key and row["planned_at"]<midnight(day,self.zone))
    def _load_day(self,key):
        r=self.db.execute("SELECT * FROM motivation_mission_day WHERE day=?",(key,)).fetchone()
        if r is None:return None
        return dict(day=r["day"],created=r["created"],end=r["end_at"],size=r["size"],goals=json.loads(r["goals_json"]))
    def _ensure(self,day,now,*,persist=True):
        key=day.isoformat()
        existing=self._load_day(key)
        if existing is not None:return existing
        if self.is_rest(day):
            return dict(day=key,created=now,end=midnight(day+timedelta(days=1),self.zone),
                        size=self.size,goals={k:[] for k in KINDS},temporary=True,rest=True)
        # This is the canonical existing queue, including its cooldown and active exclusions.
        minutes=self.campaign_budget() if self.campaign_budget is not None else None
        size=self.size if minutes is None else (10 if minutes//3<=10 else 20)
        plan=study_plan(self.learning,self.motivation.items,self.motivation.pairs,size)
        if minutes is not None:
            cap=min(size,minutes//3)
            plan={**plan,"selected":plan["selected"][:cap]}
            remaining=max(0,minutes*60-len(plan["selected"])*180)
            plan["pairs"]=plan["pairs"][:remaining//144]
        goals=definition(plan,self.motivation.pairs)
        # Do not freeze an empty day while an eligible training session is already active.
        # No synthetic daily history is generated for dates not actually visited.
        if not any(goals.values()):
            return dict(day=key,created=now,end=midnight(day+timedelta(days=1),self.zone),
                        size=self.size,goals=goals,temporary=True)
        end=midnight(day+timedelta(days=1),self.zone)
        if not now<end:return dict(day=key,created=now,end=end,size=self.size,goals={k:[] for k in KINDS},temporary=True)
        if not persist:return dict(day=key,created=now,end=end,size=size,goals=goals,temporary=True,preview=True)
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            self.db.execute("INSERT OR IGNORE INTO motivation_mission_day VALUES(?,?,?,?,?,?,?)",
                            (key,now,end,self.zone.key,VERSION,size,encode(goals)))
        return self._load_day(key)
    def _week(self,day,snapshot,history,now,*,persist=True):
        monday=day-timedelta(days=day.weekday());next_monday=monday+timedelta(days=7)
        key=monday.isoformat();end=midnight(next_monday,self.zone)
        initial=self.db.execute("SELECT * FROM motivation_mission_week WHERE week=?",(key,)).fetchone()
        goals=snapshot["goals"]
        if persist and initial is None and any(goals[k] for k in CORE) and not snapshot.get("temporary"):
            days=min(5,sum(not self.is_rest(day+timedelta(days=i)) for i in range((next_monday-day).days)))
            # Conservative visible goals; no extrapolation of future due cards.
            # New and review targets are the first planned day's eligible counts.
            targets=dict(DAYS=days,NEW=len(goals["NEW"]),REVIEW=len(goals["REVIEW"]))
            with self.db:
                self.db.execute("BEGIN IMMEDIATE")
                self.db.execute("INSERT OR IGNORE INTO motivation_mission_week VALUES(?,?,?,?,?,?)",
                                (key,snapshot["created"],end,self.zone.key,VERSION,encode(targets)))
            initial=self.db.execute("SELECT * FROM motivation_mission_week WHERE week=?",(key,)).fetchone()
        reports=[]
        for row in self.db.execute("SELECT day FROM motivation_mission_day WHERE day>=? AND day<? ORDER BY day",(key,next_monday.isoformat())).fetchall():
            saved=self._load_day(row["day"])
            if initial is None or saved["created"]>=initial["created"]:
                reports.append(progress(saved,history,now))
        distinct={k:{e["id"] for r in reports for g in r["goals"] if g["kind"]==k for e in g["evidence"]} for k in KINDS}
        actual=dict(DAYS=sum(r["completed"] for r in reports),NEW=len(distinct["NEW"]),REVIEW=len(distinct["REVIEW"]))
        targets=json.loads(initial["targets_json"]) if initial else dict(DAYS=0,NEW=0,REVIEW=0)
        rows=[]
        for k in ("DAYS","NEW","REVIEW"):
            target=targets[k];done=actual[k]
            rows.append(dict(kind=k,target=target,achieved=done,status="NOT_APPLICABLE" if not target else "COMPLETED" if done>=target else "PARTIAL" if done else "PLANNED"))
        return dict(week=key,goals=rows,observed_days=len(reports),transfer_practiced=len(distinct["TRANSFER"]))
    def report(self,*,persist=True):
        now=self.motivation.store.clock();day=local_date(now,self.zone)
        snap=self._ensure(day,now,persist=persist)
        history=self.motivation.store.history()
        daily=progress(snap,history,now)
        daily["rest"]=bool(snap.get("rest"))
        daily["preview"]=bool(snap.get("preview"))
        current={q["id"]:revision(q) for q in self.motivation.items}
        current.update({p["id"]:revision(p["variant"]) for p in self.motivation.pairs.values()})
        for row in daily["goals"]:
            done={(e["id"],e["revision"]) for e in row["evidence"]}
            row["stale"]=sum(current.get(r["id"])!=r["revision"] and (r["id"],r["revision"]) not in done
                             for r in snap["goals"][row["kind"]])
        return dict(timezone=self.zone.key,day=daily,
                    week=self._week(day,snap,history,now,persist=persist),size=snap["size"],
                    readiness="NOT_ELIGIBLE_STUDY_BANK")
