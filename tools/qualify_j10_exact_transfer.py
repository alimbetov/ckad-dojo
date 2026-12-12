#!/usr/bin/env python3
"""Exact textual transfer variants; independent from the broad J10 concept runner."""
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
BASE = ROOT / "tracks/ocp-java25/modules/J10/questions.en.md"
FIXTURES = ROOT / "tracks/ocp-java25/expert/qualification/j10/r728-exact-transfer.json"
REPORT = ROOT / "j10-exact-transfer-report.json"

def invoke(args, **kw):
    return subprocess.run(args, capture_output=True, text=True, timeout=30, **kw)

def main():
    if not sys.platform.startswith('linux'):
        raise SystemExit('Linux default filesystem provider required for these fixtures')
    version = invoke(["javac", "-version"])
    vm = invoke(["java", "-version"])
    if version.returncode or not re.search(r"javac 25(?:[.\s+\-]|$)", version.stdout + version.stderr):
        raise SystemExit("JDK 25 required: " + version.stdout + version.stderr)
    if vm.returncode or not re.search(r'version "25(?:[.\s+\-]|")', vm.stderr + vm.stdout):
        raise SystemExit("Java 25 runtime required")
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    if os.environ.get("GITHUB_SHA") and sha != os.environ["GITHUB_SHA"]:
        raise SystemExit("Exact-SHA mismatch")
    source = BASE.read_text(encoding="utf-8")
    blocks = re.split(r"^## (OCP25-J10-\d{3})$", source, flags=re.M)
    originals = {blocks[i]: re.search(r"```java\n([\s\S]*?)```", blocks[i+1]).group(1) for i in range(1,len(blocks),2)}
    cases = json.loads(FIXTURES.read_text(encoding="utf-8"))["cases"]
    expected = {f"OCP25-J10-{i:03}" for i in range(1,71)}
    if len(cases) != 70 or {c["id"] for c in cases} != expected:
        raise SystemExit("Transfer ID set mismatch")
    transfers = {}
    for path in sorted((ROOT / "tracks/ocp-java25/expert").glob("j10-batch-*.json")):
        for qid, entry in json.loads(path.read_text(encoding="utf-8"))["entries"].items():
            if qid in transfers:
                raise SystemExit("Duplicate editorial transfer: " + qid)
            transfers[qid] = {lang: entry[lang]["transfer"] for lang in ("en", "ru")}
    if set(transfers) != {f"OCP25-J10-{i:03}" for i in range(1,71)}:
        raise SystemExit("Editorial transfer inventory mismatch")
    results = []
    for c in cases:
        if c["transfer"] != transfers[c["id"]]:
            raise SystemExit("Editorial transfer text drift: " + c["id"])
        src = originals[c["id"]]
        for old,new in c["edits"]:
            if src.count(old) != 1:
                raise SystemExit("Transfer edit drift: " + c["id"] + " " + old)
            src = src.replace(old,new)
        with tempfile.TemporaryDirectory() as d:
            work = pathlib.Path(d)/"work"
            work.mkdir()
            file = pathlib.Path(d)/"Test.java"
            file.write_text(src, encoding="utf-8")
            comp = invoke(["javac","--release","25","-encoding","UTF-8","-XDrawDiagnostics","-d",d,str(file)])
            entry = {"id":c["id"],"variant_sha256":hashlib.sha256(src.encode()).hexdigest(),"transfer_sha256":hashlib.sha256(json.dumps(c["transfer"],sort_keys=True,ensure_ascii=False).encode()).hexdigest(),"compile_exit":comp.returncode,"diagnostics":comp.stderr}
            if not c["compile"]:
                ok = comp.returncode != 0 and c["diagnostic"] in comp.stderr
            elif comp.returncode:
                ok = False
            else:
                run = invoke(["java","-cp",d,"Test"], cwd=work)
                uncaught = re.findall(r'Exception in thread "([^"]*)" [\w.]+\.([\w]+)(?::|\s|$)',run.stderr)
                main_errors = [kind for thread,kind in uncaught if thread == "main"]
                worker_errors = [kind for thread,kind in uncaught if thread != "main"]
                expected_main = [c["exception"]] if c["exception"] else []
                expected_workers = [c["worker_exception"]] if c.get("worker_exception") else []
                observed = main_errors[0] if main_errors else None
                ok = (run.stdout == c["stdout"] and main_errors == expected_main
                      and worker_errors == expected_workers
                      and (run.returncode != 0 if expected_main else run.returncode == 0)
                      and (not run.stderr.strip() if not uncaught else True))
                entry["uncaught_worker_exceptions"] = worker_errors
                if "exception_message" in c:
                    first_line = run.stderr.splitlines()[0] if run.stderr else ""
                    ok = ok and first_line.endswith(": " + c["exception_message"])
                entry.update({"stdout":run.stdout,"exit":run.returncode,"exception":observed,"stderr":run.stderr})
            entry["pass"] = ok
            results.append(entry)
            print(c["id"],"PASS" if ok else "FAIL",flush=True)
    report = {"head_sha":sha,"platform":sys.platform,"isolated_working_directory":True,"jdk":(version.stdout+version.stderr).strip(),"source_sha256":hashlib.sha256(source.encode()).hexdigest(),"total":len(results),"passed":sum(x["pass"] for x in results),"cases":results}
    REPORT.write_text(json.dumps(report,indent=2)+"\n", encoding="utf-8")
    print(f'R7.28 J10 exact transfers: {report["passed"]}/{report["total"]}')
    return 0 if report["passed"] == report["total"] else 1

if __name__ == "__main__":
    sys.exit(main())
