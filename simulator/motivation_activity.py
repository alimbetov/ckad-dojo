"""MOT-R3: qualified practice days, prospective rest and calendar projections.

Only finalized personal Java practice evidence. Activity is not mastery, XP,
official readiness, time spent or a measure of work performance.
"""
from collections import defaultdict
from datetime import date,timedelta
from learning import revision
from motivation_adapters import PRACTICE_FORMS
from motivation_missions import local_date,midnight,progress

POLICY="MOT-R3-v1"
MIN_SESSION=5
WINDOW=84
REST_HORIZON=30

def completed_choices(a,i,q):
    chosen=a["answers"].get(str(i),[])
    return bool(chosen) and len(chosen)==len(q["correct"]) and len(set(chosen))==len(chosen) and set(chosen)<=set(q["options"])

def activity_rows(history,items,pairs,activation,now,zone,snapshots,rest_days):
    # Stable canonical identity: historical revisions remain practice evidence.
    # A current bank revision is not required for historical activity.
    canonical={q["id"] for q in items}
    published={p["id"] for p in pairs.values()}
    first=local_date(activation,zone);today=local_date(now,zone)
    daily=defaultdict(lambda:dict(items=set(),pairs=set(),sessions=set(),qualified_sessions=set(),short=False))
    for a in history:
        end=a["finished"]
        if end is None or not activation<=a["started"]<=end<=now:continue
        d=local_date(end,zone)
        row=daily[d]
        if a["form"] in PRACTICE_FORMS:
            ids={q["id"] for i,q in enumerate(a["questions"]) if q["id"] in canonical and completed_choices(a,i,q)}
            if not ids:continue
            row["items"].update(ids);row["sessions"].add(a["id"])
            if len(ids)>=MIN_SESSION:row["qualified_sessions"].add(a["id"])
        elif a["form"]==30 and len(a["questions"])==1:
            q=a["questions"][0];cfg=a.get("generation",{})
            if (q["id"] in published and cfg.get("mode")=="transfer" and
                cfg.get("classification")=="PUBLISHED_PAIRED_PRACTICE" and
                cfg.get("variant_id")==q["id"] and cfg.get("variant_revision")==revision(q) and completed_choices(a,0,q)):
                row["pairs"].add(q["id"]);row["sessions"].add(a["id"])
    # A small frozen due-review or published transfer mission can qualify a short day.
    # Do not invent missions for past dates or reward isolated repeat clicks.
    for snap in snapshots:
        d=date.fromisoformat(snap["day"])
        if d<first or d>today or snap["created"]<activation:continue
        r=progress(snap,history,now)
        for g in r["goals"]:
            if g["kind"] in ("REVIEW","TRANSFER") and 0<g["target"]<MIN_SESSION and g["status"]=="COMPLETED":
                daily[d]["short"]=True
    out=[]
    for offset in range(max(0,(today-first).days+1)):
        d=first+timedelta(days=offset);r=daily[d]
        qualified=bool(r["qualified_sessions"] or r["short"])
        rest=d in rest_days
        state=("REST_ACTIVE" if r["sessions"] else "REST") if rest else "QUALIFIED" if qualified else "OPEN" if d==today else "INACTIVE"
        out.append(dict(day=d.isoformat(),state=state,planned_rest=rest,qualified=qualified,
                        items=len(r["items"]),pairs=len(r["pairs"]),sessions=len(r["sessions"]),
                        qualified_sessions=len(r["qualified_sessions"]),short_mission=r["short"]))
    return out

def summarize(rows,today):
    streak=0;longest=0
    for r in rows:
        if r["planned_rest"]:continue
        if r["qualified"]:streak+=1;longest=max(streak,longest)
        elif r["day"]!=today.isoformat():streak=0
    def consistency(n):
        start=(today-timedelta(days=n-1)).isoformat()
        # Current unfinished day is not a missed planned day.
        scope=[r for r in rows if r["day"]>=start and not r["planned_rest"] and
               (r["day"]!=today.isoformat() or r["qualified"])]
        done=sum(r["qualified"] for r in scope)
        return dict(qualified=done,planned=len(scope),percent=None if not scope else round(100*done/len(scope),1))
    by_day={r["day"]:r for r in rows}
    cells=[]
    for offset in range(WINDOW-1,-1,-1):
        key=(today-timedelta(days=offset)).isoformat()
        cells.append(by_day.get(key,dict(day=key,state="BEFORE_ACTIVATION",planned_rest=False,qualified=False,items=0,pairs=0,sessions=0)))
    return dict(current_streak=streak,longest_streak=longest,week=consistency(7),month=consistency(30),
                cells=cells,qualified_days=sum(r["qualified"] and not r["planned_rest"] for r in rows),today=by_day.get(today.isoformat()))

class Activity:
    def __init__(self,missions):
        self.missions=missions;self.m=missions.motivation;self.db=self.m.db;self.zone=missions.zone
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS motivation_rest_day(
          day TEXT PRIMARY KEY, planned_at REAL NOT NULL, timezone TEXT NOT NULL);
        """)
    def set_rest(self,day,planned=True):
        if type(planned) is not bool:raise ValueError("Rest state")
        if not isinstance(day,str):raise ValueError("Rest day")
        d=date.fromisoformat(day)
        if d.isoformat()!=day:raise ValueError("Canonical date required")
        now=self.m.store.clock();today=local_date(now,self.zone)
        if not today<d<=today+timedelta(days=REST_HORIZON):raise ValueError("Rest must be scheduled prospectively within 30 days")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if planned:self.db.execute("INSERT OR IGNORE INTO motivation_rest_day VALUES(?,?,?)",(day,now,self.zone.key))
            else:self.db.execute("DELETE FROM motivation_rest_day WHERE day=?",(day,))
    def report(self):
        now=self.m.store.clock();today=local_date(now,self.zone)
        activation=self.db.execute("SELECT activated FROM motivation_activation WHERE id=1").fetchone()[0]
        rest={date.fromisoformat(r["day"]) for r in self.db.execute("SELECT * FROM motivation_rest_day")
              if r["timezone"]==self.zone.key and r["planned_at"]<midnight(date.fromisoformat(r["day"]),self.zone)}
        snapshots=[self.missions._load_day(r[0]) for r in self.db.execute("SELECT day FROM motivation_mission_day ORDER BY day").fetchall()]
        rows=activity_rows(self.m.store.history(),self.m.items,self.m.pairs,activation,now,self.zone,snapshots,rest)
        result=summarize(rows,today)
        result.update(timezone=self.zone.key,policy=POLICY,
                      future_rest=sorted(d.isoformat() for d in rest if d>today),
                      min_rest=(today+timedelta(days=1)).isoformat(),
                      max_rest=(today+timedelta(days=REST_HORIZON)).isoformat())
        return result
