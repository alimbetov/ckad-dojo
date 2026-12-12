import unittest
from mastery_zones import java_evidence,spring_evidence,metrics,zone,zone_detail,trend,evidence_threshold,evidence,coverage_band,cell

def q(i):
    return dict(id=f"Q{i}",module="J05",topic="Generics",level="L4",prompt=f"prompt {i}",options={"A":"one","B":"two"},correct=["A"])

def attempt(qs,answers,finished=100,form=0):
    return dict(id=str(finished),form=form,questions=qs,answers=answers,confidence={},started=1,finished=finished)

class ZoneTests(unittest.TestCase):
    def test_threshold_and_current_revision(self):
        qs=[q(i) for i in range(100)]
        a=attempt(qs[:10],{str(i):["A"] for i in range(10)})
        r=java_evidence(qs,[a],100)
        m=metrics(r["rows"])
        self.assertEqual((m["answered"],m["latest"],zone(m)[0]),(10,10,"none"))
        b=attempt(qs[10:20],{str(i):["A"] for i in range(10)},200)
        r=java_evidence(qs,[a,b],200)
        self.assertEqual(zone(metrics(r["rows"]))[0],"green")
        wrong=attempt(qs[:10],{str(i):["B"] for i in range(10)},300)
        r=java_evidence(qs,[a,b,wrong],300)
        m=metrics(r["rows"])
        self.assertEqual((m["first"],m["latest"],m["answered"],zone(m)[0]),(20,10,20,"orange"))
        updated=[{**qs[0],"prompt":"changed"},*qs[1:]]
        r=java_evidence(updated,[a,b,wrong],300)
        self.assertEqual(metrics(r["rows"])["answered"],19)
        html=zone_detail(r,"J05","token","/zones")
        self.assertIn("Topic heatmap",html);self.assertIn('name="modules" value="J05"',html)
        self.assertNotIn("prompt 1",html)
    def test_blank_active_transfer_and_trend(self):
        qs=[q(i) for i in range(2)]
        variant={**q(3),"id":"T1"}
        a=attempt(qs,{"0":["A"]})
        b=attempt(qs,{"1":["A"]},None)
        t=attempt([variant],{"0":["A"]},200,30)
        r=java_evidence(qs,[a,b,t],200,{"T1":{"variant":variant}})
        m=metrics(r["rows"])
        self.assertEqual((m["answered"],m["finalized"],m["latest"]),(1,2,1))
        self.assertEqual(metrics(r["transfer"]["J05"])["first"],1)
        self.assertIn("50%",trend(r["rows"]))
        self.assertIn("Мало данных",zone_detail(r,"J05","token","/zones"))
    def test_spring_has_no_invented_retention(self):
        s=dict(id="S1",module="S04",prompt={"en":"Q","ru":"Q"},options={"en":["A","B"],"ru":["A","B"]},correct=[0])
        r=spring_evidence([s],[dict(finished=1,questions=[s],answers={"0":0})])
        self.assertEqual(metrics(r["rows"])["latest"],1)
        self.assertEqual(zone(metrics(r["rows"]))[0],"green")
        self.assertEqual(evidence(metrics(r["rows"]))[0],"small")
        self.assertIn("нет данных",zone_detail(r,"S04","token","/spring/zones",True))

    def test_adaptive_threshold_and_independent_coverage(self):
        for total,threshold in ((0,0),(1,1),(2,2),(3,3),(9,3),(10,3),(15,3),(16,4),(70,14),(100,20),(110,22)):
            self.assertEqual(evidence_threshold(total),threshold)
        for correct,expected in ((0,"red"),(39,"red"),(40,"orange"),(59,"orange"),(60,"yellow"),(79,"yellow"),(80,"lime"),(89,"lime"),(90,"green"),(100,"green")):
            m=dict(total=100,answered=100,finalized=100,latest=correct)
            self.assertEqual(zone(m)[0],expected)
            self.assertEqual(coverage_band(m),"full")
        for n,expected in ((0,"none"),(1,"low"),(49,"low"),(50,"mid"),(79,"mid"),(80,"high"),(99,"high"),(100,"full")):
            self.assertEqual(coverage_band(dict(total=100,answered=n)),expected)
        partial=dict(total=100,answered=20,finalized=20,latest=20)
        self.assertEqual((zone(partial)[0],coverage_band(partial),evidence(partial)[0]),("green","low","preliminary"))
        self.assertIn("Нет заданий",cell([]))
        self.assertIn("Нет данных",cell([dict(answered=False,first=None,latest=None)]))

    def test_real_inventory_all_groups_can_color(self):
        from collections import defaultdict
        from bank import load_bank
        from catalog import spring_seed
        items,_=load_bank()
        groups=defaultdict(list)
        for q in items:groups[(q["module"],q["topic"],q["level"])].append(q)
        self.assertEqual(len(groups),283)
        self.assertEqual(sum(len(g) for g in groups.values()),1000)
        for key,group in groups.items():
            with self.subTest(group=key):
                n=len(group)
                blank=metrics([dict(answered=False,first=None,latest=None)]*n)
                self.assertEqual(zone(blank)[0],"none")
                for ok,color in ((True,"green"),(False,"red")):
                    full=metrics([dict(answered=True,first=ok,latest=ok)]*n)
                    self.assertEqual(zone(full)[0],color)
                    self.assertEqual(coverage_band(full),"full")
        modules=defaultdict(list)
        for q in spring_seed():modules[q["module"]].append(q)
        self.assertEqual(len(modules),6)
        for module,group in modules.items():
            with self.subTest(module=module):
                a=dict(finished=1,questions=group,answers={str(i):q["correct"][0] if len(q["correct"])==1 else list(q["correct"]) for i,q in enumerate(group)})
                m=metrics(spring_evidence(group,[a])["rows"])
                self.assertEqual((zone(m)[0],coverage_band(m)),("green","full"))
                if len(group)<10:self.assertEqual(evidence(m)[0],"small")
