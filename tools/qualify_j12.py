#!/usr/bin/env python3
"""Standard release matrix and explicitly isolated preview probes on JDK 25."""
import json, pathlib, re, subprocess, tempfile, sys
root=pathlib.Path(__file__).resolve().parents[1]
module=root/"tracks/ocp-java25/modules/J12"
version=subprocess.check_output(["javac","-version"],text=True,stderr=subprocess.STDOUT).strip()
if not re.match(r"javac 25(?:[.\s+-]|$)",version): sys.exit(version)
cases=json.loads((module/"qualification-cases.json").read_text(encoding="utf-8"))

# Preview experiments are explicitly isolated; never enable preview in a standard case.
preview_ids={"OCP25-J12-016-R46-PREVIEW","OCP25-J12-017-R46-PREVIEW"}
if len({c["id"] for c in cases})!=len(cases): sys.exit("Duplicate case ID")
if {c["id"] for c in cases if c.get("mode")=="preview-isolation"}!=preview_ids: sys.exit("Preview isolation inventory mismatch")
for c in cases:
    enabled=[s for s in c["steps"] if "--enable-preview" in s["argv"]]
    if c["id"] in preview_ids:
        if len(enabled)!=2 or enabled[0]["argv"][0]!="javac" or "--release" not in enabled[0]["argv"] or enabled[0]["argv"][enabled[0]["argv"].index("--release")+1]!="25" or enabled[1]["argv"][0]!="java": sys.exit("Invalid preview experiment "+c["id"])
    elif enabled: sys.exit("Preview enabled in standard case "+c["id"])
q=(module/"questions.en.md").read_text(encoding="utf-8")
a=(module/"answers.en-ru.md").read_text(encoding="utf-8")
pat=r"^## (OCP25-J12-\d{3})$"
qb=re.split(pat,q,flags=re.M); ab=re.split(pat,a,flags=re.M)
ids=qb[1::2]
if len(ids)!=80 or len(set(ids))!=80 or ids!=ab[1::2] or set(ids)!={c["questionId"] for c in cases}: sys.exit("ID mismatch")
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
        results.append({"id":c["id"],"questionId":c["questionId"],"mode":c.get("mode","standard"),"pass":ok,"details":details})
        print(c["id"],"PASS" if ok else "FAIL",json.dumps(details,ensure_ascii=False)[-1200:] if not ok else "",flush=True)
report={"jdk":version,"total":len(results),"passed":sum(x["pass"] for x in results),"cases":results}
report["standard_total"]=sum(x["mode"]=="standard" for x in results)
report["standard_passed"]=sum(x["mode"]=="standard" and x["pass"] for x in results)
report["preview_total"]=sum(x["mode"]=="preview-isolation" for x in results)
report["preview_passed"]=sum(x["mode"]=="preview-isolation" and x["pass"] for x in results)
(root/"j12-qualification-report.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(f'{report["passed"]}/{report["total"]} passed')
sys.exit(0 if report["passed"]==report["total"] else 1)
