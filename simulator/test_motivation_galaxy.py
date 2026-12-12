"""MOT-R6 module/topic parity and current-evidence qualification."""
import unittest
import tempfile
from pathlib import Path
from engine import Store
from learning import DAY
from mastery_zones import java_evidence,metrics
from motivation_galaxy import progression,project,topic_id
from motivation_galaxy_views import details
from certification_dashboard import galaxy_html
from test_motivation import q

def row(n,topic="Generics",**changes):
    return dict(id="id"+str(n),module="J05",topic=topic,level="L3",answered=False,
                first=None,latest=None,retained=False,due=False,**{}) | changes

class GalaxyProgressionTests(unittest.TestCase):
    def test_empty_and_small_samples(self):
        r=progression({"rows":[]},[])
        self.assertEqual(r["total"]["state"],"INSUFFICIENT")
        self.assertIsNone(r["total"]["first_accuracy"])
        rows=[row(i) for i in range(20)]
        rows[0].update(answered=True,first=True,latest=True)
        m=progression({"rows":rows},[])["modules"]["J05"]
        self.assertEqual(m["state"],"INSUFFICIENT")
        self.assertEqual(m["color"],"none")
        self.assertEqual(m["first_accuracy"],100)
    def test_broad_practice_not_retention(self):
        rows=[row(i,answered=True,first=True,latest=True) for i in range(10)]
        r=progression({"rows":rows},[])
        self.assertEqual(r["modules"]["J05"]["state"],"BROAD_STRONG_PRACTICE")
        self.assertEqual(r["total"]["retained"],0)
        self.assertEqual(r["readiness"],"NOT_ELIGIBLE_STUDY_BANK")
        for x in rows[:8]:x["retained"]=True
        self.assertEqual(progression({"rows":rows},[])["total"]["state"],"FRESH_RETENTION_BROAD")
        rows[0].update(retained=False,due=True)
        self.assertEqual(progression({"rows":rows},[])["total"]["state"],"BROAD_STRONG_PRACTICE")
    def test_weakness_first_not_latest(self):
        rows=[row(i,answered=True,first=False,latest=True) for i in range(10)]
        r=progression({"rows":rows},[])
        self.assertEqual(r["weak"],["J05"])
        self.assertEqual(r["total"]["color"],"green")
        self.assertEqual(r["total"]["first_accuracy"],0)
        self.assertEqual(r["total"]["latest_accuracy"],100)
    def test_topic_parity_and_transfer_membership(self):
        rows=[row(1,"T",answered=True,first=True,latest=True),row(2,"t"),row(3,"T",module="J06")]
        pairs=[dict(id="p1",source_id="id1",module="J05",attempts=1,first_confident_pair=True)]
        r=progression({"rows":rows},pairs)
        self.assertEqual(r["topic_count"],3)
        self.assertEqual(r["total"]["pair_confirmed"],1)
        m=r["modules"]["J05"]
        self.assertEqual(sum(t["total"] for t in m["topics"]),m["total"])
        self.assertEqual(sum(t["pair_total"] for t in m["topics"]),m["pair_total"])
        self.assertNotEqual(topic_id("J05","T"),topic_id("J05","t"))
        self.assertNotEqual(topic_id("J05","T"),topic_id("J06","T"))
        with self.assertRaises(ValueError):progression({"rows":rows},pairs+pairs)
        with self.assertRaises(ValueError):progression({"rows":rows},[{**pairs[0],"module":"J06"}])
    def test_real_store_finalization_revision_and_due(self):
        with tempfile.TemporaryDirectory() as d:
            now=1700000000.;store=Store(Path(d)/"db",lambda:now)
            try:
                items=[{**q(1),"topic":"T"}]
                aid=store.start(0,items);store.save(aid,0,["A"],confidence="SURE")
                def read():
                    history=store.history();java=java_evidence(items,history,now,{})
                    return project(java,items,{},history,now)
                self.assertEqual(read()["total"]["answered"],0)
                now+=1;store.finish(aid)
                self.assertEqual(read()["total"]["answered"],1)
                now+=DAY
                self.assertEqual(read()["total"]["due"],1)
                items[0]={**items[0],"prompt":"Revised"}
                self.assertEqual(read()["total"]["answered"],0)
            finally:store.close()
    def test_pair_report_preserves_active_first_fence(self):
        from knowledge import configuration
        source={**q(1),"topic":"T"};variant={**source,"id":"TRANSFER-GALAXY","prompt":"Variant"}
        pair=dict(id=variant["id"],source=source,variant=variant,concept="test",title="Test",case_id="test")
        cfg=configuration(pair)
        def a(id,start,end,form,question,generation=None):
            return dict(id=id,started=start,finished=end,form=form,questions=[question],
                        answers={"0":["A"]},confidence={"0":"SURE"},generation=generation or {})
        first=a("first",3,None,30,variant,cfg)
        history=[a("source",1,2,0,source),first,a("second",4,5,30,variant,cfg)]
        pairs={pair["id"]:pair}
        def report():
            return project(java_evidence([source],history,10,pairs),[source],pairs,history,10)
        self.assertEqual(report()["total"]["pair_confirmed"],0)
        first["finished"]=6
        self.assertEqual(report()["total"]["pair_confirmed"],1)
    def test_html_drilldown_and_escaping(self):
        java={"rows":[row(1,"<unsafe>")],"transfer":{}}
        p=progression(java,[])
        html=galaxy_html(java,None,p,"J05")
        self.assertIn('data-galaxy-ring="J05"',html)
        self.assertIn('data-galaxy-topic=',html)
        self.assertIn("&lt;unsafe&gt;",html)
        self.assertNotIn("<unsafe>",html)
        self.assertIn("/zones?module=J05",html)
        self.assertNotIn("data-galaxy-ring",galaxy_html(java,None))
        with self.assertRaises(ValueError):details(p,"BAD")
    def test_current_metrics_match_existing_zones(self):
        rows=[row(1,answered=True,first=True,latest=False,due=True),row(2)]
        r=progression({"rows":rows},[])
        self.assertEqual({k:r["total"][k] for k in metrics(rows)},metrics(rows))

if __name__=="__main__":unittest.main()
