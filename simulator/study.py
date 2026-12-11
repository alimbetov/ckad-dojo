"""Daily study recommendations and observed delayed recall; not predictive readiness."""
from collections import Counter,defaultdict
from learning import DAY,revision
from mastery import mastery_report,question_evidence
from knowledge import pair_report

PLAN_FORM=31
SIZES=(10,20)
PRIORITIES=("P0","P1","P2","P3","P4","P5")

def plan_config(size):
    if size not in SIZES:raise ValueError("Study size")
    return dict(mode="study",size=size,policy="R5.6-v1")

def canonical_queue(items,history,cards,now,size,*,eligible_ids=None):
    plan_config(size)
    report=mastery_report(items,history,now)
    current,events=question_evidence(items,history)
    states={r["id"]:r for r in report["rows"]}
    card_by={(c["qid"],c["revision"]):c for c in cards}
    active={(q["id"],revision(q)) for a in history if a["finished"] is None for q in a["questions"]}
    eligible=[];deferred=[];busy=0
    for key,q in current.items():
        if eligible_ids is not None and q['id'] not in eligible_ids:continue
        if key in active:
            busy+=1;continue
        es=events[key];last=es[-1] if es else None;r=states[q["id"]]
        card=card_by.get(key,{})
        due_dates=[d for d in (r["due"],card.get("due")) if d is not None]
        due=min(due_dates) if due_dates else None
        if last is None:
            priority="P4";reason="Unseen current question"
        else:
            # Stage-zero remediation and missing-confidence attempts also get a cooldown.
            # Either scheduler may trigger a review, but neither can bypass a recent failure.
            if not last["correct"] or last["confidence"]!="SURE" or r["stage"]==0:
                due=max(last["finished"]+DAY,due) if due is not None else last["finished"]+DAY
            if not last["correct"] and last["confidence"]=="SURE" and last["answered"]:
                priority="P0";reason="Confident wrong"
            elif r["due"] is not None and r["due"]<=now or card.get("stage",0)>0 and card.get("due") is not None and card["due"]<=now:
                priority="P1";reason="Spaced recall due"
            elif not last["correct"] and q.get("level") in ("L4","L5"):
                priority="P2";reason="Advanced incorrect or unanswered"
            elif last["correct"] and last["confidence"] in ("GUESS","UNSURE"):
                priority="P3";reason="Uncertain correct"
            else:
                priority="P1";reason="Review or confidence confirmation"
            if due is None:continue
        g=report["modules"][q["module"]]
        # Beta(1,1) shrinkage avoids treating no samples as zero knowledge.
        risk=(g["first_correct"]+1)/(g["first_total"]+2)
        row=dict(id=q["id"],module=q["module"],topic=r["topic"],level=q.get("level","UNCLASSIFIED"),
                 priority=priority,reason=reason,due=due,risk=risk,question=q)
        (deferred if due is not None and due>now else eligible).append(row)
    # Strict priority; earliest due; weak modules first. Within unseen ties spread load by module.
    counts=Counter();selected=[]
    pool=eligible.copy()
    while pool and len(selected)<size:
        row=min(pool,key=lambda x:(x["priority"],x["due"] if x["due"] is not None else now,
                   x["risk"],counts[x["module"]],x["id"]))
        pool.remove(row);selected.append(row);counts[row["module"]]+=1
    return dict(selected=selected,eligible=dict(Counter(x["priority"] for x in eligible)),
                deferred=dict(Counter(x["priority"] for x in deferred)),busy=busy,
                next_due=min((x["due"] for x in deferred),default=None))

def study_plan(learning,items,pairs,size):
    d=learning.dashboard(items);history=learning.store.history();now=learning.store.clock()
    plan=canonical_queue(items,history,d["cards"],now,size)
    active=next((a for a in history if a["form"]==PLAN_FORM and a["finished"] is None and a["generation"]==plan_config(size)),None)
    plan["active"]=active["id"] if active else None
    plan["active_count"]=len(active["questions"]) if active else 0
    # Separate optional lane, never replaces higher-priority canonical reviews.
    candidates=[]
    by_attempt={a["id"]:a for a in history}
    for r in pair_report(pairs,items,history,now):
        if not r["eligible"]:continue
        if r["active"]:candidates.append({**r,"priority":"P5"});continue
        last=by_attempt.get(r["latest_attempt"])
        if last and (last["finished"]+DAY>now or r["latest_correct"] and last["confidence"].get("0")=="SURE"):
            continue
        candidates.append({**r,"priority":"P5"})
    plan["pairs"]=sorted(candidates,key=lambda r:(not bool(r["active"]),r["attempts"]>0,r["id"]))[:2]
    plan["seconds"]=(plan["active_count"] if active else len(plan["selected"]))*180
    plan["pair_seconds"]=144*len(plan["pairs"])
    return plan

def retention_report(items,history,now):
    report=mastery_report(items,history,now)
    result=defaultdict(lambda:dict(total=0,retained=0,fresh_retained=0,overdue_retained=0,due=0,
                    next_24h=0,next_7d=0,checks=0,correct=0,confirmed=0,blank=0,regressions=0,
                    gaps={g:dict(checks=0,correct=0,confirmed=0,blank=0) for g in (1,3,7,14,30)}))
    for r in report["rows"]:
        for g in (result["ALL"],result[r["module"]]):
            g["total"]+=1
            retained=r["state"]=="RETAINED"
            g["retained"]+=retained;g["fresh_retained"]+=retained and not r["overdue"]
            g["overdue_retained"]+=retained and r["overdue"];g["due"]+=r["overdue"]
            if r["due"] is not None and now<r["due"]<=now+DAY:g["next_24h"]+=1
            if r["due"] is not None and now+DAY<r["due"]<=now+7*DAY:g["next_7d"]+=1
            g["regressions"]+=r["regressions"]
            for gap,b in r["retention_gaps"].items():
                for field,value in b.items():
                    g["gaps"][gap][field]+=value;g[field]+=value
    return dict(result)
