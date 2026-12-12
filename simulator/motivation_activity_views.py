"""Accessible 12-week practice calendar; all state derived server-side."""
from html import escape

def activity_html(r,token):
    def h(v):return escape(str(v),quote=True)
    states={"QUALIFIED":"Зачётная тренировка","REST":"Отдых","REST_ACTIVE":"Отдых и практика",
            "OPEN":"Сегодня","INACTIVE":"Нет зачётной тренировки","BEFORE_ACTIVATION":"Не отслеживалось"}
    colors={"QUALIFIED":"#15803d","REST":"#64748b","REST_ACTIVE":"#0e7490","OPEN":"#475569","INACTIVE":"#64748b","BEFORE_ACTIVATION":"#475569"}
    codes={"QUALIFIED":"Q","REST":"R","REST_ACTIVE":"R+","OPEN":"·","INACTIVE":"–","BEFORE_ACTIVATION":"?"}
    cells=[]
    for c in r["cells"]:
        label=c["day"]+": "+states[c["state"]]+"; "+str(c["items"])+" заданий; "+str(c["pairs"])+" пар"
        cells.append('<div title="'+h(label)+'" aria-label="'+h(label)+'" role="listitem" style="border:1px solid '+colors[c["state"]]+';background:color-mix(in srgb,'+colors[c["state"]]+' 22%,transparent);border-radius:4px;text-align:center;padding:3px;font-size:12px;min-width:25px"><span aria-hidden="true">'+h(codes[c["state"]])+'</span><br>'+h(c["day"][8:])+'</div>')
    def ratio(d):
        return str(d["qualified"])+"/"+str(d["planned"])+" ("+("нет данных" if d["percent"] is None else str(d["percent"])+"%")+")"
    hidden='<input type="hidden" name="csrf" value="'+h(token)+'">'
    future="".join('<form method="post" action="/motivation/rest" style="display:inline-block;margin:4px">'+hidden+
                   '<input type="hidden" name="day" value="'+h(d)+'"><button name="action" value="cancel">'+h(d)+' · Cancel / Отменить</button></form>' for d in r["future_rest"])
    return ('<section id="training-activity"><h2>Training Streak / Серия тренировок</h2>'
            '<p>Текущая: <strong>'+h(r["current_streak"])+'</strong> · Рекорд: <strong>'+h(r["longest_streak"])+'</strong></p>'
            '<p>Зачётные дни: '+h(r["qualified_days"])+' · 7 дней: '+h(ratio(r["week"]))+' · 30 дней: '+h(ratio(r["month"]))+'</p>'
            '<p>Условие зачёта: '
            'Одна сессия с 5 различными полными ответами или завершённая малая миссия повторения/переноса. Это показатель активности, не освоения знаний.</p>'
            '<h3>Activity Heatmap / Календарь активности (84 дня)</h3>'
            '<div class="table-scroll" style="overflow-x:auto"><div role="list" aria-label="Календарь активности за 84 дня" style="display:grid;grid-auto-flow:column;grid-template-rows:repeat(7,auto);grid-template-columns:repeat(12,minmax(30px,1fr));gap:3px;min-width:390px">'+''.join(cells)+'</div></div>'
            '<p>Q — зачёт; R — отдых; R+ — отдых с практикой; · — сегодня; – — нет зачёта; ? — не отслеживалось.</p>'
            '<h3>Запланировать отдых</h3><p>Только будущие даты; отдых не увеличивает и не прерывает серию.</p>'
            '<form method="post" action="/motivation/rest">'+hidden+'<label> Дата <input required type="date" name="day" min="'+h(r["min_rest"])+'" max="'+h(r["max_rest"])+'" value="'+h(r["min_rest"])+'"></label> '
            '<button name="action" value="plan">Запланировать</button></form><div>'+future+'</div></section>')
