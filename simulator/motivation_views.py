"""Read-only presentation; no answer keys, client-controlled points or exam hints."""
from html import escape

def xp_html(report):
    def h(v):return escape(str(v),quote=True)
    rows="".join("<tr><td>"+h(r["local_day"])+"</td><td>"+h(r["qid"])+"</td><td>"+h(r["reward_kind"])+"</td><td>"+h(r["points"])+"</td><td>"+h(r["reason"])+"</td></tr>" for r in report["rows"])
    return ('<h1 id="knowledge-xp">Knowledge XP / Очки знаний</h1><p><a href="/dashboard">Dashboard / Панель</a> · <a href="/study">Study / Тренировка</a></p>'
        '<h2>'+h(report["balance"])+' XP</h2><p>OCP Java 25 · Practice only / Только практика. '
        'XP is not mastery or exam readiness / XP не является допуском к экзамену.</p>'
        '<p>Spring: unavailable / Недоступно. Policy: '+h(report["policy"])+' · '+h(report["timezone"])+'</p>'
        '<div class="table-scroll" style="overflow-x:auto"><table><thead><tr><th>Date / Дата</th><th>Вопрос</th><th>Награда</th><th>XP</th><th>Evidence / Причина</th></tr></thead><tbody>'
        +rows+'</tbody></table></div>' if rows else
        '<h1 id="knowledge-xp">Knowledge XP / Очки знаний</h1><p><a href="/dashboard">Dashboard / Панель</a> · <a href="/study">Study / Тренировка</a></p>'
        '<p>0 XP · No eligible events / Нет подходящих событий. Spring unavailable / Недоступно.</p>'
        '<p>Practice only / Только практика. Not exam readiness / Не допуск к экзамену.</p>')

def dashboard_html(report,missions=None):
    result=xp_html(report)
    if missions is None:return result
    def h(v):return escape(str(v),quote=True)
    names={"NEW":"New questions / Новые вопросы","REVIEW":"Due reviews / Повторение",
           "TRANSFER":"Published transfer / Перенос знаний","DAYS":"Completed training days / Дни тренировок"}
    states={"NOT_APPLICABLE":"N/A / Нет доступных заданий","COMPLETED":"Completed / Выполнено",
            "PARTIAL":"Partial / Частично","PLANNED":"Planned / Запланировано"}
    def cards(goals):
        out=[]
        for g in goals:
            pct=0 if not g["target"] else min(100,100*g["achieved"]//g["target"])
            out.append('<section style="border:1px solid currentColor;border-radius:8px;padding:12px;margin:8px 0">'
                '<strong>'+h(names[g["kind"]])+'</strong> · '+h(g["achieved"])+'/'+h(g["target"])
                +(' · Optional / Необязательно' if g.get("optional") else '')
                +'<br><progress max="100" value="'+str(pct)+'" aria-label="'+h(names[g["kind"]])+'"></progress> '
                +h(states[g["status"]])
                +('<br>Unavailable revised items / Изменённые задания недоступны: '+h(g["stale"]) if g.get("stale") else '')
                +('<br>Correct / Верно: '+h(g["correct"])+' · Confirmed / Уверенно верно: '+h(g["confirmed"]) if "correct" in g else '')
                +'</section>')
        return "".join(out)
    daily=missions["day"];week=missions["week"]
    return ('<h1 id="daily-missions">Daily Missions / Миссии дня</h1><p>'+h(daily["day"])+' · '+h(missions["timezone"])+'</p>'
        +('<p>Planned rest / Запланированный отдых. Training remains optional / Тренировка необязательна.</p>' if daily.get('rest') else '')+
        '<p>Practice completion is not mastery / Выполнение задания не означает освоение знания.</p>'
        '<p><a href="/study">Open adaptive study / Открыть адаптивную тренировку</a></p>'
        +cards(daily["goals"])+'<h2>Weekly Goals / Недельные цели</h2><p>Week of / Неделя с '+h(week["week"])+'</p>'
        +cards(week["goals"])+result)
