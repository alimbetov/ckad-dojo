import unittest
from bank import load_bank
class ExpertContentTests(unittest.TestCase):
    def test_j01_contiguous_expert_inventory(self):
        items,_=load_bank()
        enhanced={q["id"] for q in items if "expert" in q}
        self.assertTrue({f"OCP25-J01-{i:03}" for i in range(1,43)}<=enhanced)
