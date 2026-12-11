"""Synthetic contract tests; no real reserve questions or trusted identity claims."""
import copy
import hashlib
import tempfile
import unittest
from pathlib import Path

from bank import load_bank
from exposure_corpus import expert_documents, exact_documents, reconstruct, MANIFESTS
from reserve import (CLASSIFICATION,POLICY,QUOTAS,FORM_IDS,digest,validate_package,
                     documents,screen,preflight,exposure_tokens,external_json,
                     content_digest,_profile,_compare,ROOT)

def synthetic():
    items=[];forms={};counts={}
    for f in FORM_IDS:
        forms[f]=[]
        for m,n in QUOTAS.items():
            for _ in range(n):
                counts[m]=counts.get(m,0)+1;i=f"RES-{m}-{counts[m]:03d}"
                prompt=" ".join(hashlib.sha256(f"{i}/{k}".encode()).hexdigest() for k in range(18))
                q=dict(id=i,module=m,topic="Artificial topic",rule="Artificial rule",level="L3",
                    prompt=prompt,options={"A":"Alpha","B":"Beta","C":"Gamma","D":"Delta"},
                    correct=["A"],en="Synthetic rationale",ru="Синтетическое пояснение",
                    concept_id="artificial:"+i,reasoning_signature="synthetic:"+i,
                    case_ids=["case:"+i],provenance=dict(origin="ORIGINAL_AUTHORED",author_id="synthetic-author",
                    created_utc="2026-01-01T00:00:00Z",design_note="test fixture only",objective_id="synthetic",
                    references=["https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html"],
                    exam_dump_used=False,published_or_shared_with_candidate=False))
                items.append(q);forms[f].append(i)
    return dict(schema=1,policy=POLICY,classification=CLASSIFICATION,package_id="SYNTHETIC-TEST",items=items,forms=forms)

def receipt_and_ledger(p,report):
    reviews={q["id"]:dict(item_sha256=digest(q),reviewer_id="synthetic-reviewer",
                 editorial_status="PASS",semantic_status="DISTINCT",novelty_rationale="synthetic test only",
                 jdk_release=25,preview=False,execution_status="PASS",case_ids=q["case_ids"],
                 execution_evidence_sha256="b"*64) for q in p["items"]}
    receipt=dict(schema=1,policy=POLICY,package_sha256=digest(p),study_sha256=report["study_sha256"],
        screen_sha256=digest(report),custodian_id="synthetic-custodian",scope_status="VERIFIED",
        scope_evidence_sha256="a"*64,reviews=reviews,near_decisions=[
            dict(id=f["id"],other=f["other"],decision="DISTINCT",reviewer_id="synthetic-reviewer",
                 rationale="synthetic test only") for f in report["flags"]])
    ledger=dict(schema=1,custodian_id="synthetic-custodian",candidate_id="synthetic-candidate",
                external_exposure_check="ATTESTED_NO_KNOWN_EXPOSURE",exposed=[])
    return receipt,ledger

class ReserveTests(unittest.TestCase):
    def test_corpus_inventory(self):
        items,cases=load_bank();docs=documents(items)
        self.assertEqual((len(items),cases),(1000,1170))
        self.assertEqual(sum(d["id"].startswith("TRANSFER-") for d in docs),379)
        self.assertEqual(sum(d["id"].startswith("RATIONALE:") for d in docs),1000)
        self.assertEqual(sum(d["id"].startswith(("FIXTURE:","FILES:")) for d in docs),1170)
        self.assertEqual(len({d["id"] for d in docs}),len(docs))
        for prefix in ("EXPERT:", "EXPERT-TRANSFER:", "EXPERT-ANSWER:"):
            self.assertEqual(sum(d["id"].startswith(prefix) for d in docs),2000)
        self.assertEqual(sum(d["id"].startswith("EXACT:") for d in docs),706)
        self.assertEqual(sum(MANIFESTS.values()),706)
        self.assertTrue(any(d["id"].startswith("LEGACY-CASE:") for d in docs))
        self.assertTrue(any(d["id"].startswith("STAGED:") for d in docs))
    def test_expert_prompt_and_exact_code_are_screened(self):
        items,_=load_bank()
        q=next(q for q in items if q["id"]=="OCP25-J05-001")
        docs=expert_documents([q])
        target=q["expert"]["en"]["transfer"]["question"]
        probe=_profile(dict(id="probe",prompt=target,code=[],content=None))
        matching=next(d for d in docs if d["id"]=="EXPERT-TRANSFER:"+q["id"]+":en")
        self.assertIn("EXACT_PROMPT",_compare(probe,_profile(matching))[0])
        source,components,_=reconstruct(q,{"edits":[["b=a;","b=a.clone();"]]})
        self.assertIn("b=a.clone();",source[0])
        self.assertEqual(components,[])
        exact=next(d for d in exact_documents(items, __import__("bank").TRACK)
                   if d["id"]=="EXACT:j05/r725-exact-transfer.json:"+q["id"])
        probe=_profile(dict(id="probe",prompt="Different question",code=source,content=None))
        self.assertIn("EXACT_CODE",_compare(probe,_profile(exact))[0])
        with self.assertRaisesRegex(ValueError,"nonunique or missing edit"):
            reconstruct(q,{"edits":[["not present","replacement"]]})
    def test_corpus_digest_changes_when_expert_answer_changes(self):
        items,_=load_bank()
        q=copy.deepcopy(items[0])
        before=digest(expert_documents([q]))
        q["expert"]["ru"]["transfer"]["answer"]+=" changed"
        self.assertNotEqual(before,digest(expert_documents([q])))
    def test_contract_and_disjoint_quota(self):
        p=synthetic();self.assertEqual(len(validate_package(p)),250)
        p["forms"]["U02"][0]=p["forms"]["U01"][0]
        with self.assertRaises(ValueError):validate_package(p)
        p=synthetic();p["items"][0]["provenance"]["exam_dump_used"]=True
        with self.assertRaises(ValueError):validate_package(p)
        p=synthetic();p["items"][0]["provenance"]["references"]=["https://docs.oracle.com.evil.example/jls"]
        with self.assertRaises(ValueError):validate_package(p)
    def test_option_reorder_and_exact_prompt(self):
        p=synthetic();q=p["items"][0]
        reordered={**q,"options":{"A":"Delta","B":"Gamma","C":"Beta","D":"Alpha"},"correct":["D"]}
        self.assertEqual(content_digest(q),content_digest(reordered))
        d=dict(id="STUDY",prompt=q["prompt"],code=[],content=content_digest(reordered))
        r=screen(p,[d]);self.assertEqual(r["exact"],1)
        self.assertIn("EXACT_CONTENT",r["flags"][0]["reasons"])
        receipt,ledger=receipt_and_ledger(p,r)
        with self.assertRaisesRegex(ValueError,"Exact duplicate"):
            preflight(p,[d],r,receipt,ledger,digest(receipt),digest(ledger))
    def test_near_shape_and_exact_code(self):
        a=_profile(dict(id="a",prompt="one",content=None,code=["int total=0; for(int i=0;i<20;i++){total+=i;} System.out.print(total);"]))
        b=_profile(dict(id="b",prompt="two",content=None,code=["int sum=1; for(int j=0;j<30;j++){sum+=j;} System.out.print(sum);"]))
        self.assertEqual(_compare(a,b),(["NEAR_SHAPE"],1.0))
        c=_profile(dict(id="c",prompt="three",content=None,code=["int total = 0; for(int i=0;i<20;i++){total+=i;} System.out.print(total);"]))
        self.assertIn("EXACT_CODE",_compare(a,c)[0])
    def test_preflight_is_not_issuance_and_pins(self):
        p=synthetic();r=screen(p,[]);self.assertEqual(r["flags"],[])
        receipt,ledger=receipt_and_ledger(p,r)
        self.assertEqual(preflight(p,[],r,receipt,ledger,digest(receipt),digest(ledger))["status"],"PREFLIGHT_ELIGIBLE_NOT_ISSUED")
        with self.assertRaisesRegex(ValueError,"pin mismatch"):preflight(p,[],r,receipt,ledger,"f"*64,digest(ledger))
        receipt["reviews"][p["items"][0]["id"]]["reviewer_id"]="synthetic-author"
        with self.assertRaisesRegex(ValueError,"independent evidence"):preflight(p,[],r,receipt,ledger,digest(receipt),digest(ledger))
    def test_exposed_and_stale_report(self):
        p=synthetic();r=screen(p,[]);receipt,ledger=receipt_and_ledger(p,r)
        ledger["exposed"]=[sorted(exposure_tokens(p["items"][0]))[0]]
        with self.assertRaisesRegex(ValueError,"Previously exposed"):preflight(p,[],r,receipt,ledger,digest(receipt),digest(ledger))
        p["items"][0]["ru"]+=" changed"
        with self.assertRaisesRegex(ValueError,"Stale"):preflight(p,[],r,receipt,ledger,digest(receipt),digest(ledger))
    def test_near_review_required(self):
        p=synthetic();q=p["items"][0]
        q["prompt"]=" ".join("word"+str(i) for i in range(80))
        d=dict(id="STUDY",prompt=q["prompt"].replace("word40","other40"),code=[],content=None)
        r=screen(p,[d]);self.assertEqual((r["near"],r["exact"]),(1,0))
        receipt,ledger=receipt_and_ledger(p,r)
        receipt["near_decisions"]=[]
        with self.assertRaisesRegex(ValueError,"explicit decision"):preflight(p,[d],r,receipt,ledger,digest(receipt),digest(ledger))
        receipt,ledger=receipt_and_ledger(p,r)
        self.assertEqual(preflight(p,[d],r,receipt,ledger,digest(receipt),digest(ledger))["readiness"],"NOT_ASSESSED")
    def test_external_json_placement_and_duplicate_keys(self):
        with self.assertRaisesRegex(ValueError,"outside repository"):external_json(ROOT/"fake-reserve.json")
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/"fake.json";p.write_text('{"x":1,"x":2}',encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"Duplicate JSON"):external_json(p)
