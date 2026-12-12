#!/usr/bin/env python3
"""Execute staged R8.2A.1A/B replacements without admitting them into the bank."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "tracks/ocp-java25"
PLAN = TRACK / "assurance/r82a1-l5-replacement-plan.json"
BATCH = os.getenv("R82A1_BATCH", "a")
if BATCH not in ("a", "b"):
    raise ValueError("unsupported staged batch")
START = {"a": 0, "b": 7}[BATCH]
DRAFT = TRACK / ("assurance/r82a1%s-l5-replacement-drafts.json" % BATCH)
REPORT = ROOT / ("r82a1%s-l5-evidence.json" % BATCH)
ENV = {k: v for k, v in os.environ.items()
       if k not in {"CLASSPATH", "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS", "_JAVA_OPTIONS", "JDK_JAVAC_OPTIONS"}}
ENV.update({"LC_ALL": "C.UTF-8", "LANG": "C.UTF-8", "TZ": "UTC"})


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(args, cwd):
    return subprocess.run(args, cwd=cwd, env=ENV, capture_output=True,
                          encoding="utf-8", errors="replace", timeout=45)


def prepare():
    sys.path.insert(0, str(ROOT / "simulator"))
    from bank import load_bank
    from expert_explanation import validate_expert
    items, _ = load_bank()
    bank = {q["id"]: q for q in items}
    require(len(items) == len(bank) == 1000, "canonical inventory")
    require(sum(q["level"] == "L5" for q in items) == 29, "baseline L5 changed")
    plan = json.loads(PLAN.read_text(encoding="utf-8"))
    data = json.loads(DRAFT.read_text(encoding="utf-8"))
    require(data["schema"] == 1 and data["status"] == "STAGED_NOT_ADMITTED", "draft schema")
    expected_ids = {x["id"] for x in plan["items"][START:START + 7]}
    drafts = data["items"]
    require(len(drafts) == 7 and {d["id"] for d in drafts} == expected_ids, "draft IDs")
    plans = {p["id"]: p for p in plan["items"]}
    for d in drafts:
        qid = d["id"]
        p = plans[qid]
        require(bank[qid]["level"] == d["baseline_level"] == "L4", qid + ": baseline level")
        require(d["candidate_level"] == "L5" and d["status"] == "AUTHOR_DRAFT_NOT_ADMITTED",
                qid + ": staged status")
        require(d["objective_candidate"] == p["objective_candidate"], qid + ": objective drift")
        blob = subprocess.check_output(["git", "hash-object", str(ROOT / p["source"])],
                                       cwd=ROOT, text=True).strip()
        require(blob == d["baseline_answer_blob"] == p["source_blob"], qid + ": baseline source drift")
        require(set(d["options"]) == {"A", "B", "C", "D"}
                and len(set(d["options"].values())) == 4, qid + ": option uniqueness")
        require(len(d["correct"]) == 1 and d["correct"][0] in d["options"], qid + ": key")
        validate_expert(d["expert"], d["options"])
        original, transfer = d["cases"]
        require(original["kind"] == "canonical" and transfer["kind"] == "transfer", qid + ": cases")
        require(original["code"] == d["code"] and original["expected"]["compile"]
                and original["expected"]["stdout"] == d["options"][d["correct"][0]],
                qid + ": key and execution mismatch")
        old, new = transfer["edit"]
        require(old and old != new and d["code"].count(old) == 1
                and d["code"].replace(old, new, 1) == transfer["code"], qid + ": transfer mutation")
        if not transfer["expected"]["compile"]:
            require(bool(transfer["expected"]["diagnostic"]), qid + ": missing diagnostic")
            re.compile(transfer["expected"]["diagnostic"])
        else:
            require(isinstance(transfer["expected"]["stdout"], str), qid + ": transfer stdout")
    return drafts


def execute(qid, case):
    result = {"id": qid, "kind": case["kind"],
              "code_sha256": hashlib.sha256(case["code"].encode()).hexdigest(),
              "expected": case["expected"]}
    try:
        with tempfile.TemporaryDirectory(prefix="dojo-l5-stage-") as tmp:
            root = Path(tmp)
            source = root / "Test.java"
            source.write_text(case["code"], encoding="utf-8")
            comp = run(["javac", "--release", "25", "-encoding", "UTF-8",
                        "-XDrawDiagnostics", str(source)], root)
            result.update(compile_exit=comp.returncode, compile_stdout=comp.stdout,
                          diagnostics=comp.stderr)
            expect = case["expected"]
            if not expect["compile"]:
                result["pass"] = bool(comp.returncode != 0 and
                                      re.search(expect["diagnostic"], comp.stderr))
            elif comp.returncode:
                result["pass"] = False
            else:
                locale = ["-Djava.locale.providers=CLDR"] if BATCH == "b" else []
                exe = run(["java", *locale, "-cp", str(root), "Test"], root)
                result.update(run_exit=exe.returncode, stdout=exe.stdout, stderr=exe.stderr)
                result["pass"] = bool(exe.returncode == 0 and not exe.stderr.strip()
                                      and exe.stdout == expect["stdout"])
    except (OSError, subprocess.TimeoutExpired) as exc:
        result.update({"pass": False, "error": str(exc)})
    return result


def main():
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    require(not os.getenv("GITHUB_SHA") or sha == os.environ["GITHUB_SHA"], "exact SHA mismatch")
    drafts = prepare()
    if sys.argv[1:] == ["--validate-only"]:
        print("R8.2A.1%s staging structure 7/7; 14 cases; no admission" % BATCH.upper())
        return 0
    require(not sys.argv[1:], "unsupported arguments")
    require(sys.platform.startswith("linux"), "Linux required")
    compiler = run(["javac", "-version"], ROOT)
    runtime = run(["java", "-version"], ROOT)
    require(compiler.returncode == 0 and re.search(r"javac 25(?:[.\s+\-]|$)", compiler.stdout + compiler.stderr),
            "JDK25 compiler required")
    require(runtime.returncode == 0 and re.search(r'version "25(?:[.\s+\-]|")', runtime.stdout + runtime.stderr),
            "JDK25 runtime required")
    provenance = {}
    if BATCH == "b":
        with tempfile.TemporaryDirectory(prefix="dojo-l5-tzdb-") as tmp:
            root = Path(tmp)
            source = root / "Tzdb.java"
            source.write_text('class Tzdb { public static void main(String[] args) { System.out.print(java.time.zone.ZoneRulesProvider.getVersions("America/New_York").lastKey()); } }', encoding="utf-8")
            tzdb = run(["java", "--source", "25", str(source)], root)
            require(tzdb.returncode == 0 and bool(tzdb.stdout.strip()), "tzdb provenance unavailable")
            provenance = {"tzdb_America_New_York": tzdb.stdout.strip(), "locale_provider": "CLDR"}
    results = [execute(d["id"], c) for d in drafts for c in d["cases"]]
    for item in results:
        print(item["id"], item["kind"], "PASS" if item["pass"] else "FAIL")
    passed = sum(x["pass"] for x in results)
    report = {"head_sha": sha, "batch": BATCH, "environment_provenance": provenance, "compiler": (compiler.stdout + compiler.stderr).strip(),
              "runtime": (runtime.stdout + runtime.stderr).strip(),
              "draft_sha256": hashlib.sha256(DRAFT.read_bytes()).hexdigest(),
              "canonical_bank_admitted": False, "independent_reviewed": 0,
              "total": len(results), "passed": passed, "results": results}
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("R8.2A.1%s staged runtime: %d/14; no canonical admission" % (BATCH.upper(), passed))
    return 0 if passed == 14 else 1


if __name__ == "__main__":
    sys.exit(main())
