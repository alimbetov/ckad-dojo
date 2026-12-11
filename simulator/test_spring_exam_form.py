"""Author qualification for provisional Spring forms; no official exam claim."""
from collections import Counter
from copy import deepcopy
import json
from pathlib import Path
import unittest

from catalog import spring_seed
from spring_exam_form import generate_form, SECTION_QUOTAS, MULTI_QUOTAS, digest

class SpringExamFormTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank = spring_seed()
        cls.by_id = {q["id"]: q for q in cls.bank}
        path = Path(__file__).resolve().parents[1]/"tracks"/"spring-professional"/"r2-objective-map.json"
        cls.routing = json.loads(path.read_text(encoding="utf-8"))
        cls.routes = {r["id"]: r for r in cls.routing["items"]}

    def test_quota_and_no_supplemental_for_20_seeds(self):
        for seed in range(20):
            form = generate_form(self.bank, self.routing, seed)
            items = form["items"]
            self.assertEqual(form["status"], "DRAFT_NOT_READINESS")
            self.assertEqual(form["duration_seconds"], 7800)
            self.assertEqual(len(items), 60)
            self.assertEqual(len({r["question"]["id"] for r in items}), 60)
            self.assertEqual(Counter(r["objective"].split(".")[0] for r in items), SECTION_QUOTAS)
            self.assertEqual(Counter(r["objective"].split(".")[0] for r in items if len(r["question"]["correct"]) == 2), MULTI_QUOTAS)
            self.assertTrue(all(self.routes[r["question"]["id"]]["primary"] == r["objective"] for r in items))
            for r in items:
                old = self.by_id[r["question"]["id"]]
                new = r["question"]
                p = r["permutation"]
                self.assertEqual(sorted(p), list(range(4)))
                self.assertEqual({p[i] for i in new["correct"]}, set(old["correct"]))
                self.assertEqual(r["source_digest"], digest(old))
                for lang in ("en", "ru"):
                    self.assertEqual(new["options"][lang], [old["options"][lang][i] for i in p])
                    self.assertEqual(new["explanation"][lang]["options"], [old["explanation"][lang]["options"][i] for i in p])

    def test_reproducibility_no_mutation_and_exclusion(self):
        before = digest(self.bank)
        first = generate_form(self.bank, self.routing, 73)
        self.assertEqual(first, generate_form(self.bank, self.routing, 73))
        ids = {r["question"]["id"] for r in first["items"]}
        second = generate_form(self.bank, self.routing, 74, ids)
        self.assertFalse(ids & {r["question"]["id"] for r in second["items"]})
        self.assertEqual(digest(self.bank), before)
        self.assertNotEqual(first, generate_form(self.bank, self.routing, 75))

    def test_fail_closed(self):
        with self.assertRaisesRegex(ValueError, "Insufficient"):
            generate_form(self.bank, self.routing, 1, self.by_id)
        with self.assertRaisesRegex(ValueError, "Unknown excluded"):
            generate_form(self.bank, self.routing, 1, ["NOT-A-QUESTION"])
        with self.assertRaisesRegex(ValueError, "inventory"):
            generate_form(self.bank[:-1], self.routing, 1)
        stale = deepcopy(self.routing)
        stale["items"][0]["topic"] = "STALE"
        with self.assertRaisesRegex(ValueError, "Stale"):
            generate_form(self.bank, stale, 1)
        with self.assertRaisesRegex(ValueError, "Integer seed"):
            generate_form(self.bank, self.routing, True)
