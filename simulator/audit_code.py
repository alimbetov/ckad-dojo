"""Audit every loaded question, option and explanation without changing bank data."""
import json
from collections import Counter
from html.parser import HTMLParser
from bank import load_bank
from knowledge import load_interactive_pairs
from learning import revision
from code_display import FENCE,block_presentation,text_inventory,lex
from app import prompt_html

class CodeTexts(HTMLParser):
    def __init__(self):
        super().__init__();self.active=False;self.buffer=[];self.values=[]
    def handle_starttag(self,tag,attrs):
        if tag=="pre":self.active=True;self.buffer=[]
    def handle_endtag(self,tag):
        if tag=="pre":self.values.append("".join(self.buffer));self.active=False
    def handle_data(self,data):
        if self.active:self.buffer.append(data)

def audit(items):
    totals=Counter();modules={};fields={k:Counter() for k in ("prompt","en","ru")}
    source_before=json.dumps(items,ensure_ascii=False,sort_keys=True)
    problems=[];preserved=[];question_count=0;option_count=0
    for q in items:
        question_count+=1;module=modules.setdefault(q["module"],Counter())
        option_count+=len(q["options"])
        for field in fields:
            text=q[field];counts=text_inventory(text)
            fields[field].update(counts);totals.update(counts);module.update(counts)
            expected=[]
            for i,m in enumerate(FENCE.finditer(text),1):
                source=m[2];out,status=block_presentation(source,m[1] or "code",text)
                if status!="FORMATTED":preserved.append(dict(id=q["id"],field=field,block=i,language=m[1] or "code",reason=status))
                if out!=source:
                    if [t[0] for t in lex(source)]!=[t[0] for t in lex(out)]:
                        problems.append(dict(id=q["id"],field=field,block=i,reason="TOKEN_CHANGE"))
                    expected.extend([out,source])
                else:expected.append(source)
            parser=CodeTexts();parser.feed(prompt_html(text))
            if parser.values!=expected:problems.append(dict(id=q["id"],field=field,reason="RENDER_TEXT_MISMATCH"))
    if json.dumps(items,ensure_ascii=False,sort_keys=True)!=source_before:raise AssertionError("Bank mutation")
    return dict(questions=question_count,fields_scanned=question_count*3,options_counted=option_count,
                totals=dict(totals),fields={k:dict(v) for k,v in fields.items()},
                modules={k:dict(v) for k,v in modules.items()},preserved=preserved,problems=problems,
                status="RENDER_AUDIT_PASS" if not problems else "RENDER_AUDIT_FAIL",
                limitations="Lexical and HTML text checks; not a Java parser, manual visual audit, or proof of semantic equivalence. Unmarked prose is not guessed as code. Options remain exact plain text.")

def main():
    items,cases=load_bank()
    r=audit(items);r["cases"]=cases;r["paired"]=audit([p["variant"] for p in load_interactive_pairs(items).values()])
    print(json.dumps(r,ensure_ascii=False,indent=2))
    if r["problems"] or r["paired"]["problems"]:raise SystemExit(1)

if __name__=="__main__":main()
