"""Explicit reference index and manifest-bound published paired practice."""
import json
from collections import defaultdict
from bank import TRACK,TARGETS
from learning import revision
from mastery import mastery_report,question_evidence

TRANSFER_FORM=30
CLASSIFICATION="PUBLISHED_PAIRED_PRACTICE"

def load_pairs(items,track=TRACK):
    data=json.loads((track/"transfer-pairs.json").read_text(encoding="utf-8"))
    if data.get("schema")!=1 or data.get("classification")!=CLASSIFICATION:raise ValueError("Transfer schema")
    byid={q["id"]:q for q in items}
    cases={};pairs={};source_ids=set();concepts=set()
    for e in data["entries"]:
        q=byid.get(e["source_id"])
        if q is None:
            if len(items)==sum(TARGETS):raise ValueError("Unknown canonical source: "+e["source_id"])
            continue
        if e["id"] in pairs or e["source_id"] in source_ids or e["concept"] in concepts:
            raise ValueError("Duplicate transfer identity")
        source_ids.add(e["source_id"]);concepts.add(e["concept"])
        if revision(e["source_snapshot"])!=revision(q):
            raise ValueError("Stale paired source: "+q["id"])
        m=q["module"]
        if m not in cases:
            path=track/"modules"/m/"qualification-cases.json"
            cases[m]={x["id"]:x for x in json.loads(path.read_text(encoding="utf-8"))}
        base=e["source_case"];case=e["variant_case"]
        if (base["id"]!=q["id"] or case["id"]==base["id"] or base["questionId"]!=q["id"] or case["questionId"]!=q["id"]
            or cases[m].get(base["id"])!=base or cases[m].get(case["id"])!=case or base["code"]==case["code"]
            or base["code"] not in q["prompt"] or case["exception"] is not None or case["stdout"] is None):
            raise ValueError("Stale or invalid pair fixture: "+q["id"])
        expected="Normal completion; no output" if case["stdout"]=="" else "Output: "+json.dumps(case["stdout"],ensure_ascii=False)
        if (len(e["options"])!=4 or len(set(e["options"].values()))!=4 or set(e["options"])!=set("ABCD")
            or len(e["correct"])!=1 or e["options"].get(e["correct"][0])!=expected or not e["en"].strip() or not e["ru"].strip()
            or not q.get("rule") or not e["id"].startswith("TRANSFER-")):
            raise ValueError("Invalid paired answer: "+q["id"])
        variant=dict(id=e["id"],module=m,topic=q["topic"],rule=q["rule"],level=q["level"],
            prompt="What happens when the following Java SE 25 code is compiled and run? Assume no resource exhaustion or external interruption.\n\n```java\n"+case["code"]+"\n```",
            options=e["options"],correct=e["correct"],en=e["en"],ru=e["ru"])
        pairs[e["id"]]=dict(id=e["id"],concept=e["concept"],title=e["title"],source=q,variant=variant,
            case_id=case["id"],classification=CLASSIFICATION)
    return pairs

def configuration(pair):
    return dict(mode="transfer",size=1,source_id=pair["source"]["id"],source_revision=revision(pair["source"]),
                variant_id=pair["id"],variant_revision=revision(pair["variant"]),classification=CLASSIFICATION)

def reference_graph(items,report):
    states={r["id"]:r for r in report["rows"]}
    groups=defaultdict(list)
    for q in items:
        groups[(q["module"],q.get("topic") or q["module"],q.get("rule") or "")].append(q["id"])
    return [dict(module=m,topic=t,reference=r,ids=sorted(ids),
        answered=sum(states[i]["answered"]>0 for i in ids),
        retained=sum(states[i]["state"]=="RETAINED" for i in ids))
        for (m,t,r),ids in sorted(groups.items())]

def pair_report(pairs,items,history,now):
    report=mastery_report(items,history,now)
    states={r["id"]:r for r in report["rows"]}
    _,events=question_evidence(items,history)
    result=[]
    for p in pairs.values():
        source=p["source"];variant=p["variant"];cfg=configuration(p)
        se=events[(source["id"],revision(source))]
        attempts=[a for a in history if a["form"]==TRANSFER_FORM and a.get("generation")==cfg
                  and len(a["questions"])==1 and a["questions"][0]["id"]==variant["id"] and revision(a["questions"][0])==cfg["variant_revision"]]
        attempts.sort(key=lambda a:(a["started"],a["id"]))
        done=[a for a in attempts if a["finished"] is not None]
        active=next((a["id"] for a in attempts if a["finished"] is None),None)
        first=attempts[0] if attempts and attempts[0]["finished"] is not None else None
        def correct(a):return set(a["answers"].get("0",[]))==set(variant["correct"])
        prior=[e for e in se if first and e["finished"]<first["started"]]
        confident=bool(first and prior and prior[-1]["correct"] and prior[-1]["confidence"]=="SURE"
                       and correct(first) and first["confidence"].get("0")=="SURE")
        latest=max(done,key=lambda a:(a["finished"],a["id"])) if done else None
        result.append(dict(id=p["id"],concept=p["concept"],title=p["title"],source_id=source["id"],module=source["module"],
            case_id=p["case_id"],source_state=states[source["id"]]["state"],eligible=any(e["answered"] for e in se),
            active=active,attempts=len(done),correct=sum(correct(a) for a in done),
            first_confident_pair=confident,latest_correct=correct(latest) if latest else None,
            latest_attempt=latest["id"] if latest else None))
    return sorted(result,key=lambda x:x["id"])
