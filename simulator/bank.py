"""Canonical Markdown loader and mechanical audit."""
from pathlib import Path
import json
import re
from collections import Counter
import random

ROOT=Path(__file__).resolve().parents[1]
TRACK=ROOT/"tracks/ocp-java25"
TARGETS=(80,80,90,90,100,110,70,70,90,70,70,80)
HEAD=re.compile(r"^## (OCP25-J\d{2}-\d{3})[ \t]*$",re.M)
OPT=re.compile(r"^- ([A-F])\. \x60(.*)\x60$",re.M)
KEY=re.compile(r"\*\*Correct answer: ([A-F](?:, [A-F])*) — (.*?)\*\*")
def blocks(path):
    p=HEAD.split(path.read_text(encoding="utf-8"))
    ids=p[1::2]
    if not ids or len(ids)!=len(set(ids)): raise ValueError(f"Invalid headings: {path}")
    return dict(zip(ids,p[2::2]))
def item(qid,q,a):
    pairs=OPT.findall(q); opts=dict(pairs); k=KEY.search(a)
    if not k or len(opts)!=len(pairs) or not 4<=len(opts)<=6: raise ValueError(qid+": options/key")
    keys=k[1].split(", ")
    if len(set(keys))!=len(keys) or not set(keys)<=opts.keys() or "; ".join(opts[x] for x in keys)!=k[2]:
        raise ValueError(qid+": key text mismatch")
    enmark="### Explanation (English)"
    rumark="### Пояснение (Русский)"
    if enmark not in a or rumark not in a: raise ValueError(qid+": bilingual markers")
    en,ru=a.split(enmark,1)[1].split(rumark,1)
    ru=re.split(r"\n\*\*Verification expectation:|\n---\s*$",ru,maxsplit=1)[0]
    if not en.strip() or not ru.strip(): raise ValueError(qid+": empty explanation")
    level=re.search(r"\*\*Difficulty:\*\*\s*(L[1-5]|Foundation|Intermediate|Advanced)",a)
    prompt=re.sub(r"\n---\s*$","",OPT.sub("",q)).strip()
    if not prompt: raise ValueError(qid+": empty prompt")
    return dict(id=qid,module=qid.split("-")[1],prompt=prompt,options=opts,correct=keys,
                en=en.strip(),ru=ru.strip(),level=level[1] if level else "UNCLASSIFIED",
                topic=(re.search(r"\*\*Topic:\*\*\s*([^\n·]+)",a).group(1).strip() if re.search(r"\*\*Topic:\*\*\s*([^\n·]+)",a) else qid.split("-")[1]),
                rule=(re.search(r"\*\*(?:Rule|Reference):\*\*\s*([^\n·]+)",a).group(1).strip() if re.search(r"\*\*(?:Rule|Reference):\*\*\s*([^\n·]+)",a) else ""),
                rule_anchor=bool(re.search(r"\*\*(?:Rule|Reference):\*\*",a)))
def load_bank(track=TRACK):
    items=[]; case_count=0
    for i,target in enumerate(TARGETS,1):
        m=f"J{i:02}"; d=track/"modules"/m; q={}; a={}
        for p in (("","advanced-","exam-") if i==1 else ("",)):
            for dest,s in ((q,"questions.en.md"),(a,"answers.en-ru.md")):
                b=blocks(d/(p+s))
                if dest.keys()&b.keys(): raise ValueError(m+": duplicate partitions")
                dest.update(b)
        ids={f"OCP25-{m}-{j:03}" for j in range(1,target+1)}
        if q.keys()!=ids or a.keys()!=ids: raise ValueError(m+": inventory")
        cases=json.loads((d/"qualification-cases.json").read_text(encoding="utf-8"))
        if {x["questionId"] for x in cases}!=ids or len({x["id"] for x in cases})!=len(cases):
            raise ValueError(m+": case coverage")
        case_count+=len(cases);items.extend(item(k,q[k],a[k]) for k in sorted(ids))
    return items,case_count
def audit(items,cases):
    return dict(status="STRUCTURAL_ONLY",questions=len(items),cases=cases,bilingual_pairs=len(items),
        multi_select=sum(len(x["correct"])>1 for x in items),
        difficulty=dict(Counter(x["level"] for x in items)),
        missing_inline_rule_anchor=[x["id"] for x in items if not x["rule_anchor"]],
        short_explanation_flags=[x["id"] for x in items if min(len(x["en"]),len(x["ru"]))<100],
        independent_reviewed=0)
def practice_forms(items):
    # Five disjoint forms, sampled from the existing study bank, not independent mocks.
    rng=random.Random(83125);forms=[[] for _ in range(5)]
    for i in range(1,13):
        pool=[x for x in items if x["module"]==f"J{i:02}"]
        rng.shuffle(pool); count=5 if i in (6,12) else 4
        if len(pool)<count*5: raise ValueError("Insufficient bank inventory")
        for j,form in enumerate(forms): form.extend(pool[j*count:(j+1)*count])
    for f in forms: rng.shuffle(f)
    assert all(len(f)==50 for f in forms)
    assert len({x["id"] for f in forms for x in f})==250
    return forms
if __name__=="__main__":
    items,cases=load_bank()
    print(json.dumps(audit(items,cases),ensure_ascii=False,indent=2))
