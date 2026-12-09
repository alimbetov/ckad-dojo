import unittest
import tempfile
from pathlib import Path
from bank import load_bank
from engine import Store,score
from learning import DAY,INTERVALS
from mastery import mastery_report,STATES
from app import mastery_page

class MasteryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.now=1000
        self.path=Path(self.tmp.name)/"db";self.store=Store(self.path,lambda:self.now)
        self.q=self.items[0]
    def tearDown(self):
        self.store.close();self.tmp.cleanup()
    def attempt(self,correct=True,confidence="SURE",q=None,blank=False):
        q=q or self.q
        self.now+=1
        aid=self.store.start(0,[q])
        if not blank:
            options=q["correct"] if correct else [next(k for k in q["options"] if k not in q["correct"])]
            self.store.save(aid,0,options,confidence=confidence)
        self.store.finish(aid)
        return aid
    def report(self,items=None):
        return mastery_report(self.items if items is None else items,self.store.history(),self.now)
    def row(self):
        return next(r for r in self.report()["rows"] if r["id"]==self.q["id"])
    def test_empty_inventory_and_active_excluded(self):
        aid=self.store.start(0,[self.q]);self.store.save(aid,0,self.q["correct"],confidence="SURE")
        s=self.report()["summary"]
        self.assertEqual(s["total"],1000);self.assertEqual(s["states"]["UNSEEN"],1000)
        self.assertEqual(len(self.report()["modules"]),12)
        self.assertEqual(self.report()["first"]["answered"],0)
        self.assertEqual(self.report()["readiness"],"NOT_ELIGIBLE_STUDY_BANK")
    def test_spaced_chain_refresh_and_reset(self):
        self.attempt();self.assertEqual((self.row()["state"],self.row()["stage"]),("ATTEMPTED",1))
        due=self.row()["due"]
        for _ in range(8):self.attempt()
        self.assertEqual(self.row()["stage"],1);self.assertEqual(self.row()["due"],due)
        for i,days in enumerate(INTERVALS):
            self.now=self.row()["due"]-1
            self.attempt()
            self.assertEqual(self.row()["stage"],i+2)
            self.assertEqual(self.row()["state"],"RETAINED" if i==3 else "UNDERSTOOD")
        self.assertEqual(self.row()["due"],self.now+30*DAY)
        self.now+=30*DAY;self.assertTrue(self.row()["overdue"])
        self.attempt(confidence="UNSET");self.assertTrue(self.row()["overdue"])
        self.attempt();self.assertFalse(self.row()["overdue"])
        aid=self.attempt(confidence="GUESS")
        self.assertEqual(score(self.store.get(aid))["correct"],1)
        self.assertEqual((self.row()["state"],self.row()["stage"]),("LEARNING",0))
        self.assertEqual(self.report()["summary"]["states"]["MASTERED"],0)
        self.assertEqual(self.report()["summary"]["states"]["TRANSFERRED"],0)
    def test_confidence_and_wrong_blank_semantics(self):
        self.attempt(blank=True);self.assertEqual(self.row()["state"],"ATTEMPTED")
        self.attempt(confidence="UNSET");self.assertEqual(self.row()["stage"],0)
        self.attempt(False,"SURE");self.assertEqual(self.row()["state"],"LEARNING")
        self.attempt(confidence="UNSURE");self.assertEqual(self.row()["stage"],0)
        self.attempt();self.now+=DAY;self.attempt();self.assertEqual(self.row()["state"],"UNDERSTOOD")
        self.attempt(blank=True);self.assertEqual(self.row()["state"],"LEARNING")
        d=self.report()
        self.assertEqual(d["first"]["unanswered"],1)
        self.assertEqual(d["first"]["answered"],0)
        self.assertEqual(d["all"]["unanswered"],2)
        self.assertEqual(d["all"]["bins"]["SURE"],{"correct":2,"total":3})
        self.assertEqual(d["all"]["confident_wrong"],1)
        self.assertEqual(d["all"]["uncertain_correct"],1)
        self.assertEqual(d["all"]["bins"]["UNSET"],{"correct":1,"total":1})
    def test_overlapping_and_early_attempt_cannot_advance(self):
        self.attempt();due=self.row()["due"]
        self.now=due-10
        early=self.store.start(0,[self.q]);self.store.save(early,0,self.q["correct"],confidence="SURE")
        self.now=due+1
        self.store.finish(early);self.assertEqual(self.row()["stage"],1)
        self.now+=1
        a=self.store.start(0,[self.q]);b=self.store.start(0,[self.q])
        self.store.save(a,0,self.q["correct"],confidence="SURE");self.store.save(b,0,self.q["correct"],confidence="SURE")
        self.now+=1;self.store.finish(a);self.now+=1;self.store.finish(b)
        self.assertEqual(self.row()["stage"],2)
    def test_current_revision_and_persistence(self):
        self.attempt();self.now+=DAY;self.attempt()
        original=self.report()
        self.store.close();self.store=Store(self.path,lambda:self.now)
        self.assertEqual(self.report(),original)
        revised={**self.q,"prompt":self.q["prompt"]+" revised"}
        d=self.report([revised])
        self.assertEqual(d["summary"]["states"]["UNSEEN"],1)
        self.assertEqual(d["all"]["answered"],0)
        self.assertEqual(self.report([{**self.q,"topic":"new topic"}])["summary"]["states"]["UNDERSTOOD"],1)
    def test_render_filters_and_no_keys(self):
        self.attempt()
        html=mastery_page(self.store,self.items,{"module":["J01"],"state":["ATTEMPTED"]})
        self.assertIn("1 questions · Page 1/1",html);self.assertIn("Confidence calibration",html)
        self.assertNotIn("Explanation (English)</h3>",html);self.assertNotIn("Correct:",html)
        self.assertIn("1000",mastery_page(self.store,self.items,{}))
        for query in ({"module":["J99"]},{"state":["UNKNOWN"]},{"page":["0"]},{"page":["100"]}):
            with self.assertRaises(ValueError):mastery_page(self.store,self.items,query)

if __name__=="__main__":unittest.main()
