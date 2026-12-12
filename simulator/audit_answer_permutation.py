"""Conservative canonical answer permutation preflight, not semantic approval."""
import hashlib
import json
import re
from collections import Counter
from bank import load_bank,TRACK,TARGETS
from learning import revision
from localization import load_translations,translation_for

FENCE=re.compile(r"\x60{3}[\s\S]*?\x60{3}")
RULES={
    "letter-ref":re.compile(r"\b(?:option|answer|choice|statement|alternative|item)s?\s+(?:[A-F]\b|\([A-F]\))|(?:вариант|ответ|утверждение|пункт)[а-яё]*\s+(?:[A-FА-Е]\b|\([A-FА-Е]\))",re.I),
    "relative-ref":re.compile(r"\b(?:all|none|both|either|neither|any)\s+(?:of\s+)?(?:the\s+)?(?:above|below|preceding|following|other|previous)\b|(?:все|оба|обе|ни один|ни одна|любой)\s+(?:из\s+)?(?:выше|ниже|предыдущ|перечисленн|остальн|указанн)",re.I),
    "ordinal-ref":re.compile(r"\b(?:first|second|third|fourth|last|next|previous)\s+(?:answer|option|choice|statement|alternative)s?\b|(?:перв|втор|трет|четверт|последн|предыдущ|следующ)[а-яё]*\s+(?:вариант|ответ|утверждени)",re.I),
    "paired-labels":re.compile(r"^(?:[A-F]\s*(?:and|or|,|&|/)\s*[A-F]|[А-Е]\s*(?:и|или|,)\s*[А-Е])(?:\s|$)"),
}
# These are narrowly scoped editorial dispositions, not blanket exclusions.
# If the matching text or the relevant source context changes, review again.
def disposition(q,field,value,rule,match):
    if (q["id"]=="OCP25-J01-037" and field=="en_prompt" and rule=="relative-ref"
        and match=="All of the following" and value.strip()=="All of the following replacements for the comment compile EXCEPT which one? Assume each replacement is independent."
        and "// replacement" in q["prompt"]):
        return "All replacements independent; no position-sensitive alternative."
    if (q["id"]=="OCP25-J06-077" and field in ("en_D","ru_D") and rule=="paired-labels" and value=="A,C"
        and "Collectors.joining()" in q["prompt"] and q["options"]=={"A":"Compilation fails","B":"AC","C":"ac","D":"A,C"}
        and q["correct"]==["B"]):
        return "Literal stdout distractor, not a reference to answers A and C."
    return None

def audit_question(q,t):
    if t is None:
        return [{"field":"translation","rule":"missing-or-stale","match":"","disposition":None}]
    fields={"en_prompt":FENCE.sub("",q["prompt"]),"ru_prompt":FENCE.sub("",t["prompt_ru"])}
    fields.update({"en_"+k:v for k,v in q["options"].items()})
    fields.update({"ru_"+k:v for k,v in t["options_ru"].items()})
    findings=[]
    for field,value in fields.items():
        for rule,pattern in RULES.items():
            for m in pattern.finditer(value):
                findings.append(dict(field=field,rule=rule,match=m[0],disposition=disposition(q,field,value,rule,m[0])))
    for lang,options in (("en",q["options"]),("ru",t["options_ru"])):
        if len(set(options.values()))!=len(options):
            findings.append(dict(field=lang,rule="duplicate-option-text",match="",disposition=None))
    return findings

def audit(items,translations):
    rows=[]
    for q in sorted(items,key=lambda q:q["id"]):
        t=translation_for(q,translations)
        findings=audit_question(q,t)
        localization_digest=(hashlib.sha256(json.dumps(t,sort_keys=True,ensure_ascii=False).encode()).hexdigest() if t else None)
        rows.append(dict(id=q["id"],revision=revision(q),translation_sha256=localization_digest,options=len(q["options"]),multi_select=len(q["correct"])>1,findings=findings,
            status="HOLD" if any(f["disposition"] is None for f in findings) else "PREFLIGHT_CLEAR"))
    return dict(schema=1,status="HEURISTIC_PREFLIGHT_ONLY",questions=len(rows),options=sum(r["options"] for r in rows),multi_select=sum(r["multi_select"] for r in rows),
        counts=dict(Counter(r["status"] for r in rows)),flagged_questions=sum(bool(r["findings"]) for r in rows),rows=rows)

if __name__=="__main__":
    items,_=load_bank()
    report=audit(items,load_translations(items))
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if report["questions"]!=sum(TARGETS) or report["counts"].get("HOLD",0):
        raise SystemExit(1)
