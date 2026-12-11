"""Native HTML drilldown for the existing Knowledge Galaxy."""
from html import escape
from urllib.parse import quote
from mastery_zones import NAMES,percentage

LABELS={
 "INSUFFICIENT":"Insufficient evidence / Недостаточно данных",
 "IN_PROGRESS":"In progress / В процессе",
 "WEAK_FIRST":"Weak first accuracy / Слабая первая точность",
 "BROAD_STRONG_PRACTICE":"Broad strong practice / Широкая уверенная практика",
 "FRESH_RETENTION_BROAD":"Broad fresh retention / Широкое актуальное закрепление",
}
def h(v):return escape(str(v),quote=True)
def pct(m,n,d):return h(percentage(m[n],m[d]))
def line(m):
    return ('Coverage / Охват: '+h(m["answered"])+'/'+h(m["total"])+' · First / Первая: '+pct(m,"first","finalized")+
        ' ('+h(m["first"])+'/'+h(m["finalized"])+') · Latest / Последняя: '+pct(m,"latest","finalized")+
        ' · Fresh retained / Закреплено: '+h(m["retained"])+'/'+h(m["total"])+' · Due / К повторению: '+h(m["due"])+
        ' · Published pairs / Пары: '+h(m["pair_confirmed"])+'/'+h(m["pair_total"])+' confirmed')
def details(r,selected="all"):
    if selected!="all" and selected not in r["modules"]:raise ValueError("Unknown Galaxy module")
    out='<section id="galaxy-progression"><h2>Knowledge progression / Прогресс знаний</h2>'
    out+='<p>Study-bank evidence only; no official readiness or skill equivalence. / Только учебный банк; не допуск к экзамену и не независимая квалификация навыков.</p>'
    out+='<p>'+line(r["total"])+'</p><p>Broad strong practice / Широкая практика: '+h(r["broad"])+'/'+h(len(r["modules"]))+' modules · Authored topics / Авторские темы: '+h(r["topic_count"])+'</p>'
    if "skill_count" in r:out+='<p>Skill families / Семейства: '+h(r["skill_count"])+' · Unmapped questions / Без классификации: '+h(r["unmapped"])+' · '+h(r["skill_version"])+'</p>'
    out+='<p>Weak first accuracy / Слабые первые результаты: '+h(", ".join(r["weak"]) or "—")+'</p>'
    out+='<p class="cert-muted">Colors retain the existing Knowledge Zones latest-accuracy thresholds. Ring = answered coverage; D = reviews due. Progression uses sufficient samples, first and latest accuracy; strong practice requires ≥80% coverage, ≥85% first/latest and at least 5 answered items. Broad fresh retention additionally requires ≥80% fresh retained and no overdue item. Small topic groups remain provisional.</p>'
    out+='<form method="get" action="/galaxy"><label>Module / Модуль <select name="module"><option value="all">All / Все</option>'
    for m in r["modules"]:
        out+='<option value="'+h(m)+'"'+(' selected' if selected==m else '')+'>'+h(m+" · "+NAMES.get(m,m))+'</option>'
    out+='</select></label> <button>Open topics / Темы</button></form><div class="cert-node-list">'
    for m,v in r["modules"].items():
        out+='<a class="zone-'+h(v["color"])+'" href="/galaxy?module='+quote(m,safe="")+'#galaxy-topics" data-progression-module="'+h(m)+'"><strong>'+h(m+" · "+NAMES.get(m,m))+'</strong><small>'+h(LABELS[v["state"]])+'</small><small>'+line(v)+'</small><small>'+h(v["sample_label"])+'</small></a>'
    out+='</div></section>'
    if selected=="all":
        return out+'<section id="galaxy-topics"><h2>Topic drilldown / Темы</h2><p>Select a module above / Выберите модуль для раскрытия тем.</p></section>'
    m=r["modules"][selected]
    out+='<section id="galaxy-topics"><h2>'+h(selected+" · "+NAMES.get(selected,selected))+' — Topics / Темы</h2><p>Exact authored module/topic labels; synonyms are not merged. / Точные авторские метки банка, без объединения синонимов. Topic-specific generation is not implemented; training links open the existing module.</p>'
    url=quote(selected,safe="")
    out+='<p class="cert-actions"><a class="btn" href="/zones?module='+url+'">Module training / Тренировка модуля</a><a href="/knowledge?module='+url+'">Published transfer / Перенос</a><a href="/study">Due reviews / Повторение</a></p><div class="table-scroll"><table><thead><tr><th>Topic / Тема</th><th>Coverage</th><th>First / latest</th><th>Fresh / due</th><th>Pairs</th><th>Evidence</th></tr></thead><tbody>'
    for t in m["topics"]:
        out+='<tr data-galaxy-topic="'+h(t["id"])+'"><td>'+h(t["topic"])+'</td><td>'+h(t["answered"])+'/'+h(t["total"])+'</td><td>'+pct(t,"first","finalized")+' / '+pct(t,"latest","finalized")+' · n='+h(t["finalized"])+'</td><td>'+h(t["retained"])+' / '+h(t["due"])+'</td><td>'+h(t["pair_confirmed"])+'/'+h(t["pair_total"])+'</td><td>'+h(LABELS[t["state"]])+' · '+h(t["sample_label"])+'</td></tr>'
    out+='</tbody></table></div></section>'
    out+='<section id="galaxy-skills"><h2>Skill families / Семейства навыков</h2><p>Author-routed broad families, not verified synonyms or official objectives. J01 pins prompt, options and answer set; changed questions require review. J01 mappings are prompt-pinned; changed prompts require review. / Авторская группировка, не доказанное равенство навыков.</p><div class="table-scroll"><table><thead><tr><th>Family / Семейство</th><th>Source topics / Темы</th><th>Evidence / Данные</th></tr></thead><tbody>'
    for s in m.get("skills",[]):
        out+='<tr data-galaxy-skill="'+h(s["id"])+'"><td>'+h(s["label"])+' · '+h(s["status"])+'</td><td>'+h(", ".join(s["topics"]))+'</td><td>'+line(s)+'</td></tr>'
    return out+'</tbody></table></div></section>'
