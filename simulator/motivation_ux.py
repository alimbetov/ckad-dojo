"""MOT-R11 presentation only: evidence-driven learning command center.

No new XP or mastery policy; no feedback on an unfinished attempt.
"""
from html import escape
from motivation_labels import status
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
ICONS = {
  "XP": "M13 2 4 14h7l-1 8 10-12h-7z",
  "MAP": "M12 2v20M2 12h20M12 5a7 7 0 1 0 0 14 7 7 0 0 0 0-14z",
  "BOSS": "M12 2 21 6v6c0 5-5 8-9 10-4-2-9-5-9-10V6z M8 12l3 3 5-6",
  "FIX": "M20 11a8 8 0 1 1-3-6M20 3v6h-6M12 8v4l3 2",
  "AWD": "M8 3h8v7a4 4 0 0 1-8 0z M8 5H4v3a4 4 0 0 0 4 4 M16 5h4v3a4 4 0 0 1-4 4 M12 14v5M7 21h10",
  "CAL": "M4 5h16v16H4z M4 10h16M8 2v6M16 2v6M8 15l3 3 5-5",
  "RANK": "M12 2 21 7v10l-9 5-9-5V7z M7 12l3 3 7-7",
  "STREAK": "M12 2c0 7 7 8 7 13a7 7 0 0 1-14 0c0-4 3-6 7-13z M12 12l-3 5 3 3 3-3z"
}
def glyph(code):
    return '<svg class="mot-glyph" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="'+ICONS[code]+'" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def hero(rank,awards,active,rest,size):
    metrics=awards["metrics"]
    answered=metrics["answered"];total=metrics["inventory"]
    pct=min(100,max(0,round(100*answered/max(1,total))))
    action=('<a class="btn mot-primary" href="/attempt/'+h(active)+'">Продолжить тренировку</a>' if active else
            '<a class="btn mot-primary" href="/study?size='+h(size)+'">Начать тренировку</a>' if not rest else
            '<p class="mot-hero-note">Сегодня запланирован отдых</p>')
    return (
        '<div class="mot-hero" data-visual-version="r12">'
        '<div class="mot-hero-copy"><p class="mot-eyebrow">CERT-DOJO · ROAD TO OCP JAVA 25</p>'
        '<h2>Мой учебный прогресс / Personal Learning Center</h2>'
        '<p class="mot-hero-note">Твой ранг: <strong>'+h(rank["title"])+'</strong></p>'
        '<div class="mot-hero-actions">'+action+'<a class="mot-hero-secondary" href="/galaxy">Карта знаний</a></div>'
        '</div><div class="mot-hero-coverage">'
        '<svg viewBox="0 0 120 120" class="mot-orbit" aria-hidden="true"><circle cx="60" cy="60" r="53" fill="none" stroke="#ffffff26" stroke-width="1"/>'
        '<circle cx="60" cy="60" r="45" fill="none" stroke="#ffffff26" stroke-width="8"/>'
        '<circle cx="60" cy="60" r="45" fill="none" stroke="#67e8f9" stroke-width="8" pathLength="100" stroke-linecap="round" stroke-dasharray="'+h(pct)+' 100" transform="rotate(-90 60 60)"/>'
        '<text x="60" y="58" fill="white" font-size="27" text-anchor="middle" font-weight="750">'+h(pct)+'%</text>'
        '<text x="60" y="75" fill="#dbeafe" font-size="10" text-anchor="middle">ОХВАТ</text></svg>'
        '<strong>'+h(answered)+' / '+h(total)+'</strong><span>Вопросов отвечено</span><small>Не оценка готовности к экзамену</small></div></div>'
    )

def links():
    return '<div class="mot-tiles">'+''.join('<a class="mot-tile" data-tile="'+h(mark)+'" href="'+h(url)+'"><span class="mot-mark" aria-hidden="true">'+glyph(mark)+'</span><strong>'+h(title)+'</strong><small>'+h(desc)+'</small></a>' for mark,title,desc,url in TILES)+'</div>'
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
    out='<section class="mot-ux" id="motivation-command-center">'+hero(rank,awards,active,day.get("rest"),daily["size"])+'<div class="mot-metrics mot-kpis">'
    values = [
        ("Knowledge XP", xp["balance"]),
        ("Учебный ранг", rank["title"]),
        ("Серия тренировок", str(activity["current_streak"])+" дн."),
        ("Достижения", str(awards["earned"])+"/"+str(awards["total"])),
    ]
    for (label,value),code in zip(values,("XP","RANK","STREAK","AWD")):
        out+='<div class="mot-metric" data-kpi="'+code+'"><span class="mot-kpi-icon">'+glyph(code)+'</span><small>'+h(label)+'</small><strong>'+h(value)+'</strong></div>'
    out+='</div>'
    if rank["next"]:
        nxt=rank["next"];passed=sum(g["met"] for g in nxt["requirements"])
        out+='<p><strong>Следующий ранг: '+h(nxt["title"])+'</strong> · '+h(passed)+'/'+h(len(nxt["requirements"]))+' условий</p>'+meter(passed,len(nxt["requirements"]),"Условия следующего ранга")+'<p class="mot-sub">Все условия обязательны; XP сам по себе не определяет ранг.</p>'
    if campaign and campaign.get("campaign") and campaign["campaign"]["status"] in ("ACTIVE","PAUSED"):
        c=campaign["campaign"];total=max(1,(date.fromisoformat(c["target_day"])-date.fromisoformat(c["start_day"])).days+1)
        elapsed=max(0,min(total,total-campaign["remaining_days"]))
        out+='<div class="mot-goal"><strong>Кампания · '+h(status(c["status"]))+'</strong><p>Цель '+h(c["target_day"])+' · '+h(campaign["remaining_days"])+' дней осталось · '+h(c["daily_minutes"])+' мин/день</p>'+meter(elapsed,total,"Календарный прогресс")+'<small>Календарный прогресс, не готовность к экзамену.</small></div>'
    else:out+='<p><a href="/motivation#certification-campaign">Настроить кампанию подготовки</a></p>'
    if not compact:out+='<h3 class="mot-section-title">Твой учебный маршрут</h3>'+links()
    out+='<h3 class="mot-section-title">Миссии сегодня</h3>'
    if day.get("preview"):out+='<p class="mot-sub">Предварительный план: цели будут зафиксированы при открытии раздела «Тренировка», «Мотивация» или запуске адаптивной тренировки.</p>'
    names={"NEW":"Новые вопросы","REVIEW":"Повторение","TRANSFER":"Перенос знаний"}
    if day.get("rest"):out+='<p>Запланированный отдых · тренировка необязательна.</p>'
    out+='<div class="mot-mission-grid">'
    for g in day["goals"]:
        out+='<div class="mot-goal" data-mission="'+h(g["kind"])+'"><strong>'+h(names[g["kind"]])+'</strong> · '+h(g["achieved"])+'/'+h(g["target"])+(' · необязательно' if g["optional"] else '')+meter(g["achieved"],g["target"],names[g["kind"]])+'<small>'+("Нет заданий" if not g["target"] else "Выполнено" if g["status"]=="COMPLETED" else "В работе")+'</small></div>'
    out+='</div><div class="mot-links"><a href="/motivation#daily-missions">Все миссии и недельные цели</a></div>'
    return out+'<p class="mot-sub">Реальные учебные данные. Не официальный ранг и не допуск к экзамену.</p></section>'

def reward(attempt,xp,activity,daily,awards,entries):
    if attempt["finished"] is None:raise ValueError("Unfinished motivation reward")
    # Ledger contribution, not difference of global balances; corrections remain visible.
    positive=sum(e["points"] for e in entries if e["points"]>0)
    net=sum(e["points"] for e in entries)
    out='<section class="mot-ux" id="motivation-result"><h2>Тренировка завершена</h2><div class="mot-metrics">'
    values = [
        ("XP за эту попытку", "+"+str(positive)),
        ("Баланс XP сейчас", xp["balance"]),
        ("Текущая серия", str(activity["current_streak"])+" дн."),
        ("Текущий ранг", awards["rank"]["title"]),
    ]
    for label,value in values:
        out+=metric(label,value)
    out+='</div><span hidden data-reward-positive="'+h(positive)+'" data-reward-net="'+h(net)+'"></span>'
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
