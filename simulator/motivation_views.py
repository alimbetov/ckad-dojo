"""Read-only presentation; no answer keys, client-controlled points or exam hints."""
from html import escape
from motivation_labels import status,reason

def xp_html(report):
    def h(v):return escape(str(v),quote=True)
    rows="".join("<tr><td>"+h(r["local_day"])+"</td><td>"+h(r["qid"])+"</td><td>"+h(status(r["reward_kind"]))+"</td><td>"+h(r["points"])+"</td><td>"+h(reason(r["reason"]))+"</td></tr>" for r in report["rows"])
    return ('<h1 id="knowledge-xp">Knowledge XP / Очки знаний</h1><p><a href="/dashboard">Панель</a> · <a href="/study">Тренировка</a></p>'
        '<h2>'+h(report["balance"])+' XP</h2><p>OCP Java 25 · Только практика. '
        'XP не подтверждает освоение знаний и не является допуском к экзамену.</p>'
        '<p>Для Spring мотивация пока недоступна. Версия правил: '+h(report["policy"])+' · '+h(report["timezone"])+'</p>'
        '<div class="table-scroll" style="overflow-x:auto"><table><thead><tr><th>Дата</th><th>Вопрос</th><th>Награда</th><th>XP</th><th>Причина</th></tr></thead><tbody>'
        +rows+'</tbody></table></div>' if rows else
        '<h1 id="knowledge-xp">Knowledge XP / Очки знаний</h1><p><a href="/dashboard">Панель</a> · <a href="/study">Тренировка</a></p>'
        '<p>0 XP · Нет подходящих событий. Для Spring мотивация пока недоступна.</p>'
        '<p>Только учебная практика. Не допуск к экзамену.</p>')

def dashboard_html(report,missions=None):
    result=xp_html(report)
    if missions is None:return result
    def h(v):return escape(str(v),quote=True)
    names={"NEW":"Новые вопросы","REVIEW":"Повторение",
           "TRANSFER":"Перенос знаний","DAYS":"Дни тренировок"}
    states={"NOT_APPLICABLE":"Нет доступных заданий","COMPLETED":"Выполнено",
            "PARTIAL":"Частично","PLANNED":"Запланировано"}
    def cards(goals):
        out=[]
        for g in goals:
            pct=0 if not g["target"] else min(100,100*g["achieved"]//g["target"])
            out.append('<section style="border:1px solid currentColor;border-radius:8px;padding:12px;margin:8px 0">'
                '<strong>'+h(names[g["kind"]])+'</strong> · '+h(g["achieved"])+'/'+h(g["target"])
                +(' · Необязательно' if g.get("optional") else '')
                +'<br><progress max="100" value="'+str(pct)+'" aria-label="'+h(names[g["kind"]])+'"></progress> '
                +h(states[g["status"]])
                +('<br>Изменённые задания недоступны: '+h(g["stale"]) if g.get("stale") else '')
                +('<br>Верно: '+h(g["correct"])+' · Уверенно верно: '+h(g["confirmed"]) if "correct" in g else '')
                +'</section>')
        return "".join(out)
    daily=missions["day"];week=missions["week"]
    return ('<h1 id="daily-missions">Daily Missions / Миссии дня</h1><p>'+h(daily["day"])+' · '+h(missions["timezone"])+'</p>'
        +('<p>Запланированный отдых. Тренировка необязательна.</p>' if daily.get('rest') else '')+
        '<p>Выполнение задания не означает освоение знания.</p>'
        '<p><a href="/study">Открыть адаптивную тренировку</a></p>'
        +cards(daily["goals"])+'<h2>Weekly Goals / Недельные цели</h2><p>Неделя с '+h(week["week"])+'</p>'
        +cards(week["goals"])+result)
