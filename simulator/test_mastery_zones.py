import unittest
from mastery_zones import java_evidence,spring_evidence,metrics,zone,zone_detail,trend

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
        self.assertEqual(zone(metrics(r["rows"]))[0],"none")
        self.assertIn("нет данных",zone_detail(r,"S04","token","/spring/zones",True))
