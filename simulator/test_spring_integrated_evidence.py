import unittest
from copy import deepcopy
import json
from bank import ROOT
from catalog import spring_seed
from spring_exam_form import generate_form
from spring_timed_exam import _adapt, SPRING_FORM, POLICY
from spring_timed_evidence import timed_evidence, combined_coverage

class SpringIntegratedEvidenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank=spring_seed()
        cls.routing=json.loads((ROOT/"tracks/spring-professional/r2-objective-map.json").read_text(encoding="utf-8"))
        cls.form=generate_form(cls.bank,cls.routing,42)
    def attempt(self):
        rows=_adapt(self.form)
        return {"id":"attempt","form":SPRING_FORM,"generation":{"policy":POLICY,"mode":"DRAFT_PRACTICE"},"started":1,"finished":2,"questions":rows,"answers":{"0":rows[0]["correct"]}}
    def test_current_snapshot_and_no_double_count(self):
        a=self.attempt()
        report=timed_evidence(self.bank,[a])
        row=next(r for r in report["rows"] if r["id"]==a["questions"][0]["id"])
        self.assertTrue(row["latest"])
        self.assertEqual(report["excluded_events"],0)
        self.assertEqual(sum(r["first"] is not None for r in report["rows"]),60)
        self.assertEqual(combined_coverage(report,report)["answered"],1)
        self.assertEqual(combined_coverage(report,report)["overlap"],1)
    def test_active_stale_and_permutation_drift(self):
        a=self.attempt()
        self.assertEqual(timed_evidence(self.bank,[{**a,"finished":None}])["completed_attempts"],0)
        changed=deepcopy(self.bank)
        q=next(q for q in changed if q["id"]==a["questions"][0]["id"])
        q["explanation"]["en"]["rule"]+=" changed"
        self.assertEqual(timed_evidence(changed,[a])["excluded_events"],1)
        a["questions"][0]["permutation"]=[0,0,1,2]
        self.assertEqual(timed_evidence(self.bank,[a])["excluded_events"],1)
