"""Native HTML drilldown for the existing Knowledge Galaxy."""
from html import escape
from motivation_labels import status
from urllib.parse import quote
from mastery_zones import NAMES,percentage

LABELS={
 "INSUFFICIENT":"Недостаточно данных",
 "IN_PROGRESS":"В процессе",
 "WEAK_FIRST":"Низкая точность первых ответов",
 "BROAD_STRONG_PRACTICE":"Широкая уверенная практика",
 "FRESH_RETENTION_BROAD":"Широкое актуальное закрепление",
}
def h(v):return escape(str(v),quote=True)
def pct(m,n,d):return h(percentage(m[n],m[d]))
def line(m):
    return ('Охват: '+h(m["answered"])+'/'+h(m["total"])+' · Первая точность: '+pct(m,"first","finalized")+
        ' ('+h(m["first"])+'/'+h(m["finalized"])+') · Последняя точность: '+pct(m,"latest","finalized")+
        ' · Закреплено: '+h(m["retained"])+'/'+h(m["total"])+' · К повторению: '+h(m["due"])+
        ' · Пары переноса: '+h(m["pair_confirmed"])+'/'+h(m["pair_total"])+' подтверждено')
def details(r,selected="all"):
    if selected!="all" and selected not in r["modules"]:raise ValueError("Unknown Galaxy module")
    out='<section id="galaxy-progression"><h2>Knowledge progression / Прогресс знаний</h2>'
    out+='<p>Только учебный банк; не допуск к экзамену и не независимая квалификация навыков.</p>'
    out+='<p>'+line(r["total"])+'</p><p>Широкая практика: '+h(r["broad"])+'/'+h(len(r["modules"]))+' модулей · Авторские темы: '+h(r["topic_count"])+'</p>'
    if "skill_count" in r:out+='<p>Семейства навыков: '+h(r["skill_count"])+' · Без классификации: '+h(r["unmapped"])+' · '+h(r["skill_version"])+'</p>'
    out+='<p>Слабые первые результаты: '+h(", ".join(r["weak"]) or "—")+'</p>'
    out+='<p class="cert-muted">Цвет отражает пороги последней точности Knowledge Zones. Кольцо — охват отвеченных вопросов; D — к повторению. Уверенная практика требует достаточной выборки, охвата ≥80%, первой и последней точности ≥85% и не менее пяти отвеченных заданий. Актуальное закрепление дополнительно требует ≥80% закреплённых знаний и отсутствия просроченных повторений. Малые группы тем дают предварительную оценку.</p>'
    out+='<form method="get" action="/galaxy"><label>Модуль <select name="module"><option value="all">Все</option>'
    for m in r["modules"]:
        out+='<option value="'+h(m)+'"'+(' selected' if selected==m else '')+'>'+h(m+" · "+NAMES.get(m,m))+'</option>'
    out+='</select></label> <button>Открыть темы</button></form><div class="cert-node-list">'
    for m,v in r["modules"].items():
        out+='<a class="zone-'+h(v["color"])+'" href="/galaxy?module='+quote(m,safe="")+'#galaxy-topics" data-progression-module="'+h(m)+'"><strong>'+h(m+" · "+NAMES.get(m,m))+'</strong><small>'+h(LABELS[v["state"]])+'</small><small>'+line(v)+'</small><small>'+h(v["sample_label"])+'</small></a>'
    out+='</div></section>'
    if selected=="all":
        return out+'<section id="galaxy-topics"><h2>Topic drilldown / Темы</h2><p>Выберите модуль для раскрытия тем.</p></section>'
    m=r["modules"][selected]
    out+='<section id="galaxy-topics"><h2>'+h(selected+" · "+NAMES.get(selected,selected))+' — Topics / Темы</h2><p>Точные авторские метки банка без объединения синонимов. Генерация по отдельной теме пока недоступна; ссылки открывают тренировку модуля.</p>'
    url=quote(selected,safe="")
    out+='<p class="cert-actions"><a class="btn" href="/zones?module='+url+'">Тренировка модуля</a><a href="/knowledge?module='+url+'">Перенос знаний</a><a href="/study">Повторение</a></p><div class="table-scroll"><table><thead><tr><th>Тема</th><th>Охват</th><th>Первая / последняя точность</th><th>Закреплено / к повторению</th><th>Пары</th><th>Данные</th></tr></thead><tbody>'
    for t in m["topics"]:
        out+='<tr data-galaxy-topic="'+h(t["id"])+'"><td>'+h(t["topic"])+'</td><td>'+h(t["answered"])+'/'+h(t["total"])+'</td><td>'+pct(t,"first","finalized")+' / '+pct(t,"latest","finalized")+' · n='+h(t["finalized"])+'</td><td>'+h(t["retained"])+' / '+h(t["due"])+'</td><td>'+h(t["pair_confirmed"])+'/'+h(t["pair_total"])+'</td><td>'+h(LABELS[t["state"]])+' · '+h(t["sample_label"])+'</td></tr>'
    out+='</tbody></table></div></section>'
    out+='<section id="galaxy-skills"><h2>Семейства навыков навыков</h2><p>Авторские широкие семейства, а не доказанное равенство навыков или официальные цели экзамена. Для J01 зафиксированы формулировка, варианты и ключ ответа; изменённый вопрос требует повторной проверки.</p><div class="table-scroll"><table><thead><tr><th>Семейство</th><th>Исходные темы</th><th>Данные</th></tr></thead><tbody>'
    for s in m.get("skills",[]):
        out+='<tr data-galaxy-skill="'+h(s["id"])+'"><td>'+h(s["label"])+' · '+h(status(s["status"]))+'</td><td>'+h(", ".join(s["topics"]))+'</td><td>'+line(s)+'</td></tr>'
    return out+'</tbody></table></div></section>'
