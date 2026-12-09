#!/usr/bin/env python3
"""Isolated multi-file JPMS/tool/JDBC qualification on JDK 25."""
import json, pathlib, re, subprocess, tempfile, sys
root=pathlib.Path(__file__).resolve().parents[1]
module=root/"tracks/ocp-java25/modules/J11"
version=subprocess.check_output(["javac","-version"],text=True,stderr=subprocess.STDOUT).strip()
if not re.match(r"javac 25(?:[.\s+-]|$)",version): sys.exit(version)
cases=json.loads((module/"qualification-cases.json").read_text(encoding="utf-8"))
q=(module/"questions.en.md").read_text(encoding="utf-8")
a=(module/"answers.en-ru.md").read_text(encoding="utf-8")
pat=r"^## (OCP25-J11-\d{3})$"
qb=re.split(pat,q,flags=re.M); ab=re.split(pat,a,flags=re.M)
ids=qb[1::2]
if len(ids)!=70 or len(set(ids))!=70 or ids!=ab[1::2] or set(ids)!={c["questionId"] for c in cases}: sys.exit("ID mismatch")
for i in range(1,len(qb),2):
    opts=dict(re.findall(r"^- ([A-F])\. `(.*)`$",qb[i+1],re.M))
    key=re.search(r"\*\*Correct answer: ([A-F](?:, [A-F])*) — (.*?)\*\*",ab[i+1])
    if not key or "; ".join(opts[k] for k in key[1].split(", "))!=key[2] or "### Explanation (English)" not in ab[i+1] or "### Пояснение (Русский)" not in ab[i+1]: sys.exit("Key mismatch "+qb[i])
if sum(len(re.search(r'\*\*Correct answer: ([A-F](?:, [A-F])*) —',ab[i+1]).group(1).split(', '))>1 for i in range(1,len(ab),2))!=8: sys.exit('Multi-select inventory mismatch')
results=[]
for c in cases:
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)
        for name,code in c["files"].items():
            target=p/name
            if not target.resolve().is_relative_to(p.resolve()): sys.exit("Invalid fixture path")
            target.parent.mkdir(parents=True,exist_ok=True);target.write_text(code,encoding="utf-8")
        details=[];ok=True
        for s in c["steps"]:
            try:
                run=subprocess.run(s["argv"],cwd=d,capture_output=True,text=True,timeout=120)
                actual=run.stdout.rstrip("\n")
                passed=(run.returncode!=0 if s["fail"] else run.returncode==0)
                if s["stdout"] is not None: passed &= actual==s["stdout"]
                if "contains" in s: passed &= s["contains"] in actual
                if "stderrContains" in s: passed &= s["stderrContains"] in run.stderr
                details.append({"argv":s["argv"],"exit":run.returncode,"stdout":actual,"stderr":run.stderr[-2000:],"pass":bool(passed)})
                if not passed: ok=False;break
            except subprocess.TimeoutExpired:
                ok=False;details.append({"timeout":s["argv"]});break
        results.append({"id":c["id"],"questionId":c["questionId"],"pass":ok,"details":details})
        print(c["id"],"PASS" if ok else "FAIL",json.dumps(details,ensure_ascii=False)[-1200:] if not ok else "",flush=True)
report={"jdk":version,"total":len(results),"passed":sum(x["pass"] for x in results),"cases":results}
(root/"j11-qualification-report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(f'{report["passed"]}/{report["total"]} passed')
sys.exit(0 if report["passed"]==report["total"] else 1)
