"""Accessible professional achievement gallery; no client award mutation."""
from html import escape
from datetime import datetime,timezone
from motivation_visual import emblem

LABELS={"xp":"XP","coverage":"Охват, %","first_total":"Первые попытки","accuracy":"Точность первых ответов, %",
 "fresh":"Актуальные закреплённые знания","pairs":"Уверенные пары переноса","recoveries":"Восстановленные знания",
 "days":"Зачётные дни","longest":"Рекорд серии","answered":"Отвеченные вопросы",
 "module_J05":"J05: полный охват и ≥80%","module_J06":"J06: полный охват и ≥80%","module_J09":"J09: полный охват и ≥80%"}
def gallery_html(r):
    def h(v):return escape(str(v),quote=True)
    def fmt(v):return "нет данных" if v is None else str(round(v,1)) if isinstance(v,float) else str(v)
    rank=r["rank"]
    out='<section id="career-rank"><h2>Career Rank / Учебный ранг</h2><p><strong>'+h(rank["title"])+'</strong> · Исторический максимум: '+h(r["best_rank"])+'</p>'
    out+='<p>Internal study rank only; not a job title, official certificate or exam readiness. / Внутренний учебный ранг, не должность, сертификат или допуск. Ранг может снизиться, если подтверждения устарели.</p>'
    if rank["next"]:
        out+='<h3>Следующий ранг: '+h(rank["next"]["title"])+'</h3><ul>'
        for g in rank["next"]["requirements"]:
            out+='<li>'+h(LABELS[g["metric"]])+': '+h(fmt(g["actual"]))+' / '+h(g["target"])+' · '+("Выполнено" if g["met"] else "Не выполнено")+'</li>'
        out+='</ul>'
    out+='<p>Точные первые ответы: '+h(r["metrics"]["first_correct"])+'/'+h(r["metrics"]["first_total"])+' · банк: '+h(r["metrics"]["answered"])+'/'+h(r["metrics"]["inventory"])+'</p></section>'
    out+='<section id="achievement-gallery"><h2>Achievement Gallery / Достижения</h2><p>Получено: '+h(r["earned"])+'/'+h(r["total"])+' · '+h(r["policy"])+'</p><div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,190px),1fr));gap:8px">'
    states={"CURRENT":"Подтверждено","HISTORICAL":"Историческое; сейчас не подтверждено","LOCKED":"Не получено"}
    for g in r["gallery"]:
        recognized="" if g["recognized"] is None else '<p>Получено (UTC): '+h(datetime.fromtimestamp(g["recognized"],timezone.utc).isoformat())+'</p>'
        actual=g["actual"];pct=0 if actual is None else min(100,max(0,100*actual/g["target"]))
        out+='<article style="border:1px solid currentColor;border-radius:10px;padding:10px;overflow-wrap:anywhere" data-achievement="'+h(g["code"])+'" data-state="'+h(g["state"])+'">'+emblem(g["code"])+'<h3>'+h(g["en"])+' / '+h(g["ru"].replace("свежих retained","актуальных закреплённых"))+'</h3><p>'+h(states[g["state"]])+'</p><progress max="100" value="'+h(pct)+'" aria-label="'+h(g["en"])+'"></progress><p>'+h(fmt(actual))+' / '+h(g["target"])+'</p>'+recognized+'</article>'
    return out+'</div></section>'
