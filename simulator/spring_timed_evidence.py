"""Current revision evidence for finalized Spring timed draft snapshots."""
from collections import defaultdict
from copy import deepcopy
from spring_qualification import digest, DRAFT

def matched_snapshot(q, stored):
    if stored.get("source_digest") != digest(q):
        return False
    p=stored.get("permutation")
    if not isinstance(p,list) or len(p)!=4 or any(type(i) is not int for i in p) or sorted(p)!=list(range(4)):
        return False
    expected=deepcopy(q)
    for lang in ("en","ru"):
        expected["options"][lang]=[q["options"][lang][i] for i in p]
        expected["explanation"][lang]["options"]=[q["explanation"][lang]["options"][i] for i in p]
    expected["correct"]=sorted(i for i,old in enumerate(p) if old in q["correct"])
    return (stored.get("spring_question")==expected
            and stored.get("id")==q["id"] and stored.get("module")==q["module"]
            and stored.get("topic")==q["topic"] and stored.get("prompt")==q["prompt"]["en"]
            and stored.get("options")==dict(zip("ABCD",expected["options"]["en"]))
            and stored.get("correct")==["ABCD"[i] for i in expected["correct"]])

def timed_evidence(items, history):
    from spring_timed_exam import SPRING_FORM, POLICY
    bank={q["id"]:q for q in items}
    if len(bank)!=len(items):raise ValueError("Duplicate Spring bank IDs")
    events=defaultdict(list)
    excluded=0
    completed=[a for a in history if a.get("finished") is not None and a.get("form")==SPRING_FORM
               and (a.get("generation") or {}).get("policy")==POLICY
               and (a.get("generation") or {}).get("mode")==DRAFT]
    for a in sorted(completed,key=lambda a:(a["finished"],a["started"],a["id"])):
        counts=defaultdict(int)
        for stored in a["questions"]:counts[stored.get("id")]+=1
        for i,stored in enumerate(a["questions"]):
            qid=stored.get("id");q=bank.get(qid)
            if q is None or counts[qid]!=1 or not matched_snapshot(q,stored):
                excluded+=1;continue
            selected=a["answers"].get(str(i),[])
            if (not isinstance(selected,list) or any(type(x) is not str or x not in ("A","B","C","D") for x in selected)
                or len(set(selected))!=len(selected) or len(selected)>len(stored["correct"])):
                excluded+=1;continue
            events[qid].append((bool(selected),bool(selected) and set(selected)==set(stored["correct"])))
    rows=[]
    for qid,q in bank.items():
        es=events[qid]
        rows.append(dict(id=qid,module=q["module"],topic=q["topic"],level=q["difficulty"],
            answered=any(e[0] for e in es),first=es[0][1] if es else None,latest=es[-1][1] if es else None))
    return dict(rows=rows,transfer={},spring=True,excluded_events=excluded,completed_attempts=len(completed))

def combined_coverage(untimed,timed):
    u={r["id"] for r in untimed["rows"] if r["answered"]}
    t={r["id"] for r in timed["rows"] if r["answered"]}
    return dict(total=len(untimed["rows"]),answered=len(u|t),untimed=len(u),timed=len(t),overlap=len(u&t))
