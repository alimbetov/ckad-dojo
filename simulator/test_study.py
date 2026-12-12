import unittest
import tempfile
from pathlib import Path
from bank import load_bank
from engine import Store,score
from learning import Learning,DAY
from mastery import mastery_report
from knowledge import load_pairs,configuration,TRANSFER_FORM
from study import canonical_queue,study_plan,retention_report,plan_config,PLAN_FORM

class StudyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank();cls.pairs=load_pairs(cls.items)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.now=1000
        self.store=Store(Path(self.tmp.name)/"db",lambda:self.now)
        self.learning=Learning(self.store)
        self.q=self.items[0]
    def tearDown(self):
        self.store.close();self.tmp.cleanup()
    def attempt(self,q,ok=True,confidence="SURE",blank=False):
        self.now+=1
        aid=self.store.start(0,[q])
        if not blank:
            options=q["correct"] if ok else [next(k for k in q["options"] if k not in q["correct"])]
            self.store.save(aid,0,options,confidence=confidence)
        self.store.finish(aid)
        return aid
    def queue(self,items=None,size=10):
        items=self.items if items is None else items
        d=self.learning.dashboard(items)
        return canonical_queue(items,self.store.history(),d["cards"],self.now,size)
    def state(self,q):
        return mastery_report([q],self.store.history(),self.now)["rows"][0]
    def test_priority_order_and_cooldown(self):
        ordinary=[q for q in self.items if q["level"] not in ("L4","L5")]
        advanced=next(q for q in self.items if q["level"] in ("L4","L5"))
        confident,recall,guess,fresh=ordinary[:4]
        self.attempt(confident,False,"SURE")
        self.attempt(recall)
        self.attempt(advanced,False,"UNSURE")
        self.attempt(guess,True,"GUESS")
        pool=[confident,recall,advanced,guess,fresh]
        p=self.queue(pool)
        self.assertEqual([r["id"] for r in p["selected"]],[fresh["id"]])
        self.assertEqual(p["deferred"],{"P0":1,"P1":1,"P2":1,"P3":1})
        self.now+=DAY
        p=self.queue(pool)
        self.assertEqual([r["priority"] for r in p["selected"]],["P0","P1","P2","P3","P4"])
        self.assertEqual([r["id"] for r in p["selected"]],[q["id"] for q in pool])
        self.assertEqual([q["id"] for q in self.learning.select(pool,10)],[q["id"] for q in pool])
    def test_active_and_revised_question(self):
        self.attempt(self.q,False,"SURE")
        self.now+=DAY
        aid=self.store.start(0,[self.q])
        p=self.queue([self.q])
        self.assertEqual(p["busy"],1);self.assertEqual(p["selected"],[])
        revised={**self.q,"prompt":self.q["prompt"]+" revised"}
        p=self.queue([revised]);self.assertEqual(p["selected"][0]["priority"],"P4")
        self.store.finish(aid)
        self.assertEqual(self.queue([self.q])["selected"],[])
    def test_resume_and_budget_no_filler(self):
        q=self.q;cfg=plan_config(10)
        aid=self.store.start_generated(PLAN_FORM,[q],cfg)
        self.assertEqual(self.store.start_generated(PLAN_FORM,[q],cfg),aid)
        self.assertEqual(self.store.get(aid)["deadline"]-self.now,180)
        plan=study_plan(self.learning,[q],{},10)
        self.assertEqual(plan["active"],aid);self.assertEqual(plan["seconds"],180)
        self.assertEqual(plan["selected"],[])
        self.store.save(aid,0,q["correct"],confidence="SURE");self.store.finish(aid)
        self.assertIsNone(score(self.store.get(aid))["threshold"])
        self.assertEqual(study_plan(self.learning,[q],{},10)["selected"],[])
        with self.assertRaises(ValueError):self.learning.select([q],10)
    def test_p5_optional_separate_and_cooldown(self):
        p=self.pairs["TRANSFER-J05-004"];q=p["source"]
        self.attempt(q)
        plan=study_plan(self.learning,self.items,{p["id"]:p},10)
        self.assertEqual([r["id"] for r in plan["pairs"]],[p["id"]])
        self.assertEqual(len(plan["selected"]),10)
        self.assertEqual(plan["seconds"],1800);self.assertEqual(plan["pair_seconds"],144)
        aid=self.store.start_generated(TRANSFER_FORM,[p["variant"]],configuration(p))
        self.store.finish(aid)
        self.assertFalse(study_plan(self.learning,self.items,{p["id"]:p},10)["pairs"])
        self.now+=DAY
        self.assertTrue(study_plan(self.learning,self.items,{p["id"]:p},10)["pairs"])
        aid=self.store.start_generated(TRANSFER_FORM,[p["variant"]],configuration(p))
        self.store.save(aid,0,p["variant"]["correct"],confidence="SURE");self.store.finish(aid)
        self.now+=DAY
        self.assertFalse(study_plan(self.learning,self.items,{p["id"]:p},10)["pairs"])
    def test_retention_first_opportunity_and_regression(self):
        q=self.q;self.attempt(q)
        self.attempt(q);self.assertEqual(retention_report([q],self.store.history(),self.now)["ALL"]["checks"],0)
        self.now=self.state(q)["due"]-1
        self.attempt(q,True,"UNSET")
        self.attempt(q)
        g=retention_report([q],self.store.history(),self.now)["ALL"]
        self.assertEqual(g["gaps"][1],{"checks":1,"correct":1,"confirmed":0,"blank":0})
        self.assertEqual(self.state(q)["stage"],2)
        for gap in (3,7,14):
            self.now=self.state(q)["due"]-1;self.attempt(q)
        g=retention_report([q],self.store.history(),self.now)["ALL"]
        self.assertEqual((g["checks"],g["correct"],g["confirmed"],g["fresh_retained"]),(4,4,3,1))
        self.now=self.state(q)["due"]
        g=retention_report([q],self.store.history(),self.now)["ALL"]
        self.assertEqual((g["fresh_retained"],g["overdue_retained"],g["due"]),(0,1,1))
        self.assertEqual(self.queue([q])["selected"][0]["priority"],"P1")
        self.attempt(q,blank=True)
        g=retention_report([q],self.store.history(),self.now)["ALL"]
        self.assertEqual(g["gaps"][30],{"checks":1,"correct":0,"confirmed":0,"blank":1})
        self.assertEqual((g["regressions"],g["retained"]),(1,0))
        revised={**q,"prompt":q["prompt"]+" revised"}
        self.assertEqual(retention_report([revised],self.store.history(),self.now)["ALL"]["checks"],0)
    def test_retention_early_start_and_windows(self):
        q=self.q;self.attempt(q);due=self.state(q)["due"]
        g=retention_report([q],self.store.history(),self.now)["ALL"]
        self.assertEqual((g["due"],g["next_24h"],g["next_7d"]),(0,1,0))
        self.now=due-1
        aid=self.store.start(0,[q]);self.store.save(aid,0,q["correct"],confidence="SURE")
        self.now=due+1;self.store.finish(aid)
        self.assertEqual(retention_report([q],self.store.history(),self.now)["ALL"]["checks"],0)
        self.attempt(q)
        g=retention_report([q],self.store.history(),self.now)["ALL"]
        self.assertEqual((g["checks"],g["next_24h"],g["next_7d"]),(1,0,1))
