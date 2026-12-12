"""MOT-R11 presentation only: evidence-driven learning command center.

No new XP or mastery policy; no feedback on an unfinished attempt.
"""
from html import escape
from datetime import date
def h(v):return escape(str(v),quote=True)

UX_CSS="""
.mot-ux{--mot-bg:#f3f6ff;--mot-card:#fff;--mot-ink:#172033;--mot-muted:#536079;--mot-border:#d5def1;--mot-accent:#4338ca;--mot-track:#e2e8f0;--mot-good:#17603b;--mot-warn:#9a5100;background:var(--mot-bg);color:var(--mot-ink);border:1px solid var(--mot-border);border-radius:16px;padding:clamp(12px,2vw,22px);margin:14px 0;overflow-wrap:anywhere}
.mot-ux h2,.mot-ux h3{color:var(--mot-ink);margin:0 0 8px}.mot-ux p{margin:8px 0}.mot-ux .mot-sub{color:var(--mot-muted);font-size:14px}.mot-ux a:not(.btn){color:var(--mot-accent)}
.mot-metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,140px),1fr));gap:10px;margin:12px 0}
.mot-metric,.mot-tile{background:var(--mot-card);border:1px solid var(--mot-border);border-radius:12px;padding:12px;min-width:0}
.mot-metric strong{display:block;font-size:clamp(20px,2.6vw,28px);line-height:1.15;color:var(--mot-ink);font-variant-numeric:tabular-nums}
.mot-metric small,.mot-tile small{display:block;color:var(--mot-muted);margin:4px 0}
.mot-tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,180px),1fr));gap:10px;margin:12px 0}
.mot-tile{display:block;text-decoration:none;color:var(--mot-ink)!important}.mot-tile:hover,.mot-tile:focus-visible{border-color:var(--mot-accent);outline-offset:2px}.mot-tile strong{display:block}
.mot-mark{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:11px;background:#e4e7ff;color:#3730a3;font-weight:800;margin-bottom:8px;font-size:14px}
.mot-meter{display:block;width:100%;height:10px;accent-color:var(--mot-accent);margin:7px 0}
.mot-goal{margin:8px 0;padding:10px 12px;background:var(--mot-card);border:1px solid var(--mot-border);border-radius:10px}
.mot-links{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0}
.mot-links .btn{white-space:normal;max-width:100%}
.mot-medal{display:grid;place-items:center;width:54px;height:54px;border-radius:50%;border:2px solid #818cf8;background:#eef2ff;color:#3730a3;font-weight:800;font-size:15px;margin-bottom:10px}
[data-state=LOCKED] .mot-medal{background:#e2e8f0;color:#475569;border-color:#94a3b8}
[data-state=HISTORICAL] .mot-medal{background:#fef3c7;color:#92400e;border-color:#d97706}
[data-state=CURRENT] .mot-medal{background:#dcfce7;color:#166534;border-color:#16a34a}
.mot-recovery-bar{display:flex;min-height:14px;border-radius:7px;overflow:hidden;background:var(--mot-track);margin:12px 0}
.mot-recovery-bar span{display:block;min-width:0}
.mot-status-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,140px),1fr));gap:8px}
@media(prefers-color-scheme:dark){.mot-ux{--mot-bg:#121b2c;--mot-card:#1e293b;--mot-ink:#f1f5f9;--mot-muted:#c0cce0;--mot-border:#43516b;--mot-accent:#c4b5fd;--mot-track:#334155;--mot-good:#86efac;--mot-warn:#fcd34d}}
@media(max-width:450px){.mot-ux{padding:12px}.mot-metrics,.mot-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}.mot-metric,.mot-tile{padding:10px}}
"""
TILES=(
 ("XP","Мотивационный центр","Миссии, ранг, XP и кампания","/motivation"),
 ("MAP","Галактика знаний","Прогресс по модулям","/galaxy"),
 ("BOSS","Арена испытаний","Generics, Streams, Concurrency","/motivation/boss"),
 ("FIX","Работа над ошибками","Восстановление знаний и рекорды","/motivation/errors"),
 ("AWD","Достижения","17 учебных наград","/motivation#achievement-gallery"),
 ("CAL","Календарь активности","Серия и недельная дисциплина","/motivation#training-activity"),
)
def links():
    return '<div class="mot-tiles">'+''.join('<a class="mot-tile" href="'+h(url)+'"><span class="mot-mark" aria-hidden="true">'+h(mark)+'</span><strong>'+h(title)+'</strong><small>'+h(desc)+'</small></a>' for mark,title,desc,url in TILES)+'</div>'
def metric(label,value):
    return '<div class="mot-metric"><small>'+h(label)+'</small><strong>'+h(value)+'</strong></div>'
def meter(value,total,label):
    return '<progress class="mot-meter" max="'+h(max(1,total))+'" value="'+h(min(max(0,value),max(1,total)))+'" aria-label="'+h(label)+'"></progress>'
def launch(enabled):
    if not enabled:
        return '<section class="mot-ux" id="motivation-disabled"><h2>Мотивация / Motivation</h2><p>Мотивационный режим выключен. Для персонального Java-режима запустите с <code>CERT_DOJO_MOTIVATION=1</code> или <code>--motivation</code>. В Docker задайте переменную в .env и пересоздайте контейнер.</p></section>'
    return '<section class="mot-ux" id="motivation-launch"><h2>Ваш учебный прогресс / Learning progress</h2><p class="mot-sub">Откройте мотивационный центр, чтобы увидеть реальные XP, ранг, серию и ежедневные миссии.</p>'+links()+'</section>'

def overview(xp,daily,activity,awards,campaign,*,active=None,compact=False):
    rank=awards["rank"];day=daily["day"]
    out='<section class="mot-ux" id="motivation-command-center"><p class="mot-sub">OCP Java SE 25 · Personal practice / Персональная практика</p><h2>Мой учебный прогресс / Personal Learning Center</h2><div class="mot-metrics">'
    values = [
        ("Knowledge XP", xp["balance"]),
        ("Учебный ранг", rank["title"]),
        ("Серия тренировок", str(activity["current_streak"])+" дн."),
        ("Достижения", str(awards["earned"])+"/"+str(awards["total"])),
    ]
    for label,value in values:
        out+=metric(label,value)
    out+='</div>'
    if rank["next"]:
        nxt=rank["next"];passed=sum(g["met"] for g in nxt["requirements"])
        out+='<p><strong>Следующий ранг: '+h(nxt["title"])+'</strong> · '+h(passed)+'/'+h(len(nxt["requirements"]))+' условий</p>'+meter(passed,len(nxt["requirements"]),"Rank requirements")+'<p class="mot-sub">Все условия обязательны; XP сам по себе не определяет ранг.</p>'
    if campaign and campaign.get("campaign") and campaign["campaign"]["status"] in ("ACTIVE","PAUSED"):
        c=campaign["campaign"];total=max(1,(date.fromisoformat(c["target_day"])-date.fromisoformat(c["start_day"])).days+1)
        elapsed=max(0,min(total,total-campaign["remaining_days"]))
        out+='<div class="mot-goal"><strong>Кампания / Campaign · '+h(c["status"])+'</strong><p>Цель '+h(c["target_day"])+' · '+h(campaign["remaining_days"])+' дней осталось · '+h(c["daily_minutes"])+' мин/день</p>'+meter(elapsed,total,"Calendar progress")+'<small>Календарный прогресс, не готовность к экзамену.</small></div>'
    else:out+='<p><a href="/motivation#certification-campaign">Настроить кампанию подготовки / Set campaign</a></p>'
    out+='<h3>Миссии сегодня / Today</h3>'
    if day.get("preview"):out+='<p class="mot-sub">Предварительный план: цели будут зафиксированы при открытии Study, Motivation или запуске адаптивной тренировки.</p>'
    names={"NEW":"Новые вопросы","REVIEW":"Повторение","TRANSFER":"Перенос знаний"}
    if day.get("rest"):out+='<p>Запланированный отдых · тренировка необязательна.</p>'
    for g in day["goals"]:
        out+='<div class="mot-goal"><strong>'+h(names[g["kind"]])+'</strong> · '+h(g["achieved"])+'/'+h(g["target"])+(' · необязательно' if g["optional"] else '')+meter(g["achieved"],g["target"],names[g["kind"]])+'<small>'+("Нет заданий" if not g["target"] else "Выполнено" if g["status"]=="COMPLETED" else "В работе")+'</small></div>'
    out+='<div class="mot-links">'
    if active:out+='<a class="btn" href="/attempt/'+h(active)+'">Продолжить тренировку</a>'
    elif not day.get("rest"):out+='<a class="btn" href="/study?size='+h(daily["size"])+'">Начать учебный план</a>'
    out+='<a href="/motivation#daily-missions">Все миссии и недельные цели</a></div>'
    if not compact:out+=links()
    return out+'<p class="mot-sub">Реальные учебные данные. Не официальный ранг и не допуск к экзамену.</p></section>'

def reward(attempt,xp,activity,daily,awards,entries):
    if attempt["finished"] is None:raise ValueError("Unfinished motivation reward")
    # Ledger contribution, not difference of global balances; corrections remain visible.
    positive=sum(e["points"] for e in entries if e["points"]>0)
    net=sum(e["points"] for e in entries)
    out='<section class="mot-ux" id="motivation-result"><h2>Тренировка завершена / Training feedback</h2><div class="mot-metrics">'
    values = [
        ("XP за эту попытку", "+"+str(positive)),
        ("Баланс XP сейчас", xp["balance"]),
        ("Текущая серия", str(activity["current_streak"])+" дн."),
        ("Текущий ранг", awards["rank"]["title"]),
    ]
    for label,value in values:
        out+=metric(label,value)
    out+='</div>'
    if net!=positive:out+='<p>С учётом корректировок вклад попытки: '+h(net)+' XP.</p>'
    if not positive:out+='<p class="mot-sub">Нет нового начисления XP за эту попытку. Повторные, преждевременные, неуверенные и исторические ответы могут не давать XP.</p>'
    credited=sum(e["attempt"]==attempt["id"] for g in daily["day"]["goals"] for e in g["evidence"])
    out+='<p>Вклад попытки в миссии текущего дня ('+h(daily["day"]["day"])+'): <strong>'+h(credited)+'</strong> заданий.</p>'
    out+='<p>Достижения сейчас: '+h(awards["earned"])+'/'+h(awards["total"])+'. Исторические награды и текущая квалификация различаются.</p>'
    out+='<div class="mot-links"><a class="btn" href="/motivation/errors">Работа над ошибками</a><a href="/motivation">Мой прогресс</a><a href="/study">Следующая тренировка</a></div><p class="mot-sub">Баланс, ранг и серия отражают состояние сейчас, не исторический снимок. Обновление страницы не создаёт повторную награду.</p></section>'
    return out

def recovery_summary(counts):
    names={"RECOVERED":"Устранено","RECOVERING":"Восстановление","UNRESOLVED":"Не устранено","REGRESSED":"Повторная ошибка","REVIEW_DUE":"К повторению"}
    colors={"RECOVERED":"#16a34a","RECOVERING":"#2563eb","UNRESOLVED":"#d97706","REGRESSED":"#dc2626","REVIEW_DUE":"#9333ea"}
    total=sum(counts.values())
    out='<section class="mot-ux" id="motivation-recovery-summary"><h2>Прогресс восстановления</h2><p>'+h(counts.get("RECOVERED",0))+'/'+h(total)+' текущих вопросов восстановлено</p>'
    if total:out+='<div class="mot-recovery-bar" aria-hidden="true">'+''.join('<span style="width:'+str(100*counts.get(k,0)/total)+'%;background:'+colors[k]+'"></span>' for k in names)+'</div>'
    out+='<div class="mot-status-grid">'+''.join(metric(names[k],counts.get(k,0)) for k in names)+'</div></section>'
    return out
