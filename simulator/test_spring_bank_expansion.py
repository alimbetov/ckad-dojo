import unittest
from collections import Counter
from catalog import spring_seed

class SpringBankExpansionTests(unittest.TestCase):
    def test_exact_inventory_and_explanation_contract(self):
        seed=spring_seed()
        self.assertEqual(Counter(q["module"] for q in seed),{"S01":160,"S02":100,"S03":80,"S04":60,"S05":80,"S06":120})
        self.assertEqual(len({q["id"] for q in seed}),len(seed))
        self.assertEqual(len({q["prompt"]["en"] for q in seed}),len(seed))
        self.assertEqual({q["id"] for q in seed if len(q["correct"])>1},{"SPR-S01-040","SPR-S01-042","SPR-S01-044","SPR-S01-045","SPR-S01-046","SPR-S01-049","SPR-S01-051","SPR-S01-056","SPR-S01-057","SPR-S01-058","SPR-S01-059","SPR-S01-060","SPR-S01-061","SPR-S01-062","SPR-S01-063","SPR-S01-064","SPR-S01-065","SPR-S01-066","SPR-S01-067","SPR-S01-068","SPR-S01-069","SPR-S01-070","SPR-S01-071","SPR-S01-072","SPR-S01-073","SPR-S01-074","SPR-S01-075","SPR-S01-076","SPR-S01-077","SPR-S01-078","SPR-S01-158","SPR-S01-159","SPR-S02-040","SPR-S02-044","SPR-S02-046","SPR-S02-047","SPR-S02-052","SPR-S02-053","SPR-S02-056","SPR-S02-057","SPR-S02-058","SPR-S02-059","SPR-S02-060","SPR-S02-061","SPR-S02-063","SPR-S02-064","SPR-S02-065","SPR-S02-066","SPR-S02-067","SPR-S02-068","SPR-S02-069","SPR-S02-100","SPR-S03-040","SPR-S03-044","SPR-S03-048","SPR-S03-049","SPR-S03-052","SPR-S03-055","SPR-S03-056","SPR-S03-057","SPR-S03-058","SPR-S03-059","SPR-S03-060","SPR-S03-061","SPR-S03-062","SPR-S03-063","SPR-S03-064","SPR-S03-065","SPR-S04-041","SPR-S04-044","SPR-S04-045","SPR-S04-047","SPR-S04-048","SPR-S04-052","SPR-S04-053","SPR-S04-054","SPR-S04-056","SPR-S04-057","SPR-S04-058","SPR-S04-059","SPR-S05-042","SPR-S05-044","SPR-S05-046","SPR-S05-049","SPR-S05-051","SPR-S05-053","SPR-S05-056","SPR-S05-057","SPR-S05-058","SPR-S05-059","SPR-S05-060","SPR-S05-061","SPR-S05-062","SPR-S05-063","SPR-S05-064","SPR-S05-065","SPR-S06-041","SPR-S06-044","SPR-S06-046","SPR-S06-048","SPR-S06-052","SPR-S06-055","SPR-S06-056","SPR-S06-057","SPR-S06-058","SPR-S06-059","SPR-S06-060","SPR-S06-061","SPR-S06-062","SPR-S06-063","SPR-S06-064","SPR-S06-065","SPR-S06-066","SPR-S06-067","SPR-S06-068","SPR-S06-069","SPR-S06-070","SPR-S06-071","SPR-S06-072","SPR-S06-073"})
        for q in seed:
            with self.subTest(q=q["id"]):
                self.assertEqual(q["status"],"DRAFT")
                self.assertIn(q["difficulty"],("L1","L2","L3","L4","L5"))
                self.assertIn(len(q["correct"]),(1,2))
                self.assertTrue(q["reference"].startswith("https://"))
                for lang in ("en","ru"):
                    self.assertEqual(len(set(q["options"][lang])),len(q["options"][lang]))
                    self.assertEqual(len(q["explanation"][lang]["options"]),len(q["options"][lang]))
