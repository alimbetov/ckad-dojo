"""MOT-R1D: exercise actual Store, mastery evidence and SQLite ledger."""
import sqlite3
import tempfile
import unittest
from pathlib import Path
from engine import Store,score
from learning import DAY,revision
from knowledge import configuration
from motivation_store import Motivation

def q(n=1,level="L3",prompt="Question"):
    return dict(id="OCP25-J01-%03d"%n,module="J01",prompt=prompt,options={"A":"yes","B":"no","C":"x","D":"y"},correct=["A"],level=level)

class MotivationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"db.sqlite3"
        self.now=1700000000.;self.store=Store(self.path,lambda:self.now)
        self.items=[q()];self.m=Motivation(self.store,self.items)
    def tearDown(self):
        self.store.close();self.tmp.cleanup()
    def answer(self,item=None,choice="A",conf="SURE",gap=1):
        self.now+=gap;aid=self.store.start(0,[item or self.items[0]])
        if choice:self.store.save(aid,0,[choice],confidence=conf)
        self.now+=1;self.store.finish(aid);return aid
    def balance(self):return self.m.report()["balance"]
    def test_exact_set_and_restart(self):
        aid=self.answer();self.assertEqual(self.balance(),20)
        self.assertEqual(score(self.store.get(aid))["correct"],1)
        for _ in range(10):self.assertEqual(self.balance(),20)
        self.answer();self.assertEqual(self.balance(),20)
        self.store.close();self.store=Store(self.path,lambda:self.now);self.m=Motivation(self.store,self.items)
        self.assertEqual(self.balance(),20)
    def test_guess_and_recovery(self):
        self.answer(conf="GUESS");self.assertEqual(self.balance(),0)
        self.answer();self.assertEqual(self.balance(),0)
        self.answer(gap=DAY);self.assertEqual(self.balance(),30)
        self.answer(gap=3*DAY);self.assertEqual(self.balance(),85)
        self.answer(gap=7*DAY);self.answer(gap=14*DAY);self.assertEqual(self.balance(),245)
        self.answer(choice="B");self.answer();self.answer(gap=DAY);self.assertEqual(self.balance(),245)
    def test_early_blank_and_revision(self):
        self.answer(choice=None);self.assertEqual(self.balance(),0)
        self.answer();self.answer();self.assertEqual(self.balance(),20)
        changed=q(prompt="Changed")
        self.items[:]=[changed];self.answer(item=changed)
        self.assertEqual(self.balance(),20)
    def test_baseline_and_inflight(self):
        path=Path(self.tmp.name)/"legacy.sqlite3";s=Store(path,lambda:self.now)
        self.now+=1;aid=s.start(0,[q()]);s.save(aid,0,["A"],confidence="SURE")
        self.now+=1;s.finish(aid)
        self.now+=1;m=Motivation(s,[q()]);self.assertEqual(m.report()["balance"],0)
        self.now+=1;aid=s.start(0,[q()]);s.save(aid,0,["A"],confidence="SURE");self.now+=1;s.finish(aid)
        self.assertEqual(m.report()["balance"],0);s.close()
    def test_cap_and_append_only(self):
        self.items[:]=[q(i,"L5") for i in range(1,23)]
        for item in self.items:self.answer(item=item)
        self.assertEqual(self.balance(),1000)
        entry=self.store.db.execute("SELECT id FROM motivation_xp WHERE points=50 ORDER BY id LIMIT 1").fetchone()[0]
        r=self.m.reverse(entry,"duplicate technical evidence")
        self.assertEqual(self.m.reverse(entry,"retry"),r);self.assertEqual(self.balance(),950)
        for statement in ("UPDATE motivation_xp SET points=1","DELETE FROM motivation_xp"):
            with self.assertRaises(sqlite3.IntegrityError):
                with self.store.db:self.store.db.execute(statement)
        self.assertEqual(self.balance(),950)
    def test_atomic_rollback_and_reconcile(self):
        self.items[:]=[q(1),q(2)]
        self.answer(item=self.items[0]);self.answer(item=self.items[1])
        with self.store.db:
            self.store.db.execute("""CREATE TRIGGER fail_second BEFORE INSERT ON motivation_xp
              WHEN NEW.qid='OCP25-J01-002' BEGIN SELECT RAISE(ABORT,'injected'); END""")
        with self.assertRaises(sqlite3.IntegrityError):self.m.sync()
        self.assertEqual(self.store.db.execute("SELECT count(*) FROM motivation_xp").fetchone()[0],0)
        self.assertEqual(len(self.store.history()),2)
        with self.store.db:self.store.db.execute("DROP TRIGGER fail_second")
        self.assertEqual(self.balance(),40)
    def test_multi_select_and_timeout(self):
        item=q();item["correct"]=["A","B"];self.items[:]=[item]
        self.now+=1;aid=self.store.start(0,[item])
        self.store.save(aid,0,["A"],confidence="SURE")
        self.now+=181
        self.assertEqual(self.balance(),0)
        self.assertEqual(score(self.store.get(aid))["correct"],0)
        self.now+=1;aid=self.store.start(0,[item]);self.store.save(aid,0,["A","B"],confidence="SURE")
        self.now+=1;self.store.finish(aid)
        self.assertEqual(self.balance(),0)
    def test_published_pair_and_first_attempt_fence(self):
        source=self.items[0];self.answer()
        variant=dict(q(),id="TRANSFER-TEST")
        pair=dict(id=variant["id"],source=source,variant=variant)
        self.m.pairs={pair["id"]:pair}
        cfg=configuration(pair)
        self.now+=1
        first=self.store.start_generated(30,[variant],cfg)
        # The first started variant is still active while a second snapshot exists.
        # Use the internal insertion seam to emulate historic overlapping attempts.
        self.now+=1
        with self.store.db:second=self.store._insert(30,[variant],self.now,cfg)
        self.store.save(second,0,["A"],confidence="SURE");self.now+=1;self.store.finish(second)
        self.assertEqual(self.balance(),20)
        self.store.save(first,0,["A"],confidence="SURE");self.now+=1;self.store.finish(first)
        self.assertEqual(self.balance(),45)
        self.assertEqual(self.balance(),45)
    def test_timezone_switch_does_not_rewrite_recognized_entries(self):
        self.items[:]=[q(1),q(2)]
        self.answer(item=self.items[0]);self.assertEqual(self.balance(),20)
        before=dict(self.store.db.execute("SELECT * FROM motivation_xp WHERE qid=?",(self.items[0]["id"],)).fetchone())
        self.m=Motivation(self.store,self.items,timezone_name="UTC")
        self.answer(item=self.items[1]);self.assertEqual(self.balance(),40)
        after=dict(self.store.db.execute("SELECT * FROM motivation_xp WHERE qid=?",(self.items[0]["id"],)).fetchone())
        self.assertEqual(before,after)
        self.assertEqual(self.store.db.execute("SELECT timezone FROM motivation_xp WHERE qid=?",(self.items[1]["id"],)).fetchone()[0],"UTC")
    def test_two_independent_connections_reconcile_once(self):
        from concurrent.futures import ThreadPoolExecutor
        self.answer()
        def reconcile():
            s=Store(self.path,lambda:self.now)
            try:return Motivation(s,self.items).report()["balance"]
            finally:s.close()
        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertEqual(list(pool.map(lambda _:reconcile(),range(2))),[20,20])
        self.assertEqual(self.store.db.execute("SELECT count(*) FROM motivation_xp").fetchone()[0],1)
    def test_unknown_confidence_not_rewarded(self):
        self.answer(conf="UNSET");self.assertEqual(self.balance(),0)
    def test_stale_snapshot_before_sync(self):
        self.answer();self.items[:]=[q(prompt="Changed")];self.assertEqual(self.balance(),0)
        self.answer();self.assertEqual(self.balance(),0)

if __name__=="__main__":unittest.main()
