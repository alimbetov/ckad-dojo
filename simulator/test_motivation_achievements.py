"""MOT-R5 policy, durable historical awards and rank regression tests."""
import sqlite3
import tempfile
import unittest
from pathlib import Path
from engine import Store,score
from learning import Learning,DAY
from motivation_store import Motivation
from motivation_missions import Missions
from motivation_activity import Activity
from motivation_achievements import Achievements,ACHIEVEMENTS,RANKS,rank_report
from motivation_achievement_views import gallery_html
from test_motivation import q

class AchievementTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"db";self.now=1700000000.
        self.store=Store(self.path,lambda:self.now)
        self.items=[{**q(i),"module":"J05"} for i in range(1,21)]
        self.bind()
    def bind(self):
        self.m=Motivation(self.store,self.items);self.missions=Missions(self.m,Learning(self.store))
        self.a=Activity(self.missions);self.g=Achievements(self.m)
    def tearDown(self):self.store.close();self.tmp.cleanup()
    def report(self):return self.g.report(self.m.report(),self.a.report())
    def answer(self,items,choice="A",confidence="SURE"):
        self.now+=1;aid=self.store.start(0,items)
        for i in range(len(items)):
            if choice:self.store.save(aid,i,[choice],confidence=confidence)
        self.now+=1;self.store.finish(aid);return aid
    def badge(self,code):return next(r for r in self.report()["gallery"] if r["code"]==code)
    def test_registry_and_rank_and_gate(self):
        self.assertEqual(len(ACHIEVEMENTS),17)
        self.assertEqual(len({r[0] for r in ACHIEVEMENTS}),17)
        self.assertEqual(rank_report(dict(xp=100000))["code"],"EXPLORER")
        top=dict(xp=6000,coverage=95,first_total=750,accuracy=85,fresh=100,pairs=25)
        self.assertEqual(rank_report(top)["code"],"MASTERY_CANDIDATE")
        for metric in top:
            lowered={**top,metric:0}
            self.assertNotEqual(rank_report(lowered)["code"],"MASTERY_CANDIDATE")
    def test_empty_not_earned(self):
        r=self.report();self.assertEqual(r["earned"],0);self.assertEqual(r["rank"]["code"],"EXPLORER")
        self.assertIsNone(r["metrics"]["accuracy"])
        self.assertEqual(r["readiness"],"NOT_ELIGIBLE_STUDY_BANK")
    def test_grants_idempotent_and_historical_rank(self):
        aid=self.answer(self.items)
        self.assertEqual(score(self.store.get(aid))["correct"],20)
        r=self.report();self.assertEqual(r["rank"]["code"],"APPRENTICE")
        self.assertEqual(self.badge("DAY_1")["state"],"CURRENT")
        self.assertEqual(self.badge("J05_COVERAGE")["state"],"CURRENT")
        count=self.store.db.execute("SELECT count(*) FROM motivation_achievement_grant").fetchone()[0]
        for _ in range(3):self.report()
        self.assertEqual(self.store.db.execute("SELECT count(*) FROM motivation_achievement_grant").fetchone()[0],count)
        self.items[:]=[{**x,"prompt":x["prompt"]+" revised"} for x in self.items]
        r=self.report();self.assertEqual(r["rank"]["code"],"EXPLORER")
        self.assertEqual(r["best_rank"],"Java Apprentice")
        self.assertEqual(self.badge("J05_COVERAGE")["state"],"HISTORICAL")
        self.store.close();self.store=Store(self.path,lambda:self.now);self.bind()
        self.assertEqual(self.badge("J05_COVERAGE")["state"],"HISTORICAL")
        self.assertEqual(self.report()["best_rank"],"Java Apprentice")
    def test_wrong_answers_not_rank_and_no_award_xp(self):
        self.answer(self.items,"B")
        r=self.report();self.assertEqual(r["rank"]["code"],"EXPLORER")
        self.assertEqual(r["metrics"]["xp"],0);self.assertEqual(self.badge("J05_COVERAGE")["state"],"LOCKED")
        self.assertEqual(self.badge("DAY_1")["state"],"CURRENT")
        self.assertEqual(self.m.report()["balance"],0)
    def test_grants_append_only(self):
        self.answer(self.items[:5]);self.report()
        for sql in ("UPDATE motivation_achievement_grant SET policy='x'","DELETE FROM motivation_achievement_grant"):
            with self.assertRaises(sqlite3.IntegrityError):
                with self.store.db:self.store.db.execute(sql)
    def test_retention_expiry_separates_historical(self):
        self.answer(self.items[:10])
        for gap in (1,3,7,14):
            self.now+=gap*DAY;self.answer(self.items[:10])
        self.assertEqual(self.badge("FRESH_10")["state"],"CURRENT")
        self.now+=31*DAY
        self.assertEqual(self.badge("FRESH_10")["state"],"HISTORICAL")
    def test_gallery(self):
        html=gallery_html(self.report())
        self.assertIn("Career Rank",html);self.assertIn("Achievement Gallery",html)
        self.assertEqual(html.count("data-achievement="),17)
        self.assertIn("not a job title",html)

if __name__=="__main__":unittest.main()
