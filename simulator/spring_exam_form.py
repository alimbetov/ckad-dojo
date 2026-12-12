"""Provisional Spring exam form generator. No official weighting or readiness claim."""
from collections import Counter
from copy import deepcopy
from spring_qualification import DRAFT, STRICT, digest, check_bindings, qualified_ids
import random

# Internal training policy, not Broadcom section or multiple-choice weights.
SECTION_QUOTAS = {"1": 12, "2": 12, "3": 9, "4": 8, "5": 6, "6": 13}
MULTI_QUOTAS = {"1": 2, "2": 2, "3": 2, "4": 2, "5": 1, "6": 3}
QUESTION_COUNT = 60
DURATION_SECONDS = 130 * 60
POLICY = "SPRING_DRAFT_STRATIFIED_V1"

def generate_form(questions, routing, seed, excluded_ids=(), *, mode=DRAFT, evidence=None):
    """Return a private scoring snapshot; never serialize this object to active UI.
    
    Explicitly provisional. Quotas refer to routed objective sections, not source
    modules. Excluded IDs are hard exclusions: insufficient inventory is an error.
    """
    if type(seed) is not int:
        raise ValueError("Integer seed required")
    if routing.get("schema") != 1 or routing.get("exam") != "2V0-72.22" or routing.get("status") != "PROVISIONAL_AUTHOR_ROUTING":
        raise ValueError("Unrecognized draft objective routing")
    bank = {q["id"]: q for q in questions}
    rows = {r["id"]: r for r in routing["items"]}
    if len(questions) != 600 or len(bank) != 600 or len(rows) != 600 or len(routing["items"]) != 600 or set(bank) != set(rows):
        raise ValueError("Objective map must match the complete bank inventory")
    leaves = set(routing["leaf_ids"])
    if len(leaves) != 57 or leaves != {r["primary"] for r in rows.values() if r["primary"] is not None}:
        raise ValueError("Objective leaf inventory mismatch")
    if mode not in (DRAFT, STRICT):
        raise ValueError("Unknown admission mode")
    check_bindings(bank, rows, routing)
    if mode == DRAFT and evidence is not None:
        raise ValueError("Draft mode does not consume qualification evidence")
    admitted = set(bank) if mode == DRAFT else qualified_ids(bank, rows, routing, evidence)
    excluded = set(excluded_ids)
    if not excluded <= set(bank):
        raise ValueError("Unknown excluded ID")
    pools = {(s, k): [] for s in SECTION_QUOTAS for k in (1, 2)}
    for qid in sorted(bank):
        q, row = bank[qid], rows[qid]
        if q["status"] != "DRAFT" or (q["module"], q["topic"]) != (row["module"], row["topic"]):
            raise ValueError("Stale or invalid objective routing: " + qid)
        key = q["correct"]
        if len(key) not in (1, 2) or len(set(key)) != len(key) or any(type(i) is not int or not 0 <= i < 4 for i in key):
            raise ValueError("Invalid answer key: " + qid)
        for lang in ("en", "ru"):
            if len(q["options"][lang]) != 4 or len(q["explanation"][lang]["options"]) != 4:
                raise ValueError("Invalid option inventory: " + qid)
        leaf = row["primary"]
        if leaf is None:
            if row["status"] != "SUPPLEMENTAL_CANDIDATE":
                raise ValueError("Invalid supplemental route: " + qid)
            continue
        if row["status"] != "PROVISIONAL_AUTHOR_ROUTED" or leaf not in leaves:
            raise ValueError("Invalid primary route: " + qid)
        section = leaf.split(".")[0]
        if section not in SECTION_QUOTAS:
            raise ValueError("Unknown objective section: " + qid)
        if qid not in excluded and qid in admitted:
            pools[section, len(key)].append(qid)
    rng = random.Random(seed)
    selected = []
    for section, total in SECTION_QUOTAS.items():
        quotas = {1: total - MULTI_QUOTAS[section], 2: MULTI_QUOTAS[section]}
        for k, need in quotas.items():
            if len(pools[section, k]) < need:
                raise ValueError(f"Insufficient eligible section {section}, key count {k}: {len(pools[section,k])}/{need}")
        usage = Counter()
        # Random tie-breaking; prefer distinct objectives across both question types.
        for k in (2, 1):
            pool = pools[section, k][:]
            rng.shuffle(pool)
            for _ in range(quotas[k]):
                qid = min(pool, key=lambda item: usage[rows[item]["primary"]])
                pool.remove(qid)
                usage[rows[qid]["primary"]] += 1
                selected.append(qid)
    rng.shuffle(selected)
    snapshot = []
    for qid in selected:
        q = deepcopy(bank[qid])
        permutation = list(range(4))
        rng.shuffle(permutation)
        original_correct = set(q["correct"])
        for lang in ("en", "ru"):
            q["options"][lang] = [q["options"][lang][i] for i in permutation]
            q["explanation"][lang]["options"] = [q["explanation"][lang]["options"][i] for i in permutation]
        q["correct"] = sorted(i for i, old in enumerate(permutation) if old in original_correct)
        snapshot.append({"question": q, "objective": rows[qid]["primary"],
                         "permutation": permutation, "source_digest": digest(bank[qid])})
    if len(snapshot) != QUESTION_COUNT or len(set(selected)) != QUESTION_COUNT:
        raise ValueError("Invalid generated form inventory")
    return {"policy": POLICY if mode == DRAFT else "SPRING_QUALIFIED_STRATIFIED_V1",
            "mode": mode, "status": "DRAFT_NOT_READINESS" if mode == DRAFT else "QUALIFIED_INTERNAL_FORM",
            "qualification_digest": digest(evidence) if mode == STRICT else None,
            "duration_seconds": DURATION_SECONDS,
            "seed": seed, "bank_digest": digest(questions), "routing_digest": digest(routing),
            "items": snapshot}
