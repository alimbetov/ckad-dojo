"""Local-only server-rendered exam UI. No external requests or JS frameworks."""
import argparse
import os
import re
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlparse,parse_qs
from html import escape
import secrets
import time
from pathlib import Path
from bank import load_bank,practice_forms,full_bank_forms,TARGETS
from engine import Store,score,review_summary,review_rows,REVIEW_FILTERS,StaleAttempt,form_label,LEGACY_FORM_COUNT
from learning import Learning,CATEGORIES,revision
from coverage_stats import bank_coverage
from generation import MODES,SIZES,EXPERT_LEVELS,configuration,generate,latest_outcomes
from timing import view_stamp,verify_view,timing_stats
from mastery import mastery_report,STATES,CONFIDENCES
from knowledge import load_interactive_pairs,reference_graph,pair_report,configuration as pair_configuration,TRANSFER_FORM
from study import study_plan,plan_config,retention_report,PLAN_FORM,PRIORITIES
from datetime import datetime
from academy import Academy, PersonalSpring, expert_html
from spring_exam_web import exam_get, exam_post
from navigation import NAV_CSS, navigation_html, catalog_html
from motivation_ux import UX_CSS as MOT_UX_CSS, launch as motivation_launch, overview as motivation_overview, reward as motivation_reward
from motivation_visual import VISUAL_CSS,THEME_CSS,THEME_CONTROL,THEME_BOOT,THEME_SCRIPT,header as motivation_header
from answer_review import REVIEW_CSS, answer_option_html, review_legend
from usability import UX_CSS, review_tools, review_script, question_state, result_metrics, spring_selection
from mastery_zones import ZONE_CSS, java_evidence, zone_overview, zone_detail, spring_evidence
from certification_dashboard import DESIGN_CSS, dashboard_html, galaxy_html
from design_workspaces import WORKSPACE_CSS, FOCUS_SCRIPT, heatmap_html, code_lab_html
from certification_analytics import ANALYTICS_CSS, analytics_html
from qualification_registry import registry_snapshot
from code_display import FENCE,block_html,inline_html
from localization import load_translations,translation_for,paired_parts,LEARNING_FORMS
from answer_permutation import FIELD,display_options,display_choices,canonical_choices,permutation

CSS="""*{box-sizing:border-box}body{font:16px system-ui,sans-serif;color:#172033;background:#f4f6fa;margin:0}main{max-width:1050px;margin:30px auto;padding:0 20px}h1{font-size:26px}h2{font-size:20px}section{background:white;border:1px solid #d9e0eb;border-radius:12px;padding:22px;margin:16px 0}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px ui-monospace,monospace;background:#f2f4f8;padding:16px;border-radius:6px}button,.btn{display:inline-block;background:#245b9e;color:white;padding:10px 16px;border:0;border-radius:7px;text-decoration:none;cursor:pointer;font:inherit}button.secondary{background:#506078}label.option{display:flex;gap:12px;align-items:flex-start;padding:12px;border:1px solid #d9e0eb;border-radius:6px;margin:10px 0;overflow-wrap:anywhere}label.option input{margin-top:5px;flex:none}.nav{display:flex;flex-wrap:wrap;gap:7px}.nav button{padding:7px 11px;background:#65758b}.nav button.done{background:#28734f}.nav button.partial{background:#245b9e}.nav button.current{outline:3px solid #111827}.nav button.flagged{border:2px solid #b97500}.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}.muted{color:#56657b}.warn{background:#fff6e1;border:1px solid #e8c97c;padding:12px;border-radius:6px}.ok{color:#17603b}.bad{color:#a22c30}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:9px;border-bottom:1px solid #d9e0eb}a{color:#245b9e}.timer{font:700 23px monospace}details{padding:12px 0;border-bottom:1px solid #d9e0eb}summary{cursor:pointer}"""
CSS+="""
:root{color-scheme:light;--ink:#172033;--subtle:#56657b;--edge:#d9e0eb;--blue:#245b9e}
main{max-width:1400px}
[hidden]{display:none!important}
.generated-form{border-top:1px solid var(--edge);padding:12px 0}.generated-form fieldset{min-width:0;max-width:100%}.generated-form button{max-width:100%;white-space:normal}
.exam-header{position:sticky;top:0;z-index:3;background:#f4f6fa;border-bottom:1px solid var(--edge);padding:10px 0 13px}
.exam-header h1{margin:0;font-size:clamp(19px,2.2vw,26px)}
.exam-clock{font-variant-numeric:tabular-nums}
.exam-clock.urgent{color:#a22c30}
.exam-progress{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:12px;font-size:14px}
.progress-track{height:6px;border-radius:4px;background:#d9e0eb;overflow:hidden;margin-top:8px}
.progress-fill{height:100%;background:#28734f}
.workspace{display:grid;grid-template-columns:minmax(0,1fr) minmax(230px,300px);gap:18px;align-items:start}
.workspace section{min-width:0}
.workspace aside{position:sticky;top:138px;min-width:0}
.workspace .nav{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:7px}
.workspace .nav button{min-height:42px;padding:6px;position:relative}
.workspace .nav button.flagged::after{content:"";position:absolute;right:3px;top:3px;width:6px;height:6px;border-radius:50%;background:#ffcf70}
.workspace .nav button.current{outline-offset:2px}
.code-frame{margin:12px 0;border:1px solid #d9e0eb;border-radius:7px;overflow:hidden;background:#f2f4f8}
.code-label{font:12px ui-monospace,monospace;color:#56657b;padding:7px 12px;border-bottom:1px solid #d9e0eb}
.code-frame pre{margin:0;white-space:pre;overflow-x:auto;overflow-wrap:normal;border-radius:0;font-size:var(--code-font,14px);line-height:1.65;font-family:Consolas,"Liberation Mono",ui-monospace,monospace}
.code-label{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap}
.code-original-toggle{font:12px system-ui,sans-serif;display:flex;align-items:center;gap:5px;cursor:pointer}
.code-frame .source-original{display:none}
.code-frame:has(.code-original-toggle input:checked) .source-formatted{display:none}
.code-frame:has(.code-original-toggle input:checked) .source-original{display:block}
.code-frame{background:#fff;border-color:#d2d8e2}
.code-label{background:#f3f5f8;color:#4b5563}
.code-frame pre{background:#fff;color:#1f2937;padding:12px 14px 12px 0;tab-size:4}
.code-frame code{font:inherit}
.code-line::before{content:attr(data-line);display:inline-block;width:3.2em;margin-right:1em;text-align:right;padding-right:.65em;border-right:1px solid #e3e6eb;color:#748094;user-select:none}
.tok-kw{color:#0033a0;font-weight:600}.tok-string{color:#06733a}.tok-number{color:#174bad}.tok-comment{color:#626f7e;font-style:italic}.tok-attr{color:#75420c}
.inline-code{font:0.94em Consolas,"Liberation Mono",monospace;background:#edf1f7;color:#24344e;padding:1px 4px;border-radius:4px;overflow-wrap:anywhere;white-space:pre-wrap}
.explanation{line-height:1.65;overflow-wrap:anywhere}
.answer-review,.answer-review details,.expert-lesson{min-width:0;max-width:100%;overflow-wrap:anywhere}
.answer-review select,.answer-review button{max-width:100%;white-space:normal}
.answer-review .code-frame{max-width:100%}
@media(max-width:450px){.answer-review .expert-lesson{padding:10px}}
.explanation p{margin:8px 0 13px}
.explanation h4{margin:18px 0 8px;color:#334155}
.language-toolbar{margin:10px 0;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.language-toolbar select{font:inherit;padding:5px 8px}
.study-ru{color:#24344e}.study-ru[lang=ru]{line-height:1.55}
.option-text{min-width:0;overflow-wrap:anywhere}
.option-text [data-study-lang]{display:block}
.translation-note{font-size:13px;color:#56657b}
.exam-actions{display:flex;gap:8px;flex-wrap:wrap;align-items:center;justify-content:space-between;margin-top:20px}
.exam-actions .right{display:flex;gap:8px;flex-wrap:wrap}
button:focus-visible,a:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid #1d4ed8;outline-offset:3px}
button:disabled{opacity:.5;cursor:not-allowed}
label.option:has(input:checked){border-color:#245b9e;background:#edf5ff}
label.option:focus-within{outline:2px solid #245b9e}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}
.filters a{border:1px solid var(--edge);border-radius:6px;padding:8px 10px;text-decoration:none;background:white;color:var(--ink)}
.filters a[aria-current=page]{border-color:var(--blue);color:white;background:var(--blue)}
.table-scroll{overflow-x:auto}
.table-scroll table{min-width:450px}
.link-button{background:transparent;color:#245b9e;padding:4px 8px;text-decoration:underline}
.review-status{font-weight:600}
.review-status.complete{color:#17603b}
.review-status.partial{color:#245b9e}
.review-status.unanswered{color:#56657b}
.exam-help{font-size:13px;line-height:1.5;color:var(--subtle)}
@media(max-width:800px){main{padding:0 12px;margin:12px auto}.workspace{grid-template-columns:1fr;gap:0}.workspace aside{position:static}.workspace .nav{grid-template-columns:repeat(10,minmax(0,1fr))}.exam-header{position:static}section{padding:14px}.exam-actions{justify-content:flex-start}}
@media(max-width:450px){.workspace .nav{grid-template-columns:repeat(5,minmax(0,1fr))}.exam-header .bar{align-items:flex-start}}
@media(prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
"""
CSS += NAV_CSS + REVIEW_CSS + UX_CSS + ZONE_CSS + DESIGN_CSS + WORKSPACE_CSS + ANALYTICS_CSS + MOT_UX_CSS + VISUAL_CSS + THEME_CSS
def h(x):return escape(str(x),quote=True)
def page(title,body):
    if '<header class="exam-header">' in body:body+=FOCUS_SCRIPT
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+h(title)+'</title>'+THEME_BOOT+'<style>'+CSS+'</style></head><body><main><div class="bar dojo-brand"><a href="/">CERT DOJO</a><span class="muted">LOCAL PRACTICE</span>'+THEME_CONTROL+'</div><!--dojo-navigation-->'+body+THEME_SCRIPT+'</main></body></html>'
def prompt_html(text):
    """Safe shared rendering for prompt and both post-submit explanation fields."""
    def prose(s):
        if not s.strip():return ""
        parts=[]
        for paragraph in re.split(r"\n\s*\n",s.strip()):
            if re.fullmatch(r"\*\*[^\n]+\*\*",paragraph):
                parts.append(f'<p><strong>{inline_html(paragraph[2:-2])}</strong></p>')
            elif re.fullmatch(r"#{3,4} [^\n]+",paragraph):
                parts.append(f'<h4>{inline_html(paragraph.split(" ",1)[1])}</h4>')
            else:parts.append(f'<p style="white-space:pre-wrap">{inline_html(paragraph)}</p>')
        return "".join(parts)
    out=[];last=0
    for match in FENCE.finditer(text):
        out.append(prose(text[last:match.start()]))
        out.append(block_html(match[2],match[1] or "code",text))
        last=match.end()
    out.append(prose(text[last:]))
    return "".join(out)
def hidden(k,v):return f'<input type="hidden" name="{h(k)}" value="{h(v)}">'
def csrf(token):return hidden("csrf",token)
def coverage_html(c):
    body=f'<section><h2>Current bank coverage</h2><p>Assigned: {c["assigned"]}/{c["total"]} · Finalized: {c["finalized"]}/{c["total"]} · Answered: {c["answered"]}/{c["total"]} · Correct at least once: {c["correct"]}/{c["total"]} · Correct and sure at least once: {c["confident"]}/{c["total"]}</p>'
    body+='<p class="muted">Counts are unique current question revisions across modes. Active selections do not count as answered until finalization. Correct once and self-reported confidence do not establish mastery.</p><div class="table-scroll"><table><tr><th>Module</th><th>Assigned</th><th>Answered</th><th>Correct once</th><th>Correct &amp; sure</th></tr>'
    for m,g in sorted(c["modules"].items()):
        body+=f'<tr><td>{h(m)}</td><td>{g["assigned"]}/{g["total"]}</td><td>{g["answered"]}/{g["total"]}</td><td>{g["correct"]}/{g["total"]}</td><td>{g["confident"]}/{g["total"]}</td></tr>'
    return body+'</table></div></section>'

def generation_html(items,history,token):
    expert=sum(q.get("level") in EXPERT_LEVELS for q in items)
    latest=latest_outcomes(items,history)
    mistakes=sum(not ok or conf in ("GUESS","UNSURE") for ok,conf,_ in latest.values())
    body='<section id="exam-modes"><h2>Intelligent exam generation</h2><p>Study-bank practice only. Generated forms can overlap previous attempts. Random and expert forms prefer unassigned current revisions within module quotas.</p><div class="dojo-mode-grid">'
    for mode,label,description in (("module","Module Exam","Choose one or more modules."),("expert","Expert Exam",f"{expert} available L4–L5 questions."),("balanced","Random Balanced Exam","Proportional module quotas from the current bank."),("mistakes","Mistakes &amp; Guesses Exam",f"{mistakes} eligible current questions; latest wrong or uncertain outcome.")):
        body+=f'<form method="post" action="/generate" class="generated-form">{csrf(token)}{hidden("mode",mode)}<h3>{label}</h3><p>{description}</p>'
        if mode=="module":
            body+='<fieldset><legend>Modules</legend>'
            for module in sorted({q["module"] for q in items}):
                body+=f'<label style="display:inline-block;margin:5px"><input type="checkbox" name="modules" value="{h(module)}"> {h(module)}</label>'
            body+='</fieldset>'
        body+='<label>Questions <select name="size"><option>10</option><option>20</option><option selected>50</option></select></label> '
        body+=f'<button>{"Start / Resume "+label}</button></form>'
    return body+'</div><p class="muted">2m 24s per question (50 = 120 min). Mistakes mode may contain fewer than requested questions; no unrelated filler. No paid-exam readiness claim.</p></section>'

def home(store,token,learning=None,items=(),full_forms=(),translations=None,pairs=None):
    history=store.history()
    body='<h1>OCP Java 25 — Exam Simulator</h1><p><a class="btn" href="/study">Daily study plan</a> <a class="btn" href="/mastery">Mastery dashboard</a> <a class="btn" href="/knowledge">Knowledge &amp; paired practice</a></p><p class="warn">Practice forms use the existing study bank. They are not unseen, independently qualified mock exams and cannot establish paid-exam readiness.</p>'
    active_attempts=[a for a in history if a["finished"] is None]
    body+='<section class="dojo-quick"><h2>Start or continue / Начать или продолжить</h2>'
    if active_attempts:
        body+='<div class="dojo-resume">'
        for a in active_attempts[:5]:
            state=review_summary(a)
            body+=f'<a class="btn" href="/attempt/{h(a["id"])}">Resume / Продолжить: {h(form_label(a["form"]))} · {state["complete"]}/{len(a["questions"])}</a>'
        body+='</div>'
    body+='<div class="dojo-jumps"><a href="#exam-modes">Exam modes / Режимы</a><a href="#marathon">Marathon / Марафон</a><a href="#attempt-history">History / История</a></div>'
    if learning is not None:
        d=learning.dashboard(items)
        body+=f'<h3>Adaptive learning</h3><p>Due: {d["due"]} · Scheduled: {d["scheduled"]} · Review cycle completed: {d["mastered"]}</p>'
        for n in (10,20):
            body+=f'<form method="post" action="/adaptive" style="display:inline-block;margin:5px">{csrf(token)}{hidden("size",n)}<button>Adaptive {n} questions</button></form>'
        body+='<p><a href="/learning">Learning analytics & error journal</a></p>'
    body+='</section>'
    if items:
        body+=zone_overview(java_evidence(items,history,store.clock(),pairs),"/zones")
    body+='<section><h2>Practice forms</h2><p>50 questions · 120 minutes · exact-set scoring for multiple answers · English only during the attempt.</p>'
    for i in range(1,6):
        body+=f'<form method="post" action="/start" style="display:inline-block;margin:5px">{csrf(token)}{hidden("form",i)}<button>Start form {i}</button></form>'
    body+='</section>'
    if items:
        body+=f'<section><h2>Learning Mode — EN / RU / EN + RU</h2><p>Russian question translations: {sum(q["id"] in (translations or {}) for q in items)}/{len(items)}. Draft translations are for study, not official exam wording. Full bank marathon, Module Exam, Mistakes and adaptive learning support language selection; unavailable translations fall back to English. Legacy practice forms, Expert and Random Balanced remain English-only.</p></section>'
    if full_forms:
        body+='<section id="marathon"><h2>Full bank marathon</h2><p>20 disjoint study forms × 50 questions = all 1,000 questions. Each form has 120 minutes. The five legacy forms overlap this bank; none are independent mock exams.</p><div class="table-scroll"><table><tr><th>Form</th><th>Current content status</th><th>Action</th></tr>'
        for j,form in enumerate(full_forms,LEGACY_FORM_COUNT+1):
            attempts=[a for a in history if a["form"]==j]
            active=next((a for a in attempts if a["finished"] is None),None)
            current=[(q["id"],revision(q)) for q in form]
            finished=next((a for a in attempts if a["finished"] is not None and [(q["id"],revision(q)) for q in a["questions"]]==current),None)
            if active is not None:
                old=[(q["id"],revision(q)) for q in active["questions"]]!=current
                status="In progress — previous content" if old else "In progress"
                action=f'<a class="btn" href="/attempt/{active["id"]}">Resume</a>'
            else:
                status=f'Completed — {score(finished)["correct"]}/50' if finished else "Updated — not completed" if attempts else "Not started"
                action=f'<form method="post" action="/start">{csrf(token)}{hidden("form",j)}<button>{"Retake" if finished else "Start"}</button></form>'
            body+=f'<tr><td>{h(form_label(j))}</td><td>{h(status)}</td><td>{action}</td></tr>'
        body+='</table></div></section>'
    if items:
        body+=generation_html(items,history,token)
        body+=coverage_html(bank_coverage(items,history))
    body+='<section id="attempt-history"><h2>Attempt history</h2>'
    for a in history:
        url=f'/attempt/{a["id"]}'
        name=form_label(a["form"])
        total=len(a["questions"])
        if a["finished"] is None:
            status=review_summary(a)
            label=f'Resume {name} — {status["complete"]}/{total} complete · {status["partial"]} partial'
        else:label=f'{name} — {score(a)["correct"]}/{total} — practice only'
        body+=f'<p><a href="{url}">{h(label)}</a></p>'
    return learning_ui_page("Exam Dojo",body+'</section>')
EXAM_SCRIPT=r"""<script>
(()=>{const clock=document.getElementById("clock");
if(clock){const end=performance.now()+Number(clock.dataset.seconds)*1000;
let expired=false;function tick(){const s=Math.max(0,Math.ceil((end-performance.now())/1000));
clock.textContent=String(Math.floor(s/60)).padStart(3,"0")+":"+String(s%60).padStart(2,"0");
clock.classList.toggle("urgent",s<=300);if(s===0&&!expired){expired=true;location.reload();}}
tick();setInterval(tick,250);}
const full=document.getElementById("fullscreen");if(full&&document.fullscreenEnabled){full.hidden=false;
full.addEventListener("click",async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen();}catch(e){full.textContent="Fullscreen unavailable";}});
document.addEventListener("fullscreenchange",()=>{full.textContent=document.fullscreenElement?"Exit fullscreen":"Fullscreen";});}
const font=document.getElementById("code-size");if(font){try{const v=sessionStorage.getItem("dojo-code-font");if(["12","14","16","18"].includes(v))font.value=v;}catch(e){}
function resize(){document.documentElement.style.setProperty("--code-font",font.value+"px");try{sessionStorage.setItem("dojo-code-font",font.value);}catch(e){}}
font.addEventListener("change",resize);resize();}
const language=document.getElementById("learning-language");
const ruUI={
"Learning Mode":"Режим обучения","Code size":"Размер кода","Previous":"Назад","Next":"Далее",
"Clear answer":"Очистить ответ","Save answer":"Сохранить ответ","Mark for review":"Отметить для проверки",
"Confidence":"Уверенность","Not recorded":"Не указана","Sure":"Уверен","Unsure":"Сомневаюсь","Guess":"Угадываю",
"Question navigator":"Навигация по вопросам","Review exam":"Проверить экзамен",
"Review before submission":"Проверка перед сдачей","Review questions":"Проверка вопросов",
"Final submission":"Окончательная сдача","I confirm final submission":"Подтверждаю окончательную сдачу",
"Submit exam":"Завершить экзамен","Return to questions":"Вернуться к вопросам",
"Question":"Вопрос","Status":"Статус","Review":"Отметка","Flagged":"Отмечен",
"complete":"завершён","partial":"частичный","unanswered":"без ответа",
"UNSET":"Не указана","SURE":"Уверен","UNSURE":"Сомневаюсь","GUESS":"Угадываю",
"Incomplete selections and unanswered questions score zero. You may return to any question while time remains.":"Неполные ответы и пропущенные вопросы оцениваются в ноль. Пока осталось время, можно вернуться к любому вопросу.",
"Submission is final. Answer keys become visible only after submission or timeout.":"Сдача окончательна. Ответы становятся доступны только после сдачи или истечения времени.",
"No questions match this filter.":"Нет вопросов, соответствующих фильтру.",
"Green: complete · blue: partial · gray: unanswered · amber dot: flagged. Alt + Left/Right navigates outside form inputs. Navigation saves the current answer; use Save before leaving.":"Зелёный: завершён · синий: частичный · серый: без ответа · жёлтая точка: отмечен. Alt + ←/→ — переход вне полей ввода. Навигация сохраняет текущий ответ; перед выходом нажмите «Сохранить ответ»."
};
Object.assign(ruUI,{"LOCAL PRACTICE":"ЛОКАЛЬНАЯ ПРАКТИКА","Daily study plan":"Ежедневный план","Mastery dashboard":"Освоение знаний","Knowledge & paired practice":"Правила и парные задания","Learning analytics & error journal":"Аналитика и журнал ошибок","Learning analytics":"Аналитика обучения","Mastery dashboard & confidence calibration":"Освоение и калибровка уверенности","Daily study plan & retention":"План и удержание знаний","OCP Java 25 — Exam Simulator":"OCP Java 25 — симулятор экзамена","Practice forms":"Тренировочные экзамены","Full bank marathon":"Марафон всего банка","Intelligent exam generation":"Генерация экзаменов","Module Exam":"Экзамен по модулям","Expert Exam":"Экспертный экзамен","Random Balanced Exam":"Случайный сбалансированный экзамен","Mistakes & Guesses Exam":"Ошибки и догадки","Adaptive learning":"Адаптивное обучение","Attempt history":"История попыток","Start":"Начать","Resume":"Продолжить","Retake":"Пройти снова","Questions":"Вопросы","Module":"Модуль","Form":"Вариант","Action":"Действие","Current content status":"Статус текущей редакции","Current bank coverage":"Охват текущего банка","Assigned":"Назначено","Answered":"Отвечено","Correct once":"Верно хотя бы раз","Correct & sure":"Верно и уверенно","Domain results":"Результаты по модулям","Incorrect":"Неверно","Attempt analysis":"Анализ попытки","Answer review — EN/RU":"Разбор ответов — EN/RU","Error category":"Категория ошибки","Save category":"Сохранить категорию","Return to paired practice":"К парным заданиям","Review queue":"Очередь повторения","Module accuracy — current revisions":"Точность по модулям — текущие редакции","First attempt":"Первая попытка","All attempts":"Все попытки","Topic accuracy (first attempts, current revisions)":"Точность по темам (первые попытки, текущие редакции)","Topic":"Тема","Error categories (self-reported)":"Категории ошибок (самооценка)","Observed time by module — current revisions":"Наблюдаемое время по модулям — текущие редакции","Timed samples":"Замеры времени","Mean seconds":"Среднее, сек.","Review schedule":"График повторения","Stage":"Этап","Due (local)":"Срок (местное время)","Mistakes":"Ошибки","Error journal (last 100, including historical revisions)":"Журнал ошибок (последние 100, включая старые редакции)","Current bank mastery":"Освоение текущего банка","State":"Состояние","Module mastery":"Освоение модулей","Attempted":"Попытки","First correct":"Верно с первого раза","Learning":"Изучается","Understood":"Понято","Retained":"Закреплено","Due":"К повторению","Topic mastery":"Освоение тем","Confidence calibration":"Калибровка уверенности","Correct / answered":"Верно / отвечено","Observed accuracy":"Наблюдаемая точность","Question evidence":"Доказательства по вопросам","Filter":"Фильтр","Correct / attempts":"Верно / попытки","Recall chain":"Цепочка повторений","Next review":"Следующее повторение","Explicit paired exercises":"Явные парные задания","Concept / source":"Концепция / источник","Source state":"Состояние источника","Pair result":"Результат пары","Resume pair":"Продолжить пару","Start pair":"Начать пару","Study source":"Изучить источник","Latest result":"Последний результат","Rule reference graph":"Граф ссылок на правила","Module / topic":"Модуль / тема","Reference":"Ссылка","Question IDs":"ID вопросов","Answered / retained":"Отвечено / закреплено","Recommended canonical session":"Рекомендуемая основная сессия","Question limit":"Лимит вопросов","Preview":"Предпросмотр","Resume study plan":"Продолжить план","Start study plan":"Начать план","Priority":"Приоритет","Ready":"Доступно","Deferred":"Отложено","Question / module":"Вопрос / модуль","Reason":"Причина","Optional P5 paired practice":"Дополнительная парная практика P5","Knowledge retention analytics":"Аналитика удержания знаний","Interval":"Интервал","Checks":"Проверки","Confident correct":"Верно и уверенно","Blank":"Пропуск","Retention by module":"Удержание по модулям","Current retained":"Актуально закреплено","Overdue retained":"Просрочено","Due now":"Доступно сейчас","Delayed correct / checks":"Верно после интервала / проверки","Regressions":"Регрессии","Not started":"Не начато","In progress":"В процессе","Choose one or more modules.":"Выберите один или несколько модулей."});
const prefixes={"Complete":"Завершено","Partial":"Частично","Unanswered":"Без ответа","Flagged":"Отмечено","All":"Все","Incomplete":"Незавершённые","Unsure / Guess":"Сомнение / догадка"};
function translateUI(s){
 const v=s.trim();let x=ruUI[v];
 if(!x){
 if(/^Start form \d+$/.test(v))x=v.replace("Start form","Начать вариант");
 else if(/^Adaptive \d+ questions$/.test(v))x=v.replace("Adaptive ","Адаптивные ").replace(" questions"," вопросов");
 else if(/^Start \/ Resume /.test(v)){const name=v.slice(15);x="Начать / продолжить "+(ruUI[name]||name);}
 else if(/^Result — /.test(v))x=v.replace("Result — ","Результат — ");
 else if(/^Full bank \d+$/.test(v))x=v.replace("Full bank","Весь банк");
 else if(/^\d+\. OCP25-.* — (Correct|Incorrect)$/.test(v))x=v.replace(/Correct$|Incorrect$/,m=>ruUI[m]||m);
 }
 if(!x){
 let m=v.match(/^(.*?)(: \d+(?:\/\d+)?| \(\d+\))$/);
 if(m&&prefixes[m[1]])x=prefixes[m[1]]+m[2];
 else if(/^Choose \d+ answers?\.$/.test(v)){const n=Number(v.match(/\d+/)[0]);x="Выберите "+n+(n===1?" ответ.":n>=2&&n<=4?" ответа.":" ответов.");}
 else if(/^(?:.* — )?Question \d+(?:\/\d+)?$/.test(v))x=v.replace("Question ","Вопрос ");
 }
 return x?s.replace(v,x):s;
}
// Only application chrome: never traverse question text, choice text or code.
const chrome=[];
if(language){
 const selectors="main > h1,main > .bar > span,main > p > a,main > section h3,main > section > p > a,main > section .btn,main > section details summary,.exam-header h1,.exam-progress span,.language-toolbar strong,#exam-form .bar strong,#exam-form .bar label,#exam-form section[aria-label='Current question'] > p.muted,#exam-form label:has(input[name='flag']),#exam-form label:has(select[name='confidence']),#exam-form .exam-actions button,#exam-form aside h2,#exam-form aside p.exam-help,#exam-form aside button[name='review'],main > section h2,main > section > p,main > section .filters a,main > section th,main > section td:not(:has(form)),main > section button,main > section label";
 const seen=new Set();
 for(const el of document.querySelectorAll(selectors)){
 const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT);
 let node;while(node=walker.nextNode()){
 if(seen.has(node)||node.parentElement.closest("[data-study-lang],.code-frame,.option-text,#selection-count,.explanation"))continue;
 seen.add(node);chrome.push([node,node.nodeValue]);
 }
 }
}
function russianUI(){return language&&language.value!=="en";}
function localizeChrome(){for(const [node,original] of chrome)node.nodeValue=russianUI()?translateUI(original):original;
 document.documentElement.lang=russianUI()?"ru":"en";
 const selected=document.getElementById("selection-count");
 if(selected){selected.textContent=selected.textContent.replace(/ selected$| выбрано$/,russianUI()?" выбрано":" selected");}
}

if(language){
const allowed=["en","ru","both"];
try{const saved=localStorage.getItem("dojo-learning-language");if(allowed.includes(saved))language.value=saved;}catch(e){}
function applyLanguage(){
const mode=language.value;
for(const node of document.querySelectorAll("[data-study-lang]")){
const lang=node.dataset.studyLang;
node.hidden=lang==="missing"?mode==="en":lang==="en-fallback"?false:mode!=="both"&&mode!==lang;
}
localizeChrome();
try{localStorage.setItem("dojo-learning-language",mode);}catch(e){}
}
language.addEventListener("change",applyLanguage);applyLanguage();
}
const form=document.getElementById("exam-form");if(form){let dirty=false,submitting=false;
form.addEventListener("change",()=>{dirty=true;});form.addEventListener("submit",()=>{submitting=true;});
window.addEventListener("beforeunload",e=>{if(dirty&&!submitting&&clock&&!clock.classList.contains("expired")){e.preventDefault();e.returnValue="";}});
const cap=Number(form.dataset.answerCount);const choices=[...form.querySelectorAll('input[name="choice"]')];
const selected=document.getElementById("selection-count");function update(){const n=choices.filter(x=>x.checked).length;
if(selected)selected.textContent=n+" / "+cap+(russianUI()?" выбрано":" selected");if(cap>1)for(const x of choices)x.disabled=!x.checked&&n>=cap;}
for(const x of choices)x.addEventListener("change",update);update();
document.addEventListener("keydown",e=>{if(!e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.repeat||e.target.matches("input,textarea,select,[contenteditable]"))return;
const id=e.key==="ArrowLeft"?"previous":e.key==="ArrowRight"?"next-question":null;
const button=id&&document.getElementById(id);if(button){e.preventDefault();button.click();}});}
})();
</script>"""
# Suppress unsaved-change dialog only for an actual timeout reload.
EXAM_SCRIPT=EXAM_SCRIPT.replace('expired=true;location.reload();','expired=true;clock.classList.add("expired");location.reload();')

def exam_header(a,heading,now):
    s=review_summary(a);seconds=max(0,a["deadline"]-now)
    whole=int(seconds+0.999999);timer=f"{whole//60:03}:{whole%60:02}"
    return (f'<header class="exam-header"><div class="bar"><h1>{h(heading)}</h1><div class="bar">'
            f'<span class="timer exam-clock" id="clock" data-seconds="{seconds}" aria-label="Time remaining">{timer}</span>'
            '<button type="button" class="secondary" id="fullscreen" hidden>Fullscreen</button></div></div>'
            f'<div class="exam-progress"><span>Complete: {s["complete"]}/{s["total"]}</span><span>Partial: {s["partial"]}</span>'
            f'<span>Unanswered: {s["unanswered"]}</span><span>Flagged: {s["flagged"]}</span></div>'
            f'<div class="progress-track" role="progressbar" aria-label="Complete questions" aria-valuemin="0" aria-valuemax="{s["total"]}" aria-valuenow="{s["complete"]}">'
            f'<div class="progress-fill" style="width:{100*s["complete"]/s["total"]:.1f}%"></div></div></header>')

def revision_field(a):
    return hidden("revision",a["revision"])

def language_span(text,lang,block=False,visible=True):
    tag="div" if block else "span"
    actual="ru" if lang in ("ru","missing") else "en"
    return f'<{tag} data-study-lang="{lang}" lang="{actual}" class="study-{actual}"{"" if visible else " hidden"}>{text}</{tag}>'

def ui_toolbar():
    return '<div class="language-toolbar"><strong>Learning Mode</strong><label>Language / Язык <select id="learning-language"><option value="en">EN</option><option value="ru">RU</option><option value="both">EN + RU</option></select></label></div>'

def learning_ui_page(title,body):
    return page(title,ui_toolbar()+body+EXAM_SCRIPT)

def localized_prompt(q,t):
    if not t:return language_span(prompt_html(q["prompt"]),"en-fallback",True)
    out=[]
    for kind,x,y in paired_parts(q["prompt"],t["prompt_ru"]):
        if kind=="code":out.append(block_html(y,x,q["prompt"]+"\n"+t["prompt_ru"]))
        else:
            if x.strip():out.append(language_span(prompt_html(x),"en",True))
            if y.strip():out.append(language_span(prompt_html(y),"ru",True,False))
    return "".join(out)

def localized_option(v,ru):
    if ru==v:return h(v)
    return language_span(h(v),"en")+language_span(h(ru),"ru",visible=False)

def question(a,index,token,now,translations=None):
    q=a["questions"][index];selected=a["answers"].get(str(index),[])
    total=len(a["questions"]);name=form_label(a["form"])
    if a.get("generation",{}).get("modules"):name+=" — "+", ".join(a["generation"]["modules"])
    url=f'/attempt/{a["id"]}';count=len(q["correct"])
    body=exam_header(a,f'{name} — Question {index+1}/{total}',now)
    learning_mode=a["form"] in LEARNING_FORMS
    t=translation_for(q,translations) if learning_mode else None
    if learning_mode:
        body+='<div class="language-toolbar"><strong>Learning Mode</strong><label>Language / Язык <select id="learning-language"><option value="en">EN</option><option value="ru">RU</option><option value="both">EN + RU</option></select></label>'
        if t:
            if t["status"]=="DRAFT_TRANSLATION":body+='<span class="translation-note">RU draft · перевод ожидает независимой проверки</span>'
        else:
            body+=language_span("Русский перевод пока недоступен. Показан английский оригинал.","missing",visible=False)
        body+='</div>'
    body+=f'<form id="exam-form" data-answer-count="{count}" method="post" action="{url}">{csrf(token)}{revision_field(a)}{hidden("index",index)}{hidden("view_stamp",view_stamp(a,index,now,token))}<div class="workspace"><section aria-label="Current question">'
    body+='<div class="bar"><strong>Question '+str(index+1)+'</strong><label>Code size <select id="code-size"><option>12</option><option selected>14</option><option>16</option><option>18</option></select></label></div>'
    body+=f'<p class="muted">Choose {count} answer{"s" if count!=1 else ""}. <span id="selection-count" aria-live="polite">{len(selected)} / {count} selected</span></p>'
    body+=localized_prompt(q,t) if learning_mode else prompt_html(q["prompt"])
    for label,k,v in display_options(q):
        typ="radio" if count==1 else "checkbox";checked=" checked" if k in selected else ""
        body+=f'<label class="option"><input type="{typ}" name="choice" value="{h(label)}"{checked}><span class="option-text">{h(label)}. {localized_option(v,t["options_ru"][k]) if t else h(v)}</span></label>'
    body+=f'<p><label><input type="checkbox" name="flag" value="1"{" checked" if index in a["flags"] else ""}> Mark for review</label></p>'
    body+='<p><label>Confidence <select name="confidence">'
    current=a.get("confidence",{}).get(str(index),"UNSET")
    for value,label in (("UNSET","Not recorded"),("SURE","Sure"),("UNSURE","Unsure"),("GUESS","Guess")):
        body+=f'<option value="{value}"{" selected" if current==value else ""}>{label}</option>'
    body+='</select></label></p><div class="exam-actions"><div>'
    if index>0:body+=f'<button id="previous" class="secondary" name="next" value="{index-1}">Previous</button>'
    body+=f'</div><div class="right"><button class="secondary" name="clear" value="1">Clear answer</button><button name="next" value="{index}">Save answer</button>'
    if index<total-1:body+=f'<button id="next-question" name="next" value="{index+1}">Next</button>'
    else:body+='<button name="review" value="1">Review exam</button>'
    body+='</div></div></section><aside aria-label="Exam navigation"><section><h2>Question navigator</h2><div class="nav">'
    for row in review_summary(a)["rows"]:
        i=row["index"];state=row["state"]
        cls=("done " if state=="complete" else "partial " if state=="partial" else "")+("current " if i==index else "")+("flagged" if row["flagged"] else "")
        label=f'Question {i+1}, {state}'+(", flagged" if row["flagged"] else "")
        body+=f'<button name="next" value="{i}" class="{cls.strip()}" aria-label="{label}"'+(' aria-current="step"' if i==index else '')+f'>{i+1}</button>'
    body+='</div><p class="exam-help">Green: complete · blue: partial · gray: unanswered · amber dot: flagged. Alt + Left/Right navigates outside form inputs. Navigation saves the current answer; use Save before leaving.</p><button name="review" value="1">Review before submission</button></section></aside></div></form>'
    return page("Exam in progress",body+EXAM_SCRIPT)

def review_page(a,token,now,filter_name="all"):
    summary=review_summary(a);rows=review_rows(summary,filter_name);url=f'/attempt/{a["id"]}'
    body=exam_header(a,"Review before submission",now)
    if a["form"] in LEARNING_FORMS:
        body+='<div class="language-toolbar"><strong>Learning Mode</strong><label>Language / Язык <select id="learning-language"><option value="en">EN</option><option value="ru">RU</option><option value="both">EN + RU</option></select></label></div>'
    body+='<section><h2>Review questions</h2>'
    if summary["partial"] or summary["unanswered"]:
        body+='<p class="warn">Incomplete selections and unanswered questions score zero. You may return to any question while time remains.</p>'
    body+='<nav class="filters" aria-label="Review filters">'
    for key,label in (("all","All"),("incomplete","Incomplete"),("unanswered","Unanswered"),("partial","Partial"),("complete","Complete"),("flagged","Flagged"),("uncertain","Unsure / Guess")):
        n=len(review_rows(summary,key))
        body+=f'<a href="{url}?review=1&amp;filter={key}"'+(' aria-current="page"' if key==filter_name else '')+f'>{label} ({n})</a>'
    body+='</nav><div class="table-scroll"><table><tr><th>Question</th><th>Status</th><th>Review</th><th>Confidence</th></tr>'
    for row in rows:
        i=row["index"];state=row["state"]
        body+=f'<tr data-state="{state}"><td><form method="post" action="{url}">{csrf(token)}{revision_field(a)}<button class="link-button" name="review_goto" value="{i}" aria-label="Open question {i+1}">{i+1}</button></form></td><td class="review-status {state}">{h(state)}</td><td>{"Flagged" if row["flagged"] else "—"}</td><td>{h(row["confidence"])}</td></tr>'
    body+='</table></div>'
    if not rows:body+='<p class="muted">No questions match this filter.</p>'
    body+=f'<form method="post" action="{url}">{csrf(token)}{revision_field(a)}<button class="secondary" name="review_goto" value="{a["position"]}">Return to questions</button></form></section>'
    body+=f'<section><h2>Final submission</h2><p>Submission is final. Answer keys become visible only after submission or timeout.</p><form method="post" action="{url}">{csrf(token)}{revision_field(a)}{hidden("submit_review","1")}<label><input type="checkbox" name="confirm" value="1" required> I confirm final submission</label> <button>Submit exam</button></form></section>'
    return page("Review exam",body+EXAM_SCRIPT)

def results(a,learning=None,token="",translations=None):
    if learning is not None:learning.sync()
    learning_mode=a["form"] in LEARNING_FORMS
    s=score(a);body=f'<h1>Result — {s["correct"]}/{s["total"]} ({s["percent"]:.0f}%)</h1><p class="warn">Practice only — NOT eligible for independent exam readiness. No independent readiness claim.</p><section><h2>Domain results</h2><p>Elapsed: {int(s["elapsed"]//60)} min {int(s["elapsed"]%60)} sec</p><table><tr><th>Module</th><th>Correct</th></tr>'
    for m,(n,t) in sorted(s["domains"].items()):body+=f'<tr><td>{h(m)}</td><td>{n}/{t} ({100*n/t:.0f}%)</td></tr>'
    body+='</table></section>'
    body+=f'<section><h2>Attempt analysis</h2><p>Completion: {h(s["completion"])} · Confidence recorded: {s["confidence_recorded"]}/{s["total"]} · Correct guesses: {s["guessed_correct"]} · Correct but unsure: {s["unsure_correct"]}</p>'
    if s["timed_count"]:
        body+=f'<p>Observed question time: {s["observed_total"]:.1f}s across {s["timed_count"]}/{s["total"]} questions · mean {s["observed_average"]:.1f}s</p>'
    else:body+='<p>Observed question time: not recorded.</p>'
    body+='<p class="muted">Observed time covers server-rendered page to accepted save, includes idle time, excludes unsaved visits and is not precise thinking time.</p>'
    if s["threshold"] is not None:
        for k,label in (("pass_reference","68% reference (34/50)"),("internal_target","90% internal target (45/50)"),("stretch_target","96% stretch target (48/50)")):
            body+=f'<p>{label}: <strong>{"Reached" if s["threshold"][k] else "Not reached"}</strong></p>'
        body+='<p class="muted">Practice score comparison only. A correct guess is not evidence of transferable knowledge; no independent readiness claim.</p>'
    if a["form"]==TRANSFER_FORM:body+='<p class="warn">Published paired practice only. No independent transfer or mastery promotion.</p><p><a href="/knowledge">Return to paired practice</a></p>'
    body+='</section><section class="answer-review" data-review-root><h2>Answer review — EN/RU</h2>'+review_legend()
    states=[question_state(x["correct"],bool(x["chosen"])) for x in s["details"]]
    body+=result_metrics(states)+review_tools(states)
    body+='<div class="language-toolbar"><label>Code size <select id="code-size"><option>12</option><option selected>14</option><option>16</option><option>18</option></select></label></div>'
    for i,x in enumerate(s["details"],1):
        q=x["question"];t=translation_for(q,translations) if learning_mode else None
        body+=f'<details data-review-kind="{states[i-1]}"><summary class="{"ok" if x["correct"] else "bad"}">{i}. {h(q["id"])} — {"Correct" if x["correct"] else "Incorrect"}</summary>'
        body+=localized_prompt(q,t) if learning_mode else prompt_html(q["prompt"])
        if learning_mode and not t:body+=language_span("Русский перевод пока недоступен. Показан английский оригинал.","missing",True,False)
        body+='<div class="review-options">'
        for label,k,v in display_options(q):
            # Display labels may be shuffled; stored choices and keys are canonical.
            body+=answer_option_html(label,localized_option(v,t["options_ru"][k]) if t else h(v),k in q["correct"],k in x["chosen"])
        body+='</div>'
        if FIELD in q:
            legend=", ".join(label+" → "+key for label,key in permutation(q).items())
            body+=f'<p class="muted">Attempt letters → original reference letters: {h(legend)}. Explanations use original reference letters. / Пояснения используют исходные буквы.</p>'
        timing_text=f'{x["observed_seconds"]:.1f}s' if x["observed_seconds"] is not None else "Not recorded"
        body+=f'<p>Your answer: {h(", ".join(display_choices(q,x["chosen"])) or "Unanswered")} · Correct: {h(", ".join(display_choices(q,q["correct"])))} · Confidence: {h(x["confidence"])} · Observed time: {timing_text}</p><h3>Explanation (English)</h3><div class="explanation" lang="en">{prompt_html(q["en"])}</div><h3>Пояснение (Русский)</h3><div class="explanation" lang="ru">{prompt_html(q["ru"])}</div>'
        if learning is not None and a["form"]!=TRANSFER_FORM and not x["correct"]:
            category=learning.category(a["id"],q["id"])
            body+=f'<form method="post" action="/classify">{csrf(token)}{hidden("attempt",a["id"])}{hidden("qid",q["id"])}<label>Error category <select name="category">'
            for c in CATEGORIES:body+=f'<option value="{h(c)}"{" selected" if c==category else ""}>{h(c)}</option>'
            body+='</select></label> <button>Save category</button></form>'
        body+=expert_html(q,prompt_html)
        body+='</details>'
    body+='</section>'+review_script()
    return learning_ui_page("Exam results",body) if learning_mode else page("Exam results",body+EXAM_SCRIPT)
def learning_page(learning,items):
    d=learning.dashboard(items)
    body=f'<h1>Learning analytics</h1><p><a href="/mastery">Mastery dashboard & confidence calibration</a></p><section><h2>Review queue</h2><p>Due now: {d["due"]} · Scheduled: {d["scheduled"]} · Completed cycles: {d["mastered"]}</p><p class="muted">1 → 3 → 7 → 14 days between successful due reviews. A wrong answer resets the cycle. Wrong, guessed and unsure answers are scheduled for review; a guessed correct answer still scores as correct. Completion is not certification readiness.</p></section><section><h2>Module accuracy — current revisions</h2><table><tr><th>Module</th><th>First attempt</th><th>All attempts</th></tr>'
    for m in sorted(d["stats"]):
        n,t=d["stats"][m];n1,t1=d["first"][m]
        body+=f'<tr><td>{h(m)}</td><td>{n1}/{t1} ({100*n1/t1:.0f}%)</td><td>{n}/{t} ({100*n/t:.0f}%)</td></tr>'
    body+='</table></section><section><h2>Topic accuracy (first attempts, current revisions)</h2><table><tr><th>Module</th><th>Topic</th><th>Correct</th></tr>'
    for (m,t),(n,total) in sorted(d["topics"].items(),key=lambda x:(x[1][0]/x[1][1],x[0])):
        body+=f'<tr><td>{h(m)}</td><td>{h(t)}</td><td>{n}/{total} ({100*n/total:.0f}%)</td></tr>'
    body+='</table><p class="muted">Legacy items without topic metadata are grouped by module; sample sizes are shown.</p></section><section><h2>Error categories (self-reported)</h2>'
    for c,n in sorted(d["categories"].items()):body+=f'<p>{h(c)}: {n}</p>'
    body+='</section><section><h2>Observed time by module — current revisions</h2><p class="muted">Finalized attempts only; repeated attempts are separate samples. Missing values are excluded.</p><table><tr><th>Module</th><th>Timed samples</th><th>Mean seconds</th></tr>'
    for m,(n,seconds) in sorted(timing_stats(items,learning.store.history()).items()):
        body+=f'<tr><td>{h(m)}</td><td>{n}</td><td>{seconds/n:.1f}</td></tr>'
    body+='</table></section><section><h2>Review schedule</h2><table><tr><th>Question</th><th>Stage</th><th>Due (local)</th><th>Mistakes</th></tr>'
    for c in sorted(d["cards"],key=lambda x:(x["due"] is None,x["due"] or 0))[:100]:
        due=datetime.fromtimestamp(c["due"]).astimezone().strftime("%Y-%m-%d %H:%M %Z") if c["due"] is not None else "Cycle completed"
        body+=f'<tr><td>{h(c["qid"])}</td><td>{c["stage"]}/4</td><td>{h(due)}</td><td>{c["mistakes"]}</td></tr>'
    body+='</table><p class="muted">Showing up to 100 current review cards.</p></section><section><h2>Error journal (last 100, including historical revisions)</h2>'
    for x in d["errors"][:100]:
        body+=f'<p><a href="/attempt/{h(x["attempt"])}">{h(x["qid"])}</a> · {h(x["topic"])} · {h(x["category"])} · {"Answered" if x["answered"] else "Unanswered"}<br>Rule: {h(x.get("rule") or "Unmapped — review required")}</p>'
    return learning_ui_page("Learning analytics",body+'</section>')

def mastery_page(store,items,query):
    report=mastery_report(items,store.history(),store.clock())
    module=query.get("module",["all"])[0];state=query.get("state",["all"])[0]
    number=int(query.get("page",["1"])[0])
    if module!="all" and module not in report["modules"]:raise ValueError("Module")
    if state!="all" and state not in STATES:raise ValueError("Mastery state")
    if number<1:raise ValueError("Page")
    s=report["summary"]
    body='<h1>Mastery dashboard</h1><p><a class="btn" href="/zones">Knowledge zones / Карта знаний</a></p><p><a href="/study">Daily study plan &amp; retention</a> · <a href="/knowledge">Knowledge &amp; paired practice</a> · <a href="/learning">Learning analytics & error journal</a></p><p class="warn">Familiar-question recall evidence only. UNDERSTOOD and RETAINED are operational study labels, not proof of comprehension or transfer. TRANSFERRED and MASTERED are reserved for future qualified evidence. No certification readiness claim.</p>'
    body+=f'<section><h2>Current bank mastery</h2><p>Attempted: {s["attempted"]}/{s["total"]} · Answered at least once: {s["answered"]}/{s["total"]} · Review due: {s["overdue"]}</p><div class="table-scroll"><table><tr><th>State</th><th>Questions</th></tr>'
    for label,n in s["states"].items():
        body+=f'<tr><td>{h(label)}</td><td>{n}/{s["total"]}</td></tr>'
    body+='</table></div><p class="muted">Two confident correct attempts separated by at least one day establish UNDERSTOOD; five confident correct attempts separated by 1, 3, 7 and 14 days establish RETAINED. Wrong or uncertain responses reset the chain. Missing confidence cannot advance it. Retained evidence becomes due for refresh after 30 days, not a new mastery claim.</p></section>'
    body+='<section><h2>Module mastery</h2><div class="table-scroll"><table><tr><th>Module</th><th>Attempted</th><th>First correct</th><th>Learning</th><th>Understood</th><th>Retained</th><th>Due</th></tr>'
    for m,g in sorted(report["modules"].items()):
        body+=f'<tr><td><a href="/mastery?module={h(m)}">{h(m)}</a></td><td>{g["attempted"]}/{g["total"]}</td><td>{g["first_correct"]}/{g["first_total"]}</td><td>{g["states"]["LEARNING"]}</td><td>{g["states"]["UNDERSTOOD"]}</td><td>{g["states"]["RETAINED"]}</td><td>{g["overdue"]}</td></tr>'
    body+='</table></div><p class="muted">0/0 means no completed first attempts.</p></section><section><h2>Topic mastery</h2><div class="table-scroll"><table><tr><th>Module</th><th>Topic</th><th>Attempted</th><th>First correct</th><th>Understood</th><th>Retained</th><th>Due</th></tr>'
    for (m,t),g in sorted(report["topics"].items()):
        if module!="all" and m!=module:continue
        body+=f'<tr><td>{h(m)}</td><td>{h(t)}</td><td>{g["attempted"]}/{g["total"]}</td><td>{g["first_correct"]}/{g["first_total"]}</td><td>{g["states"]["UNDERSTOOD"]}</td><td>{g["states"]["RETAINED"]}</td><td>{g["overdue"]}</td></tr>'
    body+='</table></div></section><section><h2>Confidence calibration</h2><p class="muted">Observed accuracy by self-reported confidence, not probability calibration. Blank answers are excluded from confidence bins and reported separately. First finalized attempt per current question and all finalized attempts are separate.</p>'
    for key,label in (("first","First attempts"),("all","All attempts")):
        c=report[key]
        body+=f'<h3>{label}</h3><p>Confidence recorded: {c["recorded"]}/{c["answered"]} answered · Unanswered: {c["unanswered"]} · Confident wrong: {c["confident_wrong"]} · Uncertain correct: {c["uncertain_correct"]}</p><div class="table-scroll"><table><tr><th>Confidence</th><th>Correct / answered</th><th>Observed accuracy</th></tr>'
        for conf in CONFIDENCES:
            b=c["bins"][conf];n,t=b["correct"],b["total"]
            pct=f"{100*n/t:.1f}%" if t else "No samples"
            body+=f'<tr><td>{h(conf)}</td><td>{n}/{t}</td><td>{pct}</td></tr>'
        body+='</table></div>'
    body+='</section><section><h2>Question evidence</h2><form method="get" action="/mastery"><label>Module <select name="module">'
    for m in ["all",*sorted(report["modules"])]:
        body+=f'<option value="{h(m)}"{" selected" if m==module else ""}>{h(m)}</option>'
    body+='</select></label> <label>State <select name="state">'
    for st in ("all",*STATES):
        body+=f'<option value="{st}"{" selected" if st==state else ""}>{st}</option>'
    body+='</select></label> <button>Filter</button></form>'
    rows=[r for r in report["rows"] if (module=="all" or r["module"]==module) and (state=="all" or r["state"]==state)]
    pages=max(1,(len(rows)+49)//50)
    if number>pages:raise ValueError("Page")
    body+=f'<p>{len(rows)} questions · Page {number}/{pages}</p><div class="table-scroll"><table><tr><th>ID</th><th>State</th><th>Correct / attempts</th><th>Recall chain</th><th>Next review</th></tr>'
    for r in rows[(number-1)*50:number*50]:
        due=datetime.fromtimestamp(r["due"]).astimezone().strftime("%Y-%m-%d %H:%M") if r["due"] is not None else "—"
        body+=f'<tr><td>{h(r["id"])}</td><td>{h(r["state"])}</td><td>{r["correct"]}/{r["attempts"]}</td><td>{r["stage"]}/5</td><td>{h(due)}{" (due)" if r["overdue"] else ""}</td></tr>'
    body+='</table></div><nav class="filters" aria-label="Question evidence pages">'
    for p,label in ((number-1,"Previous"),(number+1,"Next")):
        if 1<=p<=pages:body+=f'<a href="/mastery?module={h(module)}&amp;state={h(state)}&amp;page={p}">{label}</a>'
    return learning_ui_page("Mastery dashboard",body+'</nav></section>')

def knowledge_page(store,items,pairs,token,query):
    history=store.history();now=store.clock()
    report=mastery_report(items,history,now)
    graph=reference_graph(items,report)
    rows=pair_report(pairs,items,history,now)
    selected=query.get("module",["all"])[0];number=int(query.get("page",["1"])[0])
    if selected!="all" and selected not in report["modules"]:raise ValueError("Module")
    if number<1:raise ValueError("Page")
    mapped=sum(len(g["ids"]) for g in graph if g["reference"])
    body=f'<h1>Knowledge &amp; paired practice</h1><p><a href="/mastery">Mastery dashboard</a></p><p class="warn">Reference links are a citation index, not proof that questions test the same rule. Explicit paired exercises use existing published Java fixtures; they are not unseen transfer or independent exam evidence.</p><section><h2>Explicit paired exercises</h2><p>{len(rows)} published variants · source must have a finalized answered attempt. The original bank and exam scores are unchanged.</p><div class="table-scroll"><table><tr><th>Concept / source</th><th>Source state</th><th>Pair result</th><th>Action</th></tr>'
    for r in rows:
        if selected!="all" and r["module"]!=selected:continue
        if r["active"]:action=f'<a href="/attempt/{h(r["active"])}">Resume pair</a>'
        elif r["eligible"]:action=f'<form method="post" action="/transfer">{csrf(token)}{hidden("pair",r["id"])}<button>Start pair</button></form>'
        else:action=f'<form method="post" action="/pair-source">{csrf(token)}{hidden("pair",r["id"])}<button>Study source</button></form>'
        label=f'{r["correct"]}/{r["attempts"]} · {"First confident pair" if r["first_confident_pair"] else "Practice only"}'
        if r["latest_attempt"]:label+=f' · <a href="/attempt/{h(r["latest_attempt"])}">Latest result</a>'
        body+=f'<tr><td>{h(r["title"])}<br>{h(r["source_id"])}<br>{h(r["case_id"])}</td><td>{h(r["source_state"])}</td><td>{label}</td><td>{action}</td></tr>'
    body+='</table></div><p class="muted">First confident pair means the first pair attempt was correct and SURE and the latest source outcome before it began was correct and SURE. Repeats do not create first-attempt evidence. This is familiar material, not TRANSFERRED or MASTERED.</p></section>'
    body+=f'<section><h2>Rule reference graph</h2><p>Reference mapped: {mapped}/{len(items)} · Unmapped: {len(items)-mapped} · Reference groups: {len(graph)}</p><form method="get" action="/knowledge"><label>Module <select name="module">'
    for m in ["all",*sorted(report["modules"])]:
        body+=f'<option value="{h(m)}"{" selected" if m==selected else ""}>{h(m)}</option>'
    body+='</select></label> <button>Filter</button></form>'
    groups=[g for g in graph if selected=="all" or g["module"]==selected]
    pages=max(1,(len(groups)+19)//20)
    if number>pages:raise ValueError("Page")
    body+=f'<p>{len(groups)} groups · Page {number}/{pages}</p><div class="table-scroll"><table><tr><th>Module / topic</th><th>Reference</th><th>Question IDs</th><th>Answered / retained</th></tr>'
    for g in groups[(number-1)*20:number*20]:
        body+=f'<tr><td>{h(g["module"])} · {h(g["topic"])}</td><td>{h(g["reference"] or "Unmapped")}</td><td>{h(", ".join(g["ids"]))}</td><td>{g["answered"]}/{len(g["ids"])} · {g["retained"]} retained</td></tr>'
    body+='</table></div><nav class="filters" aria-label="Reference graph pages">'
    for p,label in ((number-1,"Previous"),(number+1,"Next")):
        if 1<=p<=pages:body+=f'<a href="/knowledge?module={h(selected)}&amp;page={p}">{label}</a>'
    return learning_ui_page("Knowledge & paired practice",body+'</nav></section>')

def study_page(learning,items,pairs,token,query):
    size=int(query.get("size",["10"])[0]);plan=study_plan(learning,items,pairs,size)
    retention=retention_report(items,learning.store.history(),learning.store.clock())
    body='<h1>Daily study plan</h1><p><a href="/mastery">Mastery dashboard</a> · <a href="/knowledge">Knowledge &amp; paired practice</a></p><p class="warn">Practice guidance only. Current question revisions, completed attempts, and review deadlines determine recommendations; no exam readiness prediction.</p><section><h2>Recommended canonical session</h2><form method="get" action="/study"><label>Question limit <select name="size">'
    for n in (10,20):body+=f'<option value="{n}"{" selected" if n==size else ""}>{n}</option>'
    body+='</select></label> <button>Preview</button></form>'
    if plan["active"]:
        body+=f'<p>Active session: {plan["active_count"]} questions · <a class="btn" href="/attempt/{h(plan["active"])}">Resume study plan</a></p><p class="muted">Preview below excludes active questions; finish or resume your existing session first.</p>'
    elif plan["selected"]:
        body+=f'<form method="post" action="/adaptive">{csrf(token)}{hidden("size",size)}<button>Start study plan</button></form>'
    else:body+='<p>No eligible canonical questions now.</p>'
    body+=f'<p>Session budget: {plan["seconds"]//60} min · Questions in active attempts excluded: {plan["busy"]}</p>'
    if plan["next_due"] is not None:
        next_due=datetime.fromtimestamp(plan["next_due"]).astimezone().strftime("%Y-%m-%d %H:%M %Z")
        body+=f'<p>Next deferred review: {h(next_due)}</p>'
    body+='<div class="table-scroll"><table><tr><th>Priority</th><th>Ready</th><th>Deferred</th></tr>'
    for p in PRIORITIES[:-1]:
        body+=f'<tr><td>{p}</td><td>{plan["eligible"].get(p,0)}</td><td>{plan["deferred"].get(p,0)}</td></tr>'
    body+='</table></div><p class="muted">Priority cannot bypass a future review deadline. P0 confident wrong; P1 due recall or general review; P2 advanced wrong; P3 uncertain correct; P4 unseen weak-module practice. Earlier eligible items win within priority; module first-attempt accuracy is smoothed, not a mastery score.</p><div class="table-scroll"><table><tr><th>Priority</th><th>Question / module</th><th>Reason</th></tr>'
    for r in plan["selected"]:body+=f'<tr><td>{r["priority"]}</td><td>{h(r["id"])} · {h(r["level"])}</td><td>{h(r["reason"])}</td></tr>'
    body+='</table></div></section><section><h2>Optional P5 paired practice</h2><p class="muted">Up to two separate published exercises, not part of the canonical session or independent transfer. Successful confident latest pairs are not recommended again; unsuccessful pairs wait at least one day.</p>'
    if plan["pairs"]:body+=f'<p>Optional pair budget: {plan["pair_seconds"]/60:.1f} min</p>'
    for r in plan["pairs"]:
        body+=f'<p>{h(r["title"])} · {h(r["source_id"])}</p>'
        if r["active"]:body+=f'<a href="/attempt/{h(r["active"])}">Resume pair</a>'
        else:body+=f'<form method="post" action="/transfer">{csrf(token)}{hidden("pair",r["id"])}<button>Start pair</button></form>'
    if not plan["pairs"]:body+='<p>No eligible paired practice now.</p>'
    body+='</section><section><h2>Knowledge retention analytics</h2><p class="muted">Current-revision recall evidence. Overdue retained evidence is shown separately. A delayed check counts only the first eligible outcome for each scheduled opportunity; early and overlapping attempts do not count. Correct and explicitly SURE correct are separate. These are observed outcomes, not a predicted forgetting curve.</p>'
    all_stats=retention.get("ALL")
    if all_stats:
        g=all_stats
        body+=f'<p>Retained: {g["retained"]}/{g["total"]} · Current: {g["fresh_retained"]} · Refresh overdue: {g["overdue_retained"]} · Recall regressions: {g["regressions"]}</p>'
        body+=f'<p>Due now: {g["due"]} · Next 24 hours: {g["next_24h"]} · Following six days: {g["next_7d"]}</p><div class="table-scroll"><table><tr><th>Interval</th><th>Checks</th><th>Correct</th><th>Confident correct</th><th>Blank</th></tr>'
        for gap,b in g["gaps"].items():
            body+=f'<tr><td>{gap} days</td><td>{b["checks"]}</td><td>{b["correct"]}/{b["checks"]}</td><td>{b["confirmed"]}/{b["checks"]}</td><td>{b["blank"]}</td></tr>'
        body+='</table></div>'
    body+='<h3>Retention by module</h3><div class="table-scroll"><table><tr><th>Module</th><th>Current retained</th><th>Overdue retained</th><th>Due now</th><th>Delayed correct / checks</th><th>Confident correct</th><th>Regressions</th></tr>'
    for m,g in sorted(retention.items()):
        if m!="ALL":body+=f'<tr><td>{h(m)}</td><td>{g["fresh_retained"]}/{g["total"]}</td><td>{g["overdue_retained"]}</td><td>{g["due"]}</td><td>{g["correct"]}/{g["checks"]}</td><td>{g["confirmed"]}/{g["checks"]}</td><td>{g["regressions"]}</td></tr>'
    return learning_ui_page("Daily study plan",body+'</table></div></section>')

def make_server(store,forms,port=8765,items=None,*,private_proxy_network=False,academy_root=None,spring_db=None,private_proxy_spring=False,motivation_enabled=False,motivation_timezone="Asia/Almaty"):
    items=items if items is not None else [q for form in forms for q in form]
    full_forms=full_bank_forms(items) if len(items)==sum(TARGETS) else []
    pairs=load_interactive_pairs(items)
    translations=load_translations([*items,*(p["variant"] for p in pairs.values())])
    from audit_answer_permutation import audit
    # Admission is tied to the loaded canonical revision and current bilingual content.
    admission={}
    if len(items)==sum(TARGETS):
        report=audit(items,translations)
        if report['counts'].get('HOLD',0)==0 and report['questions']==sum(TARGETS):
            admission={row['id']:row['revision'] for row in report['rows']}
    store.permutation_admission=admission
    learning=Learning(store)
    token=secrets.token_urlsafe(32)
    if academy_root is not None and private_proxy_network:
        raise ValueError('Trusted profile mode is local only')
    if private_proxy_spring and (not private_proxy_network or spring_db is None or academy_root is not None):
        raise ValueError('Private proxy Spring requires explicit personal isolated proxy mode')
    if spring_db is not None and (academy_root is not None or private_proxy_network and not private_proxy_spring):
        raise ValueError('Personal Spring requires local or explicitly opted-in private proxy mode')
    academy=Academy(academy_root) if academy_root is not None else None
    personal_spring=None
    motivation=None
    missions=None
    activity=None
    campaign=None
    achievements=None
    bosses=None
    error_revenge=None
    if motivation_enabled and academy is None:
        from motivation_store import Motivation
        motivation=Motivation(store,items,pairs,motivation_timezone)
        from motivation_missions import Missions
        missions=Missions(motivation,learning)
        from motivation_activity import Activity
        activity=Activity(missions)
        from motivation_campaign import Campaign
        campaign=Campaign(missions)
        missions.campaign_budget=campaign.active_budget
        from motivation_achievements import Achievements
        achievements=Achievements(motivation)
        from motivation_boss import Bosses
        bosses=Bosses(store,items)
        from motivation_errors import ErrorRevenge
        error_revenge=ErrorRevenge(motivation,learning)
    def motivation_snapshot(*,persist_missions=True):
        xp=motivation.report();daily=missions.report(persist=persist_missions);active=activity.report()
        return xp,daily,active,achievements.report(xp,active),campaign.report()
    def command_center(snapshot,compact=False):
        active=next((a['id'] for a in store.history() if a['finished'] is None),None)
        return motivation_overview(*snapshot,active=active,compact=compact)
    def add_panel(body,panel):
        return body.replace('<!--dojo-navigation-->','<!--dojo-navigation-->'+panel,1)
    def get_spring():
        nonlocal personal_spring
        if personal_spring is None:
            personal_spring=PersonalSpring(spring_db,store.clock)
        return personal_spring
    class Handler(BaseHTTPRequestHandler):
        def mot_snapshot(self,*,persist_missions=True):
            snap=motivation_snapshot(persist_missions=persist_missions)
            self._mot_progress=(snap[0],snap[2],snap[3])
            return snap
        def send_html(self,body,status=200):
            if status == 200:
                path=urlparse(self.path).path
                session=academy.session(self.headers.get("Cookie","")) if academy is not None else None
                active="dashboard" if path in ("/dashboard","/galaxy","/heatmap","/code-lab","/analytics") else "catalog" if path=="/catalog" else "academy" if path=="/academy" else "spring" if path=="/spring" or path.startswith("/spring/") or session is not None and session.track=="spring-professional" else "java"
                # No motivation navigation or feedback in unfinished exam/review or Spring pages.
                visible=motivation is not None and '<header class="exam-header">' not in body and not path.startswith("/spring")
                if visible and path.startswith("/motivation"):active="motivation"
                nav=navigation_html(active,spring_db is not None,academy is not None,session,motivation=visible)
                if visible and path!='/health':
                    progress=getattr(self,'_mot_progress',None)
                    if progress is None:
                        xp=motivation.report();act=activity.report()
                        progress=(xp,act,achievements.report(xp,act))
                    nav+=motivation_header(*progress)
                body=body.replace('<!--dojo-navigation-->',nav,1)
            data=body.encode("utf-8");self.send_response(status)
            self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff");self.send_header("X-Frame-Options","DENY")
            self.send_header("Content-Security-Policy","default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
        def allowed(self):
            return self.headers.get("Host") in (f"127.0.0.1:{self.server.server_port}",f"localhost:{self.server.server_port}")
        def redirect(self,url):
            self.send_response(303);self.send_header("Location",url);self.end_headers()
        def context(self):
            if academy is None:return store,learning,token,None
            session=academy.session(self.headers.get("Cookie",""))
            if session is None or not session.profile:return None
            if session.track=='ocp-java25':session.store.permutation_admission=admission
            return session.store,session.learning,session.csrf,session
        def do_GET(self):
            self._mot_progress=None
            if not self.allowed():return self.send_html(page("Forbidden","Forbidden"),403)
            if urlparse(self.path).path=="/health":return self.send_html(page("Health","OK"))
            if academy is not None and urlparse(self.path).path=="/academy":
                header=self.headers.get("Cookie","")
                s=academy.session(header)
                if s is None:
                    s=academy.new()
                    self.send_response(303);self.send_header("Location","/academy");self.send_header("Set-Cookie",academy.cookie(s));self.end_headers();return
                return self.send_html(academy.home(page,header))
            ctx=self.context()
            if ctx is None:return self.redirect("/academy")
            store,learning,token,session=ctx
            path=urlparse(self.path).path
            if academy is None and path=="/motivation/errors" and error_revenge is not None:
                from motivation_error_views import error_html
                return self.send_html(page("Error Revenge",error_html(error_revenge.report(),token)))
            if academy is None and path=="/motivation/boss" and bosses is not None:
                from motivation_boss_views import arena_html
                return self.send_html(page("Boss Battle Arena",arena_html(bosses.report(),token)))
            if academy is None and path=="/motivation" and motivation is not None:
                from motivation_views import dashboard_html as motivation_html
                from motivation_activity_views import activity_html
                from motivation_campaign_views import campaign_html
                from motivation_achievement_views import gallery_html
                snap=self.mot_snapshot();xp,daily,active,awards,cp=snap
                return self.send_html(page("Knowledge XP",command_center(snap)+campaign_html(cp,token)+motivation_html(xp,daily)+gallery_html(awards)+activity_html(active,token)))
            if academy is None and path=="/code-lab":
                try:return self.send_html(page("Engineering Code Lab",code_lab_html(pairs,parse_qs(urlparse(self.path).query,keep_blank_values=True))))
                except ValueError:return self.send_html(page("Invalid request","Invalid Code Lab filter"),400)
            if academy is None and path in ("/dashboard","/galaxy","/heatmap","/analytics"):
                history=store.history()
                java=java_evidence(items,history,store.clock(),pairs)
                spring=None
                if spring_db is not None:
                    workspace=get_spring()
                    spring=spring_evidence(workspace.seed,workspace.session.store.history())
                    if path in ("/dashboard","/analytics"):
                        spring["timed"]=workspace.timed().learning_evidence(workspace.seed)
                if path=="/analytics":
                    timed=[]
                    if spring_db is not None:
                        exam=get_spring().timed()
                        timed=[{"id":r["id"],"started":r["started"],**{k:v for k,v in exam.result(r["id"]).items() if k in ("correct","total","percent","completion","elapsed")}} for r in exam.history() if r["finished"]]
                    return self.send_html(page("Learning analytics",analytics_html(items,history,store.clock(),java,spring,learning.dashboard(items),timed,registry_snapshot(items,workspace.seed if spring is not None else None))))
                if path=="/dashboard":
                    return self.send_html(page("Certification dashboard", (command_center(self.mot_snapshot(persist_missions=False)) if motivation is not None else motivation_launch(False))+dashboard_html(java,spring,learning.dashboard(items))))
                if path=="/heatmap":
                    try:return self.send_html(page("Interactive heatmap",heatmap_html(java,spring,parse_qs(urlparse(self.path).query,keep_blank_values=True))))
                    except ValueError:return self.send_html(page("Invalid request","Invalid heatmap filter"),400)
                if motivation is not None:
                    from motivation_galaxy import project
                    try:
                        query=parse_qs(urlparse(self.path).query,keep_blank_values=True)
                        selected=query.get("module",["all"])
                        if len(selected)!=1:raise ValueError("Module")
                        return self.send_html(page("Knowledge galaxy",galaxy_html(java,spring,project(java,items,pairs,history,store.clock()),selected[0])))
                    except ValueError:return self.send_html(page("Invalid request","Invalid Galaxy module or evidence"),400)
                return self.send_html(page("Knowledge galaxy",galaxy_html(java,spring)))
            if path=="/catalog":
                return self.send_html(page("Certification catalog",catalog_html(len(items),len(pairs),spring_db is not None,academy is not None,session)))
            if spring_db is not None and (path=="/spring" or path.startswith("/spring/")):
                try:
                    workspace=get_spring()
                    if path=="/spring/exam" or path.startswith("/spring/exam/"):
                        return self.send_html(exam_get(workspace,page,path))
                    return self.send_html(workspace.spring_page(page,workspace.session,path))
                except KeyError:return self.send_html(page("Not found","Spring route unavailable"),404)
                except ValueError:return self.send_html(page("Invalid request","Invalid Spring exam request"),400)
            if session is not None and session.track!="ocp-java25":
                try:return self.send_html(academy.spring_page(page,session,path))
                except KeyError:return self.send_html(page("Not found","Track route unavailable"),404)
            u=urlparse(self.path)
            try:
                if u.path=="/":
                    body=home(store,token,learning,items,full_forms,translations,pairs)
                    if academy is None:
                        # Preview without freezing daily mission targets.
                        panel=command_center(self.mot_snapshot(persist_missions=False)) if motivation is not None else motivation_launch(False)
                        body=add_panel(body,panel)
                    return self.send_html(body)
                if u.path=="/zones":
                    report=java_evidence(items,store.history(),store.clock(),pairs)
                    module=parse_qs(u.query).get("module",["all"])[0]
                    return self.send_html(learning_ui_page("Knowledge zones",zone_detail(report,module,token,"/zones")))
                if u.path=="/learning":return self.send_html(learning_page(learning,items))
                if u.path=="/mastery":return self.send_html(mastery_page(store,items,parse_qs(u.query)))
                if u.path=="/knowledge":return self.send_html(knowledge_page(store,items,pairs,token,parse_qs(u.query)))
                if u.path=="/study":
                    body=study_page(learning,items,pairs,token,parse_qs(u.query))
                    if motivation is not None:body=add_panel(body,command_center(self.mot_snapshot(),compact=True))
                    return self.send_html(body)
                if not u.path.startswith("/attempt/"):raise KeyError(u.path)
                a=store.get(u.path.split("/")[-1])
                if a["finished"] is not None:
                    body=results(a,learning,token,translations)
                    if motivation is not None:
                        xp,daily,active,awards,_=self.mot_snapshot(persist_missions=False)
                        entries=motivation.db.execute("SELECT points FROM motivation_xp WHERE attempt=?",(a["id"],)).fetchall()
                        body=add_panel(body,motivation_reward(a,xp,active,daily,awards,entries))
                    return self.send_html(body)
                query=parse_qs(u.query)
                if query.get("review")==["1"]:
                    return self.send_html(review_page(a,token,store.clock(),query.get("filter",["all"])[0]))
                i=int(query.get("q",[str(a["position"])])[0])
                if not 0<=i<len(a["questions"]):raise ValueError("Index")
                self.send_html(question(a,i,token,store.clock(),translations))
            except KeyError:self.send_html(page("Not found","Attempt not found"),404)
            except ValueError:self.send_html(page("Bad request","Invalid question"),400)
        def do_POST(self):
            if not self.allowed():return self.send_html(page("Forbidden","Forbidden"),403)
            ctx=self.context()
            try:
                n=int(self.headers.get("Content-Length","0"))
                if not 0<n<=16000:raise ValueError("Length")
                f=parse_qs(self.rfile.read(n).decode("utf-8"))
                if academy is not None and self.path=="/academy/select":
                    new=academy.select(self.headers.get("Cookie",""),f)
                    self.send_response(303);self.send_header("Location","/");self.send_header("Set-Cookie",academy.cookie(new));self.end_headers();return
                if ctx is None:return self.send_html(page("Forbidden","Select a profile"),403)
                store,learning,token,session=ctx
                if spring_db is not None and self.path.startswith("/spring/"):
                    workspace=get_spring()
                    if not secrets.compare_digest(f.get("csrf",[""])[0],workspace.session.csrf):
                        return self.send_html(page("Forbidden","Refresh the page"),403)
                    if self.path=="/spring/exam" or self.path.startswith("/spring/exam/"):
                        return self.redirect(exam_post(workspace,self.path,f))
                    return self.redirect(workspace.spring_post(workspace.session,self.path,f))
                if not secrets.compare_digest(f.get("csrf",[""])[0],token):
                    return self.send_html(page("Forbidden","Refresh the page"),403)
                if session is not None and session.track=="spring-professional":return self.redirect(academy.spring_post(session,self.path,f))
                if self.path=="/motivation/errors/start" and error_revenge is not None and academy is None:
                    if len(f.get("size",[]))!=1:raise ValueError("Error review size")
                    return self.redirect("/attempt/"+error_revenge.start(int(f["size"][0])))
                if self.path=="/motivation/boss/start" and bosses is not None and academy is None:
                    if len(f.get("boss",[]))!=1 or len(f.get("size",[]))!=1:raise ValueError("Challenge parameters")
                    return self.redirect("/attempt/"+bosses.start(f["boss"][0],int(f["size"][0])))
                if self.path=="/motivation/campaign" and campaign is not None and academy is None:
                    action=f["action"][0]
                    if action=="CREATE_PRESET":campaign.create(int(f["minutes"][0]),preset=int(f["preset"][0]))
                    elif action=="CREATE_CUSTOM":campaign.create(int(f["minutes"][0]),target=f["target"][0])
                    else:
                        campaign.change(int(f["cid"][0]),int(f["version"][0]),action,
                                        minutes=int(f["minutes"][0]) if action=="EDIT" else None,
                                        target=f["target"][0] if action=="EDIT" else None)
                    return self.redirect("/motivation")
                if self.path=="/motivation/rest" and activity is not None and academy is None:
                    action=f["action"][0]
                    if action not in ("plan","cancel"):raise ValueError("Rest action")
                    activity.set_rest(f["day"][0],action=="plan")
                    return self.redirect("/motivation")
                if self.path=="/pair-source":
                    source=pairs[f["pair"][0]]["source"]
                    active=next((a["id"] for a in store.history() if a["form"]==0 and a["finished"] is None and len(a["questions"])==1
                                 and a["questions"][0]["id"]==source["id"] and revision(a["questions"][0])==revision(source)),None)
                    return self.redirect("/attempt/"+(active or store.start(0,[source])))
                if self.path=="/transfer":
                    pair=pairs[f["pair"][0]]
                    config=pair_configuration(pair)
                    active=store.active_generated(TRANSFER_FORM,config)
                    if active:return self.redirect("/attempt/"+active)
                    row=pair_report({pair["id"]:pair},items,store.history(),store.clock())[0]
                    if not row["eligible"]:raise ValueError("Answer source first")
                    return self.redirect("/attempt/"+store.start_generated(TRANSFER_FORM,[pair["variant"]],config))
                if self.path=="/generate":
                    config=configuration(f["mode"][0],int(f["size"][0]),f.get("modules",[]),items)
                    mode=MODES[config["mode"]]
                    active=store.active_generated(mode,config)
                    if active:return self.redirect("/attempt/"+active)
                    qs=generate(items,store.history(),config)
                    return self.redirect("/attempt/"+store.start_generated(mode,qs,config))
                if self.path=="/adaptive":
                    size=int(f["size"][0]);cfg=plan_config(size)
                    active=store.active_generated(PLAN_FORM,cfg)
                    if active:return self.redirect("/attempt/"+active)
                    qs=learning.select(items,size)
                    if motivation is not None and qs:missions.report()
                    return self.redirect("/attempt/"+store.start_generated(PLAN_FORM,qs,cfg))
                if self.path=="/classify":
                    id=f["attempt"][0];learning.classify(id,f["qid"][0],f["category"][0])
                    return self.redirect("/attempt/"+id)
                if self.path=="/start":
                    i=int(f["form"][0])
                    available=list(forms)+full_forms
                    if not 1<=i<=len(available):raise ValueError("Form")
                    return self.redirect("/attempt/"+store.start_fixed(i,available[i-1]))
                if not self.path.startswith("/attempt/"):raise KeyError("Path")
                id=self.path.split("/")[-1];a=store.get(id)
                if a["finished"] is not None:return self.redirect("/attempt/"+id)
                expected=int(f["revision"][0])
                if expected<0:raise ValueError("Revision")
                if "submit_review" in f:
                    if f.get("submit_review")!=["1"] or f.get("confirm")!=["1"]:raise ValueError("Confirmation")
                    store.finish(id,expected)
                    return self.redirect("/attempt/"+id)
                if "review_goto" in f:
                    nxt=int(f["review_goto"][0])
                    if not store.navigate(id,nxt,expected):return self.redirect("/attempt/"+id)
                    return self.redirect(f"/attempt/{id}?q={nxt}")
                i=int(f["index"][0]);nxt=int(f.get("next",[str(i)])[0])
                if not 0<=nxt<len(a["questions"]):raise ValueError("Next")
                observed=verify_view(a,i,expected,f["view_stamp"][0],token) if "view_stamp" in f else None
                if not 0<=i<len(a["questions"]):raise ValueError("Question index")
                choices=canonical_choices(a["questions"][i],[] if "clear" in f else f.get("choice",[]))
                if not store.save(id,i,choices,"flag" in f,
                                  f.get("confidence",["UNSET"])[0],nxt,expected,observed):
                    return self.redirect("/attempt/"+id)
                if "review" in f or "finish" in f:return self.redirect(f"/attempt/{id}?review=1")
                self.redirect(f"/attempt/{id}?q={nxt}")
            except StaleAttempt:
                self.send_html(page("Attempt changed",f'<p class="warn">This page is stale. Your submission was not applied. <a href="{h(self.path)}">Reload the latest saved attempt</a>.</p>'),409)
            except (KeyError,ValueError,UnicodeError):
                self.send_html(page("Invalid submission",'<p>Invalid request or too many selections. <a href="/">Return home</a> and resume your attempt.</p>'),400)
    # Only the explicitly opted-in isolated container network uses all interfaces.
    # Host allowlist remains unchanged; the proxy must rewrite Host to localhost.
    class ManagedServer(HTTPServer):
        def server_close(self):
            try:
                if academy is not None:academy.close()
                if personal_spring is not None:personal_spring.close()
            finally:super().server_close()
    return ManagedServer(("0.0.0.0" if private_proxy_network else "127.0.0.1",port),Handler)
def main():
    p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=8765);p.add_argument("--db",type=Path,default=Path.home()/".cert-dojo"/"attempts.sqlite3");p.add_argument("--private-proxy-network",action="store_true",help="Only for an isolated, authenticated reverse-proxy deployment; never publish the backend port");p.add_argument("--academy-root",type=Path,help="Opt-in local trusted profiles; never expose publicly");p.add_argument("--private-proxy-spring",action="store_true",help="Explicitly enable single-person Spring behind the isolated authenticated proxy");p.add_argument("--motivation",action="store_true",help="Enable personal Java motivation (same as CERT_DOJO_MOTIVATION=1)");args=p.parse_args()
    if args.private_proxy_spring and (not args.private_proxy_network or args.academy_root is not None):p.error("--private-proxy-spring requires --private-proxy-network and no Academy profiles")
    items,cases=load_bank();forms=practice_forms(items)
    args.db.parent.mkdir(parents=True,exist_ok=True);store=Store(args.db)
    spring_db=args.db.with_name(args.db.stem+"-spring.sqlite3") if args.academy_root is None and (not args.private_proxy_network or args.private_proxy_spring) else None
    server=make_server(store,forms,args.port,items,private_proxy_network=args.private_proxy_network,academy_root=args.academy_root,spring_db=spring_db,private_proxy_spring=args.private_proxy_spring,motivation_enabled=args.motivation or os.environ.get("CERT_DOJO_MOTIVATION")=="1",motivation_timezone=os.environ.get("CERT_DOJO_MOTIVATION_TZ","Asia/Almaty"))
    location="Private reverse-proxy backend (do not expose directly)" if args.private_proxy_network else f"Open http://127.0.0.1:{server.server_port}"
    print(f"Loaded {len(items)} study questions / {cases} cases. {location}",flush=True)
    print("Motivation: "+("enabled" if (args.motivation or os.environ.get("CERT_DOJO_MOTIVATION")=="1") and args.academy_root is None else "disabled"),flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close();store.close()
if __name__=="__main__":main()
