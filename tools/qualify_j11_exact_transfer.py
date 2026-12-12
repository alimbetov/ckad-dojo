#!/usr/bin/env python3
"""R7.29-RQ: execute the exact published J11 transfer edits on Linux/JDK 25."""
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import shlex
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TRACK = ROOT / "tracks/ocp-java25"
BASE = TRACK / "modules/J11/questions.en.md"
MANIFEST = TRACK / "expert/qualification/j11/r729-exact-transfer.json"
REPORT = ROOT / "j11-exact-transfer-report.json"
ENV = {k: v for k, v in os.environ.items()
       if k not in {"CLASSPATH", "JAVA_TOOL_OPTIONS", "JDK_JAVA_OPTIONS", "_JAVA_OPTIONS", "JDK_JAVAC_OPTIONS"}}
ENV.update({"LC_ALL": "C.UTF-8", "LANG": "C.UTF-8", "TZ": "UTC"})

def require(condition, message):
    if not condition:
        raise ValueError(message)

def invoke(args, cwd, timeout=90):
    return subprocess.run(args, cwd=cwd, env=ENV, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=timeout)

def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode()).hexdigest()

def replace_once(text, old, replacement):
    require(bool(old) and text.count(old) == 1, "nonunique or missing edit: " + old)
    return text.replace(old, replacement, 1)

def originals():
    blocks = re.split(r"^## (OCP25-J11-\d{3})\s*$", BASE.read_text(encoding="utf-8"), flags=re.M)
    result = {}
    for i in range(1, len(blocks), 2):
        qid, block = blocks[i:i+2]
        pairs = re.findall(r"\*\*([^*\n]+)\*\*\s*" + r"\x60{3}java\n([\s\S]*?)\x60{3}", block)
        files = {name: content.strip() for name, content in pairs}
        require(len(files) == len(pairs) and files, qid + ": source files")
        commands = [line for chunk in re.findall(r"\x60{3}sh\n([\s\S]*?)\x60{3}", block)
                    for line in chunk.strip().splitlines()]
        require(commands and qid not in result, qid + ": source commands")
        result[qid] = (files, commands)
    return result

def prepare():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    require(data["schema"] == 1, "manifest schema")
    blob = subprocess.check_output(["git", "hash-object", str(BASE)], cwd=ROOT, text=True).strip()
    require(blob == data["source_blob_sha"], "canonical source blob drift")
    source = originals()
    editorial = {}
    for file in sorted((TRACK / "expert").glob("j11-batch-*.json")):
        for qid, entry in json.loads(file.read_text(encoding="utf-8"))["entries"].items():
            require(qid not in editorial, "duplicate editorial ID " + qid)
            editorial[qid] = {lang: entry[lang]["transfer"] for lang in ("en", "ru")}
    ids = {"OCP25-J11-%03d" % n for n in range(1, 71)}
    cases = data["cases"]
    require(len(cases) == 70 and {c["id"] for c in cases} == ids
            and set(source) == ids and set(editorial) == ids, "J11 ID inventory mismatch")
    prepared = []
    for case in cases:
        qid = case["id"]
        require(case["transfer"] == editorial[qid], qid + ": editorial transfer drift")
        files, commands = source[qid]
        files, commands = dict(files), list(commands)
        for edit in case["edits"]:
            name = edit["file"]
            files[name] = replace_once(files[name], edit["old"], edit["replacement"])
        for edit in case["command_edits"]:
            idx = edit["index"]
            commands[idx] = replace_once(commands[idx], edit["old"], edit["replacement"])
        if case.get("append_command"):
            commands.append(case["append_command"])
        for name in files:
            path = PurePosixPath(name)
            require(not path.is_absolute() and ".." not in path.parts and path.suffix == ".java",
                    qid + ": unsafe source path")
        argv = [shlex.split(line) for line in commands]
        require(all(a and a[0] in {"javac", "java", "jar", "jdeps", "jlink", "image/bin/java"}
                    for a in argv), qid + ": unexpected tool")
        prepared.append((case, files, argv))
    return prepared

def evaluate(expect, stages):
    last = stages[-1]
    kind = expect["kind"]
    if kind == "compile_error":
        return (last["argv"][0] == "javac" and last["exit"] != 0
                and re.search(expect["pattern"], last["stderr"]) is not None)
    if kind == "runtime_error":
        return (last["argv"][0] in {"java", "image/bin/java"} and last["exit"] != 0
                and last["stdout"] == expect.get("stdout", "")
                and re.search(expect["pattern"], last["stderr"]) is not None)
    if kind == "launch_error":
        return (last["argv"][0] == "java" and last["exit"] != 0
                and re.search(expect["pattern"], last["stdout"] + last["stderr"]) is not None)
    if last["exit"] != 0:
        return False
    if kind == "stdout":
        return last["stdout"] == expect["value"] and not last["stderr"].strip()
    if kind == "tool_output":
        return (re.search(expect["pattern"], last["stdout"]) is not None
                and not (expect.get("forbidden") and re.search(expect["forbidden"], last["stdout"])))
    if kind == "module_list":
        return set(last["stdout"].strip().split(",")) == set(expect["modules"])
    if kind == "linked_modules":
        names = {line.split("@", 1)[0] for line in last["stdout"].splitlines() if line.strip()}
        return names == set(expect["modules"])
    raise ValueError("Unknown expectation " + kind)

def execute(case, files, argv):
    result = {"id": case["id"], "variant_sha256": digest({"files": files, "argv": argv}),
              "transfer_sha256": digest(case["transfer"]), "expected": case["expected"], "stages": []}
    try:
        with tempfile.TemporaryDirectory(prefix="j11-transfer-") as temp:
            work = Path(temp)
            for name, source in files.items():
                path = work / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(source + "\n", encoding="utf-8")
            for i, cmd in enumerate(argv):
                actual = list(cmd)
                if actual[0] == "javac":
                    actual[1:1] = ["-encoding", "UTF-8", "-XDrawDiagnostics"]
                proc = invoke(actual, work)
                result["stages"].append({"argv": actual, "exit": proc.returncode,
                                         "stdout": proc.stdout, "stderr": proc.stderr})
                if proc.returncode:
                    break
            stages = result["stages"]
            # A failure must occur on its intended phase, never a failed prior packaging stage.
            kind = case["expected"]["kind"]
            reached = (len(stages) == len(argv) or kind == "compile_error")
            result["pass"] = bool(reached and evaluate(case["expected"], stages))
    except (OSError, subprocess.TimeoutExpired, ValueError) as exc:
        result.update({"pass": False, "error": str(exc)})
    return result

def main():
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    require(not os.getenv("GITHUB_SHA") or sha == os.environ["GITHUB_SHA"], "exact SHA mismatch")
    cases = prepare()
    if sys.argv[1:] == ["--validate-only"]:
        print("J11 structural transfer binding: 70/70 (no execution)")
        return 0
    require(not sys.argv[1:], "unsupported argument")
    require(sys.platform.startswith("linux"), "Linux required")
    javac = invoke(["javac", "-version"], ROOT)
    java = invoke(["java", "-version"], ROOT)
    require(javac.returncode == 0 and re.search(r"javac 25(?:[.\s+\-]|$)", javac.stdout + javac.stderr),
            "JDK 25 compiler required")
    require(java.returncode == 0 and re.search(r'version "25(?:[.\s+\-]|")', java.stdout + java.stderr),
            "JDK 25 runtime required")
    results = []
    for case, files, argv in cases:
        result = execute(case, files, argv)
        results.append(result)
        print(case["id"], "PASS" if result["pass"] else "FAIL", flush=True)
    report = {"head_sha": sha, "jdk": (javac.stdout + javac.stderr).strip(),
              "platform": sys.platform, "isolated_workspaces": True,
              "manifest_sha256": hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),
              "total": len(results), "passed": sum(x["pass"] for x in results), "cases": results}
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("J11 exact transfers: %d/%d" % (report["passed"], report["total"]))
    return 0 if report["passed"] == report["total"] else 1

if __name__ == "__main__":
    sys.exit(main())
