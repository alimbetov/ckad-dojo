"""MOT-R3: real persisted attempts, rest dates and calendar boundary tests."""
import tempfile
import unittest
from pathlib import Path
from datetime import date,timedelta
from zoneinfo import ZoneInfo
from engine import Store,score
from learning import Learning,DAY
from motivation_store import Motivation
from motivation_missions import Missions,midnight,local_date
from motivation_activity import Activity
from motivation_activity_views import activity_html
from test_motivation import q

class ActivityTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"db"
        self.zone=ZoneInfo("Asia/Almaty")
        self.day=date(2026,12,7);self.now=midnight(self.day,self.zone)+60
        self.store=Store(self.path,lambda:self.now)
        self.items=[q(i) for i in range(1,11)]
        self.m=Motivation(self.store,self.items)
        self.missions=Missions(self.m,Learning(self.store));self.a=Activity(self.missions)
    def tearDown(self):
        self.store.close();self.tmp.cleanup()
    def advance(self,n):
        self.now=midnight(self.day+timedelta(days=n),self.zone)+60
    def session(self,items=None,count=5,choice="A"):
        self.now+=1;aid=self.store.start(0,self.items[:count] if items is None else items)
        a=self.store.get(aid)
        for i in range(len(a["questions"])):
            if choice:self.store.save(aid,i,[choice],confidence="SURE")
        self.now+=1;self.store.finish(aid);return aid
    def test_distinct_and_finalized_only(self):
        aid=self.store.start(0,self.items[:5])
        for i in range(5):self.store.save(aid,i,["A"],confidence="SURE")
        self.assertEqual(self.a.report()["current_streak"],0)
        self.now+=1;self.store.finish(aid)
        self.assertEqual(self.a.report()["current_streak"],1)
        self.session(count=5)
        r=self.a.report()
        self.assertEqual(r["today"]["items"],5)
        self.assertEqual(r["today"]["sessions"],2)
        self.assertEqual(r["qualified_days"],1)
        self.assertEqual(score(self.store.get(aid))["correct"],5)
    def test_single_session_threshold_and_blank(self):
        for _ in range(5):self.session(count=1)
        self.session(count=5,choice=None)
        self.assertEqual(self.a.report()["current_streak"],0)
        self.session(count=5,choice="B")
        self.assertEqual(self.a.report()["current_streak"],1)
    def test_planned_rest_neutral_and_restart(self):
        rest=(self.day+timedelta(days=1)).isoformat()
        self.a.set_rest(rest);self.session()
        self.advance(1)
        self.assertEqual(self.a.report()["today"]["state"],"REST")
        self.assertTrue(self.missions.report()["day"]["rest"])
        self.session()
        self.assertEqual(self.a.report()["today"]["state"],"REST_ACTIVE")
        self.assertEqual(self.a.report()["current_streak"],1)
        with self.assertRaises(ValueError):self.a.set_rest(rest,False)
        self.advance(2);self.session()
        r=self.a.report();self.assertEqual((r["current_streak"],r["longest_streak"]),(2,2))
        self.assertEqual(r["week"]["planned"],2);self.assertEqual(r["week"]["qualified"],2)
        self.store.close();self.store=Store(self.path,lambda:self.now)
        self.m=Motivation(self.store,self.items);self.a=Activity(Missions(self.m,Learning(self.store)))
        self.assertEqual(self.a.report()["current_streak"],2)
    def test_missed_closed_day_and_open_today(self):
        self.session();self.advance(1)
        self.assertEqual(self.a.report()["current_streak"],1)
        self.advance(2)
        self.assertEqual(self.a.report()["current_streak"],0)
        self.session();self.assertEqual(self.a.report()["longest_streak"],1)
        self.assertEqual(self.a.report()["week"]["planned"],3)
    def test_small_due_mission(self):
        self.items[:]=self.items[:1];self.session(count=1,choice="B")
        self.now+=DAY
        r=self.missions.report()
        self.assertEqual(next(g for g in r["day"]["goals"] if g["kind"]=="REVIEW")["target"],1)
        self.session(count=1)
        self.assertTrue(self.a.report()["today"]["short_mission"])
        self.assertEqual(self.a.report()["current_streak"],1)
    def test_future_only_and_calendar(self):
        for bad in (self.day.isoformat(),(self.day-timedelta(days=1)).isoformat(),"20261208","invalid",(self.day+timedelta(days=31)).isoformat()):
            with self.assertRaises(ValueError):self.a.set_rest(bad)
        day=(self.day+timedelta(days=2)).isoformat();self.a.set_rest(day);self.a.set_rest(day)
        self.assertEqual(self.a.report()["future_rest"],[day])
        self.a.set_rest(day,False);self.assertEqual(self.a.report()["future_rest"],[])
        self.assertEqual(len(self.a.report()["cells"]),84)
        self.assertEqual(self.a.report()["week"]["percent"],None)
        self.assertIn("Training Streak",activity_html(self.a.report(),"<csrf>"))
        self.assertNotIn('value="<csrf>"',activity_html(self.a.report(),"<csrf>"))
    def test_midnight_attribution_and_historical_revision(self):
        self.now=midnight(self.day+timedelta(days=1),self.zone)-1
        aid=self.store.start(0,self.items[:5])
        for i in range(5):self.store.save(aid,i,["A"],confidence="SURE")
        self.now+=2;self.store.finish(aid)
        r=self.a.report();self.assertEqual(r["today"]["items"],5)
        self.assertEqual(r["cells"][-2]["items"],0)
        self.items[0]=q(1,prompt="Revised")
        self.assertEqual(self.a.report()["today"]["items"],5)
    def test_calendar_leap_and_dst(self):
        # Calendar conversion is by local date, not fixed 86400-second boundaries.
        eastern=ZoneInfo("America/New_York")
        spring=date(2026,3,8)
        self.assertEqual(midnight(spring+timedelta(days=1),eastern)-midnight(spring,eastern),23*3600)
        fall=date(2026,11,1)
        self.assertEqual(midnight(fall+timedelta(days=1),eastern)-midnight(fall,eastern),25*3600)
        leap=date(2028,2,29)
        self.assertEqual(local_date(midnight(leap,self.zone),self.zone),leap)

if __name__=="__main__":unittest.main()
