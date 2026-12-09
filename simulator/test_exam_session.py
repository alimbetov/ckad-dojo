import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from engine import Store,score,review_summary,DURATION
from app import question,review_page,results

def form():
    return [dict(id=f"TEST-{i}",module="J01",prompt="Prompt "+str(i),
                 options={"A":"One","B":"Two","C":"Three","D":"Four"},
                 correct=["A","B"] if i==0 else ["A"],
                 en="SECRET EN",ru="SECRET RU") for i in range(50)]

class ExamSessionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"test.db";self.now=1000
        self.s=Store(self.path,lambda:self.now);self.q=form()
    def tearDown(self):
        self.s.close();self.tmp.cleanup()
    def test_review_partial_and_resume(self):
        aid=self.s.start(1,self.q)
        self.s.save(aid,0,["A"],True,"UNSURE",3)
        self.s.close();self.s=Store(self.path,lambda:self.now)
        a=self.s.get(aid);r=review_summary(a)
        self.assertEqual((a["position"],r["partial"],r["complete"],r["unanswered"],r["flagged"]),(3,1,0,49,1))
        self.assertEqual(r["rows"][0]["confidence"],"UNSURE")
        html=review_page(a,"token",self.now)
        self.assertNotIn("SECRET EN",html);self.assertNotIn("SECRET RU",html)
        self.assertNotIn("Correct:",html)
        self.s.save(aid,0,["A","B"],False,"GUESS",0)
        self.assertEqual(review_summary(self.s.get(aid))["complete"],1)
        self.s.save(aid,0,[],False,"SURE",0)
        self.assertEqual(self.s.get(aid)["confidence"]["0"],"UNSET")
    def test_thresholds_and_guess(self):
        for n in (33,34,44,45,47,48,50):
            aid=self.s.start(1,self.q)
            for i in range(n):self.s.save(aid,i,self.q[i]["correct"],False,"GUESS" if i==0 else "SURE")
            a=self.s.finish(aid);r=score(a)
            self.assertEqual(r["correct"],n)
            self.assertEqual(r["threshold"],dict(pass_reference=n>=34,internal_target=n>=45,stretch_target=n>=48))
            self.assertEqual(r["guessed_correct"],1)
            self.assertEqual(r["readiness"],"NOT_ELIGIBLE_STUDY_BANK")
            self.assertFalse(self.s.save(aid,0,[]))
    def test_expiry_and_adaptive(self):
        aid=self.s.start(1,self.q);self.now+=DURATION
        self.assertFalse(self.s.save(aid,0,["A","B"],confidence="SURE"))
        self.assertEqual(score(self.s.get(aid))["completion"],"TIME_EXPIRED")
        a=self.s.start(0,self.q[:2]);self.assertIsNone(score(self.s.finish(a))["threshold"])
    def test_invalid_confidence_and_position_do_not_write(self):
        aid=self.s.start(1,self.q)
        for kw in ({"confidence":"INVALID"},{"position":50}):
            with self.assertRaises(ValueError):self.s.save(aid,0,["A"],**kw)
        self.assertEqual(self.s.get(aid)["answers"],{})
    def test_existing_database_migration(self):
        self.s.close()
        db=sqlite3.connect(self.path)
        db.execute("DROP TABLE attempt")
        db.execute("CREATE TABLE attempt(id TEXT PRIMARY KEY, form INTEGER NOT NULL, started REAL NOT NULL, deadline REAL NOT NULL, finished REAL, questions TEXT NOT NULL, answers TEXT NOT NULL DEFAULT '{}', flags TEXT NOT NULL DEFAULT '[]')")
        db.execute("INSERT INTO attempt(id,form,started,deadline,questions) VALUES(?,?,?,?,?)",("old",1,1000,8200,json.dumps(self.q)))
        db.commit();db.close()
        self.s=Store(self.path,lambda:self.now);a=self.s.get("old")
        self.assertEqual(a["position"],0);self.assertEqual(a["confidence"],{})
        self.assertTrue(self.s.save("old",0,["A","B"],False,"SURE",1))
