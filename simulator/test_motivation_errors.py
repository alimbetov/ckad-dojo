"""MOT-R8 and J01 author mapping acceptance candidates."""
import tempfile
import unittest
from pathlib import Path
from engine import Store
from learning import Learning,DAY
from motivation_store import Motivation
from motivation_errors import ErrorRevenge,episodes,records
from motivation_error_views import error_html
from motivation_skill_taxonomy import skill,J01
from bank import load_bank
from test_motivation import q

class ErrorTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"db";self.now=1700000000.
        self.s=Store(self.path,lambda:self.now);self.items=[q(1),q(2)]
        self.m=Motivation(self.s,self.items);self.e=ErrorRevenge(self.m,Learning(self.s))
    def tearDown(self):self.s.close();self.tmp.cleanup()
    def attempt(self,choice="A",confidence="SURE",item=None):
        self.now+=1;aid=self.s.start(0,[item or self.items[0]])
        if choice:self.s.save(aid,0,[choice],confidence=confidence)
        self.now+=1;self.s.finish(aid);return aid
    def state(self):return self.e.report()["rows"][0]["state"]
    def test_recovery_regression_and_due(self):
        self.attempt("B");self.assertEqual(self.state(),"UNRESOLVED")
        self.attempt();self.assertEqual(self.state(),"RECOVERING")
        self.attempt();self.assertEqual(self.state(),"RECOVERING")
        self.now+=DAY;self.attempt();self.assertEqual(self.state(),"RECOVERING")
        self.now+=3*DAY;self.attempt();self.assertEqual(self.state(),"RECOVERED")
        self.now+=7*DAY;self.assertEqual(self.state(),"REVIEW_DUE")
        self.attempt("A","GUESS");self.assertEqual(self.state(),"REGRESSED")
        self.assertEqual(self.e.report()["episodes"],2)
        self.assertEqual(self.e.report()["historical_recoveries"],1)
    def test_queue_cooldown_and_resume(self):
        self.attempt("B")
        self.assertEqual(self.e.report()["eligible"],0)
        with self.assertRaises(ValueError):self.e.start(10)
        self.now+=DAY
        self.assertEqual(self.e.report()["eligible"],1)
        aid=self.e.start(10)
        self.assertEqual(self.e.start(10),aid)
        self.assertEqual([x["id"] for x in self.s.get(aid)["questions"]],[self.items[0]["id"]])
        with self.assertRaises(ValueError):self.e.start(20)
    def test_revision_and_blank(self):
        self.attempt(None);self.assertEqual(self.e.report()["affected"],0)
        self.attempt("A","UNSURE");self.assertEqual(self.state(),"UNRESOLVED")
        self.items[0]={**self.items[0],"prompt":"changed"}
        self.assertEqual(self.e.report()["affected"],0)
    def test_records_comparable_and_no_incomplete(self):
        self.attempt("B");self.attempt("B");self.attempt("A")
        self.attempt(None)
        rows=self.e.report()["records"]
        self.assertEqual(len(rows),2)
        repeat=next(x for x in rows if x["best"]["fresh"]==0)
        self.assertEqual(repeat["attempts"],2)
        self.assertEqual(repeat["improvement"],1)
    def test_same_time_exposure_and_active_fence(self):
        first=self.s.start(0,[self.items[0]])
        second=self.s.start(0,[self.items[0]])
        self.s.save(second,0,["A"],confidence="SURE")
        self.now+=1;self.s.finish(second)
        rows=records(self.s.history(),self.now)
        self.assertEqual(len(rows),1);self.assertEqual(rows[0]["best"]["fresh"],0)
        self.assertEqual(rows[0]["best"]["attempt"],second)
        self.assertIsNone(self.s.get(first)["finished"])
    def test_view_and_no_answer_content(self):
        self.attempt("B");html=error_html(self.e.report(),"<csrf>")
        self.assertIn("Error Revenge",html)
        self.assertIn("Comparable Personal Records",html)
        self.assertNotIn('value="<csrf>"',html)
    def test_j01_pinned_inventory(self):
        items,_=load_bank()
        j01=[x for x in items if x["module"]=="J01"]
        self.assertEqual(len(j01),80);self.assertEqual(set(J01),{x["id"] for x in j01})
        self.assertTrue(all(skill("J01",x["topic"],x)["status"]=="AUTHOR_FAMILY" for x in j01))
        self.assertEqual(skill("J01",j01[0]["topic"],{**j01[0],"prompt":"changed"})["status"],"UNMAPPED")
        self.assertEqual(skill("J01",j01[0]["topic"],{**j01[0],"options":{**j01[0]["options"],"A":"changed"}})["status"],"UNMAPPED")
        new_key=next(k for k in j01[0]["options"] if k not in j01[0]["correct"])
        self.assertEqual(skill("J01",j01[0]["topic"],{**j01[0],"correct":[new_key]})["status"],"UNMAPPED")
    def test_author_family_inventory(self):
        from collections import Counter
        from motivation_galaxy import project
        from mastery_zones import java_evidence
        items,_=load_bank()
        counts=Counter(skill(q["module"],q["topic"],q)["status"] for q in items)
        self.assertEqual(counts,{"AUTHOR_FAMILY":1000})
        r=project(java_evidence(items,[],self.now,{}),items,{},[],self.now)
        self.assertEqual(r["unmapped"],0)
        self.assertEqual(sum(s["total"] for m in r["modules"].values() for s in m["skills"]),1000)

if __name__=="__main__":unittest.main()
