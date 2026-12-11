"""Structural bilingual audit. Does not certify natural-language semantics."""
import json
from collections import Counter
from bank import load_bank
from knowledge import load_interactive_pairs
from localization import load_translations,translation_for,blocks
from code_display import block_presentation
from app import localized_prompt,localized_option
from audit_code import CodeTexts
from learning import revision

def audit(items,translations):
    problems=[];modules=Counter();statuses=Counter();options=0;code_blocks=0
    canonical=0;canonical_options=0;unchanged=0
    before=[revision(q) for q in items]
    for q in items:
        i=q["id"];t=translation_for(q,translations)
        if i.startswith("OCP25-"):
            canonical+=1;canonical_options+=len(q["options"])
        options+=len(q["options"])
        if not t:problems.append(dict(id=i,reason="MISSING_OR_STALE"));continue
        modules[q["module"]]+=1;statuses[t["status"]]+=1
        if not any("\u0400"<=c<="\u04ff" for c in t["prompt_ru"]):
            problems.append(dict(id=i,reason="NO_RUSSIAN_PROSE"))
        if list(q["options"])!=list(t["options_ru"]) or len(set(t["options_ru"].values()))!=len(q["options"]):
            problems.append(dict(id=i,reason="OPTION_ID_OR_COLLISION"))
        expected=[]
        for lang,source in blocks(q["prompt"]):
            code_blocks+=1
            formatted,_=block_presentation(source,lang or "code",q["prompt"]+"\n"+t["prompt_ru"])
            expected.extend([formatted,source] if formatted!=source else [source])
        parser=CodeTexts();parser.feed(localized_prompt(q,t))
        if parser.values!=expected:problems.append(dict(id=i,reason="RENDER_CODE_MISMATCH"))
        for k,v in q["options"].items():
            ru=t["options_ru"][k]
            if ru==v:unchanged+=1
            localized_option(v,ru)
    if [revision(q) for q in items]!=before:problems.append(dict(reason="REVISION_MUTATION"))
    return dict(status="STRUCTURAL_PASS" if not problems else "STRUCTURAL_FAIL",
                questions=len(items),canonical_questions=canonical,options=options,canonical_options=canonical_options,
                code_blocks=code_blocks,unchanged_options=unchanged,modules=dict(modules),
                translation_status=dict(statuses),independent_reviewed=0,problems=problems,
                limitations="Source binding, option identity and rendered code only; no independent semantic review or guarantee of translation correctness.")

def main():
    items,cases=load_bank()
    items=[*items,*(p["variant"] for p in load_interactive_pairs(items).values())]
    r=audit(items,load_translations(items));r["cases"]=cases
    print(json.dumps(r,ensure_ascii=False,indent=2))
    if r["problems"] or r["questions"]!=1669:raise SystemExit(1)

if __name__=="__main__":main()
