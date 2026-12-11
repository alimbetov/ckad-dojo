import unittest
from certification_analytics import scheduled_buckets,radar_html,memory_html,error_html,readiness_html,timed_html
from learning import DAY,revision

class CertificationAnalyticsTests(unittest.TestCase):
    def test_disjoint_deadline_windows(self):
        now=1000
        ds=[None,now,now-1,now+DAY,now+DAY+1,now+3*DAY,now+7*DAY,now+14*DAY,now+30*DAY,now+31*DAY]
        result=scheduled_buckets([{"due":x} for x in ds],now)
        self.assertEqual(result,{"none":1,"due":2,"1":1,"3":2,"7":1,"14":1,"30":1,"later":1})
        self.assertEqual(sum(result.values()),len(ds))
    def test_unknown_radar_no_zero_polygon(self):
        report={"rows":[{"id":"X","module":"J01","answered":False,"first":None,"latest":None}]}
        html=radar_html(report)
        self.assertIn('class="unknown"',html)
        self.assertNotIn('fill-opacity=".15"',html)
        self.assertIn("<td>—</td>",html)
    def test_errors_and_readiness_separation(self):
        q={"id":"A","prompt":"P","options":{"A":"X"},"correct":["A"]}
        old={"qid":"A","revision":"old","category":"RULE","finished":1,"attempt":"old"}
        row={**old,"revision":revision(q),"attempt":"new"}
        html=error_html([q],[old,row,row])
        self.assertIn('Error events</span><strong>2',html)
        self.assertIn('Repeated IDs</span><strong>1',html)
        self.assertIn('Older revision events</span><strong>1',html)
        self.assertIn("NO-GO",readiness_html(True))
        self.assertNotIn("0/120",readiness_html(False))
        self.assertIn("No completed timed exams",timed_html([]))
