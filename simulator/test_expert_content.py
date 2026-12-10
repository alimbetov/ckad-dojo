import unittest
from bank import load_bank
class ExpertContentTests(unittest.TestCase):
    def test_j01_complete_expert_inventory(self):
        items,_=load_bank()
        j01=[q for q in items if q["module"]=="J01"]
        self.assertEqual(len(j01),80)
        self.assertEqual({q["id"] for q in j01 if "expert" in q},{f"OCP25-J01-{i:03}" for i in range(1,81)})
    def test_j02_complete_expert_inventory(self):
        items,_=load_bank()
        j02=[q for q in items if q["module"]=="J02"]
        self.assertEqual(len(j02),80)
        self.assertEqual({q["id"] for q in j02 if "expert" in q},{f"OCP25-J02-{i:03}" for i in range(1,81)})
    def test_j03_expert_prefix(self):
        items,_=load_bank()
        self.assertTrue({f"OCP25-J03-{i:03}" for i in range(1,39)}<={q["id"] for q in items if "expert" in q})
