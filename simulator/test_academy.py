import tempfile
import unittest
from academy import Academy, expert_html

class AcademyTests(unittest.TestCase):
    def test_switch_and_isolation(self):
        with tempfile.TemporaryDirectory() as root:
            a=Academy(root)
            try:
                guest=a.new()
                with self.assertRaises(ValueError):a.select(a.cookie(guest),{"csrf":["bad"]})
                one=a.select(a.cookie(guest),{"csrf":[guest.csrf],"profile":["avenger-01"],"track":["ocp-java25"]})
                self.assertIsNone(a.session(a.cookie(guest)))
                aid=one.store.start(0,[{"id":"demo","prompt":"Demo question","options":{"A":"Yes","B":"No"},"correct":["A"]}])
                two=a.select(a.cookie(one),{"csrf":[one.csrf],"profile":["avenger-02"],"track":["ocp-java25"]})
                self.assertIsNone(a.session(a.cookie(one)))
                with self.assertRaises(KeyError):two.store.get(aid)
                draft=a.select(a.cookie(two),{"csrf":[two.csrf],"profile":["avenger-02"],"track":["spring-professional"]})
                self.assertIsNotNone(draft.store)
                self.assertEqual(len(a.seed),600)
            finally:a.close()
    def test_no_expert_fallback(self):
        self.assertEqual(expert_html({},str),"")
