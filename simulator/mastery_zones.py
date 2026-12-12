"""Read-only, current-revision learning evidence. Never predicts certification success."""
from collections import defaultdict
from datetime import datetime, timezone
from html import escape
from urllib.parse import quote
from learning import revision
from mastery import question_evidence, state_for
from spring_practice import answer_choices, answer_correct

NAMES={
 "J01":"Java Fundamentals","J02":"Control Flow","J03":"Classes & Objects",
 "J04":"Inheritance & Polymorphism","J05":"Collections & Generics","J06":"Streams & Lambda",
 "J07":"Exceptions","J08":"Date, Time & Localization","J09":"Concurrency",
 "J10":"IO, NIO & Serialization","J11":"Modules & Deployment","J12":"Modern Java Features",
 "S01":"Core, DI, AOP","S02":"Data & Transactions","S03":"MVC & REST","S04":"Security",
 "S05":"Testing","S06":"Boot & Actuator"}
LEVELS=("L1","L2","L3","L4","L5")
ZONE_CSS="""
.zone-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.zone-card{display:block;text-decoration:none;border:1px solid var(--zone-edge);background:var(--zone-bg);color:var(--zone-text);border-radius:10px;padding:14px;min-width:0;overflow-wrap:anywhere}
.zone-card:hover{box-shadow:0 0 0 2px var(--zone-edge)}
.zone-card strong{display:block;font-size:25px;line-height:1.2}
.zone-card .zone-name{font-weight:650;display:block;margin:6px 0}
.zone-card small{display:block}
.zone-track{display:block;height:7px;background:#00000018;border-radius:5px;overflow:hidden;margin:10px 0}
.zone-fill{display:block;height:100%;background:#64748b}
.coverage-none .zone-fill{background:#94a3b8}
.coverage-low .zone-fill{background:#a78bfa}
.coverage-mid .zone-fill{background:#818cf8}
.coverage-high .zone-fill{background:#4f46e5}
.coverage-full .zone-fill{background:#312e81}
.zone-coverage{display:block;margin:8px 0;color:#334155;font-size:12px}
.zone-coverage .zone-track{background:#dbe2ef;margin:5px 0}
.zone-evidence{display:block;font-size:12px;font-weight:600;margin:5px 0}
.zone-evidence[data-evidence=small]{border-left:3px solid #64748b;padding-left:6px}
.zone-evidence[data-evidence=preliminary]{border-left:3px dashed #64748b;padding-left:6px}
.zone-cell .zone-evidence{white-space:normal;text-align:left}
.zone-cell .zone-coverage{font-size:11px}
.zone-cell .zone-track{height:5px}
.zone-cell{min-width:118px}
.zone-coverage-legend{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0;font-size:12px}
.zone-coverage-legend span{display:inline-flex;align-items:center;gap:5px}
.zone-coverage-legend i{display:block;width:15px;height:7px;border-radius:3px}
.zone-none{--zone-bg:#f1f5f9;--zone-edge:#cbd5e1;--zone-text:#475569}
.zone-red{--zone-bg:#fee2e2;--zone-edge:#fca5a5;--zone-text:#991b1b}
.zone-orange{--zone-bg:#ffedd5;--zone-edge:#fdba74;--zone-text:#9a3412}
.zone-yellow{--zone-bg:#fef9c3;--zone-edge:#e5c84d;--zone-text:#854d0e}
.zone-lime{--zone-bg:#ecfccb;--zone-edge:#a3d66e;--zone-text:#3f6212}
.zone-green{--zone-bg:#dcfce7;--zone-edge:#86d6a0;--zone-text:#166534}
.zone-legend{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}
.zone-legend span,.zone-cell{padding:6px 9px;border-radius:5px;background:var(--zone-bg);color:var(--zone-text);border:1px solid var(--zone-edge)}
.zone-cell{display:block;text-align:center;white-space:nowrap}
.zone-cell small{display:block;font-size:11px}
.zone-table{min-width:550px}
.zone-train{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.zone-train form{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
@media(max-width:850px){.zone-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:450px){.zone-grid{grid-template-columns:1fr}.zone-card strong{font-size:23px}}
"""
def h(s):return escape(str(s),quote=True)
def pct(n,d):return 100*n/d if d else None
def percentage(n,d):
    if not d:return "—"
    # Truncate to one decimal so displayed accuracy never crosses a zone boundary.
    tenths=1000*n//d
    return f"{tenths//10}.{tenths%10}%" if tenths%10 else f"{tenths//10}%"

def metrics(rows):
    total=len(rows);seen=sum(r["answered"] for r in rows)
    finalized=sum(r["first"] is not None for r in rows)
    first=sum(r["first"] is True for r in rows)
    latest=sum(r["latest"] is True for r in rows)
    retained=sum(r.get("retained",False) for r in rows)
    return dict(total=total,answered=seen,finalized=finalized,first=first,latest=latest,
                retained=retained,due=sum(r.get("due",False) for r in rows))

def evidence_threshold(total):
    """Inventory-aware pedagogical threshold, not statistical confidence."""
    return min(total,max(3,(total+4)//5))

def evidence(m):
    total=m["total"];answered=m["answered"];threshold=evidence_threshold(total)
    if not total:return "empty","Нет заданий"
    if not m["finalized"]:return "none",f"Нет данных · порог {threshold}"
    if answered<threshold:return "insufficient",f"Мало данных · {answered}/{threshold} для зоны"
    if total<10 or answered<10:return "small",f"Малая выборка · {answered}/{total}"
    if 5*answered<4*total:return "preliminary",f"Предварительно · {answered}/{total}"
    return "broad",f"Широкий охват · {answered}/{total}"

def zone(m):
    status,label=evidence(m)
    if status in ("empty","none","insufficient"):return "none",label
    p=pct(m["latest"],m["finalized"])
    if p<40:return "red","Низкая точность"
    if p<60:return "orange","Слабая точность"
    if p<80:return "yellow","Средняя точность"
    if p<90:return "lime","Хорошая точность"
    return "green","Высокая точность"

def coverage_band(m):
    n=m["answered"];d=m["total"]
    if not d or not n:return "none"
    if n==d:return "full"
    if 2*n<d:return "low"
    if 5*n<4*d:return "mid"
    return "high"

def coverage_html(m):
    width=pct(m["answered"],m["total"]) or 0
    band=coverage_band(m)
    return (f'<span class="zone-coverage coverage-{band}" data-coverage="{band}">'
            f'Охват {m["answered"]}/{m["total"]} · {percentage(m["answered"],m["total"])}'
            f'<span class="zone-track" role="progressbar" aria-label="Охват вопросов" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{width:.2f}"><span class="zone-fill" style="width:{width:.2f}%"></span></span></span>')

def evidence_html(m):
    status,label=evidence(m)
    return f'<span class="zone-evidence" data-evidence="{status}">{h(label)}</span>'

def coverage_legend():
    return '<div class="zone-coverage-legend" aria-label="Градиент охвата">'+''.join(
        f'<span><i style="background:{color}"></i>{label}</span>' for color,label in (
        ("#94a3b8","0%"),("#a78bfa","1–49%"),("#818cf8","50–79%"),("#4f46e5","80–99%"),("#312e81","100%")))+'</div>'

def java_evidence(items,history,now,pairs=None):
    canonical=[a for a in history if a["form"]!=30]
    current,events=question_evidence(items,canonical)
    rows=[]
    for key,q in current.items():
        es=events[key];s=state_for(q,es,now)
        rows.append(dict(id=q["id"],module=q["module"],topic=q.get("topic") or q["module"],
            level=q.get("level","UNCLASSIFIED"),answered=any(e["answered"] for e in es),
            first=es[0]["correct"] if es else None,latest=es[-1]["correct"] if es else None,
            retained=s["state"]=="RETAINED" and not s["overdue"],due=s["overdue"],
            first_time=es[0]["finished"] if es else None,
            answered_time=next((e["finished"] for e in es if e["answered"]),None)))
    variants=[p["variant"] for p in (pairs or {}).values()]
    vc,ve=question_evidence(variants,[a for a in history if a["form"]==30])
    transfer=defaultdict(list)
    for key,q in vc.items():
        es=ve[key]
        transfer[q["module"]].append(dict(answered=any(e["answered"] for e in es),
            first=es[0]["correct"] if es else None,latest=es[-1]["correct"] if es else None))
    return dict(rows=rows,transfer=dict(transfer),spring=False)

def spring_evidence(items,history):
    # Spring stores finalized snapshots but has no timestamps or spaced evidence.
    current={(q["id"],revision(q)):q for q in items}
    events=defaultdict(list)
    for a in reversed(history):
        if not a["finished"]:continue
        for i,q in enumerate(a["questions"]):
            key=(q["id"],revision(q))
            if key in current:
                answer=a["answers"].get(str(i))
                events[key].append((bool(answer_choices(answer)),answer_correct(q,answer)))
    rows=[]
    for key,q in current.items():
        es=events[key]
        rows.append(dict(id=q["id"],module=q["module"],topic=q.get("topic") or q["module"],
            level=q.get("difficulty",q.get("level","UNCLASSIFIED")),answered=any(e[0] for e in es),
            first=es[0][1] if es else None,latest=es[-1][1] if es else None))
    return dict(rows=rows,transfer={},spring=True)

def group_rows(rows,field):
    groups=defaultdict(list)
    for r in rows:groups[r[field]].append(r)
    return dict(sorted(groups.items()))

def href(base,module,spring=False):
    return base+("/"+quote(module,safe="") if spring else "?module="+quote(module,safe=""))

def legend():
    return '<div class="zone-legend">'+''.join(f'<span class="zone-{c}">{label}</span>' for c,label in (
        ("none","Нет / мало данных"),("red","0–39%"),("orange","40–59%"),("yellow","60–79%"),
        ("lime","80–89%"),("green","90–100%")))+'</div>'

def zone_overview(report,base,spring=False):
    rows=report["rows"];allm=metrics(rows)
    body='<section id="knowledge-zones"><h2>Knowledge zones / Карта знаний</h2>'
    body+=f'<p>Охват: <strong>{allm["answered"]}/{allm["total"]}</strong> · Первая попытка: <strong>{percentage(allm["first"],allm["finalized"])}</strong> · Последняя попытка: <strong>{percentage(allm["latest"],allm["finalized"])}</strong></p>'
    body+='<p class="muted">Фон — последняя точность по уникальным заданиям текущей редакции; пропуски считаются ошибками. Фиолетовая шкала — независимый охват отвеченных вопросов. Порог окраски: минимум из размера группы и максимума (3, 20% группы с округлением вверх). При малой выборке или неполном охвате цвет предварительный. Активные попытки не учитываются. Это не прогноз сдачи.</p>'+legend()+coverage_legend()+'<div class="zone-grid">'
    for module,rs in group_rows(rows,"module").items():
        m=metrics(rs);color,label=zone(m)
        body+=f'<a class="zone-card zone-{color}" href="{h(href(base,module,spring))}"><span class="zone-name">{h(module)} · {h(NAMES.get(module,module))}</span><strong>{percentage(m["latest"],m["finalized"])}</strong><small>{h(label)} · {m["latest"]}/{m["finalized"]} верно</small>'+coverage_html(m)+evidence_html(m)+f'<small>Первая точность {percentage(m["first"],m["finalized"])}</small>'
        if not spring:
            t=metrics(report["transfer"].get(module,[]))
            body+=f'<small>Закреплено {m["retained"]}/{m["total"]} · Transfer {percentage(t["first"],t["finalized"])} ({t["finalized"]}/{t["total"]})</small>'
        body+='</a>'
    return body+'</div><p><a class="btn" href="'+h(base)+'">Подробнее / Knowledge zones</a></p></section>'

def train(module,token,spring,total):
    action="/spring/start" if spring else "/generate"
    body=f'<div class="zone-train"><form method="post" action="{action}"><input type="hidden" name="csrf" value="{h(token)}">'
    if spring:body+=f'<input type="hidden" name="module" value="{h(module)}">'
    else:body+=f'<input type="hidden" name="mode" value="module"><input type="hidden" name="modules" value="{h(module)}">'
    sizes=[n for n in (10,20,50) if n<=total]
    if spring:sizes=sizes or [10]
    if not sizes:return ''
    body+='<label>Вопросов <select name="size">'+''.join(f'<option>{n}</option>' for n in sizes)+'</select></label><button>Тренировать модуль</button></form>'
    if not spring:body+='<a href="/study">План повторения</a> · <a href="/knowledge">Transfer</a>'
    return body+'</div>'

def cell(rs):
    m=metrics(rs);color,label=zone(m)
    if not m["total"]:return '<span class="zone-cell zone-none" data-evidence="empty">—<small>Нет заданий</small></span>'
    return f'<span class="zone-cell zone-{color}" title="{h(label)}">{percentage(m["latest"],m["finalized"])}<small>{m["latest"]}/{m["finalized"]} верно</small>'+coverage_html(m)+evidence_html(m)+'</span>'

def trend(rows):
    # Cumulative first-attempt score and unique answered coverage by UTC day.
    days=defaultdict(lambda:[0,0,0])
    for r in rows:
        if r.get("first_time") is not None:
            day=datetime.fromtimestamp(r["first_time"],timezone.utc).date().isoformat()
            days[day][0]+=int(r["first"]);days[day][1]+=1
        if r.get("answered_time") is not None:
            day=datetime.fromtimestamp(r["answered_time"],timezone.utc).date().isoformat()
            days[day][2]+=1
    if not days:return '<p class="muted">Динамика появится после первой завершённой попытки.</p>'
    total=[0,0,0];data=[]
    for day,delta in sorted(days.items()):
        total=[a+b for a,b in zip(total,delta)]
        data.append((day,*total))
    body='<div class="table-scroll"><table><tr><th>Дата UTC</th><th>Первая точность (накопительно)</th><th>Охват (накопительно)</th></tr>'
    for day,ok,n,seen in data[-30:]:
        body+=f'<tr><td>{day}</td><td>{percentage(ok,n)} · {ok}/{n}</td><td>{percentage(seen,len(rows))} · {seen}/{len(rows)}</td></tr>'
    return body+'</table></div>'

def zone_detail(report,module,token,base,spring=False):
    groups=group_rows(report["rows"],"module")
    if module!="all" and module not in groups:raise ValueError("Unknown zone module")
    body='<h1>Knowledge zones / Карта знаний</h1><p><a href="'+h("/spring" if spring else "/")+'">На главную</a></p>'
    if module=="all":
        body+=zone_overview(report,base,spring)
        if not spring:body+='<section><h2>Динамика по дням</h2>'+trend(report["rows"])+'</section>'
        else:body+='<p class="muted">Spring: история не содержит времени, уверенности и интервального закрепления. Эти показатели не рассчитываются.</p>'
        return body
    rows=groups[module];m=metrics(rows);color,label=zone(m)
    body+=f'<section><p><a href="{h(base)}">Все модули</a></p><h2>{h(module)} · {h(NAMES.get(module,module))}</h2><div class="zone-card zone-{color}"><strong>{percentage(m["latest"],m["finalized"])}</strong>{h(label)} · последняя точность {m["latest"]}/{m["finalized"]}'+coverage_html(m)+evidence_html(m)+f'</div><p>Первая точность {percentage(m["first"],m["finalized"])} ({m["first"]}/{m["finalized"]})</p>'
    if not spring:
        t=metrics(report["transfer"].get(module,[]))
        body+=f'<p>Закреплено (актуально) {m["retained"]}/{m["total"]} · к повторению {m["due"]} · Transfer, первая попытка {percentage(t["first"],t["finalized"])} ({t["first"]}/{t["finalized"]}), охват {t["answered"]}/{t["total"]}</p>'
    else:body+='<p class="muted">Spring: нет данных для Retention, Transfer или динамики по датам.</p>'
    body+=train(module,token,spring,m["total"])+'</section>'
    topics=group_rows(rows,"topic")
    if any(r["level"] in LEVELS for r in rows):
        levels=list(LEVELS)
        extra=sorted({r["level"] for r in rows}-set(LEVELS));levels+=extra
        body+='<section><h2>Темы × сложность / Topic heatmap</h2>'+legend()+coverage_legend()+'<div class="table-scroll"><table class="zone-table"><tr><th>Тема</th>'+''.join('<th>'+h(l)+'</th>' for l in levels)+'</tr>'
        for topic,rs in topics.items():
            body+='<tr><th>'+h(topic)+'</th>'+''.join('<td>'+cell([r for r in rs if r["level"]==l])+'</td>' for l in levels)+'</tr>'
        body+='</table></div><p class="muted">В каждой ячейке: последняя точность, верно/завершено, независимый охват и статус выборки. Пустая группа и недостаток данных различаются. Цвет малой выборки не подтверждает освоение темы.</p></section>'
    else:
        body+='<section><h2>Темы / Topics</h2>'+legend()+coverage_legend()+'<div class="table-scroll"><table><tr><th>Тема</th><th>Точность и охват</th></tr>'
        for topic,rs in topics.items():body+='<tr><th>'+h(topic)+'</th><td>'+cell(rs)+'</td></tr>'
        body+='</table></div></section>'
    if not spring:body+='<section><h2>Динамика по дням</h2>'+trend(rows)+'</section>'
    return body
