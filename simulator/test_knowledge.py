import unittest
import tempfile
from pathlib import Path
from bank import load_bank
from engine import Store,score
from learning import Learning
from mastery import mastery_report
from coverage_stats import bank_coverage
from knowledge import load_pairs,configuration,pair_report,reference_graph,TRANSFER_FORM
from app import knowledge_page,question

class KnowledgeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank();cls.pairs=load_pairs(cls.items)
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.now=1000
        self.store=Store(Path(self.tmp.name)/"db",lambda:self.now)
        self.p=self.pairs["TRANSFER-J05-004"]
    def tearDown(self):
        self.store.close();self.tmp.cleanup()
    def report(self):
        return pair_report({self.p["id"]:self.p},self.items,self.store.history(),self.now)[0]
    def source(self):
        q=self.p["source"];aid=self.store.start(0,[q])
        self.store.save(aid,0,q["correct"],confidence="SURE")
        self.store.finish(aid);self.now+=1
        return aid
    def pair(self,ok=True,confidence="SURE"):
        q=self.p["variant"];cfg=configuration(self.p)
        aid=self.store.start_generated(TRANSFER_FORM,[q],cfg)
        self.assertEqual(self.store.start_generated(TRANSFER_FORM,[q],cfg),aid)
        self.assertEqual(self.store.get(aid)["deadline"]-self.now,144)
        choice=q["correct"] if ok else [next(k for k in q["options"] if k not in q["correct"])]
        self.store.save(aid,0,choice,confidence=confidence)
        self.store.finish(aid);self.now+=1
        return aid
    def test_manifest_and_graph(self):
        self.assertEqual(len(self.pairs),9)
        self.assertEqual(len({p["concept"] for p in self.pairs.values()}),9)
        self.assertEqual({p["source"]["module"] for p in self.pairs.values()},{"J05","J06","J08","J09","J10"})
        d=mastery_report(self.items,[],self.now);g=reference_graph(self.items,d)
        self.assertEqual(sum(len(x["ids"]) for x in g),1000)
        self.assertEqual(len({i for x in g for i in x["ids"]}),1000)
        revised=[{**q,"prompt":q["prompt"]+" changed"} if q["id"]==self.p["source"]["id"] else q for q in self.items]
        with self.assertRaises(ValueError):load_pairs(revised)
    def test_isolation_first_pair_and_no_promotion(self):
        self.assertFalse(self.report()["eligible"])
        self.source();self.assertTrue(self.report()["eligible"])
        before=bank_coverage(self.items,self.store.history())
        aid=self.pair()
        self.assertEqual(score(self.store.get(aid))["correct"],1)
        self.assertIsNone(score(self.store.get(aid))["threshold"])
        self.assertTrue(self.report()["first_confident_pair"])
        self.assertEqual(bank_coverage(self.items,self.store.history()),before)
        d=mastery_report(self.items,self.store.history(),self.now)
        self.assertEqual(d["summary"]["states"]["TRANSFERRED"],0)
        self.assertEqual(d["summary"]["states"]["MASTERED"],0)
        self.assertEqual(d["summary"]["attempted"],1)
        l=Learning(self.store);l.sync()
        self.assertEqual(l.db.execute("SELECT count(*) FROM learning_event").fetchone()[0],1)
        self.pair(False);self.assertTrue(self.report()["first_confident_pair"])
        self.assertFalse(self.report()["latest_correct"])
        self.assertEqual(self.report()["attempts"],2)
    def test_repeats_cannot_replace_first(self):
        self.source();self.pair(False);self.pair()
        self.assertFalse(self.report()["first_confident_pair"])
        self.assertEqual(self.report()["correct"],1)
    def test_no_active_answer_leak(self):
        self.source();q=self.p["variant"]
        aid=self.store.start_generated(TRANSFER_FORM,[q],configuration(self.p))
        a=self.store.get(aid)
        html=question(a,0,"token",self.now)
        self.assertNotIn("Explanation (English)</h3>",html)
        self.assertNotIn(q["ru"],html)
        self.assertEqual(self.report()["active"],aid)
        html=knowledge_page(self.store,self.items,self.pairs,"token",{"module":["J05"]})
        self.assertIn("Resume pair",html);self.assertNotIn(q["ru"],html)
        with self.assertRaises(ValueError):knowledge_page(self.store,self.items,self.pairs,"token",{"module":["J99"]})
