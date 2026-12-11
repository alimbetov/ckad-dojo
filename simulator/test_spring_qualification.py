"""Admission controls, not a substitute for independent review."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from catalog import spring_seed
from spring_exam_form import generate_form
from spring_qualification import CHECKS, DRAFT, STRICT, blueprint, digest, revision_digest

ROOT = Path(__file__).resolve().parents[1] / "tracks" / "spring-professional"

class SpringQualificationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank = spring_seed()
        cls.routing = json.loads((ROOT / "r2-objective-map.json").read_text(encoding="utf-8"))

    def test_all_600_bindings_and_default_draft(self):
        form = generate_form(self.bank, self.routing, 31)
        self.assertEqual(len(self.routing["revision_bindings"]), 600)
        self.assertEqual(form["mode"], DRAFT)
        self.assertEqual(form["status"], "DRAFT_NOT_READINESS")
        self.assertIsNone(form["qualification_digest"])

    def test_same_topic_edits_invalidate_binding(self):
        for field in ("prompt", "options", "correct", "explanation", "reference", "difficulty"):
            with self.subTest(field=field):
                bank = deepcopy(self.bank)
                bank[0][field] = None
                with self.assertRaisesRegex(ValueError, "Stale revision binding"):
                    generate_form(bank, self.routing, 31)

    def test_route_and_blueprint_changes_invalidate_binding(self):
        for change in ("route", "source"):
            with self.subTest(change=change):
                routing = deepcopy(self.routing)
                if change == "route":
                    routing["items"][0]["secondary"] = ["1.1"]
                else:
                    routing["source"]["checked"] = "changed"
                with self.assertRaisesRegex(ValueError, "Stale revision binding"):
                    generate_form(self.bank, routing, 31)

    def test_real_ledger_blocks_strict_mode(self):
        evidence = json.loads((ROOT / "r2-qualification.json").read_text(encoding="utf-8"))
        self.assertEqual(evidence["items"], [])
        with self.assertRaisesRegex(ValueError, "Official blueprint"):
            generate_form(self.bank, self.routing, 31, mode=STRICT, evidence=evidence)
        with self.assertRaisesRegex(ValueError, "requires review evidence"):
            generate_form(self.bank, self.routing, 31, mode=STRICT)
        with self.assertRaisesRegex(ValueError, "Draft mode"):
            generate_form(self.bank, self.routing, 31, evidence=evidence)

    def synthetic_review(self):
        # Test-only records. They are not evidence for the real question bank.
        routing = deepcopy(self.routing)
        routing["source"]["guide_access"] = "VERIFIED"
        routing["source"]["guide_sha256"] = "a" * 64
        bank = {q["id"]: q for q in self.bank}
        records = []
        for row in routing["items"]:
            qid = row["id"]
            rev = revision_digest(bank[qid], row, routing)
            routing["revision_bindings"][qid] = rev
            if row["primary"] is not None:
                records.append({"id": qid, "revision": rev,
                                "status": "INDEPENDENTLY_QUALIFIED",
                                "author": "test-author", "reviewer": "test-reviewer",
                                "reference": "synthetic test record",
                                "checks": dict.fromkeys(CHECKS, "PASS")})
        return routing, {"schema": 1, "exam": routing["exam"], "items": records,
                         "blueprint": {"status": "VERIFIED", "digest": digest(blueprint(routing)),
                                       "reviewer": "test-reviewer", "reference": "test guide"}}

    def test_strict_admission_and_no_draft_fallback(self):
        routing, evidence = self.synthetic_review()
        form = generate_form(self.bank, routing, 31, mode=STRICT, evidence=evidence)
        self.assertEqual(form["status"], "QUALIFIED_INTERNAL_FORM")
        self.assertEqual(form["qualification_digest"], digest(evidence))
        self.assertEqual(len(form["items"]), 60)
        for reason in ("stale", "same_reviewer", "failed_check", "missing_check"):
            with self.subTest(reason=reason):
                invalid = deepcopy(evidence)
                for record in invalid["items"]:
                    if reason == "stale":
                        record["revision"] = "0" * 64
                    elif reason == "same_reviewer":
                        record["reviewer"] = " TEST-AUTHOR "
                    elif reason == "failed_check":
                        record["checks"]["distractors"] = "FAIL"
                    else:
                        del record["checks"]["distractors"]
                with self.assertRaisesRegex(ValueError, "Insufficient"):
                    generate_form(self.bank, routing, 31, mode=STRICT, evidence=invalid)
        evidence["items"].append(deepcopy(evidence["items"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate review ID"):
            generate_form(self.bank, routing, 31, mode=STRICT, evidence=evidence)
