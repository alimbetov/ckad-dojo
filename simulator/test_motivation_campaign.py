"""MOT-R4 campaign state, estimates and integration tests."""
import tempfile
import unittest
from pathlib import Path
from datetime import date,timedelta
from zoneinfo import ZoneInfo
from engine import Store,score
from learning import Learning,DAY
from motivation_store import Motivation
from motivation_missions import Missions,midnight
from motivation_activity import Activity
from motivation_campaign import Campaign,PRESETS
from motivation_campaign_views import campaign_html
from test_motivation import q

class CampaignTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"db"
        self.zone=ZoneInfo("Asia/Almaty");self.day=date(2026,12,11)
        self.now=midnight(self.day,self.zone)+60
        self.store=Store(self.path,lambda:self.now);self.items=[q(i) for i in range(1,41)]
        self.bind()
    def bind(self):
        self.m=Motivation(self.store,self.items);self.missions=Missions(self.m,Learning(self.store))
        self.c=Campaign(self.missions);self.missions.campaign_budget=self.c.active_budget
        self.a=Activity(self.missions)
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def answer(self,items,correct=True):
        self.now+=1;aid=self.store.start(0,items)
        for i in range(len(items)):self.store.save(aid,i,["A" if correct else "B"],confidence="SURE")
        self.now+=1;self.store.finish(aid);return aid
    def test_presets_and_lifecycle(self):
        for n in PRESETS:
            row=self.c.create(60,preset=n)
            self.assertEqual(row["target_day"],(self.day+timedelta(days=n-1)).isoformat())
            self.assertEqual(self.c.report()["remaining_days"],n)
            row=self.c.change(row["id"],row["version"],"COMPLETE")
            self.assertEqual(row["status"],"COMPLETED")
        row=self.c.create(120,target=(self.day+timedelta(days=10)).isoformat())
        self.assertEqual(self.c.report()["remaining_days"],11)
    def test_stale_version_duplicate_and_audit(self):
        row=self.c.create(120,preset=42)
        with self.assertRaises(ValueError):self.c.create(60,preset=21)
        paused=self.c.change(row["id"],1,"PAUSE")
        with self.assertRaises(ValueError):self.c.change(row["id"],1,"RESUME")
        self.assertIsNone(self.c.active_budget())
        resumed=self.c.change(row["id"],paused["version"],"RESUME")
        changed=self.c.change(row["id"],resumed["version"],"EDIT",minutes=30,target=(self.day+timedelta(days=30)).isoformat())
        self.assertEqual(changed["version"],4)
        self.assertEqual([e["action"] for e in self.c.report()["events"]],["EDIT","RESUME","PAUSE","CREATE"])
        self.store.close();self.store=Store(self.path,lambda:self.now);self.bind()
        self.assertEqual(self.c.active_budget(),30)
        self.c.change(row["id"],4,"ARCHIVE")
        self.assertIsNone(self.c.active_budget())
    def test_validation(self):
        for n in (0,20,365):
            with self.assertRaises(ValueError):self.c.create(60,preset=n)
        for m in (0,16,181,True):
            with self.assertRaises(ValueError):self.c.create(m,preset=21)
        for d in ("20261212","invalid",(self.day-timedelta(days=1)).isoformat(),(self.day+timedelta(days=365)).isoformat()):
            with self.assertRaises(ValueError):self.c.create(60,target=d)
    def test_replanning_coverage_due_rest_and_score(self):
        self.c.create(15,preset=21)
        r=self.c.report();self.assertEqual(r["incomplete"],40);self.assertEqual(r["capacity"],105)
        self.a.set_rest((self.day+timedelta(days=1)).isoformat())
        self.assertEqual(self.c.report()["planned_days"],20)
        aid=self.answer(self.items[:5],False)
        r=self.c.report();self.assertEqual(r["incomplete"],35);self.assertEqual(r["campaign_items"],5)
        self.assertEqual(score(self.store.get(aid))["correct"],0)
        self.now+=DAY
        r=self.c.report();self.assertEqual(r["due"],5);self.assertEqual(r["weak"][0]["module"],"J01")
        self.assertEqual(r["next_action"],"REST")
    def test_budget_only_new_missions(self):
        row=self.c.create(15,preset=42)
        first=self.missions.report()
        self.assertEqual(first["day"]["goals"][0]["target"],5)
        self.c.change(row["id"],1,"EDIT",minutes=120,target=row["target_day"])
        self.assertEqual(self.missions.report()["day"]["goals"][0]["target"],5)
        self.now+=DAY
        self.assertEqual(self.missions.report()["day"]["goals"][0]["target"],20)
    def test_overdue_and_active_session(self):
        row=self.c.create(15,target=self.day.isoformat())
        aid=self.store.start_generated(31,self.items[:10],{"mode":"study","size":10,"policy":"R5.6-v1"})
        self.assertEqual(self.c.report()["next_action"],"RESUME")
        self.assertEqual(self.c.report()["active_attempt"],aid)
        self.now+=DAY
        r=self.c.report();self.assertEqual(r["remaining_days"],0)
        self.assertEqual(r["next_action"],"TARGET_PASSED");self.assertIsNone(r["daily_needed"])
        self.assertIsNone(self.c.active_budget())
    def test_overlap_bounds_and_other_size_resume(self):
        self.c.create(15,preset=21)
        self.now+=1;aid=self.store.start(0,[self.items[0]])
        self.now+=1;self.store.finish(aid)
        self.now+=DAY
        r=self.c.report()
        self.assertEqual((r["incomplete"],r["due"]),(40,1))
        self.assertEqual((r["workload_min"],r["workload_max"]),(40,41))
        aid=self.store.start_generated(31,self.items[:20],{"mode":"study","size":20,"policy":"R5.6-v1"})
        r=self.c.report();self.assertEqual(r["next_action"],"RESUME")
        self.assertEqual(r["active_attempt"],aid)
    def test_view_and_no_certification_claim(self):
        self.assertIn("Certification Campaign",campaign_html(self.c.report(),"<csrf>"))
        self.c.create(60,preset=42)
        html=campaign_html(self.c.report(),"<csrf>")
        self.assertIn("Independent exam assurance is separate",html)
        self.assertNotIn('value="<csrf>"',html)
        self.assertEqual(self.c.report()["readiness"],"NOT_ELIGIBLE_STUDY_BANK")

if __name__=="__main__":unittest.main()
