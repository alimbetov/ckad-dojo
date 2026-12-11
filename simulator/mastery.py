"""Conservative, revision-aware familiar-question evidence, not certification readiness.

Derived from immutable finalized attempt snapshots, independent of the adaptive
review-card scheduler. No schema migration and no transfer/mastery promotion.
"""
from collections import Counter,defaultdict
from learning import revision,DAY,INTERVALS

STATES=("UNSEEN","ATTEMPTED","LEARNING","UNDERSTOOD","RETAINED","TRANSFERRED","MASTERED")
CONFIDENCES=("SURE","UNSURE","GUESS","UNSET")
REFRESH_DAYS=30

def question_evidence(items,history):
    current={(q["id"],revision(q)):q for q in items}
    if len(current)!=len(items) or len({q["id"] for q in items})!=len(items):
        raise ValueError("Duplicate current bank IDs")
    events=defaultdict(list)
    for a in sorted((a for a in history if a["finished"] is not None),
                    key=lambda a:(a["finished"],a["started"],a["id"])):
        for i,q in enumerate(a["questions"]):
            key=(q["id"],revision(q))
            if key not in current:continue
            choices=a["answers"].get(str(i),[])
            conf=a.get("confidence",{}).get(str(i),"UNSET")
            events[key].append(dict(started=a["started"],finished=a["finished"],
                attempt=a["id"],answered=bool(choices),correct=set(choices)==set(q["correct"]),
                confidence=conf if choices and conf in CONFIDENCES else "UNSET"))
    return current,events

def state_for(q,events,now,*,on_transition=None):
    stage=0;anchor=None;last_finished=None;state="UNSEEN";due=None;any_answered=False
    retention_gaps={g:dict(checks=0,correct=0,confirmed=0,blank=0) for g in (*INTERVALS,REFRESH_DAYS)}
    checked=set();regressions=0
    for e in events:
        previous_stage=stage
        ok=e["correct"];conf=e["confidence"]
        # Count the first eligible outcome per scheduled opportunity, not repeated attempts.
        if stage and due is not None and e["started"]>=due and (last_finished is None or e["started"]>last_finished):
            opportunity=(stage,anchor,due)
            if opportunity not in checked:
                checked.add(opportunity)
                gap=INTERVALS[stage-1] if stage<5 else REFRESH_DAYS
                b=retention_gaps[gap];b["checks"]+=1;b["correct"]+=int(ok)
                b["confirmed"]+=int(ok and conf=="SURE");b["blank"]+=int(not e["answered"])
        if stage>=2 and (not ok or conf in ("GUESS","UNSURE")):regressions+=1
        # Any wrong or explicitly uncertain outcome invalidates the familiar-recall chain.
        # A blank response is not evidence of knowledge; after a previous correct it resets the chain.
        if not ok or conf in ("GUESS","UNSURE"):
            stage=0;anchor=None;due=None
            state="LEARNING" if e["answered"] or any_answered else "ATTEMPTED"
        elif conf=="SURE":
            # Non-overlapping attempts only. A delayed submission cannot manufacture spaced evidence.
            if last_finished is None or e["started"]>last_finished:
                if stage==0:
                    stage=1;anchor=e["finished"];due=anchor+INTERVALS[0]*DAY
                elif e["started"]>=due:
                    stage=min(5,stage+1);anchor=e["finished"]
                    due=anchor+(INTERVALS[stage-1] if stage<5 else REFRESH_DAYS)*DAY
            if stage:state="RETAINED" if stage==5 else "UNDERSTOOD" if stage>=2 else "ATTEMPTED"
            elif state=="UNSEEN":state="ATTEMPTED"
        else:
            # Correct with missing confidence is recorded, but cannot promote or refresh a chain.
            if state=="UNSEEN":state="ATTEMPTED"
        any_answered=any_answered or e["answered"]
        last_finished=e["finished"]
        if on_transition is not None:on_transition(e,previous_stage,stage)
    return dict(id=q["id"],module=q["module"],topic=q.get("topic") or q["module"],
                state=state,stage=stage,due=due,overdue=due is not None and due<=now,
                attempts=len(events),answered=sum(e["answered"] for e in events),
                correct=sum(e["correct"] for e in events),
                last=events[-1]["finished"] if events else None,
                first_correct=events[0]["correct"] if events else None,
                last_confidence=events[-1]["confidence"] if events else None,
                retention_gaps=retention_gaps,regressions=regressions)

def calibration(events):
    bins={c:{"correct":0,"total":0} for c in CONFIDENCES};unanswered=0
    for e in events:
        if not e["answered"]:
            unanswered+=1;continue
        b=bins[e["confidence"]];b["total"]+=1;b["correct"]+=int(e["correct"])
    answered=sum(b["total"] for b in bins.values())
    recorded=answered-bins["UNSET"]["total"]
    return dict(bins=bins,answered=answered,recorded=recorded,unanswered=unanswered,
                confident_wrong=bins["SURE"]["total"]-bins["SURE"]["correct"],
                uncertain_correct=bins["UNSURE"]["correct"]+bins["GUESS"]["correct"])

def _aggregate(rows):
    counts=Counter(r["state"] for r in rows)
    return dict(total=len(rows),states={s:counts[s] for s in STATES},
                attempted=sum(r["attempts"]>0 for r in rows),
                answered=sum(r["answered"]>0 for r in rows),
                overdue=sum(r["overdue"] for r in rows),
                first_correct=sum(r["first_correct"] is True for r in rows),
                first_total=sum(r["first_correct"] is not None for r in rows))

def mastery_report(items,history,now):
    current,events=question_evidence(items,history)
    rows=[state_for(q,events[key],now) for key,q in current.items()]
    modules=defaultdict(list);topics=defaultdict(list)
    for r in rows:
        modules[r["module"]].append(r);topics[(r["module"],r["topic"])].append(r)
    return dict(summary=_aggregate(rows),rows=sorted(rows,key=lambda r:r["id"]),
                modules={m:_aggregate(rs) for m,rs in modules.items()},
                topics={t:_aggregate(rs) for t,rs in topics.items()},
                first=calibration(es[0] for es in events.values() if es),
                all=calibration(e for es in events.values() for e in es),
                readiness="NOT_ELIGIBLE_STUDY_BANK")
