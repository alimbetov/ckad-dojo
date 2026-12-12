#!/usr/bin/env python3
"""Run independent question snippets on JDK 25. No network, no dependencies."""
import json
import pathlib
import re
import subprocess
import tempfile
import sys

root = pathlib.Path(__file__).resolve().parents[1]
module = root / "tracks/ocp-java25/modules/J06"
version = subprocess.check_output(["javac", "-version"], text=True, stderr=subprocess.STDOUT).strip()
if not re.match(r"javac 25(?:[.\s+-]|$)", version):
    sys.exit("Required JDK 25, found " + version)
print(version)
cases = json.loads((module / "qualification-cases.json").read_text())
question_text = (module / "questions.en.md").read_text(encoding="utf-8")
answer_text = (module / "answers.en-ru.md").read_text(encoding="utf-8")
qids = re.findall(r"^## (OCP25-J06-\d{3})$", question_text, re.M)
aids = re.findall(r"^## (OCP25-J06-\d{3})$", answer_text, re.M)
if len(qids) != 110 or len(set(qids)) != 110 or qids != aids or set(qids) != {c["questionId"] for c in cases}:
    sys.exit("Question/answer/manifest ID mismatch")
qblocks = re.split(r"^## OCP25-J06-\d{3}$", question_text, flags=re.M)[1:]
ablocks = re.split(r"^## OCP25-J06-\d{3}$", answer_text, flags=re.M)[1:]
multi = 0
for qid, qb, ab in zip(qids, qblocks, ablocks):
    options = dict(re.findall(r"^- ([A-F])\. `(.*)`$", qb, re.M))
    key = re.search(r"\*\*Correct answer: ([A-F](?:, [A-F])*) — (.*?)\*\*", ab)
    if not key or not all(k in options for k in key.group(1).split(", ")):
        sys.exit("Missing answer option: " + qid)
    labels = key.group(1).split(", ")
    if "; ".join(options[k] for k in labels) != key.group(2):
        sys.exit("Answer text mismatch: " + qid)
    if "### Explanation (English)" not in ab or "### Пояснение (Русский)" not in ab:
        sys.exit("Missing bilingual explanation: " + qid)
    multi += len(labels) > 1
if multi != 10:
    sys.exit("Multi-select inventory mismatch")
print("Structural bank validation: 110/110, multi-select 10/10")
results = []
for case in cases:
    with tempfile.TemporaryDirectory() as d:
        src = pathlib.Path(d) / "Test.java"
        code = case["code"]
        if not code.startswith(("class Test", "import ")):
            code = "class Test { public static void main(String[] args) {\n" + code + "\n} }"
        src.write_text(code, encoding="utf-8")
        comp = subprocess.run(["javac", "--release", str(case.get("release", 25)), "-encoding", "UTF-8", str(src)], capture_output=True, text=True, timeout=30)
        expected = case["stdout"]
        if expected is None:
            ok = comp.returncode != 0
            details = ("unexpected compilation success" if not ok else "expected compile failure observed")
        elif comp.returncode != 0:
            ok = False
            details = comp.stderr
        else:
            run = subprocess.run(["java", "-cp", d, "Test"], capture_output=True, text=True, timeout=15)
            actual = run.stdout.rstrip("\n")
            exc = case["exception"]
            if exc:
                # Check exact exception family for substring bounds (per public API).
                match = re.search(r'Exception in thread "main" java\.(?:lang|util)\.([A-Za-z]+Exception)', run.stderr)
                actual_exc = match.group(1) if match else ""
                exc_ok = actual_exc == exc or (exc == "IndexOutOfBoundsException" and actual_exc == "StringIndexOutOfBoundsException")
                ok = actual == expected and run.returncode != 0 and exc_ok
            else:
                ok = (actual.endswith(expected) if case.get("stdoutMode") == "suffix" else actual == expected) and run.returncode == 0
            details = repr(actual) + " exit=" + str(run.returncode) + (" " + run.stderr.splitlines()[0] if run.stderr else "")
        results.append({"id": case["id"], "questionId": case["questionId"], "pass": ok, "details": details})
        print(case["id"], "PASS" if ok else "FAIL", details, flush=True)
groups = {}
for item in results:
    groups.setdefault(item["questionId"], []).append(item["pass"])
report = {"jdk": version, "total": len(results), "passed": sum(x["pass"] for x in results), "question_total": len(groups), "question_passed": sum(all(v) for v in groups.values()), "cases": results}
if len(groups) != 110:
    sys.exit("Incomplete J06 question coverage")
(root / "j06-qualification-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(f'{report["passed"]}/{report["total"]} passed')
sys.exit(0 if report["passed"] == report["total"] else 1)
