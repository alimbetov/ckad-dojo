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

# Explicit module admission policy. Legacy J10 options and prompts remain unchanged.
EXACT_PRACTICE_MODULES={
    "J01": ("interactive-transfer-j01.json","j01/audit-r710a-exact-transfer.json",80,48727430957),
    "J10": ("interactive-transfer-pilot.json","j10/r728-exact-transfer.json",70,48713293891),
    "J09": ("interactive-transfer-j09.json","j09/r727-exact-transfer.json",90,48713293928),
    "J05": ("interactive-transfer-j05.json","j05/r725-exact-transfer.json",100,48713293878),
    "J06": ("interactive-transfer-j06.json","j06/r725b-exact-transfer.json",110,48713293892),
    "J08": ("interactive-transfer-j08.json","j08/r725d-exact-transfer.json",70,48713293897),
    "J07": ("interactive-transfer-j07.json","j07/r725c-exact-transfer.json",70,48713293940),
    "J11": ("interactive-transfer-j11.json","j11/r729-exact-transfer.json",70,48725204173),
    "J12": ("interactive-transfer-j12.json","j12/r730-exact-transfer.json",80,48725204153),
}
HISTORICAL_RUNTIME_SHA="16071b1d970de8091363938d73b90a46264c2872"
J09_HEADING="What happens when this modified Java SE 25 program is compiled and run? Assume normal scheduling progress, no resource exhaustion and no external interruption. Select one."

def exact_outcome(case):
    """Distinguish stdout, compiler rejection, main and worker failures."""
    if not case["compile"]:
        return "Compilation fails"
    stdout=case["stdout"]
    suffix="; no stdout" if stdout=="" else "; stdout: "+json.dumps(stdout,ensure_ascii=False)
    main=case.get("exception")
    worker=case.get("worker_exception")
    if main and worker:
        raise ValueError("Combined exception outcome requires explicit admission")
    if main:return "Uncaught main exception: "+main+suffix
    if worker:return "Uncaught worker exception: "+worker+"; main completes"+suffix
    return "Normal completion; no output" if stdout=="" else "Output: "+json.dumps(stdout,ensure_ascii=False)

def load_interactive_pairs(items,track=TRACK):
    """Explicit module manifests, source-bound edits and historical runtime pins.

    All variants are published study material, never blind readiness evidence.
    """
    from exposure_corpus import reconstruct
    pairs=load_pairs(items,track)
    byid={q["id"]:q for q in items}
    for module,(name,manifest_name,total,run) in EXACT_PRACTICE_MODULES.items():
        data=json.loads((track/name).read_text(encoding="utf-8"))
        manifest=json.loads((track/"expert/qualification"/manifest_name).read_text(encoding="utf-8"))
        if data["schema"]!=1 or data["classification"]!="PUBLISHED_EXACT_PRACTICE" or data["status"]!="EDITORIAL_DRAFT":
            raise ValueError("Interactive transfer schema")
        cases={c["id"]:c for c in manifest["cases"]}
        seen=set()
        for entry in data["entries"]:
            sid=entry["source_id"];identity=entry["id"]
            if identity in pairs or sid in seen or identity!="TRANSFER-EXACT-"+sid[6:] or not sid.startswith("OCP25-"+module+"-"):
                raise ValueError("Interactive transfer identity")
            seen.add(sid)
            if sid not in byid:
                if len(items)==sum(TARGETS):raise ValueError("Missing interactive source")
                continue
            q=byid[sid];c=entry["case"]
            if q["module"]!=module or entry["source_prompt"]!=q["prompt"] or c!=cases[sid] or c["transfer"]!={l:q["expert"][l]["transfer"] for l in ("en","ru")}:
                raise ValueError("Stale interactive source or transfer "+sid)
            if module=="J11":
                from jpms_transfer import reconstruct_project,project_prompt,project_outcome
                files,commands=reconstruct_project(q,c)
                if entry["variant_project"]!={"files":files,"commands":commands}:
                    raise ValueError("Interactive project drift "+sid)
                prompt=project_prompt(files,commands)
                expected=project_outcome(c)
            else:
                sources,components,_=reconstruct(q,c)
                if len(sources)!=1 or components or sources[0]!=entry["variant_code"]:
                    raise ValueError("Interactive variant source drift "+sid)
                if module=="J12":
                    from release_transfer import release_prompt,release_outcome
                    prompt=release_prompt(q,c)
                    expected=release_outcome(c)
            options=entry["options"];correct=entry["correct"]
            if module=="J10":
                if not c["compile"] or c.get("worker_exception") or (c["exception"] is not None and c["stdout"]!=""):
                    raise ValueError("Unsupported legacy J10 outcome")
                expected=c["exception"] or (c["stdout"] if c["stdout"]!="" else "Normal completion; no output")
                original_pilot=sid in {"OCP25-J10-%03d"%n for n in (1,2,4,5,10,11,14,15,16,18)}
                heading=("What is the exact output of this modified Java SE 25 program? Assume normal execution in a fresh Linux workspace. Select one." if original_pilot else "What happens when this modified Java SE 25 program is compiled and run in a fresh Linux workspace? Select one.")
            elif module=="J01":
                from j01_transfer import j01_outcome,J01_HEADING,J01_CONTRACT_HEADING
                expected=j01_outcome(c)
                heading=J01_CONTRACT_HEADING if c["expected"]["kind"]=="allowed_stdout" else J01_HEADING
            elif module not in ("J11","J12"):
                expected=exact_outcome(c)
                heading={"J07":"What happens when this modified Java SE 25 program is compiled and run without preview, with assertions disabled (default)? Select one.","J08":"What happens when this modified Java SE 25 program is compiled and run without preview? Use the locale and zone specified by the code. Select one.","J09":J09_HEADING}.get(module,"What happens when this modified Java SE 25 program is compiled and run without preview? Select one.")
            if module not in ("J11","J12"):
                prompt=heading+"\n\n\x60\x60\x60java\n"+sources[0]+"\x60\x60\x60"
            if (set(options)!=set("ABCD") or len(set(options.values()))!=4 or correct!=[k for k,v in options.items() if v==expected] or len(correct)!=1):
                raise ValueError("Interactive variant answer mismatch "+sid)
            evidence_sha="ac1a4163a81f28859dffcd8fa4ae23029d39b65b" if module in ("J11","J12") else HISTORICAL_RUNTIME_SHA
            if module=="J01":evidence_sha="a6cb62561337f8f43e62ce76abf4990e636b55d6"
            if entry["runtime_evidence"]!={"sha":evidence_sha,"run":run}:
                raise ValueError("Interactive runtime evidence pin")
            variant=dict(id=identity,module=q["module"],topic=q["topic"],rule=q["rule"],level=q["level"],
                prompt=prompt,
                options=options,correct=correct,en=c["transfer"]["en"]["answer"],ru=c["transfer"]["ru"]["answer"])
            pairs[identity]=dict(id=identity,concept="exact:"+sid,title="Exact Transfer (draft): "+q["topic"],
                source=q,variant=variant,case_id="EXACT:"+sid,classification="PUBLISHED_EXACT_PRACTICE")
        if seen!={"OCP25-"+module+"-%03d"%n for n in range(1,total+1)}:
            raise ValueError("Interactive "+module+" inventory")
    return pairs
