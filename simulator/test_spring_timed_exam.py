"""Exact-set, persistence, deadline, and DTO boundaries on the actual bank."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from catalog import spring_seed
from engine import StaleAttempt, Store
from spring_timed_exam import SpringTimedExam

ROOT = Path(__file__).resolve().parents[1] / "tracks" / "spring-professional"

class SpringTimedExamTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bank = spring_seed()
        cls.routing = json.loads((ROOT / "r2-objective-map.json").read_text(encoding="utf-8"))

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "spring-timed.db"
        self.now = 1000
        self.exam = SpringTimedExam(self.path, lambda: self.now)
        self.aid = self.exam.start(self.bank, self.routing, 42)

    def tearDown(self):
        self.exam.close()
        self.tmp.cleanup()

    def test_active_dto_resume_and_revision_fence(self):
        state = self.exam.state(self.aid)
        self.assertEqual(state["remaining_seconds"], 7800)
        self.assertEqual(state["total"], 60)
        self.assertEqual(state["deadline"], 8800)
        self.assertEqual(set(state["question"]), {"prompt", "options", "select_count"})
        def fields(value):
            if isinstance(value, dict):
                return set(value) | set().union(*(fields(v) for v in value.values()))
            if isinstance(value, list):
                return set().union(*(fields(v) for v in value))
            return set()
        self.assertFalse(fields(state) & {"correct", "explanation", "source_digest", "permutation", "seed", "spring_question"})
        with self.assertRaises(ValueError):
            self.exam.result(self.aid)
        self.assertTrue(self.exam.save(self.aid, 0, ["A"], expected_revision=0, flag=True, position=1))
        with self.assertRaises(StaleAttempt):
            self.exam.save(self.aid, 0, [], expected_revision=0)
        self.exam.close()
        self.now += 100
        self.exam = SpringTimedExam(self.path, lambda: self.now)
        self.assertEqual(self.exam.start(self.bank, self.routing, 99), self.aid)
        state = self.exam.state(self.aid)
        self.assertEqual((state["remaining_seconds"], state["position"]), (7700, 1))
        self.assertTrue(state["review"]["rows"][0]["flagged"])
        self.assertTrue(self.exam.navigate(self.aid, 0, expected_revision=state["revision"]))
        self.assertEqual(self.exam.state(self.aid)["selected"], ["A"])

    def test_deadline_and_idempotent_finish(self):
        self.now = 8800
        self.assertFalse(self.exam.save(self.aid, 0, ["A"], expected_revision=0))
        state = self.exam.state(self.aid)
        self.assertEqual(state["status"], "FINISHED")
        result = self.exam.result(self.aid)
        self.assertEqual((result["correct"], result["total"], result["elapsed"]), (0, 60, 7800))
        self.assertEqual(result["completion"], "TIME_EXPIRED")
        self.assertEqual(result, self.exam.finish(self.aid, expected_revision=0))
        self.assertNotEqual(self.aid, self.exam.start(self.bank, self.routing, 42))

    def test_exact_set_and_no_oracle_threshold(self):
        # Test-only use of the private snapshot to verify scoring.
        private = self.exam._get(self.aid)
        multi = next(i for i,q in enumerate(private["questions"]) if len(q["correct"]) == 2)
        q = private["questions"][multi]
        with self.assertRaises(ValueError):
            self.exam.save(self.aid, multi, ["A","B","C"], expected_revision=0)
        self.assertTrue(self.exam.save(self.aid, multi, q["correct"][:1], expected_revision=0, position=multi))
        state = self.exam.state(self.aid)
        self.assertEqual(state["review"]["partial"], 1)
        self.assertTrue(self.exam.save(self.aid, multi, list(reversed(q["correct"])), expected_revision=state["revision"]))
        with self.assertRaises(StaleAttempt):
            self.exam.finish(self.aid, expected_revision=0)
        revision = self.exam.state(self.aid)["revision"]
        result = self.exam.finish(self.aid, expected_revision=revision)
        self.assertEqual(result["correct"], 1)
        self.assertEqual(result["completion"], "SUBMITTED")
        self.assertEqual(result["readiness"], "NOT_ELIGIBLE_STUDY_BANK")
        self.assertNotIn("threshold", result)
        self.assertEqual(sum(v[1] for v in result["objectives"].values()), 60)
        self.assertEqual(result, self.exam.finish(self.aid, expected_revision=revision))
        self.assertFalse(self.exam.navigate(self.aid, 0, expected_revision=revision))

    def test_snapshot_unchanged_and_store_isolation(self):
        original = deepcopy(self.exam._get(self.aid)["questions"])
        changed = deepcopy(self.bank)
        changed[0]["prompt"]["en"] = "edited"
        self.assertEqual(self.exam.start(changed, self.routing, 99), self.aid)
        self.assertEqual(self.exam._get(self.aid)["questions"], original)
        other = SpringTimedExam(Path(self.tmp.name) / "other.db", lambda: self.now)
        try:
            with self.assertRaises(KeyError):
                other.state(self.aid)
        finally:
            other.close()
        java_path = Path(self.tmp.name) / "java.db"
        java = Store(java_path, lambda: self.now)
        try:
            java_id = java.start(0, [{"id":"JAVA-TEST","module":"J01","prompt":"P","options":{"A":"A"},"correct":["A"]}])
        finally:
            java.close()
        with self.assertRaises(ValueError):
            SpringTimedExam(java_path, lambda: self.now)
        java = Store(java_path, lambda: self.now)
        try:
            self.assertEqual(java.get(java_id)["deadline"], self.now+180)
        finally:
            java.close()
