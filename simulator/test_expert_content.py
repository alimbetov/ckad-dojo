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
    def test_j03_complete_expert_inventory(self):
        items,_=load_bank()
        j03=[q for q in items if q["module"]=="J03"]
        self.assertEqual(len(j03),90)
        self.assertEqual({q["id"] for q in j03 if "expert" in q},{f"OCP25-J03-{i:03}" for i in range(1,91)})
    def test_j04_complete_expert_inventory(self):
        items,_=load_bank()
        j04=[q for q in items if q["module"]=="J04"]
        self.assertEqual(len(j04),90)
        self.assertEqual({q["id"] for q in j04 if "expert" in q},{f"OCP25-J04-{i:03}" for i in range(1,91)})
    def test_j05_complete_expert_inventory(self):
        items,_=load_bank()
        j05=[q for q in items if q["module"]=="J05"]
        self.assertEqual(len(j05),100)
        self.assertEqual({q["id"] for q in j05 if "expert" in q},{f"OCP25-J05-{i:03}" for i in range(1,101)})
    def test_j06_first_expert_batch(self):
        items,_=load_bank()
        j06=[q for q in items if q["module"]=="J06"]
        self.assertEqual(len(j06),110)
        expected={f"OCP25-J06-{i:03}" for i in (36,60,61,63,64,65,68,69,71,102,104,109)}
        self.assertTrue(expected.issubset({q["id"] for q in j06 if "expert" in q}))
