#!/usr/bin/env python3
"""R7.30-RQ: exact published J12 transfer variants; standard release matrix."""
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
BASE = TRACK / "modules/J12/questions.en.md"
MANIFEST = TRACK / "expert/qualification/j12/r730-exact-transfer.json"
REPORT = ROOT / "j12-exact-transfer-report.json"
ENV = {k: v for k, v in os.environ.items()
       if k not in {"CLASSPATH", "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS", "_JAVA_OPTIONS", "JDK_JAVAC_OPTIONS"}}
ENV.update({"LC_ALL": "C.UTF-8", "LANG": "C.UTF-8", "TZ": "UTC"})


def require(condition, message):
    if not condition:
        raise ValueError(message)


def invoke(args, cwd):
    return subprocess.run(args, cwd=cwd, env=ENV, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=45)


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def prepare():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    require(data["schema"] == 1, "manifest schema")
    blob = subprocess.check_output(["git", "hash-object", str(BASE)], cwd=ROOT, text=True).strip()
    require(blob == data["source_blob_sha"], "canonical source blob drift")
    blocks = re.split(r"^## (OCP25-J12-\d{3})[ \t]*$", BASE.read_text(encoding="utf-8"), flags=re.M)
    originals = {}
    for i in range(1, len(blocks), 2):
        qid, body = blocks[i:i+2]
        code = re.findall(r"\x60{3}java\n([\s\S]*?)\x60{3}", body)
        require(len(code) == 1 and qid not in originals, qid + ": canonical code")
        originals[qid] = code[0]
    editorial = {}
    for file in sorted((TRACK / "expert").glob("j12-batch-*.json")):
        for qid, entry in json.loads(file.read_text(encoding="utf-8"))["entries"].items():
            require(qid not in editorial, "duplicate editorial ID " + qid)
            editorial[qid] = {lang: entry[lang]["transfer"] for lang in ("en", "ru")}
    ids = {"OCP25-J12-%03d" % n for n in range(1, 81)}
    cases = data["cases"]
    require(len(cases) == 80 and {c["id"] for c in cases} == ids
            and set(originals) == ids and set(editorial) == ids, "J12 ID inventory mismatch")
    prepared = []
    for case in cases:
        qid = case["id"]
        require(case["transfer"] == editorial[qid], qid + ": editorial transfer drift")
        releases = {"21", "25"} if int(qid[-3:]) <= 20 else {"25"}
        require(set(case["expected"]) == releases, qid + ": release matrix mismatch")
        require(all(isinstance(a, str) for a in case["args"]), qid + ": application arguments")
        variant = originals[qid]
        require(case["edits"] or case["args"], qid + ": no transfer mutation")
        for old, new in case["edits"]:
            require(bool(old) and old != new and variant.count(old) == 1, qid + ": edit drift " + old)
            variant = variant.replace(old, new, 1)
        for expect in case["expected"].values():
            require(type(expect["compile"]) is bool, qid + ": compile expectation")
            if expect["compile"]:
                require(isinstance(expect["stdout"], str) and
                        (expect["exception"] is None or isinstance(expect["exception"], str)),
                        qid + ": runtime expectation")
            else:
                require(bool(expect["diagnostic"]), qid + ": missing diagnostic")
                re.compile(expect["diagnostic"])
        prepared.append((case, variant))
    require(sum(len(c["expected"]) for c, _ in prepared) == 100, "release matrix size")
    return prepared


def execute(case, variant, release, expected):
    result = {"id": case["id"], "release": int(release),
              "variant_sha256": digest({"source": variant, "args": case["args"], "release": release}),
              "transfer_sha256": digest(case["transfer"]), "expected": expected}
    try:
        with tempfile.TemporaryDirectory(prefix="j12-transfer-") as temp:
            root = Path(temp)
            source = root / "Test.java"
            source.write_text(variant, encoding="utf-8")
            out, work = root / "out", root / "work"
            out.mkdir()
            work.mkdir()
            argv = ["javac", "--release", release, "-encoding", "UTF-8",
                    "-XDrawDiagnostics", "-d", str(out), str(source)]
            comp = invoke(argv, root)
            result.update({"compile_argv": argv, "compile_exit": comp.returncode,
                           "compile_stdout": comp.stdout, "diagnostics": comp.stderr})
            if not expected["compile"]:
                result["pass"] = bool(comp.returncode != 0 and re.search(expected["diagnostic"], comp.stderr))
            elif comp.returncode:
                result["pass"] = False
            else:
                run_argv = ["java", "-cp", str(out), "Test", *case["args"]]
                run = invoke(run_argv, work)
                errors = re.findall(r'^Exception in thread "([^"]+)" ([\w.$]+)(?::|\s|$)',
                                    run.stderr, flags=re.M)
                wanted = expected["exception"]
                observed = [(thread, name.rsplit(".", 1)[-1]) for thread, name in errors]
                ok = (run.stdout == expected["stdout"] and
                      observed == ([("main", wanted)] if wanted else []) and
                      (run.returncode != 0 if wanted else run.returncode == 0) and
                      (bool(wanted) or not run.stderr.strip()))
                result.update({"run_argv": run_argv, "run_exit": run.returncode,
                               "stdout": run.stdout, "stderr": run.stderr,
                               "uncaught": observed, "pass": bool(ok)})
    except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
        result.update({"pass": False, "error": str(exc)})
    return result


def main():
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    require(not os.getenv("GITHUB_SHA") or sha == os.environ["GITHUB_SHA"], "exact SHA mismatch")
    cases = prepare()
    if sys.argv[1:] == ["--validate-only"]:
        print("J12 structural transfer binding: 80/80; 100 release targets (no execution)")
        return 0
    require(not sys.argv[1:], "unsupported argument")
    require(sys.platform.startswith("linux"), "Linux required")
    compiler = invoke(["javac", "-version"], ROOT)
    runtime = invoke(["java", "-version"], ROOT)
    require(compiler.returncode == 0 and re.search(r"javac 25(?:[.\s+\-]|$)", compiler.stdout + compiler.stderr),
            "JDK 25 compiler required")
    require(runtime.returncode == 0 and re.search(r'version "25(?:[.\s+\-]|")', runtime.stdout + runtime.stderr),
            "JDK 25 runtime required")
    results = []
    for case, variant in cases:
        for release, expected in sorted(case["expected"].items()):
            result = execute(case, variant, release, expected)
            results.append(result)
            print(case["id"], release, "PASS" if result["pass"] else "FAIL", flush=True)
            if not result["pass"]:
                print(json.dumps({k:result.get(k) for k in ("id","release","compile_exit","diagnostics","run_exit","stdout","stderr","error")},ensure_ascii=False),flush=True)
    accepted = {c["id"] for c, _ in cases
                if all(r["pass"] for r in results if r["id"] == c["id"])}
    report = {"head_sha": sha, "platform": sys.platform,
              "compiler": (compiler.stdout + compiler.stderr).strip(),
              "runtime": (runtime.stdout + runtime.stderr).strip(),
              "preview": False, "isolated_workspaces": True,
              "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),
              "total": len(cases), "passed": len(accepted), "release_targets": len(results),
              "passed_release_targets": sum(r["pass"] for r in results), "cases": results}
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("J12 exact transfers: %d/%d; release targets %d/%d" %
          (report["passed"], report["total"], report["passed_release_targets"], report["release_targets"]))
    return 0 if report["passed"] == 80 and report["passed_release_targets"] == 100 else 1


if __name__ == "__main__":
    sys.exit(main())
