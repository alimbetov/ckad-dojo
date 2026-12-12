"""MOT-R6: read-only Galaxy progression over the existing Knowledge Zones.

Authored bank topic membership is not an independently qualified skill taxonomy.
No new learning scheduler, knowledge inference, XP grant or exam admission.
"""
from collections import defaultdict
from hashlib import sha256
import json
from mastery_zones import metrics,evidence,zone,evidence_threshold
from motivation_adapters import PRACTICE_FORMS
from knowledge import pair_report
from motivation_skill_taxonomy import skill,VERSION as SKILL_VERSION

POLICY="MOT-R6-v1"

def topic_id(module,topic):
    return sha256(json.dumps([module,topic],ensure_ascii=False,separators=(",",":")).encode()).hexdigest()

def summarize(rows,pairs):
    m=metrics(rows)
    sample,label=evidence(m)
    color,_=zone(m)
    n=m["total"];seen=m["answered"];first_n=m["finalized"]
    enough=sample not in ("empty","none","insufficient")
    strong=enough and n>=5 and seen>=max(5,evidence_threshold(n)) and 5*seen>=4*n and 100*m["first"]>=85*first_n and 100*m["latest"]>=85*first_n
    # This label describes current published-practice evidence, not mastery.
    state=("INSUFFICIENT" if not enough else "FRESH_RETENTION_BROAD" if strong and 5*m["retained"]>=4*n and not m["due"]
           else "BROAD_STRONG_PRACTICE" if strong else "WEAK_FIRST" if 100*m["first"]<60*first_n else "IN_PROGRESS")
    return dict(**m,sample=sample,sample_label=label,color=color,state=state,
        coverage=None if not n else 100*seen/n,
        first_accuracy=None if not first_n else 100*m["first"]/first_n,
        latest_accuracy=None if not first_n else 100*m["latest"]/first_n,
        pair_total=len(pairs),pair_attempted=sum(p["attempts"]>0 for p in pairs),
        pair_confirmed=sum(p["first_confident_pair"] for p in pairs))

def progression(java,paired_rows,items=None):
    rows=java["rows"]
    by_id={r["id"]:r for r in rows}
    if len(by_id)!=len(rows):raise ValueError("Duplicate Galaxy question ID")
    inventory={q["id"]:q for q in (items or [])}
    groups=defaultdict(list);topics=defaultdict(list);module_pairs=defaultdict(list);topic_pairs=defaultdict(list)
    for row in rows:
        groups[row["module"]].append(row)
        topics[(row["module"],row["topic"])].append(row)
    seen_pairs=set()
    for pair in paired_rows:
        if pair["id"] in seen_pairs:raise ValueError("Duplicate Galaxy pair")
        seen_pairs.add(pair["id"])
        source=by_id.get(pair["source_id"])
        if source is None or source["module"]!=pair["module"]:raise ValueError("Galaxy pair source mismatch")
        module_pairs[source["module"]].append(pair)
        topic_pairs[(source["module"],source["topic"])].append(pair)
    modules={}
    for module,rs in sorted(groups.items()):
        m=summarize(rs,module_pairs[module]);m["module"]=module
        m["topics"]=[dict(id=topic_id(mod,topic),topic=topic,**summarize(tr,topic_pairs[(mod,topic)]))
                      for (mod,topic),tr in sorted(topics.items()) if mod==module]
        skill_groups=defaultdict(list);skill_pairs=defaultdict(list);definitions={}
        for row in rs:
            definition=skill(module,row["topic"],inventory.get(row["id"]));sid=definition["id"]
            definitions[sid]=definition;skill_groups[sid].append(row)
        for pair in module_pairs[module]:
            sid=skill(module,by_id[pair["source_id"]]["topic"],inventory.get(pair["source_id"]))["id"]
            skill_pairs[sid].append(pair)
        m["skills"]=[dict(**definitions[sid],**summarize(sr,skill_pairs[sid]),
                         topics=sorted({row["topic"] for row in sr}))
                     for sid,sr in sorted(skill_groups.items())]
        modules[module]=m
    weak=sorted((m for m in modules.values() if m["state"]=="WEAK_FIRST"),
                key=lambda m:(m["first_accuracy"],-m["due"],m["module"]))
    return dict(policy=POLICY,modules=modules,total=summarize(rows,paired_rows),
        topic_count=len(topics),skill_version=SKILL_VERSION,
        skill_count=sum(len(m["skills"]) for m in modules.values()),
        unmapped=sum(s["total"] for m in modules.values() for s in m["skills"] if s["status"]=="UNMAPPED"),weak=[m["module"] for m in weak],
        broad=sum(m["state"] in ("BROAD_STRONG_PRACTICE","FRESH_RETENTION_BROAD") for m in modules.values()),
        readiness="NOT_ELIGIBLE_STUDY_BANK",taxonomy="AUTHORED_BANK_TOPICS_NOT_INDEPENDENTLY_QUALIFIED")

def project(java,items,pairs,history,now):
    # Preserve active first-attempt fences for pair_report. No future finalizations.
    admitted=[a for a in history if a["form"] in PRACTICE_FORMS | {30}
              and a["started"]<=now and (a["finished"] is None or a["finished"]<=now)]
    return progression(java,pair_report(pairs,items,admitted,now),items)
