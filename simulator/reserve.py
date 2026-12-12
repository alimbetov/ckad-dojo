"""R6.1 offline reserve contract and screening. Not an exam runner.

No reserve content is loaded by the study app. A successful preflight is not
an issue/release transaction and does not attest that a human actually reviewed
anything; custody and trusted receipt verification remain external requirements.
"""
import argparse
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

from bank import ROOT, TRACK, load_bank
from knowledge import load_interactive_pairs
from exposure_corpus import expert_documents, exact_documents, other_published_documents

MODULES=tuple(f"J{i:02}" for i in range(1,13))
QUOTAS={m:5 if m in ("J05","J06") else 4 for m in MODULES}
FORM_IDS=tuple(f"U{i:02}" for i in range(1,6))
CLASSIFICATION="PRIVATE_UNSEEN_CANDIDATE"
POLICY="OCP25-R6.1-v1"
HEX=re.compile(r"^[0-9a-f]{64}$")
ITEM_ID=re.compile(r"^RES-J(?:0[1-9]|1[0-2])-[0-9]{3}$")
# Preserve identifier case, string contents, operators and literal values.
TOKEN=re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|[\w$]+|[^\s]',re.UNICODE)
FENCE=re.compile(r"\x60\x60\x60(?:java)?[ \t]*\n(.*?)\x60\x60\x60",re.S|re.I)
JAVA_ID=re.compile(r"^[A-Za-z_$][\w$]*$")
NUM=re.compile(r"^\d[\w.]*$")
NEAR_THRESHOLD=0.80
MIN_SHINGLES=8

def require(ok,message):
    if not ok:raise ValueError(message)

def digest(obj):
    return hashlib.sha256(json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()

def nonempty(value):
    return isinstance(value,str) and bool(value.strip())

def hex_digest(value):
    return isinstance(value,str) and HEX.fullmatch(value) is not None

def official_reference(value):
    if not nonempty(value):return False
    u=urlsplit(value)
    return u.scheme=="https" and u.hostname=="docs.oracle.com" and not u.username and not u.password and (
        u.path.startswith("/javase/specs/jls/se25/") or u.path.startswith("/en/java/javase/25/docs/api/"))

def tokens(text):
    return TOKEN.findall(text)

def exact_prompt(q):
    return digest(tokens(q["prompt"]))

def content_digest(q):
    # Order-independent choices; key remains bound by option text.
    return digest(dict(prompt=tokens(q["prompt"]),
        options=sorted(tokens(v) for v in q["options"].values()),
        correct=sorted(tokens(q["options"][k]) for k in q["correct"])))

def code_blocks(q):
    return FENCE.findall(q["prompt"])

def shingles(seq,n=4):
    return {tuple(seq[i:i+n]) for i in range(len(seq)-n+1)}

def shape(text):
    # A deliberately coarse lexical heuristic, not Java parsing or semantic proof.
    return ["ID" if JAVA_ID.fullmatch(t) else "NUM" if NUM.fullmatch(t) else "STR" if t.startswith(("'",'"')) else t for t in tokens(text)]

def documents(items,track=TRACK):
    docs=[dict(id=q["id"],prompt=q["prompt"],code=code_blocks(q),content=content_digest(q)) for q in items]
    for q in items:
        # Bind the published explanations too; exposed worked changes can be there.
        docs.append(dict(id="RATIONALE:"+q["id"],prompt=q["en"]+"\n"+q["ru"],
                         code=FENCE.findall(q["en"]+"\n"+q["ru"]),content=None))
    for p in load_interactive_pairs(items,track).values():
        q=p["variant"]
        docs.append(dict(id=q["id"],prompt=q["prompt"],code=code_blocks(q),content=content_digest(q)))
    # All published executable fixtures, including variants not rendered by the app.
    for m in MODULES:
        path=track/"modules"/m/"qualification-cases.json"
        for c in json.loads(path.read_text(encoding="utf-8")):
            code=c.get("code")
            if isinstance(code,str) and code.strip():
                docs.append(dict(id="FIXTURE:"+c["id"],prompt="",code=[code],content=None))
            # Multisource fixtures may have a files map; include string source bodies.
            files=c.get("files")
            if isinstance(files,dict):
                bodies=[v for v in files.values() if isinstance(v,str)]
                if bodies:
                    # Exact match on a complete multi-file fixture, not a common module-info fragment.
                    docs.append(dict(id="FILES:"+c["id"],prompt="",code=["\n".join(v for _,v in sorted(files.items()) if isinstance(v,str))],
                                     components=bodies if len(bodies)>1 else [],content=None))
    docs.extend(expert_documents(items))
    docs.extend(exact_documents(items,track))
    docs.extend(other_published_documents(track))
    require(len({d["id"] for d in docs})==len(docs),"Duplicate comparison identity")
    return sorted(docs,key=lambda d:d["id"])

def validate_package(package):
    # The release/preflight contract remains full-reserve only.
    return _validate_inventory(package,FORM_IDS)

def _validate_inventory(package,form_ids):
    require(package.get("schema")==1 and package.get("policy")==POLICY and package.get("classification")==CLASSIFICATION,"Reserve schema or policy")
    require(nonempty(package.get("package_id")),"Package identity")
    items=package["items"];forms=package["forms"]
    expected_count=50*len(form_ids)
    require(isinstance(items,list) and len(items)==expected_count,f"Reserve requires exactly {expected_count} items")
    byid={}
    for q in items:
        i=q["id"];m=q["module"]
        require(isinstance(i,str) and ITEM_ID.fullmatch(i) and i.split("-")[1]==m and m in MODULES and i not in byid,"Reserve identity")
        require(q.get("level") in ("L1","L2","L3","L4","L5"),i+": difficulty")
        require(all(nonempty(q.get(k)) for k in ("topic","rule","prompt","en","ru","concept_id","reasoning_signature")),i+": missing content")
        opts=q["options"];key=q["correct"]
        require(isinstance(opts,dict) and 4<=len(opts)<=6 and set(opts)==set("ABCDEF"[:len(opts)]) and all(nonempty(v) for v in opts.values()),i+": options")
        require(len({tuple(tokens(v)) for v in opts.values()})==len(opts),i+": duplicate choices")
        require(isinstance(key,list) and 0<len(key)<len(opts) and len(set(key))==len(key) and set(key)<=set(opts),i+": key")
        p=q["provenance"]
        require(p.get("origin")=="ORIGINAL_AUTHORED" and p.get("exam_dump_used") is False and p.get("published_or_shared_with_candidate") is False,i+": provenance")
        require(all(nonempty(p.get(k)) for k in ("author_id","created_utc","design_note","objective_id")),i+": provenance fields")
        require(isinstance(p.get("references"),list) and p["references"] and all(official_reference(u) for u in p["references"]),i+": Java 25 references")
        require(isinstance(q.get("case_ids"),list) and q["case_ids"] and len(set(q["case_ids"]))==len(q["case_ids"]) and all(nonempty(x) for x in q["case_ids"]),i+": case mapping")
        byid[i]=q
    require(isinstance(forms,dict) and set(forms)==set(form_ids),"Required form inventory mismatch")
    seen=[]
    for f in form_ids:
        ids=forms[f]
        require(isinstance(ids,list) and len(ids)==50 and len(set(ids))==50 and set(ids)<=byid.keys(),f+": inventory")
        require(Counter(byid[i]["module"] for i in ids)==Counter(QUOTAS),f+": internal module quotas")
        seen.extend(ids)
    require(len(set(seen))==expected_count,"Forms must be disjoint and exhaustive")
    return byid

def _profile(d):
    ps=tokens(d["prompt"])
    codes=[tokens(c) for c in d["code"]]
    return dict(id=d["id"],prompt=digest(ps) if ps else None,content=d["content"],
        code_exact={digest(c) for c in codes if c},
        sets=[("prompt",shingles(ps))]+[("code",shingles(c)) for c in codes]+
             [("shape",shingles(shape(c))) for c in d["code"]]+
             [("code",shingles(tokens(c))) for c in d.get("components",[])]+
             [("shape",shingles(shape(c))) for c in d.get("components",[])])

def _compare(a,b):
    exact=[]
    if a["prompt"] is not None and a["prompt"]==b["prompt"]:exact.append("EXACT_PROMPT")
    if a["content"] is not None and a["content"]==b["content"]:exact.append("EXACT_CONTENT")
    if a["code_exact"]&b["code_exact"]:exact.append("EXACT_CODE")
    if exact:return exact,1.0
    best=0.0;kind=None
    for ka,sa in a["sets"]:
        if len(sa)<MIN_SHINGLES:continue
        for kb,sb in b["sets"]:
            if ka!=kb or len(sb)<MIN_SHINGLES:continue
            if min(len(sa),len(sb))/max(len(sa),len(sb))<NEAR_THRESHOLD:continue
            sim=len(sa&sb)/len(sa|sb)
            if sim>best:best=sim;kind=ka
    return (["NEAR_"+kind.upper()],round(best,6)) if kind and best>=NEAR_THRESHOLD else ([],0.0)

def screen(package,study_docs):
    return _screen_validated(package,study_docs,validate_package(package))

def _screen_validated(package,study_docs,byid):
    profiles=[_profile(d) for d in study_docs]
    require(len({d["id"] for d in profiles})==len(profiles),"Comparison IDs")
    require(not (set(byid)&{d["id"] for d in profiles}),"Reserve/study identity collision")
    flags=[]
    for i,q in sorted(byid.items()):
        a=_profile(dict(id=i,prompt=q["prompt"],code=code_blocks(q),content=content_digest(q)))
        for b in profiles:
            reasons,sim=_compare(a,b)
            if reasons:
                flags.append(dict(id=i,other=b["id"],reasons=reasons,similarity=sim))
        profiles.append(a)
    return dict(policy=POLICY,package_sha256=digest(package),study_sha256=digest(study_docs),
                flags=sorted(flags,key=lambda f:(f["id"],f["other"])),
                exact=sum(any(x.startswith("EXACT_") for x in f["reasons"]) for f in flags),
                near=sum(not any(x.startswith("EXACT_") for x in f["reasons"]) for f in flags),
                status="SCREEN_ONLY_NOT_SEMANTIC_APPROVAL")

def exposure_tokens(q):
    return {q["id"],exact_prompt(q),content_digest(q),*(digest(tokens(c)) for c in code_blocks(q))}

def preflight(package,study_docs,report,receipt,ledger,trusted_receipt_sha256,trusted_ledger_sha256):
    byid=validate_package(package)
    # Never trust an uploaded screening report without recomputing it.
    require(report==screen(package,study_docs),"Stale or altered screening report")
    require(report["exact"]==0,"Exact duplicate blocks admission")
    require(hex_digest(trusted_receipt_sha256) and digest(receipt)==trusted_receipt_sha256,"Custodian receipt pin mismatch")
    require(hex_digest(trusted_ledger_sha256) and digest(ledger)==trusted_ledger_sha256,"Custodian ledger pin mismatch")
    require(receipt.get("schema")==1 and receipt.get("policy")==POLICY and receipt.get("package_sha256")==digest(package)
        and receipt.get("study_sha256")==report["study_sha256"] and receipt.get("screen_sha256")==digest(report),"Receipt binding")
    require(nonempty(receipt.get("custodian_id")) and receipt.get("scope_status")=="VERIFIED" and hex_digest(receipt.get("scope_evidence_sha256")),"Scope review missing")
    require(ledger.get("schema")==1 and ledger.get("custodian_id")==receipt["custodian_id"] and ledger.get("candidate_id") and
            ledger.get("external_exposure_check")=="ATTESTED_NO_KNOWN_EXPOSURE","Exposure ledger missing")
    require(isinstance(ledger.get("exposed"),list) and all(nonempty(x) for x in ledger["exposed"]),"Exposure ledger entries")
    exposed=set(ledger["exposed"])
    require(all(not (exposure_tokens(q)&exposed) for q in byid.values()),"Previously exposed item or content")
    reviews=receipt["reviews"];require(isinstance(reviews,dict) and set(reviews)==set(byid),"Every item requires review")
    for i,q in byid.items():
        v=reviews[i]
        require(v.get("item_sha256")==digest(q) and nonempty(v.get("reviewer_id")) and v["reviewer_id"]!=q["provenance"]["author_id"]
            and v.get("editorial_status")=="PASS" and v.get("semantic_status")=="DISTINCT" and nonempty(v.get("novelty_rationale"))
            and v.get("jdk_release")==25 and v.get("preview") is False and v.get("execution_status")=="PASS"
            and set(v.get("case_ids",[]))==set(q["case_ids"]) and hex_digest(v.get("execution_evidence_sha256")),i+": missing independent evidence")
    decisions=receipt["near_decisions"]
    expected={(f["id"],f["other"]) for f in report["flags"]}
    actual={(d["id"],d["other"]) for d in decisions}
    require(len(actual)==len(decisions) and actual==expected,"Every near match needs an explicit decision")
    for d in decisions:
        require(d.get("decision")=="DISTINCT" and nonempty(d.get("rationale")) and d.get("reviewer_id")==reviews[d["id"]]["reviewer_id"],"Near match not resolved")
    return dict(status="PREFLIGHT_ELIGIBLE_NOT_ISSUED",package_sha256=digest(package),forms=5,questions=250,
                receipt_sha256=digest(receipt),ledger_sha256=digest(ledger),candidate_id=ledger["candidate_id"],
                readiness="NOT_ASSESSED",limitations="Externally pinned attestations, not verified human identity or proctored secrecy.")

def external_json(path):
    p=Path(path).resolve()
    require(not p.is_relative_to(ROOT),"Reserve/custody files must be outside repository")
    def unique(pairs):
        result={}
        for k,v in pairs:
            require(k not in result,"Duplicate JSON object key")
            result[k]=v
        return result
    def invalid_constant(_):
        raise ValueError("Non-finite JSON value")
    return json.loads(p.read_text(encoding="utf-8"),object_pairs_hook=unique,parse_constant=invalid_constant)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("package");p.add_argument("--receipt");p.add_argument("--ledger")
    p.add_argument("--receipt-sha256");p.add_argument("--ledger-sha256")
    a=p.parse_args()
    try:
        package=external_json(a.package);items,_=load_bank();docs=documents(items)
        report=screen(package,docs)
        if any((a.receipt,a.ledger,a.receipt_sha256,a.ledger_sha256)):
            require(all((a.receipt,a.ledger,a.receipt_sha256,a.ledger_sha256)),"All preflight arguments required")
            report=preflight(package,docs,report,external_json(a.receipt),external_json(a.ledger),a.receipt_sha256,a.ledger_sha256)
        print(json.dumps(report,ensure_ascii=False,indent=2))
    except (ValueError,KeyError,TypeError,OSError) as exc:
        p.exit(2,"Reserve rejected: "+str(exc)+"\n")
if __name__=="__main__":main()
