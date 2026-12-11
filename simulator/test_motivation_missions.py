"""MOT-R2 acceptance vectors on real Store/Learning, no new scheduler."""
import tempfile
import unittest
from pathlib import Path
from engine import Store,score
from learning import Learning,DAY
from motivation_store import Motivation
from motivation_missions import Missions,midnight
from datetime import timedelta
from study import plan_config,PLAN_FORM
from test_motivation import q

class MissionTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"db"
        self.now=1700000000.;self.store=Store(self.path,lambda:self.now)
        self.items=[q(i) for i in range(1,4)];self.learning=Learning(self.store)
        self.m=Motivation(self.store,self.items);self.missions=Missions(self.m,self.learning)
    def tearDown(self):
        self.store.close();self.tmp.cleanup()
    def goal(self,kind,report=None):
        return next(x for x in (report or self.missions.report())["day"]["goals"] if x["kind"]==kind)
    def answer(self,item,choice="A"):
        self.now+=1;aid=self.store.start(0,[item])
        if choice:self.store.save(aid,0,[choice],confidence="SURE")
        self.now+=1;self.store.finish(aid);return aid
    def test_snapshot_progress_and_no_duplicate(self):
        r=self.missions.report()
        self.assertEqual(self.goal("NEW",r)["target"],3)
        self.assertEqual(self.goal("REVIEW",r)["status"],"NOT_APPLICABLE")
        self.answer(self.items[0],"B");self.answer(self.items[0])
        g=self.goal("NEW")
        self.assertEqual((g["achieved"],g["correct"]),(1,0))
        self.answer(self.items[1]);self.answer(self.items[2])
        self.assertTrue(self.missions.report()["day"]["completed"])
        self.assertEqual(self.missions.report()["week"]["goals"][0]["achieved"],1)
        self.assertEqual(self.missions.report()["week"]["goals"][1]["achieved"],3)
        self.store.close();self.store=Store(self.path,lambda:self.now)
        self.m=Motivation(self.store,self.items);self.missions=Missions(self.m,Learning(self.store))
        self.assertEqual(self.goal("NEW")["achieved"],3)
    def test_due_queue_cooldown_and_empty(self):
        self.items[:]=self.items[:1]
        self.answer(self.items[0],"B")
        self.assertEqual(self.goal("REVIEW")["status"],"NOT_APPLICABLE")
        self.assertEqual(self.store.db.execute("SELECT count(*) FROM motivation_mission_day").fetchone()[0],0)
        self.now+=DAY
        self.assertEqual(self.goal("REVIEW")["target"],1)
        self.answer(self.items[0])
        self.assertEqual(self.goal("REVIEW")["achieved"],1)
        self.assertEqual(self.goal("REVIEW")["confirmed"],1)
    def test_midnight_and_no_retroactive_days(self):
        r=self.missions.report();self.now=r["day"]["end"]-1
        aid=self.store.start(0,[self.items[0]])
        self.store.save(aid,0,["A"],confidence="SURE")
        self.now+=2;self.store.finish(aid)
        r2=self.missions.report()
        self.assertNotEqual(r["day"]["day"],r2["day"]["day"])
        self.assertEqual(self.goal("NEW",r2)["achieved"],0)
        self.assertEqual(self.goal("NEW",r2)["target"],2)
    def test_active_queue_not_fabricated(self):
        self.items[:]=self.items[:1]
        aid=self.store.start_generated(PLAN_FORM,self.items,plan_config(10))
        self.assertEqual(self.goal("NEW")["status"],"NOT_APPLICABLE")
        self.assertEqual(self.store.db.execute("SELECT count(*) FROM motivation_mission_day").fetchone()[0],0)
        self.assertEqual(self.store.start_generated(PLAN_FORM,self.items,plan_config(10)),aid)
    def test_revision_and_partial_selection(self):
        self.items[0]["correct"]=["A","B"]
        self.missions.report()
        self.answer(self.items[0])
        self.assertEqual(self.goal("NEW")["achieved"],0)
        changed=q(2,prompt="Revised")
        self.items[1]=changed;self.answer(changed)
        self.assertEqual(self.goal("NEW")["achieved"],0)
    def test_week_boundary_and_frozen_targets(self):
        from datetime import date
        sunday=date(2026,12,13)
        self.now=midnight(sunday,self.missions.zone)+60
        r=self.missions.report()
        self.assertEqual(r["week"]["week"],"2026-12-07")
        self.assertEqual(r["week"]["goals"][0]["target"],1)
        for item in self.items:self.answer(item)
        self.assertEqual(self.missions.report()["week"]["goals"][0]["status"],"COMPLETED")
        self.now=midnight(sunday+timedelta(days=1),self.missions.zone)+60
        r2=self.missions.report()
        self.assertEqual(r2["week"]["week"],"2026-12-14")
        self.assertEqual(r2["week"]["goals"][0]["achieved"],0)
    def test_stale_mission_target_visible(self):
        self.missions.report()
        self.items[0]=q(1,prompt="Revised")
        self.assertEqual(self.goal("NEW")["stale"],1)
        self.assertEqual(self.goal("NEW")["target"],3)
    def test_published_transfer_is_optional_and_bound(self):
        from knowledge import configuration
        source=self.items[0]
        self.answer(source)
        variant=dict(q(),id="TRANSFER-MISSION-TEST",prompt="Variant")
        pair=dict(id=variant["id"],source=source,variant=variant,concept="test",title="Test",case_id="test")
        self.m.pairs={pair["id"]:pair}
        r=self.missions.report()
        self.assertEqual(self.goal("TRANSFER",r)["target"],1)
        self.assertTrue(self.goal("TRANSFER",r)["optional"])
        for item in self.items[1:]:self.answer(item)
        self.assertTrue(self.missions.report()["day"]["completed"])
        self.now+=1;aid=self.store.start_generated(30,[variant],configuration(pair))
        self.store.save(aid,0,["A"],confidence="SURE");self.now+=1;self.store.finish(aid)
        self.assertEqual(self.goal("TRANSFER")["achieved"],1)
        self.assertEqual(self.goal("TRANSFER")["confirmed"],1)
    def test_calendar_pinned_and_weekly_no_duplicate(self):
        r=self.missions.report();self.answer(self.items[0])
        m=Motivation(self.store,self.items,timezone_name="UTC")
        again=Missions(m,Learning(self.store),size=20).report()
        self.assertEqual(again["timezone"],r["timezone"])
        self.assertEqual(again["size"],r["size"])
        self.assertEqual(again["week"]["goals"][1]["achieved"],1)
        self.assertEqual(again["week"]["goals"][1]["target"],r["week"]["goals"][1]["target"])

if __name__=="__main__":unittest.main()
