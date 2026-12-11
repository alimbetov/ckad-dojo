import unittest
from certification_dashboard import dashboard_html,galaxy_html
from mastery_zones import NAMES

def report(spring=False):
    rows=[{"id":m+"-001","module":m,"answered":False,"first":None,"latest":None}
          for m in NAMES if m.startswith("S" if spring else "J")]
    return {"rows":rows,"spring":spring,"transfer":{}}

class CertificationDashboardTests(unittest.TestCase):
    def test_unknown_accuracy_is_not_zero_or_mastery(self):
        html=dashboard_html(report(),report(True),{"due":0,"scheduled":0,"mastered":0})
        self.assertIn('data-track="java"',html)
        self.assertIn('data-track="spring"',html)
        self.assertIn('0/12',html)
        self.assertIn('0/6',html)
        self.assertIn('Latest accuracy</span><strong>—',html)
        self.assertIn('Untimed practice evidence only',html)

    def test_track_visibility_and_membership_links(self):
        html=galaxy_html(report(),report(True))
        self.assertEqual(html.count('class="node"'),18)
        self.assertIn('/zones?module=J05',html)
        self.assertIn('/spring/zones/S02',html)
        self.assertEqual(html.count('class="edge"'),18)
        self.assertNotIn('/spring/zones/',galaxy_html(report(),None))
        self.assertNotIn('/spring/exam',dashboard_html(report(),None,{"due":0,"scheduled":0,"mastered":0}))

    def test_dashboard_hides_planned_catalog_section(self):
        html=dashboard_html(report(),report(True),{"due":0,"scheduled":0,"mastered":0})
        self.assertNotIn("<h2>Certification catalog</h2>",html)
        self.assertNotIn("Oracle SQL / PL/SQL",html)
        self.assertNotIn("CKAD / CKA",html)
        self.assertIn('data-track="java"',html)
        self.assertIn('data-track="spring"',html)
