"""Attach validated editorial drafts before attempt snapshots are created."""
import json
from expert_explanation import validate_expert

def attach_expert(items,track):
    byid={q["id"]:q for q in items}
    seen=set()
    for path in sorted((track/"expert").glob("*.json")):
        data=json.loads(path.read_text(encoding="utf-8"))
        if data["schema"]!=1 or data["status"]!="EDITORIAL_DRAFT":raise ValueError("Expert schema")
        for qid,e in data["entries"].items():
            if qid not in byid or qid in seen:raise ValueError("Expert ID")
            seen.add(qid)
            validate_expert(e,byid[qid]["options"])
            byid[qid]["expert"]=e
    return seen
