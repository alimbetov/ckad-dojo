"""Provisional Spring objective map structure; not semantic acceptance."""
import json
import unittest
from pathlib import Path
from collections import Counter
from catalog import spring_seed

class SpringObjectiveRoutingTests(unittest.TestCase):
    def test_exact_id_and_topic_parity(self):
        path=Path(__file__).resolve().parents[1]/"tracks"/"spring-professional"/"r2-objective-map.json"
        data=json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(data["status"],"PROVISIONAL_AUTHOR_ROUTING")
        seed={q["id"]:q for q in spring_seed()}
        rows=data["items"]
        self.assertEqual(len(rows),600)
        self.assertEqual(Counter(r["id"] for r in rows),Counter(seed.keys()))
        leaves=set(data["leaf_ids"])
        for row in rows:
            with self.subTest(id=row["id"]):
                q=seed[row["id"]]
                self.assertEqual(row["topic"],q["topic"])
                self.assertEqual(row["module"],q["module"])
                self.assertTrue(set(row["secondary"])<=leaves)
                self.assertNotIn(row["primary"],row["secondary"])
                if row["primary"] is None:
                    self.assertEqual(row["status"],"SUPPLEMENTAL_CANDIDATE")
                    self.assertEqual(row["secondary"],[])
                else:
                    self.assertIn(row["primary"],leaves)
                    self.assertEqual(row["status"],"PROVISIONAL_AUTHOR_ROUTED")
        self.assertEqual({r["primary"] for r in rows if r["primary"]},leaves)
