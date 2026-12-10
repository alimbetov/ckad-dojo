import unittest
from catalog import spring_seed
from spring_library import SpringLibrary

class SpringProvenanceTests(unittest.TestCase):
    def test_adapted_card_provenance(self):
        lib=SpringLibrary()
        adapted=[q for q in spring_seed() if "source" in q]
        self.assertEqual(len(adapted),28)
        for q in adapted:
            s=q["source"]
            self.assertIn(s["card_id"],lib.cards)
            self.assertEqual(s["commit"],lib.manifest["commit"])
            self.assertEqual(s["repository"],lib.manifest["repository"])
            for lang in ("en","ru"):
                for field in ("reasoning","example"):
                    self.assertTrue(q["explanation"][lang][field].strip())
