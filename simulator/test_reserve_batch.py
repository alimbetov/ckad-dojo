"""Synthetic incremental authoring tests, no actual exam content."""
import copy
import unittest
from reserve import validate_package,screen
from reserve_batch import assemble,batch_screen,BATCH_CLASSIFICATION,DIFFICULTY_TARGET
from test_reserve import synthetic

def batches():
    p=synthetic();byid={q["id"]:q for q in p["items"]}
    return [dict(schema=1,policy=p["policy"],classification=BATCH_CLASSIFICATION,
                 reserve_id=p["package_id"],custodian_id="synthetic-custodian",form_id=form,
                 question_ids=ids,items=[byid[i] for i in ids]) for form,ids in p["forms"].items()]

class BatchTests(unittest.TestCase):
    def test_single_batch_not_admission(self):
        b=batches()[:1];p=assemble(b);r=batch_screen(b,[])
        self.assertEqual((r["questions"],r["remaining"],r["admitted"]),(50,200,0))
        self.assertEqual(r["status"],"AUTHORING_SCREEN_ONLY_NOT_ADMITTED")
        with self.assertRaises(ValueError):validate_package(p)
        with self.assertRaises(ValueError):screen(p,[])
    def test_five_batches_same_full_contract(self):
        b=batches();p=assemble(b);self.assertEqual(p,synthetic())
        self.assertEqual(len(validate_package(p)),250)
    def test_cross_batch_exact_detection(self):
        b=batches()[:2];b[1]["items"][0]["prompt"]=b[0]["items"][0]["prompt"]
        r=batch_screen(b,[])
        self.assertEqual(r["exact"],1)
        self.assertEqual(r["admitted"],0)
        self.assertEqual(r["flags"][0]["id"],b[1]["items"][0]["id"])
    def test_reject_gaps_wrong_custody_duplicate_case(self):
        b=batches()
        with self.assertRaises(ValueError):assemble([b[0],b[2]])
        b[1]["custodian_id"]="other"
        with self.assertRaises(ValueError):assemble(b[:2])
        b=batches();b[1]["items"][0]["case_ids"]=b[0]["items"][0]["case_ids"]
        with self.assertRaises(ValueError):assemble(b[:2])
    def test_difficulty_advisory_and_corpus_binding(self):
        b=batches()[:1];r=batch_screen(b,[])
        self.assertFalse(r["inventory"]["U01"]["difficulty_target_match"])
        levels=[level for level,n in DIFFICULTY_TARGET.items() for _ in range(n)]
        for q,level in zip(b[0]["items"],levels):q["level"]=level
        r2=batch_screen(b,[])
        self.assertTrue(r2["inventory"]["U01"]["difficulty_target_match"])
        self.assertNotEqual(r["batch_sha256"],r2["batch_sha256"])
        d=dict(id="PUBLIC",prompt=b[0]["items"][0]["prompt"],code=[],content=None)
        r3=batch_screen(b,[d]);self.assertEqual(r3["exact"],1)
        self.assertNotEqual(r2["study_sha256"],r3["study_sha256"])
