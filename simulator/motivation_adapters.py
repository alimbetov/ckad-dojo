"""MOT-R1A: deterministic reward candidates from immutable Java practice snapshots.

All stable milestones are consumed once, including zero-point baseline decisions.
No independent readiness or Spring evidence is admitted.
"""
from collections import defaultdict
from learning import revision
from mastery import state_for
from knowledge import configuration

LEVEL_XP={"L1":5,"L2":10,"L3":20,"L4":35,"L5":50}
PRACTICE_FORMS=frozenset(range(30)) | {31}

def candidates(items, history, pairs):
    current={q["id"]:revision(q) for q in items}
    if len(current)!=len(items):
        raise ValueError("Duplicate canonical IDs")
    history=sorted(history,key=lambda a:(a["finished"] if a["finished"] is not None else float("inf"),a["started"],a["id"]))
    groups=defaultdict(list)
    snapshots={}
    by_id=defaultdict(list)
    out=[]
    def emit(e,kind,key,points,reason):
        out.append(dict(source_key=key,reward_kind=kind,attempt=e["attempt"],
                        qid=e["qid"],revision=e["revision"],finished=e["finished"],
                        started=e["started"],points=points,reason=reason))
    for a in history:
        if a["finished"] is None or a["form"] not in PRACTICE_FORMS:
            continue
        for i,q in enumerate(a["questions"]):
            if not q["id"].startswith("OCP25-"):
                continue
            rev=revision(q);key=(q["id"],rev)
            choices=a["answers"].get(str(i),[])
            e=dict(qid=q["id"],revision=rev,attempt=a["id"],started=a["started"],
                   finished=a["finished"],answered=bool(choices),
                   correct=bool(choices) and set(choices)==set(q["correct"]),
                   confidence=a.get("confidence",{}).get(str(i),"UNSET"),
                   level=q.get("level"))
            groups[key].append(e);snapshots[key]=q;by_id[q["id"]].append(e)
    for qid,events in by_id.items():
        first=next((e for e in events if e["answered"]),None)
        if first:
            points=LEVEL_XP.get(first["level"],0) if first["correct"] and first["confidence"]=="SURE" else 0
            emit(first,"FIRST_CORRECT",qid,points,"First answered outcome; confident exact-set success required")
    for (qid,rev),events in groups.items():
        had_error=False
        def transition(e,before,after):
            nonlocal had_error
            if e["answered"] and (not e["correct"] or e["confidence"] in ("GUESS","UNSURE")):
                had_error=True
            if after>before and after>=2:
                emit(e,"SPACED_"+str(after-1),qid,30,"Mastery due step "+str(after-1))
                if after>=3 and had_error:
                    emit(e,"ERROR_RECOVERED",qid,25,"Two spaced confident recall advances after error")
                if after==5:
                    emit(e,"RETAINED",qid,100,"First retained milestone")
        state_for(snapshots[(qid,rev)],events,0,on_transition=transition)
    # A pair is a published practice item, never an independent novel transfer.
    # First started variant wins even across revisions; an unfinished first attempt blocks later rewards.
    variants=defaultdict(list)
    for a in history:
        if a["form"]==30 and len(a["questions"])==1:
            variants[a["questions"][0]["id"]].append(a)
    for pid,attempts in variants.items():
        first=min(attempts,key=lambda a:(a["started"],a["id"]))
        if first["finished"] is None:
            continue
        q=first["questions"][0];rev=revision(q)
        pair=pairs.get(pid);cfg=configuration(pair) if pair else None
        prior=[] if not cfg else [e for e in groups.get((cfg["source_id"],cfg["source_revision"]),[]) if e["finished"]<first["started"]]
        ok=bool(cfg and first.get("generation")==cfg and rev==cfg["variant_revision"] and prior
                and prior[-1]["correct"] and prior[-1]["confidence"]=="SURE"
                and set(first["answers"].get("0",[]))==set(q["correct"])
                and first.get("confidence",{}).get("0")=="SURE")
        e=dict(attempt=first["id"],qid=pid,revision=rev,finished=first["finished"],started=first["started"])
        emit(e,"PUBLISHED_TRANSFER",pid,25 if ok else 0,"Published paired practice; first confident pair required")
    for e in out:
        e["current"]= (e["qid"] in pairs and revision(pairs[e["qid"]]["variant"])==e["revision"]
                       if e["reward_kind"]=="PUBLISHED_TRANSFER" else current.get(e["qid"])==e["revision"])
    return sorted(out,key=lambda e:(e["finished"],e["started"],e["attempt"],e["source_key"],e["reward_kind"]))
