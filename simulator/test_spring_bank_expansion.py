import unittest
from collections import Counter
from catalog import spring_seed

class SpringBankExpansionTests(unittest.TestCase):
    def test_exact_inventory_and_explanation_contract(self):
        seed=spring_seed()
        self.assertEqual(Counter(q["module"] for q in seed),{"S01":160,"S02":100,"S03":80,"S04":60,"S05":80,"S06":120})
        self.assertEqual(len({q["id"] for q in seed}),len(seed))
        self.assertEqual(len({q["prompt"]["en"] for q in seed}),len(seed))
        self.assertEqual({q["id"] for q in seed if len(q["correct"])>1},{"SPR-S01-040","SPR-S01-042","SPR-S01-044","SPR-S01-045","SPR-S01-046","SPR-S01-049","SPR-S01-051","SPR-S01-158","SPR-S01-159","SPR-S02-040","SPR-S02-044","SPR-S02-046","SPR-S02-047","SPR-S02-052","SPR-S02-053","SPR-S02-100","SPR-S03-040","SPR-S03-044","SPR-S03-048","SPR-S03-049","SPR-S03-052","SPR-S03-055","SPR-S04-041","SPR-S04-044","SPR-S04-045","SPR-S04-047","SPR-S04-048","SPR-S04-052","SPR-S05-042","SPR-S05-044","SPR-S05-046","SPR-S05-049","SPR-S05-051","SPR-S05-053","SPR-S06-041","SPR-S06-044","SPR-S06-046","SPR-S06-048","SPR-S06-052","SPR-S06-055"})
        for q in seed:
            with self.subTest(q=q["id"]):
                self.assertEqual(q["status"],"DRAFT")
                self.assertIn(q["difficulty"],("L1","L2","L3","L4","L5"))
                self.assertIn(len(q["correct"]),(1,2))
                self.assertTrue(q["reference"].startswith("https://"))
                for lang in ("en","ru"):
                    self.assertEqual(len(set(q["options"][lang])),len(q["options"][lang]))
                    self.assertEqual(len(q["explanation"][lang]["options"]),len(q["options"][lang]))
