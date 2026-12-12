import unittest
import tempfile
from collections import Counter
from pathlib import Path
from bank import load_bank,full_bank_forms,TARGETS
from engine import Store,StaleAttempt,DURATION
from coverage_stats import bank_coverage
from app import prompt_html

class FullBankTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank();cls.forms=full_bank_forms(cls.items)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.now=1000
        self.path=Path(self.tmp.name)/"test.db";self.s=Store(self.path,lambda:self.now)
    def tearDown(self):
        self.s.close();self.tmp.cleanup()
    def test_disjoint_proportional_and_stable(self):
        self.assertEqual([len(f) for f in self.forms],[50]*20)
        self.assertEqual(Counter(q["id"] for f in self.forms for q in f),Counter(q["id"] for q in self.items))
        for f in self.forms:
            c=Counter(q["module"] for q in f)
            for i,n in enumerate(TARGETS,1):
                self.assertIn(c[f"J{i:02}"],{n//20,(n+19)//20})
        revised=[{**q,"prompt":q["prompt"]+" revised"} for q in reversed(self.items)]
        self.assertEqual([[q["id"] for q in f] for f in self.forms],[[q["id"] for q in f] for f in full_bank_forms(revised)])
        with self.assertRaises(ValueError):full_bank_forms(self.items[:-1])
    def test_idempotent_fixed_start_and_snapshot(self):
        q=self.forms[0];aid=self.s.start_fixed(6,q)
        changed=[{**x,"prompt":x["prompt"]+" revised"} for x in q]
        self.assertEqual(self.s.start_fixed(6,changed),aid)
        self.assertEqual(self.s.get(aid)["questions"],q)
        self.now+=DURATION
        new=self.s.start_fixed(6,changed)
        self.assertNotEqual(new,aid)
        self.assertEqual(self.s.get(aid)["finished"],1000+DURATION)
        self.assertEqual(self.s.get(new)["questions"],changed)
    def test_revision_fence(self):
        aid=self.s.start_fixed(6,self.forms[0]);a=self.s.get(aid);q=a["questions"][0]
        self.s.save(aid,0,q["correct"],True,"SURE",1,a["revision"])
        with self.assertRaises(StaleAttempt):self.s.save(aid,0,[],expected_revision=a["revision"])
        with self.assertRaises(StaleAttempt):self.s.finish(aid,a["revision"])
        with self.assertRaises(StaleAttempt):self.s.navigate(aid,2,a["revision"])
        latest=self.s.get(aid)
        self.assertEqual(latest["answers"]["0"],q["correct"])
        self.assertEqual(latest["flags"],[0])
        self.assertEqual(latest["position"],1)
    def test_coverage_current_revision_and_dedup(self):
        q=self.forms[0];aid=self.s.start_fixed(6,q)
        self.s.save(aid,0,q[0]["correct"],confidence="GUESS")
        self.s.save(aid,1,q[1]["correct"],confidence="SURE")
        c=bank_coverage(self.items,self.s.history())
        self.assertEqual((c["assigned"],c["finalized"],c["answered"]),(50,0,0))
        self.s.finish(aid)
        c=bank_coverage(self.items,self.s.history())
        self.assertEqual((c["assigned"],c["finalized"],c["answered"],c["correct"],c["confident"]),(50,50,2,2,1))
        aid=self.s.start_fixed(6,q);self.s.save(aid,0,q[0]["correct"],confidence="SURE");self.s.finish(aid)
        c=bank_coverage(self.items,self.s.history())
        self.assertEqual((c["assigned"],c["answered"],c["correct"],c["confident"]),(50,2,2,2))
        revised=[{**x,"prompt":x["prompt"]+" changed"} if x["id"]==q[0]["id"] else x for x in self.items]
        c=bank_coverage(revised,self.s.history())
        self.assertEqual((c["assigned"],c["answered"],c["correct"],c["confident"]),(49,1,1,1))
    def test_code_markup_escaped(self):
        text="**src/Test.java**\n\n\x60\x60\x60java\nList<String> a; // <script>alert(1)</script>\n\x60\x60\x60"
        html=prompt_html(text)
        self.assertIn("<strong>src/Test.java</strong>",html)
        from test_code_display import code_texts
        self.assertEqual(code_texts(html),["List<String> a; // <script>alert(1)</script>"])
        self.assertNotIn("<script>",html)
        self.assertIn("code-frame",html)
