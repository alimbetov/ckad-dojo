"""R7-FINAL-RQ: fail closed if a canonical question lacks an Expert+ lesson."""
import unittest
from collections import Counter

from bank import TARGETS, load_bank
from expert_explanation import validate_expert


class ExpertInventoryClosureTest(unittest.TestCase):
    def test_all_canonical_ids_have_bilingual_expert_transfer(self):
        items, _ = load_bank()
        expected = {
            f"OCP25-J{module:02d}-{n:03d}"
            for module, count in enumerate(TARGETS, 1)
            for n in range(1, count + 1)
        }
        self.assertEqual(len(items), 1000)
        self.assertEqual({q["id"] for q in items}, expected)
        missing = [q["id"] for q in items if "expert" not in q]
        self.assertEqual(missing, [], f"Missing Expert+ entries: {missing}")
        for question in items:
            with self.subTest(question=question["id"]):
                self.assertTrue(validate_expert(question["expert"], question["options"]))
        self.assertEqual(
            Counter(q["module"] for q in items if "expert" in q),
            Counter({f"J{i:02d}": n for i, n in enumerate(TARGETS, 1)}),
        )
        # The inventory gate qualifies editorial structure, not semantic correctness
        # or JDK execution of transfer variants.
        print("R7-FINAL-RQ Expert+ structural inventory: 1000/1000, 12/12 modules")


if __name__ == "__main__":
    unittest.main()
