import unittest
import tempfile
import random
from pathlib import Path
from collections import Counter
from bank import load_bank
from engine import Store,score,StaleAttempt
from generation import configuration,generate,latest_outcomes,MODES
from timing import view_stamp,verify_view,timing_stats

class GenerationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.now=1000
        self.s=Store(Path(self.tmp.name)/"db",lambda:self.now)
    def tearDown(self):
        self.s.close();self.tmp.cleanup()
    def config(self,mode,size=50,modules=()):
        return configuration(mode,size,list(modules),self.items)
    def generate(self,c):
        return generate(self.items,self.s.history(),c,random.Random(25))
    def test_module_expert_balanced(self):
        for mode,modules,size in (("module",["J05","J06"],50),("expert",[],50),("balanced",[],50)):
            c=self.config(mode,size,modules);qs=self.generate(c)
            self.assertEqual(len({q["id"] for q in qs}),50)
            if mode=="module":self.assertEqual({q["module"] for q in qs},set(modules))
            if mode=="expert":self.assertTrue(all(q["level"] in ("L4","L5") for q in qs))
            if mode=="balanced":
                self.assertEqual(len({q["module"] for q in qs}),12)
                counts=Counter(q["module"] for q in self.items)
                for m,n in Counter(q["module"] for q in qs).items():
                    self.assertIn(n,{counts[m]//20,(counts[m]+19)//20})
            aid=self.s.start_generated(MODES[mode],qs,c)
            a=self.s.get(aid)
            self.assertEqual(a["generation"],c)
            self.assertEqual(a["deadline"]-a["started"],7200)
            self.assertEqual(self.s.start_generated(MODES[mode],qs,c),aid)
            self.assertEqual(self.s.active_generated(MODES[mode],c),aid)
            self.assertEqual(score(self.s.finish(aid))["threshold"] is not None,mode=="balanced")
    def test_prefer_unassigned_and_size(self):
        c=self.config("balanced",20)
        first=self.generate(c);aid=self.s.start_generated(28,first,c);self.s.finish(aid)
        second=self.generate(c)
        self.assertFalse({q["id"] for q in first}&{q["id"] for q in second})
        aid=self.s.start_generated(28,second,c)
        self.assertEqual(self.s.get(aid)["deadline"]-self.now,2880)
    def test_mistakes_latest_revision_and_no_filler(self):
        c=self.config("mistakes",50)
        with self.assertRaises(ValueError):self.generate(c)
        q=self.items[:3];aid=self.s.start(0,q)
        self.s.save(aid,0,q[0]["correct"],confidence="GUESS")
        self.s.save(aid,1,q[1]["correct"],confidence="SURE")
        self.s.finish(aid)
        self.assertEqual({x["id"] for x in self.generate(c)},{q[0]["id"],q[2]["id"]})
        self.now+=1;aid=self.s.start(0,[q[0]])
        self.s.save(aid,0,q[0]["correct"],confidence="SURE");self.s.finish(aid)
        result=self.generate(c);self.assertEqual([x["id"] for x in result],[q[2]["id"]])
        revised=[{**x,"prompt":x["prompt"]+" revised"} if x["id"]==q[2]["id"] else x for x in self.items]
        with self.assertRaises(ValueError):generate(revised,self.s.history(),c)
        aid=self.s.start_generated(29,result,c);self.assertEqual(self.s.get(aid)["deadline"]-self.now,144)
    def test_reject_invalid_config(self):
        for args in (("module",50,[]),("module",10,["J99"]),("module",10,["J01","J01"]),("expert",10,["J01"]),("balanced",1,[])):
            with self.assertRaises(ValueError):self.config(*args)
    def test_observed_time_fenced_and_current(self):
        c=self.config("module",10,["J01"]);qs=self.generate(c);aid=self.s.start_generated(26,qs,c)
        a=self.s.get(aid);stamp=view_stamp(a,0,self.now,"secret")
        self.now+=20.5
        self.assertEqual(verify_view(a,0,a["revision"],stamp,"secret"),1000)
        with self.assertRaises(ValueError):verify_view(a,1,a["revision"],stamp,"secret")
        self.s.save(aid,0,qs[0]["correct"],expected_revision=a["revision"],view_started=1000)
        with self.assertRaises(StaleAttempt):self.s.save(aid,0,[],expected_revision=a["revision"],view_started=1000)
        a=self.s.get(aid);self.now+=4.5
        self.s.save(aid,0,qs[0]["correct"],expected_revision=a["revision"],view_started=1020.5)
        result=score(self.s.finish(aid))
        self.assertEqual((result["timed_count"],result["observed_total"],result["observed_average"]),(1,25,25))
        self.assertIsNone(result["details"][1]["observed_seconds"])
        self.assertEqual(timing_stats(self.items,self.s.history()),{"J01":[1,25]})
        self.assertEqual(timing_stats([q for q in self.items if q["id"]!=qs[0]["id"]],self.s.history()),{})
