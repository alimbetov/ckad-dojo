"""MOT-R8: revision-aware error episodes and comparable practice records.

Derived from finalized canonical evidence. Recovery uses existing mastery transitions;
no XP bonuses, new scheduler, or official readiness.
"""
from collections import defaultdict,Counter
from hashlib import sha256
import json
from engine import score
from learning import revision
from mastery import question_evidence,state_for
from motivation_adapters import PRACTICE_FORMS
from study import canonical_queue,plan_config,PLAN_FORM

POLICY="MOT-R8-v1"

def episodes(items,history,now):
    finalized=[a for a in history if a["form"] in PRACTICE_FORMS and a["finished"] is not None and a["started"]<=a["finished"]<=now]
    current,events=question_evidence(items,finalized)
    rows=[]
    for key,q in current.items():
        chain=[];active=None
        def transition(e,before,after):
            nonlocal active
            failure=not e["correct"] or e["confidence"] in ("GUESS","UNSURE")
            if failure:
                if active is None and not e["answered"] and not chain:return
                if active is None or active["recovered_at"] is not None:
                    active=dict(id=q["id"]+":"+key[1]+":"+e["attempt"],qid=q["id"],module=q["module"],
                                revision=key[1],source=e["attempt"],opened=e["finished"],failures=0,
                                recovered_at=None,recovery_attempt=None,regression=bool(chain))
                    chain.append(active)
                active["failures"]+=1
            elif active is not None and active["recovered_at"] is None and after>=3 and after>before:
                active["recovered_at"]=e["finished"];active["recovery_attempt"]=e["attempt"]
        state=state_for(q,events[key],now,on_transition=transition)
        if not chain:continue
        last=chain[-1]
        if last["recovered_at"] is not None:
            status="REVIEW_DUE" if state["overdue"] else "RECOVERED"
        else:status="REGRESSED" if last["regression"] else "RECOVERING" if state["stage"] else "UNRESOLVED"
        rows.append(dict(qid=q["id"],module=q["module"],topic=state["topic"],revision=key[1],
                         state=status,stage=state["stage"],due=state["due"],episodes=chain,
                         episode_count=len(chain),last=state["last"]))
    return sorted(rows,key=lambda r:(r["module"],r["qid"]))

def records(history,now):
    """Compare only identical canonical question sets, revisions, generation,
    duration and exact local exposure count. Different sets are not equivalent.
    """
    eligible=sorted((a for a in history if a["form"] in PRACTICE_FORMS and a["started"]<=now),
                    key=lambda a:(a["started"],a["id"]))
    assigned=set();groups=defaultdict(list)
    # Linear pass over assigned snapshots (after ordering); equal-time shared IDs
    # conservatively count as exposed for both attempts, even if one is unfinished.
    assignments={a["id"]:{(q["id"],revision(q)) for q in a["questions"]} for a in eligible}
    at_time=defaultdict(Counter)
    for a in eligible:at_time[a["started"]].update(assignments[a["id"]])
    for a in eligible:
        keys=assignments[a["id"]]
        fresh=sum(key not in assigned and at_time[a["started"]][key]==1 for key in keys)
        assigned.update(keys)
        if a["finished"] is None or a["finished"]>now or a["finished"]<a["started"]:continue
        s=score(a)
        if s["completion"]!="SUBMITTED" or not all(len(a["answers"].get(str(i),[]))==len(q["correct"]) for i,q in enumerate(a["questions"])):continue
        signature=sha256(json.dumps([a["form"],a.get("generation",{}),sorted(keys),a["deadline"]-a["started"],fresh],sort_keys=True,separators=(",",":")).encode()).hexdigest()
        groups[signature].append(dict(attempt=a["id"],finished=a["finished"],correct=s["correct"],total=s["total"],fresh=fresh,form=a["form"],confidence_recorded=s["confidence_recorded"]))
    out=[]
    for sig,rs in groups.items():
        rs.sort(key=lambda r:(r["finished"],r["attempt"]))
        best=max(rs,key=lambda r:(r["correct"],-r["finished"]))
        out.append(dict(signature=sig,attempts=len(rs),best=best,first=rs[0],latest=rs[-1],improvement=rs[-1]["correct"]-rs[0]["correct"] if len(rs)>1 else None))
    return sorted(out,key=lambda r:(-r["latest"]["finished"],r["signature"]))

class ErrorRevenge:
    def __init__(self,motivation,learning):
        self.m=motivation;self.learning=learning;self.store=motivation.store
    def plan(self,size=10):
        plan_config(size)
        history=self.store.history();now=self.store.clock()
        rows=episodes(self.m.items,history,now)
        ids={r["qid"] for r in rows if r["state"]!="RECOVERED"}
        cards=self.learning.dashboard(self.m.items)["cards"]
        queue=canonical_queue(self.m.items,history,cards,now,size,eligible_ids=ids)
        cfg={**plan_config(size),"purpose":"ERROR_REVENGE","motivation_policy":POLICY}
        active=next((a for a in history if a["finished"] is None),None)
        return dict(rows=rows,queue=queue,config=cfg,active=active,history=history,now=now)
    def start(self,size):
        if type(size) is not int:raise ValueError("Size")
        p=self.plan(size)
        if p["active"]:
            if p["active"]["generation"]==p["config"]:return p["active"]["id"]
            raise ValueError("Resume active practice first")
        qs=[r["question"] for r in p["queue"]["selected"]]
        if not qs:raise ValueError("No eligible error review")
        return self.store.start_generated(PLAN_FORM,qs,p["config"])
    def report(self,size=10):
        p=self.plan(size);rows=p["rows"]
        counts={k:sum(r["state"]==k for r in rows) for k in ("UNRESOLVED","RECOVERING","RECOVERED","REGRESSED","REVIEW_DUE")}
        return dict(rows=rows,counts=counts,affected=len(rows),episodes=sum(r["episode_count"] for r in rows),
                    historical_recoveries=sum(e["recovered_at"] is not None for r in rows for e in r["episodes"]),
                    eligible=sum(p["queue"]["eligible"].values()),deferred=sum(p["queue"]["deferred"].values()),
                    selected=len(p["queue"]["selected"]),busy=p["queue"]["busy"],
                    active=None if not p["active"] else p["active"]["id"],records=records(p["history"],p["now"])[:30],
                    policy=POLICY,readiness="NOT_ELIGIBLE_STUDY_BANK")
