"""Local Spring timed draft session adapter over the shared Java session store.

Local HTTP integration is separate; no user authentication or readiness admission.
Use a dedicated SQLite path. The trusted local operator can read the database.
"""
from collections import Counter, defaultdict
from copy import deepcopy
import time

from engine import Store, review_summary, score
from spring_exam_form import generate_form, DURATION_SECONDS, QUESTION_COUNT
from spring_qualification import DRAFT

SPRING_FORM = 32
LETTERS = "ABCD"
POLICY = "SPRING_TIMED_DRAFT_V1"

def _adapt(form):
    if (form["mode"] != DRAFT or form["status"] != "DRAFT_NOT_READINESS"
            or form["duration_seconds"] != DURATION_SECONDS
            or len(form["items"]) != QUESTION_COUNT):
        raise ValueError("Draft Spring form required")
    items = []
    for row in form["items"]:
        q = row["question"]
        items.append({
            "id": q["id"], "module": q["module"], "topic": q["topic"],
            "prompt": q["prompt"]["en"], "options": dict(zip(LETTERS, q["options"]["en"])),
            "correct": [LETTERS[i] for i in q["correct"]],
            "spring_question": deepcopy(q), "objective": row["objective"],
            "source_digest": row["source_digest"], "permutation": row["permutation"],
        })
    if len({q["id"] for q in items}) != QUESTION_COUNT or Counter(len(q["correct"]) for q in items) != {1:48, 2:12}:
        raise ValueError("Invalid Spring timed form inventory")
    return items

class SpringTimedExam:
    def __init__(self, path, clock=time.time):
        # A separate database is part of the caller contract; no learning-event
        # ingestion or Java form numbering is changed.
        self._store = Store(path, clock)
        if self._store.db.execute("SELECT 1 FROM attempt WHERE form<>? LIMIT 1", (SPRING_FORM,)).fetchone():
            self._store.close()
            raise ValueError("Spring timed sessions require a dedicated database")

    def start(self, questions, routing, seed):
        """A repeat start resumes the existing active attempt, even after restart."""
        store = self._store
        with store.db:
            store.db.execute("BEGIN IMMEDIATE")
            now = store.clock()
            store.db.execute("UPDATE attempt SET finished=deadline WHERE form=? AND finished IS NULL AND deadline<=?", (SPRING_FORM, now))
            row = store.db.execute("SELECT id FROM attempt WHERE form=? AND finished IS NULL ORDER BY started DESC,id LIMIT 1", (SPRING_FORM,)).fetchone()
            if row:
                return row["id"]
            form = generate_form(questions, routing, seed, mode=DRAFT)
            items = _adapt(form)
            generation = {k: form[k] for k in ("mode","status","seed","bank_digest","routing_digest")}
            generation["policy"] = POLICY
            return store._insert(SPRING_FORM, items, store.clock(), generation,
                                 duration_seconds=DURATION_SECONDS)

    def _get(self, aid):
        a = self._store.get(aid)
        if a["form"] != SPRING_FORM or a["generation"].get("policy") != POLICY:
            raise KeyError(aid)
        return a

    def state(self, aid):
        """Explicit allowlist for future HTTP/UI integration. Never includes keys,
        rationale, source digests, permutation, private snapshot or seed.
        """
        a = self._get(aid)
        now = self._store.clock()
        if a["finished"] is not None:
            return {"id": aid, "status": "FINISHED", "revision": a["revision"],
                    "total": len(a["questions"]), "remaining_seconds": 0}
        i = a["position"]
        q = a["questions"][i]
        return {
            "id": aid, "status": "ACTIVE", "mode": DRAFT,
            "revision": a["revision"], "position": i, "total": len(a["questions"]),
            "deadline": a["deadline"], "remaining_seconds": max(0, a["deadline"]-now),
            "question": {"prompt": q["prompt"], "options": dict(q["options"]),
                         "select_count": len(q["correct"])},
            "selected": list(a["answers"].get(str(i), [])), "flagged": i in a["flags"],
            "review": review_summary(a),
        }

    def history(self):
        return [{"id": a["id"], "finished": a["finished"] is not None,
                 "started": a["started"]}
                for a in self._store.history() if a["form"] == SPRING_FORM
                and a["generation"].get("policy") == POLICY]

    def learning_evidence(self, questions):
        from spring_timed_evidence import timed_evidence
        return timed_evidence(questions, self._store.history())

    @staticmethod
    def _revision(expected_revision):
        if type(expected_revision) is not int or expected_revision < 0:
            raise ValueError("Revision required")

    def save(self, aid, index, choices, *, expected_revision, flag=False, position=None):
        self._revision(expected_revision)
        if type(index) is not int or (position is not None and type(position) is not int):
            raise ValueError("Invalid position")
        if not isinstance(choices, list) or any(type(c) is not str or c not in tuple(LETTERS) for c in choices):
            raise ValueError("Invalid choices")
        if type(flag) is not bool:
            raise ValueError("Invalid flag")
        self._get(aid)
        return self._store.save(aid, index, choices, flag=flag, position=position,
                                expected_revision=expected_revision)

    def navigate(self, aid, position, *, expected_revision):
        self._revision(expected_revision)
        if type(position) is not int:
            raise ValueError("Invalid position")
        self._get(aid)
        return self._store.navigate(aid, position, expected_revision=expected_revision)

    def finish(self, aid, *, expected_revision):
        self._revision(expected_revision)
        self._get(aid)
        self._store.finish(aid, expected_revision=expected_revision)
        return self.result(aid)

    def result(self, aid):
        a = self._get(aid)
        summary = score(a)  # Rejects active attempts.
        objectives = defaultdict(lambda: [0, 0])
        details = []
        for row in summary["details"]:
            q = row["question"]
            objectives[q["objective"]][0] += int(row["correct"])
            objectives[q["objective"]][1] += 1
            details.append({
                "question": deepcopy(q["spring_question"]),
                "selected": list(row["chosen"]), "correct": row["correct"],
                "objective": q["objective"],
            })
        return {"id": aid, "status": "FINISHED", "mode": DRAFT,
                "readiness": "NOT_ELIGIBLE_STUDY_BANK",
                "correct": summary["correct"], "total": summary["total"],
                "percent": summary["percent"], "completion": summary["completion"],
                "elapsed": summary["elapsed"], "objectives": dict(objectives),
                "details": details}

    def close(self):
        self._store.close()
