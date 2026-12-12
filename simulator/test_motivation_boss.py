"""MOT-R7 existing Store/Expert engine qualification vectors."""
import tempfile
import unittest
from pathlib import Path
from engine import Store,score
from motivation_boss import Bosses,config,recognized,result
from motivation_boss_views import arena_html
from motivation_skill_taxonomy import skill
from motivation_galaxy import progression
from test_motivation import q

class BossTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.path=Path(self.tmp.name)/"db";self.now=1700000000.
        self.s=Store(self.path,lambda:self.now)
        self.items=[{**q(i,"L4"),"id":"OCP25-J05-%03d"%i,"module":"J05"} for i in range(1,21)]
        self.items.append({**q(21,"L3"),"module":"J05"})
        self.b=Bosses(self.s,self.items)
    def tearDown(self):self.s.close();self.tmp.cleanup()
    def finish(self,aid,correct=10,blank=False):
        a=self.s.get(aid)
        for i in range(len(a["questions"])):
            if not(blank and i==len(a["questions"])-1):self.s.save(aid,i,["A" if i<correct else "B"],confidence="SURE")
        self.now+=1;return self.s.finish(aid)
    def test_pool_shortage_validation_and_no_fallback(self):
        for code,n in (("BAD",10),("GENERICS",50),("STREAMS",10),("GENERICS",True)):
            with self.assertRaises(ValueError):self.b.start(code,n)
        aid=self.b.start("GENERICS",20);a=self.s.get(aid)
        self.assertTrue(recognized(a));self.assertEqual(len(a["questions"]),20)
        self.assertTrue(all(x["level"]=="L4" for x in a["questions"]))
    def test_resume_and_frozen_timer(self):
        aid=self.b.start("GENERICS",10);deadline=self.s.get(aid)["deadline"]
        self.now+=3;self.assertEqual(self.b.start("GENERICS",10),aid)
        with self.assertRaises(ValueError):self.b.start("GENERICS",20)
        self.s.close();self.s=Store(self.path,lambda:self.now);self.b=Bosses(self.s,self.items)
        self.assertEqual(self.b.start("GENERICS",10),aid);self.assertEqual(self.s.get(aid)["deadline"],deadline)
    def test_first_preference_and_records(self):
        a=self.b.start("GENERICS",10);self.finish(a,8)
        self.now+=1;b=self.b.start("GENERICS",10);self.finish(b,10)
        rows=self.b.report()["history"]
        self.assertEqual([x["fresh"] for x in rows],[10,10])
        self.assertTrue(all(x["passed"] for x in rows))
        self.assertEqual(score(self.s.get(a))["correct"],8)
        self.now+=1;c=self.b.start("GENERICS",10);self.finish(c,10)
        self.assertEqual(self.b.report()["history"][0]["exposure"],"REPEATED")
        self.assertEqual(len(self.b.report()["definitions"][0]["records"]),2)
    def test_blank_and_timeout_no_victory(self):
        aid=self.b.start("GENERICS",10);self.finish(aid,10,blank=True)
        self.assertFalse(self.b.report()["history"][0]["passed"])
        self.now+=1;aid=self.b.start("GENERICS",10)
        for i in range(10):self.s.save(aid,i,["A"],confidence="SURE")
        self.now=self.s.get(aid)["deadline"]
        self.assertFalse(self.b.report()["history"][0]["passed"])
    def test_blueprint_change_and_no_fake_boss(self):
        aid=self.b.start("GENERICS",10);self.finish(aid)
        self.items[0]={**self.items[0],"prompt":"New revision"}
        self.assertEqual(self.b.report()["definitions"][0]["current_wins"],0)
        self.assertEqual(self.b.report()["definitions"][0]["wins"],1)
        self.now+=1
        generic=self.s.start_generated(27,self.items[1:11],dict(mode="expert",size=10,modules=[]))
        self.assertFalse(recognized(self.s.get(generic)))
        with self.assertRaises(ValueError):self.b.start("GENERICS",10)
    def test_view_no_active_answers(self):
        self.b.start("GENERICS",10)
        html=arena_html(self.b.report(),"<csrf>")
        self.assertIn("Resume existing practice",html)
        self.assertNotIn("Victory / Победа",html)
        self.assertNotIn(self.items[0]["prompt"],html)
    def test_taxonomy_partition_and_unmapped(self):
        def row(i,module,topic):
            return dict(id=str(i),module=module,topic=topic,answered=False,first=None,latest=None,retained=False,due=False)
        rows=[row(1,"J05","Capture conversion"),row(2,"J05","Wildcards, PECS, Capture"),row(3,"J01","J01"),row(4,"J05","Other")]
        r=progression({"rows":rows},[])
        self.assertEqual(r["skill_count"],3);self.assertEqual(r["unmapped"],1)
        self.assertEqual(skill("J05","Capture conversion")["id"],skill("J05","Wildcards, PECS, Capture")["id"])
        self.assertEqual(sum(x["total"] for x in r["modules"]["J05"]["skills"]),3)
        self.assertNotEqual(skill("J05","Other")["id"],skill("J06","Other")["id"])

if __name__=="__main__":unittest.main()
