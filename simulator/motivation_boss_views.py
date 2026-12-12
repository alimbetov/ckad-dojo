"""Server-rendered Boss Arena. Only finalized outcomes and aggregate inventory."""
from html import escape
from motivation_labels import status
from motivation_visual import emblem
def h(v):return escape(str(v),quote=True)
def arena_html(r,token):
    body='<section id="boss-arena"><h1>Boss Battle Arena / Арена испытаний</h1><p>Опубликованная практика L4–L5, не независимый экзамен. Победа: ≥80%, полные ответы и отправка до истечения времени. Дополнительные XP не начисляются.</p><p><a href="/motivation">Motivation / Мотивация</a> · <a href="/galaxy">Галактика знаний</a></p>'
    if r["active"]:body+='<p><a href="/attempt/'+h(r["active"])+'">Resume existing practice / Продолжить текущую тренировку</a></p>'
    body+='<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:12px">'
    for d in r["definitions"]:
        body+='<article class="mot-ux" data-boss="'+h(d["code"])+'">'+emblem(d["code"],boss=True)+'<h2>'+h(d["title"])+'</h2><p>'+h(d["module"] or "Все модули Java")+' · L4–L5</p><p>Банк: '+h(d["pool"])+' · Не назначались локально: '+h(d["fresh"])+'</p><p>Победы текущей версии: '+h(d["current_wins"])+' · Исторические: '+h(d["wins"])+'</p>'
        for n in d["sizes"]:
            if n>d["pool"]:body+='<p>'+h(n)+' — Недостаточно заданий</p>'
            elif not r["active"]:
                body+='<form method="post" action="/motivation/boss/start"><input type="hidden" name="csrf" value="'+h(token)+'"><input type="hidden" name="boss" value="'+h(d["code"])+'"><input type="hidden" name="size" value="'+h(n)+'"><button>'+h(n)+' вопросов · '+h(n*144//60)+' мин / Начать</button></form>'
        for rec in d["records"]:
            body+='<p>Рекорд: '+h(rec["correct"])+'/'+h(rec["size"])+' · '+h(status(rec["exposure"]))+'</p>'
        body+='</article>'
    body+='</div><h2>Завершённые испытания</h2><div class="table-scroll"><table><thead><tr><th>Испытание</th><th>Результат</th><th>Исход</th><th>Новые / Всего</th></tr></thead><tbody>'
    for a in r["history"]:
        body+='<tr><td><a href="/attempt/'+h(a["attempt"])+'">'+h(a["code"])+'</a></td><td>'+h(a["correct"])+'/'+h(a["size"])+'</td><td>'+("Victory / Победа" if a["passed"] else "Practice / Практика")+' · '+h(status(a["completion"]))+'</td><td>'+h(a["fresh"])+'/'+h(a["size"])+' · '+h(status(a["exposure"]))+'</td></tr>'
    return body+'</tbody></table></div><p>Новые вопросы определяются по локальной истории назначений; они могли встречаться за пределами симулятора.</p></section>'
