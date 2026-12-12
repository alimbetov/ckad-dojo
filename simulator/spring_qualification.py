"""Revision-bound Spring exam admission. A hash is not evidence of review."""
from hashlib import sha256
import json
import re

DRAFT = "DRAFT_PRACTICE"
STRICT = "QUALIFIED_EXAM"
CHECKS = frozenset({
    "objective_alignment", "answer_correctness", "distractors",
    "bilingual_parity", "version_and_source", "semantic_uniqueness",
    "difficulty", "explanation_quality",
})

def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":"),
                             ensure_ascii=False).encode("utf-8")).hexdigest()

def blueprint(routing):
    return {key: routing[key] for key in ("exam", "source", "leaf_ids")}

def revision_digest(question, route, routing):
    return digest({"question": question, "route": route,
                   "blueprint": blueprint(routing)})

def check_bindings(bank, rows, routing):
    bindings = routing.get("revision_bindings")
    if not isinstance(bindings, dict) or set(bindings) != set(bank):
        raise ValueError("Stale revision binding inventory")
    for qid, question in bank.items():
        if bindings[qid] != revision_digest(question, rows[qid], routing):
            raise ValueError("Stale revision binding: " + qid)

def _nonblank(value):
    return isinstance(value, str) and bool(value.strip())

def qualified_ids(bank, rows, routing, evidence):
    """Consume trusted server-side review records, never client input.

    Identifiers document reviewer separation; the caller must authenticate
    identities and protect evidence from unauthorized writes.
    No records are manufactured by the generator.
    """
    if not isinstance(evidence, dict) or evidence.get("schema") != 1:
        raise ValueError("Strict admission requires review evidence")
    if evidence.get("exam") != routing["exam"]:
        raise ValueError("Review evidence exam mismatch")
    bp = evidence.get("blueprint")
    if (not isinstance(bp, dict) or bp.get("status") != "VERIFIED"
            or bp.get("digest") != digest(blueprint(routing))
            or routing["source"].get("guide_access") != "VERIFIED"
            or not isinstance(routing["source"].get("guide_sha256"), str)
            or not re.fullmatch(r"[0-9a-f]{64}", routing["source"]["guide_sha256"])
            or not _nonblank(bp.get("reviewer"))
            or not _nonblank(bp.get("reference"))):
        raise ValueError("Official blueprint qualification required")
    records = evidence.get("items")
    if not isinstance(records, list):
        raise ValueError("Invalid review evidence inventory")
    admitted = set()
    seen = set()
    for record in records:
        if not isinstance(record, dict):
            raise ValueError("Invalid review record")
        qid = record.get("id")
        if not isinstance(qid, str) or qid not in bank or qid in seen:
            raise ValueError("Unknown or duplicate review ID")
        seen.add(qid)
        author, reviewer = record.get("author"), record.get("reviewer")
        checks = record.get("checks")
        if (record.get("status") == "INDEPENDENTLY_QUALIFIED"
                and record.get("revision") == revision_digest(bank[qid], rows[qid], routing)
                and rows[qid]["primary"] is not None
                and _nonblank(author) and _nonblank(reviewer)
                and author.strip().casefold() != reviewer.strip().casefold()
                and _nonblank(record.get("reference"))
                and isinstance(checks, dict) and set(checks) == CHECKS
                and all(value == "PASS" for value in checks.values())):
            admitted.add(qid)
    return admitted
