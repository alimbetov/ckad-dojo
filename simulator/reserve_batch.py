"""Custodian-only incremental authoring screening, never reserve admission."""
import argparse
import json
from collections import Counter
from reserve import (FORM_IDS,POLICY,CLASSIFICATION,QUOTAS,require,digest,nonempty,external_json,
                     documents,_validate_inventory,_screen_validated)
from bank import load_bank

DIFFICULTY_TARGET={"L1":3,"L2":7,"L3":15,"L4":18,"L5":7}
BATCH_CLASSIFICATION="PRIVATE_AUTHORING_BATCH"

def validate_batch(batch,form):
    require(batch.get("classification")==BATCH_CLASSIFICATION,"Private authoring batch classification required")
    require(batch.get("form_id")==form,"Unexpected batch order")
    require(batch.get("schema")==1 and batch.get("policy")==POLICY,"Batch schema/policy")
    require(nonempty(batch.get("reserve_id")),"Reserve identity required")
    require(nonempty(batch.get("custodian_id")),"Custodian identity required")
    normalized=dict(schema=1,policy=POLICY,classification=CLASSIFICATION,
                    package_id=batch["reserve_id"],items=batch["items"],forms={form:batch["question_ids"]})
    return _validate_inventory(normalized,(form,))

def assemble(batches):
    require(1<=len(batches)<=len(FORM_IDS),"Provide ordered batch prefix U01..U05")
    first=batches[0];items=[];forms={};case_ids=set()
    for form,batch in zip(FORM_IDS,batches):
        byid=validate_batch(batch,form)
        require(batch["reserve_id"]==first["reserve_id"] and batch["custodian_id"]==first["custodian_id"],
                "Mixed reserve or custodian identity")
        for q in byid.values():
            require(not (set(q["case_ids"])&case_ids),"Case identity reused across questions")
            case_ids.update(q["case_ids"])
        items.extend(batch["items"]);forms[form]=batch["question_ids"]
    package=dict(schema=1,policy=POLICY,classification=CLASSIFICATION,package_id=first["reserve_id"],
                 items=items,forms=forms)
    _validate_inventory(package,tuple(forms))
    return package

def batch_screen(batches,study_docs):
    package=assemble(batches);forms=tuple(package["forms"])
    byid=_validate_inventory(package,forms)
    result=_screen_validated(package,study_docs,byid)
    result["status"]="AUTHORING_SCREEN_ONLY_NOT_ADMITTED"
    result["batch_sha256"]={b["form_id"]:digest(b) for b in batches}
    result["custodian_id"]=batches[0]["custodian_id"]
    result["inventory"]={form:dict(count=len(ids),
        module_counts=dict(Counter(byid[i]["module"] for i in ids)),
        difficulty_counts=dict(Counter(byid[i]["level"] for i in ids)),
        difficulty_target_match=Counter(byid[i]["level"] for i in ids)==Counter(DIFFICULTY_TARGET))
        for form,ids in package["forms"].items()}
    result["questions"]=len(byid);result["remaining"]=250-len(byid)
    result["admitted"]=0
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("batches",nargs="+",help="External private JSON batches in U01..U05 order")
    a=p.parse_args()
    try:
        batches=[external_json(x) for x in a.batches]
        items,_=load_bank()
        report=batch_screen(batches,documents(items))
        print(json.dumps(report,ensure_ascii=False,indent=2))
        if report["exact"]:return 2
    except (ValueError,KeyError,TypeError,OSError) as exc:
        p.exit(2,"Authoring screen rejected: "+str(exc)+"\n")
    return 0

if __name__=="__main__":raise SystemExit(main())
