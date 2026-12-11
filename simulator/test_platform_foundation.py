import tempfile
import unittest
from pathlib import Path
from catalog import spring_seed, track_for
from profile_store import profiles, database_path, open_ocp_store
from expert_explanation import validate_expert

class PlatformFoundationTests(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(track_for("ocp-java25").exam,"1Z0-831")
        self.assertEqual(track_for("spring-professional").state,"DRAFT")
        self.assertEqual(len(spring_seed()),119)
        with self.assertRaises(KeyError):track_for("../escape")

    def test_profile_storage(self):
        self.assertEqual(len(profiles()),20)
        with tempfile.TemporaryDirectory() as root:
            a=open_ocp_store(root,"avenger-01")
            b=open_ocp_store(root,"avenger-02")
            try:
                aid=a.start(0,[{"id":"test","prompt":"Test question","options":{"A":"Yes","B":"No"},"correct":["A"]}])
                self.assertEqual(a.get(aid)["id"],aid)
                with self.assertRaises(KeyError):b.get(aid)
                self.assertNotEqual(database_path(root,"avenger-01","ocp-java25"),database_path(root,"avenger-01","spring-professional"))
                with self.assertRaises(KeyError):database_path(root,"../outside","ocp-java25")
            finally:
                a.close()
                b.close()
            reopened=open_ocp_store(root,"avenger-01")
            try:self.assertEqual(reopened.get(aid)["id"],aid)
            finally:reopened.close()

    def test_expert_contract(self):
        e=dict(theory="theory",rule="rule",reasoning="reason",distractors={"A":"reason A","B":"reason B"},example="example",transfer={"question":"question","answer":"answer"},reference="reference")
        self.assertTrue(validate_expert({"en":e,"ru":e},["A","B"]))
        with self.assertRaises(ValueError):validate_expert({"en":e,"ru":e},["A","B","C"])
