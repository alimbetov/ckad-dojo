import unittest
from spring_library import SpringLibrary, paragraph

class SpringLibraryTests(unittest.TestCase):
    def test_all_cards_and_routes(self):
        lib=SpringLibrary()
        self.assertEqual(len(lib.cards),413)
        self.assertEqual(len(lib.batches),15)
        self.assertIn("CORE-B01",lib.render("/spring/library"))
        self.assertIn("CORE-B01-C001",lib.render("/spring/library/batch/CORE-B01"))
        for key in lib.cards:
            page=lib.render("/spring/library/card/"+key)
            self.assertIn("Recall answer",page)
            self.assertIn("Pinned source",page)
        self.assertEqual(len(lib.assets["groups"]["labs"]),80)
        self.assertEqual(sum(a["path"].endswith("/README.md") for a in lib.assets["groups"]["labs"]),14)
        self.assertGreaterEqual(len(lib.labs),3)
        self.assertIn("pom.xml",lib.render("/spring/library/lab/AOP-B01"))
        with self.assertRaises(KeyError):lib.render("/spring/library/card/unknown")
        with self.assertRaises(KeyError):lib.render("/spring/library/batch/../")
    def test_escape(self):
        self.assertNotIn("<script>",paragraph("<script>alert(1)</script>"))
