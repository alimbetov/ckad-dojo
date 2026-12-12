"""Local-only Spring timed exam HTML; only active public DTO reaches rendering."""
from html import escape
import json
import math
import secrets
from pathlib import Path
from answer_review import answer_option_html, review_legend
from spring_timed_exam import LETTERS

ROOT=Path(__file__).resolve().parents[1]/"tracks"/"spring-professional"
BASE="/spring/exam"

def h(v):return escape(str(v),quote=True)

def hidden(name,value):
    return f'<input type="hidden" name="{h(name)}" value="{h(value)}">'

def fields(workspace,state):
    return hidden("csrf",workspace.session.csrf)+hidden("revision",state["revision"])

SCRIPT="""<script>
(() => {
 const clock=document.getElementById('spring-clock');
 if(clock){
  const start=performance.now(), seconds=Number(clock.dataset.seconds);
  const tick=()=>{const left=Math.max(0,Math.ceil(seconds-(performance.now()-start)/1000));
   clock.textContent=String(Math.floor(left/60)).padStart(3,'0')+':'+String(left%60).padStart(2,'0');
   if(left===0){location.reload();return;} setTimeout(tick,250);};
  tick();
 }
 const form=document.getElementById('spring-exam-form');
 if(form){
  const boxes=Array.from(form.querySelectorAll('input[name=choice]'));
  const max=Number(form.dataset.count);
  const update=()=>{const n=boxes.filter(b=>b.checked).length;
   boxes.forEach(b=>{if(b.type==='checkbox')b.disabled=!b.checked&&n>=max;});
   document.getElementById('spring-selection').textContent=n+' / '+max+' selected';};
  boxes.forEach(b=>b.addEventListener('change',update)); update();
 }
})();
</script>"""

def header(state,title):
    seconds=math.ceil(state["remaining_seconds"])
    r=state["review"]
    return (f'<header class="exam-header"><div class="bar"><h1>{h(title)}</h1>'
            f'<span class="timer" id="spring-clock" data-seconds="{state["remaining_seconds"]}" aria-label="Time remaining">{seconds//60:03}:{seconds%60:02}</span></div>'
            f'<p>Complete: {r["complete"]}/{r["total"]} · Partial: {r["partial"]} · Unanswered: {r["unanswered"]} · Flagged: {r["flagged"]}</p>'
            '<p class="muted">Draft practice — no official scaled score or readiness claim.</p></header>')

def parse_path(path):
    parts=path.split("/")
    if len(parts) not in (5,6) or parts[1:4]!=["spring","exam","attempt"] or not parts[4]:
        raise KeyError(path)
    if len(parts)==6 and parts[5]!="review":raise KeyError(path)
    return parts[4],len(parts)==6

def exam_get(workspace,page,path):
    exam=workspace.timed()
    if path==BASE:
        body='<h1>Spring Timed Exam</h1><p>60 questions · 130 minutes · English · Draft practice only.</p>'
        body+=f'<form method="post" action="{BASE}/start">{hidden("csrf",workspace.session.csrf)}<button>Start / Resume timed exam</button></form>'
        body+='<p class="muted">Save or navigate before closing the tab. Unsaved selections are not persisted. The timer continues during restart.</p><section><h2>Timed exam history</h2>'
        for row in exam.history():
            body+=f'<p><a href="{BASE}/attempt/{h(row["id"])}">{"Completed exam" if row["finished"] else "Resume active exam"}</a></p>'
        return page("Spring timed exam",body+'</section><p><a href="/spring">Return to Spring practice</a></p>')
    aid,review=parse_path(path)
    state=exam.state(aid)
    url=f'{BASE}/attempt/{h(aid)}'
    if state["status"]=="FINISHED":
        return page("Spring exam results",render_result(exam.result(aid)))
    common=fields(workspace,state)
    if review:
        body=header(state,"Review before submission")
        body+='<section><p>Unanswered and partial selections score zero.</p><div class="table-scroll"><table><tr><th>Question</th><th>Status</th><th>Flag</th></tr>'
        for row in state["review"]["rows"]:
            i=row["index"]
            body+=f'<tr data-state="{h(row["state"])}"><td><form method="post" action="{url}">{common}<button name="goto" value="{i}" aria-label="Open question {i+1}">{i+1}</button></form></td><td>{h(row["state"])}</td><td>{"Flagged" if row["flagged"] else "—"}</td></tr>'
        body+=f'</table></div></section><section><form method="post" action="{url}">{common}<label><input type="checkbox" name="confirm" value="1" required> I confirm final submission</label> <button name="submit" value="1">Submit exam</button></form></section>'
        return page("Spring exam review",body+SCRIPT)
    i=state["position"];q=state["question"];count=q["select_count"]
    body=header(state,f'Spring — Question {i+1}/{state["total"]}')
    body+=f'<form id="spring-exam-form" data-count="{count}" method="post" action="{url}">{common}{hidden("index",i)}<div class="workspace"><section>'
    body+=f'<p>Choose {count} answer{"s" if count!=1 else ""}. <span id="spring-selection" aria-live="polite"></span></p><p style="white-space:pre-wrap">{h(q["prompt"])}</p>'
    for letter,value in q["options"].items():
        checked=" checked" if letter in state["selected"] else ""
        typ="radio" if count==1 else "checkbox"
        body+=f'<label class="option"><input type="{typ}" name="choice" value="{h(letter)}"{checked}>{h(letter)}. {h(value)}</label>'
    checked=" checked" if state["flagged"] else ""
    body+=f'<p><label><input type="checkbox" name="flag" value="1"{checked}> Mark for review</label></p><div class="bar">'
    if i>0:body+=f'<button name="next" value="{i-1}">Previous</button>'
    body+=f'<button name="next" value="{i}">Save answer</button><button name="clear" value="1">Clear answer</button>'
    if i+1<state["total"]:body+=f'<button name="next" value="{i+1}">Next</button>'
    body+='<button name="review" value="1">Review before submission</button></div></section><aside><section><h2>Question navigator</h2><div class="nav">'
    for row in state["review"]["rows"]:
        j=row["index"];cls=("done " if row["state"]=="complete" else "partial " if row["state"]=="partial" else "")+("flagged " if row["flagged"] else "")+("current" if i==j else "")
        current=' aria-current="step"' if i==j else ''
        body+=f'<button class="{cls.strip()}" name="next" value="{j}" aria-label="Question {j+1}, {h(row["state"])}"{current}>{j+1}</button>'
    body+='</div></section></aside></div></form>'
    return page("Spring exam question",body+SCRIPT)

def render_result(result):
    body=f'<h1>Result — {result["correct"]}/{result["total"]} ({result["percent"]:.0f}%)</h1><p class="warn">Draft practice only — NOT eligible for independent readiness. Not a Broadcom scaled score.</p><p>{h(result["completion"])} · Elapsed: {int(result["elapsed"]//60)} min</p>'
    body+='<section><h2>Provisional objective results</h2><table><tr><th>Objective</th><th>Correct</th></tr>'
    for objective,(n,total) in sorted(result["objectives"].items()):
        body+=f'<tr><td>{h(objective)}</td><td>{n}/{total}</td></tr>'
    body+='</table></section><section><h2>Answer review — EN/RU</h2>'+review_legend()
    for i,row in enumerate(result["details"],1):
        q=row["question"];body+=f'<details><summary>{i}. {h(q["id"])} — {"Correct" if row["correct"] else "Incorrect"}</summary>'
        body+=f'<p>{h(q["prompt"]["en"])}</p><p>{h(q["prompt"]["ru"])}</p>'
        for j,letter in enumerate(LETTERS):
            body+=answer_option_html(letter,h(q["options"]["en"][j])+" / "+h(q["options"]["ru"][j]),j in q["correct"],letter in row["selected"])
        for lang,label in (("en","Explanation (English)"),("ru","Пояснение (Русский)")):
            e=q["explanation"][lang];body+=f'<h3>{label}</h3><p>{h(e["rule"])}</p>'
            for field in ("reasoning","example"):
                if e.get(field):body+=f'<p>{h(e[field])}</p>'
            body+='<ol>'+''.join(f'<li>{h(x)}</li>' for x in e["options"])+'</ol><p>'+h(e["transfer"])+'</p>'
        body+='<p>'+h(q["reference"])+'</p></details>'
    return body+'</section><a class="btn" href="/spring/exam">Return to timed exam</a>'

def one(f,key):
    values=f.get(key)
    if not isinstance(values,list) or len(values)!=1:raise ValueError("Invalid form field")
    return values[0]

def exam_post(workspace,path,f):
    exam=workspace.timed()
    if path==BASE+"/start":
        routing=json.loads((ROOT/"r2-objective-map.json").read_text(encoding="utf-8"))
        return BASE+"/attempt/"+exam.start(workspace.seed,routing,secrets.randbits(64))
    aid,review=parse_path(path)
    if review:raise ValueError("Invalid submission path")
    url=BASE+"/attempt/"+aid
    state=exam.state(aid)
    if state["status"]=="FINISHED":return url
    rev=int(one(f,"revision"))
    if "submit" in f:
        if one(f,"submit")!="1" or one(f,"confirm")!="1":raise ValueError("Confirmation required")
        exam.finish(aid,expected_revision=rev)
    elif "goto" in f:
        exam.navigate(aid,int(one(f,"goto")),expected_revision=rev)
    else:
        i=int(one(f,"index"));nxt=int(one(f,"next")) if "next" in f else i
        accepted=exam.save(aid,i,[] if "clear" in f else f.get("choice",[]),
                           expected_revision=rev,flag="flag" in f,position=nxt)
        if accepted and "review" in f:return url+"/review"
    return url
