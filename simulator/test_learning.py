import unittest
import tempfile
from pathlib import Path
from bank import load_bank,practice_forms
from engine import Store,score
from learning import Learning,DAY,INTERVALS,revision
from app import question,results,learning_page,home
class LearningTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items,_=load_bank()
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.path=Path(self.tmp.name)/"test.db";self.now=1000
        self.store=Store(self.path,lambda:self.now);self.l=Learning(self.store)
        self.q=self.items[0]
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def attempt(self,ok,question=None):
        q=question or self.q
        id=self.store.start(0,[q])
        if ok:self.store.save(id,0,q["correct"])
        self.store.finish(id);self.l.sync()
        return id
    def card(self):
        return dict(self.store.db.execute("SELECT * FROM review_card WHERE qid=? AND revision=?",(self.q["id"],revision(self.q))).fetchone())
    def test_schedule_and_reset(self):
        self.attempt(False);self.assertEqual(self.card()["due"],self.now+DAY)
        self.attempt(True);self.assertEqual(self.card()["stage"],0)
        for i,days in enumerate(INTERVALS):
            self.now+=days*DAY
            self.attempt(True);self.assertEqual(self.card()["stage"],i+1)
        self.assertIsNone(self.card()["due"])
        self.attempt(False);self.assertEqual(self.card()["stage"],0);self.assertEqual(self.card()["mistakes"],2)
    def test_idempotent_and_reopen(self):
        id=self.attempt(False);self.l.classify(id,self.q["id"],"LANGUAGE")
        self.l.sync();self.assertEqual(self.card()["mistakes"],1)
        self.store.close();self.store=Store(self.path,lambda:self.now);self.l=Learning(self.store)
        self.assertEqual(self.l.category(id,self.q["id"]),"LANGUAGE")
        self.assertEqual(len(self.l.dashboard(self.items)["errors"]),1)
        self.assertEqual(self.card()["mistakes"],1)
    def test_select_due_and_unseen(self):
        self.attempt(False)
        self.assertNotIn(self.q["id"],[q["id"] for q in self.l.select(self.items,10)])
        self.now+=DAY
        qs=self.l.select(self.items,10)
        self.assertEqual(qs[0]["id"],self.q["id"]);self.assertEqual(len({q["id"] for q in qs}),10)
    def test_early_start_does_not_advance(self):
        self.attempt(False);self.now+=DAY-1
        id=self.store.start(0,[self.q]);self.store.save(id,0,self.q["correct"])
        self.now+=2;self.store.finish(id);self.l.sync();self.assertEqual(self.card()["stage"],0)
    def test_revision_isolated(self):
        self.attempt(False);q={**self.q,"prompt":self.q["prompt"]+" revised"}
        self.assertEqual(self.l.dashboard([q])["scheduled"],0)
    def test_correct_guess_and_unsure_schedule_without_false_mistakes(self):
        for confidence in ("GUESS","UNSURE"):
            aid=self.store.start(0,[self.q])
            self.store.save(aid,0,self.q["correct"],confidence=confidence)
            self.store.finish(aid);self.l.sync()
            self.assertEqual(score(self.store.get(aid))["correct"],1)
            self.assertEqual(self.card()["mistakes"],0)
            self.assertEqual(self.card()["stage"],0)
            self.assertEqual(self.card()["due"],self.now+DAY)
            self.now+=DAY
        self.assertEqual(self.l.select(self.items,10)[0]["id"],self.q["id"])
        self.attempt(True)
        self.assertEqual(self.card()["stage"],1)
    def test_current_revision_accuracy_excludes_old_items(self):
        self.attempt(False)
        q={**self.q,"prompt":self.q["prompt"]+" revised"}
        d=self.l.dashboard([q])
        self.assertEqual(d["stats"],{})
        self.assertEqual(d["first"],{})
        self.assertEqual(len(d["errors"]),1)
        self.attempt(True,q)
        d=self.l.dashboard([q])
        self.assertEqual(d["first"][q["module"]],[1,1])
    def test_classify_only_error(self):
        id=self.attempt(True)
        with self.assertRaises(ValueError):self.l.classify(id,self.q["id"],"RULE")
    def test_adaptive_timer_and_render(self):
        qs=self.l.select(self.items,10);id=self.store.start(0,qs);a=self.store.get(id)
        self.assertEqual(a["deadline"]-a["started"],1800)
        html=question(a,9,"token",self.now)
        self.assertIn("Question 10/10",html);self.assertNotIn('name="next" value="10"',html)
        self.assertNotIn("Correct:",html)
        self.store.finish(id)
        self.assertIn("0/10",results(self.store.get(id),self.l,"token"))
        self.assertIn("Error journal",learning_page(self.l,self.items))
        self.assertIn("Adaptive 10 questions",home(self.store,"token",self.l,self.items))
    def test_expired_attempt_ingested(self):
        id=self.store.start(0,[self.q]);self.now+=180
        d=self.l.dashboard(self.items)
        self.assertEqual(d["errors"][0]["category"],"TIME");self.assertEqual(self.card()["due"],self.now+DAY)
    def test_first_vs_repeat(self):
        self.attempt(False);self.now+=DAY;self.attempt(True)
        d=self.l.dashboard(self.items);m=self.q["module"]
        self.assertEqual(d["first"][m],[0,1]);self.assertEqual(d["stats"][m],[1,2])
if __name__=="__main__":unittest.main()
