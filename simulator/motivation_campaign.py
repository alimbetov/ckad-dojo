"""MOT-R4: versioned personal certification campaign, advisory replanning.

No change to scoring, mastery, independent exam eligibility or session timers.
"""
from datetime import date,timedelta
from math import ceil
from learning import revision
from mastery import mastery_report
from study import study_plan
from motivation_missions import local_date
from motivation_adapters import PRACTICE_FORMS
from motivation_activity import completed_choices

POLICY="MOT-R4-v1"
PRESETS=(21,30,42,60)
BUDGETS=(15,30,45,60,90,120,150,180)
LIVE=("ACTIVE","PAUSED")

def parse_date(value):
    if not isinstance(value,str):raise ValueError("Date required")
    d=date.fromisoformat(value)
    if d.isoformat()!=value:raise ValueError("ISO date required")
    return d

def budget(value):
    if type(value) is not int or value not in BUDGETS:raise ValueError("Unsupported daily budget")
    return value

def mission_limits(minutes):
    """Existing scheduler supports 10/20; freeze a subset for short daily budgets."""
    cap=min(20,minutes//3)
    return (10 if cap<=10 else 20),cap

class Campaign:
    def __init__(self,missions):
        self.missions=missions;self.m=missions.motivation;self.db=self.m.db;self.zone=missions.zone
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS motivation_campaign(
          id INTEGER PRIMARY KEY, track TEXT NOT NULL CHECK(track='ocp-java25'),
          created REAL NOT NULL, start_day TEXT NOT NULL, target_day TEXT NOT NULL,
          daily_minutes INTEGER NOT NULL, timezone TEXT NOT NULL,
          status TEXT NOT NULL CHECK(status IN ('ACTIVE','PAUSED','COMPLETED','ARCHIVED')),
          version INTEGER NOT NULL, policy TEXT NOT NULL);
        CREATE UNIQUE INDEX IF NOT EXISTS motivation_campaign_live
          ON motivation_campaign(track) WHERE status IN ('ACTIVE','PAUSED');
        CREATE TABLE IF NOT EXISTS motivation_campaign_event(
          campaign_id INTEGER NOT NULL, version INTEGER NOT NULL, occurred REAL NOT NULL,
          action TEXT NOT NULL, status TEXT NOT NULL, target_day TEXT NOT NULL,
          daily_minutes INTEGER NOT NULL, PRIMARY KEY(campaign_id,version));
        """)
    def _today(self):return local_date(self.m.store.clock(),self.zone)
    def latest(self):
        row=self.db.execute("SELECT * FROM motivation_campaign ORDER BY id DESC LIMIT 1").fetchone()
        return dict(row) if row else None
    def active_budget(self):
        row=self.latest()
        return row["daily_minutes"] if row and row["status"]=="ACTIVE" and self._today()<=parse_date(row["target_day"]) else None
    def _target(self,preset,target):
        today=self._today()
        if preset is not None:
            if type(preset) is not int or preset not in PRESETS or target not in (None,""):raise ValueError("Choose preset or custom date")
            d=today+timedelta(days=preset-1)
        else:d=parse_date(target)
        if not today<=d<=today+timedelta(days=364):raise ValueError("Target must be within the next 365 calendar days")
        return d.isoformat()
    def _event(self,row,action,now):
        self.db.execute("INSERT INTO motivation_campaign_event VALUES(?,?,?,?,?,?,?)",
            (row["id"],row["version"],now,action,row["status"],row["target_day"],row["daily_minutes"]))
    def create(self,minutes,*,preset=None,target=None):
        minutes=budget(minutes);target=self._target(preset,target)
        now=self.m.store.clock();today=local_date(now,self.zone).isoformat()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            if self.db.execute("SELECT 1 FROM motivation_campaign WHERE status IN ('ACTIVE','PAUSED')").fetchone():raise ValueError("Existing live campaign")
            cur=self.db.execute("""INSERT INTO motivation_campaign(track,created,start_day,target_day,daily_minutes,timezone,status,version,policy)
                VALUES('ocp-java25',?,?,?,?,?,'ACTIVE',1,?)""",(now,today,target,minutes,self.zone.key,POLICY))
            row=dict(self.db.execute("SELECT * FROM motivation_campaign WHERE id=?",(cur.lastrowid,)).fetchone())
            self._event(row,"CREATE",now)
        return row
    def change(self,cid,version,action,*,minutes=None,target=None):
        if type(cid) is not int or type(version) is not int:raise ValueError("Campaign identity")
        now=self.m.store.clock()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            raw=self.db.execute("SELECT * FROM motivation_campaign WHERE id=?",(cid,)).fetchone()
            if raw is None:raise ValueError("Unknown campaign")
            row=dict(raw)
            if row["version"]!=version:raise ValueError("Stale campaign; reload")
            status=row["status"];new_status=status
            new_minutes=row["daily_minutes"];new_target=row["target_day"]
            if action=="EDIT" and status in LIVE:
                new_minutes=budget(minutes);new_target=self._target(None,target)
            elif action=="PAUSE" and status=="ACTIVE":new_status="PAUSED"
            elif action=="RESUME" and status=="PAUSED":new_status="ACTIVE"
            elif action=="COMPLETE" and status in LIVE:new_status="COMPLETED"
            elif action=="ARCHIVE" and status in (*LIVE,"COMPLETED"):new_status="ARCHIVED"
            else:raise ValueError("Invalid campaign transition")
            self.db.execute("UPDATE motivation_campaign SET status=?,target_day=?,daily_minutes=?,version=version+1 WHERE id=? AND version=?",
                (new_status,new_target,new_minutes,cid,version))
            row=dict(self.db.execute("SELECT * FROM motivation_campaign WHERE id=?",(cid,)).fetchone())
            self._event(row,action,now)
        return row
    def report(self):
        row=self.latest();now=self.m.store.clock();today=local_date(now,self.zone)
        result=dict(campaign=row,today=today.isoformat(),max_target=(today+timedelta(days=364)).isoformat(),
                    presets=PRESETS,budgets=BUDGETS,readiness="NOT_ELIGIBLE_STUDY_BANK")
        if not row:return result
        target=parse_date(row["target_day"])
        remaining=max(0,(target-today).days+1)
        planned=sum(not self.missions.is_rest(today+timedelta(days=i)) for i in range(remaining))
        items=self.m.items;history=self.m.store.history()
        current={q["id"]:revision(q) for q in items}
        # Existing mastery evidence is all-time/current-revision, not limited to campaign.
        master=mastery_report(items,history,now);s=master["summary"]
        unseen=sum(r["attempts"]==0 for r in master["rows"])
        incomplete=s["total"]-s["answered"]
        size,cap=mission_limits(row["daily_minutes"])
        p=study_plan(self.missions.learning,items,self.m.pairs,size)
        due=sum(p["eligible"].get(k,0) for k in ("P0","P1","P2","P3"))
        eligible_new=p["eligible"].get("P4",0)
        # Budget is a planning estimate only. Reserve current eligible reviews once;
        # future recall, explanations, labs and mock exams consume extra time.
        capacity=planned*row["daily_minutes"]//3
        # The same unanswered item can also be due. Bounds are descriptive, not forecasts.
        workload_min=max(incomplete,due)
        workload_max=incomplete+due
        active=next((a["id"] for a in sorted(history,key=lambda a:(a["started"],a["id"]))
                     if a["finished"] is None and a["form"] in PRACTICE_FORMS | {30}),None)
        weak=[]
        for m,g in master["modules"].items():
            n=g["first_total"]
            if n>=min(5,g["total"]) and n and g["first_correct"]/n<.85:
                weak.append(dict(module=m,correct=g["first_correct"],total=n))
        weak.sort(key=lambda x:(x["correct"]/x["total"],x["module"]))
        # Descriptive stages, not hard-coded exam objectives or eligibility gates.
        if s["answered"]<ceil(s["total"]*.2):phase="DIAGNOSTICS"
        elif s["answered"]<ceil(s["total"]*.6):phase="FOUNDATIONS"
        elif due or weak:phase="WEAK_AREAS"
        elif incomplete:phase="ADVANCED_PRACTICE"
        else:phase="EXAM_PRACTICE"
        # Completed practice since creation, including paused periods, explicitly labeled.
        sessions=[];attempted=set();days=set()
        for a in history:
            if a["finished"] is None or not row["created"]<=a["started"]<=a["finished"]<=now or a["form"] not in PRACTICE_FORMS:continue
            ids={q["id"] for i,q in enumerate(a["questions"]) if current.get(q["id"])==revision(q) and completed_choices(a,i,q)}
            if ids:sessions.append(a["id"]);attempted.update(ids);days.add(local_date(a["finished"],self.zone).isoformat())
        if row["status"]!="ACTIVE":next_action="CAMPAIGN_INACTIVE"
        elif not remaining:next_action="TARGET_PASSED"
        elif active:next_action="RESUME"
        elif self.missions.is_rest(today):next_action="REST"
        elif due:next_action="REVIEW"
        elif eligible_new:next_action="NEW"
        elif p["pairs"]:next_action="TRANSFER"
        else:next_action="NO_ELIGIBLE_TASKS"
        result.update(remaining_days=remaining,planned_days=planned,budget_minutes=planned*row["daily_minutes"],
            capacity=capacity,workload_min=workload_min,workload_max=workload_max,
            capacity_gap=max(0,workload_min-capacity),potential_gap=max(0,workload_max-capacity),
            daily_needed=None if not planned else ceil(workload_max/planned),phase=phase,
            summary=s,unseen=unseen,incomplete=incomplete,due=due,weak=weak[:5],
            size=size,mission_cap=cap,selected_count=min(cap,len(p["selected"])),
            next_action=next_action,active_attempt=active,
            campaign_sessions=len(sessions),campaign_items=len(attempted),campaign_days=len(days),
            events=[dict(e) for e in self.db.execute("SELECT * FROM motivation_campaign_event WHERE campaign_id=? ORDER BY version DESC",(row["id"],))])
        return result
