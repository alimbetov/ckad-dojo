"""Accessible 12-week practice calendar; all state derived server-side."""
from html import escape

def activity_html(r,token):
    def h(v):return escape(str(v),quote=True)
    states={"QUALIFIED":"Qualified / Тренировка","REST":"Rest / Отдых","REST_ACTIVE":"Rest + practice / Отдых и практика",
            "OPEN":"Today / Сегодня","INACTIVE":"No qualified session / Нет зачётной тренировки","BEFORE_ACTIVATION":"Not tracked / Не отслеживалось"}
    colors={"QUALIFIED":"#15803d","REST":"#64748b","REST_ACTIVE":"#0e7490","OPEN":"#475569","INACTIVE":"#64748b","BEFORE_ACTIVATION":"#475569"}
    codes={"QUALIFIED":"Q","REST":"R","REST_ACTIVE":"R+","OPEN":"·","INACTIVE":"–","BEFORE_ACTIVATION":"?"}
    cells=[]
    for c in r["cells"]:
        label=c["day"]+": "+states[c["state"]]+"; "+str(c["items"])+" items; "+str(c["pairs"])+" pairs"
        cells.append('<div title="'+h(label)+'" aria-label="'+h(label)+'" role="listitem" style="border:1px solid '+colors[c["state"]]+';background:color-mix(in srgb,'+colors[c["state"]]+' 22%,transparent);border-radius:4px;text-align:center;padding:3px;font-size:12px;min-width:25px"><span aria-hidden="true">'+h(codes[c["state"]])+'</span><br>'+h(c["day"][8:])+'</div>')
    def ratio(d):
        return str(d["qualified"])+"/"+str(d["planned"])+" ("+("N/A" if d["percent"] is None else str(d["percent"])+"%")+")"
    hidden='<input type="hidden" name="csrf" value="'+h(token)+'">'
    future="".join('<form method="post" action="/motivation/rest" style="display:inline-block;margin:4px">'+hidden+
                   '<input type="hidden" name="day" value="'+h(d)+'"><button name="action" value="cancel">'+h(d)+' · Cancel / Отменить</button></form>' for d in r["future_rest"])
    return ('<section id="training-activity"><h2>Training Streak / Серия тренировок</h2>'
            '<p>Current / Текущая: <strong>'+h(r["current_streak"])+'</strong> · Longest / Рекорд: <strong>'+h(r["longest_streak"])+'</strong></p>'
            '<p>Qualified days / Зачётные дни: '+h(r["qualified_days"])+' · 7 days / 7 дней: '+h(ratio(r["week"]))+' · 30 days / 30 дней: '+h(ratio(r["month"]))+'</p>'
            '<p>One session with 5 distinct complete answers, or a completed smaller due/transfer mission. '
            'Одна сессия с 5 различными полными ответами или завершённая малая миссия повторения/переноса. Это активность, не mastery.</p>'
            '<h3>Activity Heatmap / Календарь активности (84 days)</h3>'
            '<div class="table-scroll" style="overflow-x:auto"><div role="list" aria-label="84-day activity calendar" style="display:grid;grid-auto-flow:column;grid-template-rows:repeat(7,auto);grid-template-columns:repeat(12,minmax(30px,1fr));gap:3px;min-width:390px">'+''.join(cells)+'</div></div>'
            '<p>Q — qualified / зачёт; R — rest / отдых; R+ — rest with practice / отдых с практикой; · — today / сегодня; – — no qualified session / нет зачёта; ? — not tracked / не отслеживалось.</p>'
            '<h3>Plan rest / Запланировать отдых</h3><p>Future dates only; rest neither advances nor breaks a streak. / Только будущие даты; отдых не увеличивает и не прерывает серию.</p>'
            '<form method="post" action="/motivation/rest">'+hidden+'<label> Date / Дата <input required type="date" name="day" min="'+h(r["min_rest"])+'" max="'+h(r["max_rest"])+'" value="'+h(r["min_rest"])+'"></label> '
            '<button name="action" value="plan">Plan / Запланировать</button></form><div>'+future+'</div></section>')
