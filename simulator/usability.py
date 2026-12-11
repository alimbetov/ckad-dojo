"""Presentation helpers; no answer keys rendered in active exam UI."""
from collections import Counter
from html import escape

UX_CSS = """
body{line-height:1.55}
main{max-width:1280px}
h1,h2,h3{line-height:1.3;letter-spacing:-.015em}
h1{font-size:clamp(24px,3vw,32px)}
section{box-shadow:0 2px 8px #17203308}
button,.btn{font-weight:600;min-height:44px}
button:hover,.btn:hover{filter:brightness(.93)}
select{font:inherit;color:var(--ink);background:white;border:1px solid #9caabd;border-radius:6px;padding:6px 9px;max-width:100%}
label.option{min-height:48px;padding:14px 16px;line-height:1.55;cursor:pointer}
label.option:hover{border-color:#7f9cc1}
input[type=radio],input[type=checkbox]{accent-color:#245b9e;width:18px;height:18px}
.dojo-quick{border-top:4px solid var(--blue);background:#fff}
.dojo-resume,.dojo-jumps{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}
.dojo-jumps a{border:1px solid var(--edge);border-radius:6px;padding:7px 10px;text-decoration:none}
.dojo-mode-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.dojo-mode-grid .generated-form{border:1px solid var(--edge);border-radius:8px;padding:14px;min-width:0}
.dojo-mode-grid .generated-form h3{margin-top:0}
.dojo-result-metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:12px 0}
.dojo-result-metrics div{border:1px solid var(--edge);border-radius:8px;padding:12px;overflow-wrap:anywhere}
.dojo-result-metrics strong{display:block;font-size:26px;line-height:1.2}
.dojo-result-metrics .metric-correct strong{color:#165b33}
.dojo-result-metrics .metric-wrong strong{color:#922636}
.review-tools{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:12px 0}
.review-tools button{background:#fff;color:var(--ink);border:1px solid #9caabd;padding:8px 12px;min-height:42px}
.review-tools button[aria-pressed=true]{background:var(--blue);color:white;border-color:var(--blue)}
.answer-review>details{border:1px solid var(--edge);border-radius:8px;padding:12px;margin:10px 0;background:#fff}
.answer-review>details>summary{font-weight:650;overflow-wrap:anywhere}
.answer-review>details[open]>summary{margin-bottom:12px}
@media(max-width:800px){.dojo-mode-grid{grid-template-columns:1fr}.exam-actions .right{flex:1}.exam-actions .right button{flex:1 1 auto}label.option{padding:12px}.dojo-result-metrics div{padding:8px}.dojo-result-metrics strong{font-size:22px}}
@media(max-width:450px){.dojo-result-metrics{grid-template-columns:1fr}.dojo-resume a{width:100%}.review-tools button{flex:1 1 auto}}
"""

def question_state(correct,answered):
    return "correct" if correct else "wrong" if answered else "blank"

def result_metrics(states):
    counts=Counter(states)
    return ('<div class="dojo-result-metrics">'
            f'<div class="metric-correct"><strong>{counts["correct"]}</strong>Correct / Верно</div>'
            f'<div class="metric-wrong"><strong>{counts["wrong"]}</strong>Incorrect / Ошибки</div>'
            f'<div><strong>{counts["blank"]}</strong>Unanswered / Пропущено</div></div>')

def review_tools(states):
    counts=Counter(states)
    labels=[("all",len(states),"All / Все"),("wrong",counts["wrong"],"Errors / Ошибки"),("blank",counts["blank"],"Unanswered / Пропущено"),("correct",counts["correct"],"Correct / Верно")]
    body='<div class="review-tools" hidden aria-label="Result filters / Фильтры результатов">'
    for key,n,label in labels:
        body+=f'<button type="button" data-review-filter="{key}" aria-pressed="{str(key=="all").lower()}">{escape(label)} ({n})</button>'
    body+='<button type="button" data-review-action="expand">Expand visible / Раскрыть</button><button type="button" data-review-action="collapse">Collapse / Свернуть</button></div>'
    return body+'<p class="muted" data-review-count aria-live="polite" hidden></p>'

def review_script():
    return """<script>
(()=>{for(const root of document.querySelectorAll("[data-review-root]")){
const tools=root.querySelector(".review-tools");
const rows=[...root.querySelectorAll(":scope > details[data-review-kind]")];
const buttons=[...tools.querySelectorAll("[data-review-filter]")];
const count=root.querySelector("[data-review-count]");
function filter(key){for(const row of rows)row.hidden=key!=="all"&&row.dataset.reviewKind!==key;
for(const button of buttons)button.setAttribute("aria-pressed",String(button.dataset.reviewFilter===key));
count.textContent="Shown / Показано: "+rows.filter(r=>!r.hidden).length+" / "+rows.length;}
for(const button of buttons)button.addEventListener("click",()=>filter(button.dataset.reviewFilter));
for(const button of tools.querySelectorAll("[data-review-action]"))button.addEventListener("click",()=>{for(const row of rows)if(!row.hidden)row.open=button.dataset.reviewAction==="expand";});
tools.hidden=false;count.hidden=false;filter("all");
}})();
</script>"""

def spring_selection(seed,history,size,module):
    if size not in ("10","20","50","all") or module not in {"all",*(q["module"] for q in seed)}:
        raise ValueError("Invalid Spring practice configuration")
    pool=[q for q in seed if module=="all" or q["module"]==module]
    seen={q["id"] for a in history if a["finished"] for q in a["questions"]}
    pool=sorted(pool,key=lambda q:q["id"] in seen)
    return pool if size=="all" else pool[:int(size)]
