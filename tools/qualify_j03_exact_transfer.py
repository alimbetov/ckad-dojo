#!/usr/bin/env python3
"""Exact J03 transfer exercise qualification; not independent semantic review."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"simulator"))
from bank import load_bank,TRACK
from j01_transfer import core_source
MANIFEST=TRACK/"expert/qualification/j03/audit-r710c-exact-transfer.json"
REPORT=ROOT/"j03-exact-transfer-report.json"

def invoke(argv,cwd):
    env={k:v for k,v in os.environ.items() if k not in {"CLASSPATH","JAVA_TOOL_OPTIONS","JDK_JAVA_OPTIONS","_JAVA_OPTIONS","JDK_JAVAC_OPTIONS"}}
    env.update({"LC_ALL":"C.UTF-8","TZ":"UTC"})
    return subprocess.run(argv,cwd=cwd,env=env,capture_output=True,text=True,encoding="utf-8",timeout=30)

def main():
    sha=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    if os.getenv("GITHUB_SHA") and os.getenv("GITHUB_SHA")!=sha:raise SystemExit("Exact SHA mismatch")
    items,_=load_bank()
    byid={q["id"]:q for q in items if q["module"]=="J03"}
    data=json.loads(MANIFEST.read_text(encoding="utf-8"))
    cases=data["cases"]
    if data["schema"]!=1 or len(cases)!=90 or {c["id"] for c in cases}!=set(byid):raise SystemExit("J03 inventory drift")
    prepared=[(c,core_source(byid[c["id"]],c,"J03")) for c in cases]
    if sys.argv[1:]==["--validate-only"]:
        print("J03 structural binding: 90/90");return 0
    if sys.argv[1:]:raise SystemExit("Unsupported argument")
    javac=invoke(["javac","-version"],ROOT)
    java=invoke(["java","-version"],ROOT)
    if javac.returncode or java.returncode or not re.search(r"javac 25(?:[.\s+\-]|$)",javac.stdout+javac.stderr) or not re.search(r'version "25(?:[.\s+\-]|")',java.stdout+java.stderr):raise SystemExit("JDK 25 required")
    results=[]
    for c,source in prepared:
        e=c["expected"];kind=e["kind"]
        result={"id":c["id"],"source_sha256":hashlib.sha256(source.encode()).hexdigest(),"expected":e}
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp);(d/"Test.java").write_text(source,encoding="utf-8")
            comp=invoke(["javac","--release","25","-encoding","UTF-8","-XDrawDiagnostics","Test.java"],d)
            result.update(compile_exit=comp.returncode,diagnostics=comp.stderr)
            if kind=="compile_error":
                ok=comp.returncode!=0 and bool(re.search(e["diagnostic"],comp.stderr))
            elif comp.returncode:
                ok=False
            else:
                run=invoke(["java","-cp",str(d),"Test"],d)
                result.update(stdout=run.stdout,stderr=run.stderr,exit=run.returncode)
                if kind=="exception":
                    match=re.search(r'^Exception in thread "main" [\w.$]+\.([\w$]+)(?::|\s|$)',run.stderr,re.M)
                    ok=run.returncode!=0 and bool(match and match.group(1)==e["exception"]) and run.stdout==e["stdout"]
                elif kind=="stdout":
                    ok=run.returncode==0 and not run.stderr.strip() and run.stdout==e["stdout"]
                elif kind=="stdout_pattern":
                    if c["id"]!="OCP25-J03-086" or e["pattern"]!=r"Test\$B@[0-9a-f]+":raise ValueError("Unapproved variable output contract")
                    ok=run.returncode==0 and not run.stderr.strip() and bool(re.fullmatch(e["pattern"],run.stdout))
                elif kind=="allowed_stdout":
                    ok=run.returncode==0 and not run.stderr.strip() and run.stdout in e["values"]
                else:raise ValueError("Unknown expectation "+kind)
            result["pass"]=bool(ok)
            results.append(result)
            print(c["id"],"PASS" if ok else "FAIL",flush=True)
            if not ok:print(json.dumps(result,ensure_ascii=False),flush=True)
    report={"head_sha":sha,"compiler":(javac.stdout+javac.stderr).strip(),"runtime":(java.stdout+java.stderr).strip(),"manifest_sha256":hashlib.sha256(MANIFEST.read_bytes()).hexdigest(),"total":len(results),"passed":sum(x["pass"] for x in results),"cases":results}
    REPORT.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print("J03 exact transfers: %d/%d"%(report["passed"],report["total"]))
    return 0 if report["passed"]==90 else 1
if __name__=="__main__":sys.exit(main())
