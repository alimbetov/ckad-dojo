"""Read-only projection of local qualification evidence. Never grants admission."""
import hashlib
import json
from pathlib import Path
from bank import ROOT
from spring_qualification import check_bindings, qualified_ids

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def inventory(items,rows):
    bank={q["id"]:q for q in items}
    mapped={r["id"]:r for r in rows}
    if len(bank)!=len(items) or len(mapped)!=len(rows) or set(bank)!=set(mapped):
        raise ValueError("Registry inventory mismatch")
    return bank,mapped

def ocp_snapshot(items,root):
    data=load(root/"tracks/ocp-java25/assurance/r81-provisional-objective-routing.json")
    if data["schema"]!=1 or data["exam"]!="1Z0-831" or data["status"]!="PROVISIONAL_ROUTING_NOT_QUALIFIED":
        raise ValueError("Unsupported OCP registry")
    bank,rows=inventory(items,data["items"])
    objectives=data["objectives"]
    routed=0
    for row in rows.values():
        candidates=row["candidate_objectives"]
        if not isinstance(candidates,list) or any(x not in objectives for x in candidates):
            raise ValueError("Unknown OCP objective")
        routed+=bool(candidates)
    blobs=data["source_blobs"]
    track=(root/"tracks/ocp-java25").resolve()
    if not blobs:raise ValueError("Missing answer pins")
    matched=0
    for name,expected in blobs.items():
        path=(root/name).resolve()
        if not path.is_relative_to(track):raise ValueError("Unexpected registry path")
        raw=path.read_bytes()
        actual=hashlib.sha1(b"blob "+str(len(raw)).encode("ascii")+bytes([0])+raw).hexdigest()
        matched+=actual==expected
    return dict(total=len(bank),routed=routed,objectives=len(objectives),
                binding=f"{matched}/{len(blobs)} answer-file pins",
                registry="PROVISIONAL" if matched==len(blobs) else "STALE",
                review_records="No trusted OCP reviewer admission contract",
                admitted=0,reserve="Not verified (target 250)")

def spring_snapshot(items,root):
    track=root/"tracks/spring-professional"
    routing=load(track/"r2-objective-map.json")
    ledger=load(track/"r2-qualification.json")
    if routing["schema"]!=1 or routing["exam"]!="2V0-72.22" or routing["status"]!="PROVISIONAL_AUTHOR_ROUTING":
        raise ValueError("Unsupported Spring registry")
    bank,rows=inventory(items,routing["items"])
    leaves=set(routing["leaf_ids"])
    if any(r["primary"] is not None and r["primary"] not in leaves for r in rows.values()):
        raise ValueError("Unknown Spring objective")
    if ledger["schema"]!=1 or ledger["exam"]!=routing["exam"] or not isinstance(ledger["items"],list):
        raise ValueError("Unsupported Spring ledger")
    check_bindings(bank,rows,routing)
    try:
        candidates=len(qualified_ids(bank,rows,routing,ledger))
    except ValueError:
        candidates=0
    return dict(total=len(bank),routed=sum(r["primary"] is not None for r in rows.values()),
                objectives=len(leaves),binding=f"{len(bank)}/{len(bank)} full revision pins",
                registry="PROVISIONAL" if ledger["blueprint"]["status"]!="VERIFIED" else "REVIEW CLAIM - UNAUTHENTICATED",
                review_records=f'{len(ledger["items"])} records; {candidates} contract-eligible (identity not verified)',
                admitted=0,reserve="Not verified (target 120)")

def safe_snapshot(fn,items,root,target):
    try:return fn(items,root)
    except (OSError,ValueError,KeyError,TypeError,AttributeError):
        return dict(total=len(items),routed=None,objectives=None,binding="Unavailable / stale",
                    registry="BLOCKED - registry validation failed",review_records="Not verified",
                    admitted=0,reserve=f"Not verified (target {target})")

def registry_snapshot(java,spring=None,root=ROOT):
    root=Path(root)
    result={"java":safe_snapshot(ocp_snapshot,java,root,250)}
    if spring is not None:result["spring"]=safe_snapshot(spring_snapshot,spring,root,120)
    return result
