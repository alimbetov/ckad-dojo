"""Bilingual campaign UI; native forms and server-derived estimates."""
from html import escape
from motivation_labels import status

def campaign_html(r,token):
    def h(v):return escape(str(v),quote=True)
    csrf='<input type="hidden" name="csrf" value="'+h(token)+'">'
    def options(values,selected):
        return "".join('<option value="'+h(v)+'"'+(" selected" if v==selected else "")+'>'+h(v)+'</option>' for v in values)
    def form(action,body):
        return '<form method="post" action="/motivation/campaign" style="margin:8px 0">'+csrf+'<input type="hidden" name="action" value="'+h(action)+'">'+body+'</form>'
    row=r["campaign"];head='<section id="certification-campaign"><h2>Certification Campaign / Кампания сертификации</h2><p>OCP Java SE 25 · Только практика. Независимая экзаменационная квалификация проводится отдельно (Independent exam assurance is separate).</p>'
    if row is None or row["status"] in ("COMPLETED","ARCHIVED"):
        if row:head+='<p>Последняя кампания: '+h(status(row["status"]))+' · '+h(row["target_day"])+'</p>'
        selector='<label>Минут в день <select name="minutes">'+options(r["budgets"],120)+'</select></label>'
        return head+form("CREATE_PRESET",'<label>Дней <select name="preset">'+options(r["presets"],42)+'</select></label> '+selector+' <button>Начать</button>')+form("CREATE_CUSTOM",'<label>Целевая дата <input type="date" required name="target" min="'+h(r["today"])+'" max="'+h(r["max_target"])+'"></label> '+selector+' <button>Начать свой план</button>')+'</section>'
    ids='<input type="hidden" name="cid" value="'+h(row["id"])+'"><input type="hidden" name="version" value="'+h(row["version"])+'">'
    phases={"DIAGNOSTICS":"Диагностика","FOUNDATIONS":"Фундамент","WEAK_AREAS":"Слабые темы","ADVANCED_PRACTICE":"Продвинутая практика","EXAM_PRACTICE":"Пробные экзамены"}
    actions={"CAMPAIGN_INACTIVE":"Кампания на паузе","TARGET_PASSED":"Дата цели прошла — измените её или завершите кампанию","RESUME":"Продолжить активную тренировку","REST":"Запланированный отдых","REVIEW":"Повторить слабые знания","NEW":"Новые вопросы","TRANSFER":"Дополнительная практика переноса","NO_ELIGIBLE_TASKS":"Нет доступных заданий"}
    s=r["summary"];first=str(s["first_correct"])+"/"+str(s["first_total"])
    head+='<p><strong>'+h(status(row["status"]))+'</strong> · '+h(row["start_day"])+' → '+h(row["target_day"])+' · '+h(row["daily_minutes"])+' мин/день</p>'
    head+='<p>Осталось: '+h(r["remaining_days"])+' календарных дней, '+h(r["planned_days"])+' учебных дней, '+h(round(r["budget_minutes"]/60,1))+' ч.</p>'
    head+='<p>Этап: '+h(phases[r["phase"]])+' · '+h(r["phase"])+'</p>'
    head+='<p>Текущий банк: '+h(s["answered"])+'/'+h(s["total"])+' отвечено · Первый результат: '+h(first)+' · К повторению: '+h(r["due"])+'</p>'
    head+='<progress max="'+h(max(1,s["total"]))+'" value="'+h(s["answered"])+'" aria-label="Охват банка"></progress>'
    head+='<p>Диапазон текущей нагрузки: '+h(r["workload_min"])+'–'+h(r["workload_max"])+' заданий (неотвеченные и подлежащие повторению могут пересекаться). Оценка ресурса: '+h(r["capacity"])+' заданий по 3 мин. Возможный дефицит: '+h(r["capacity_gap"])+'–'+h(r["potential_gap"])+'</p>'
    head+='<p>Это оценка бюджета, не прогноз сдачи; будущие повторения, теория и экзамены требуют времени.</p>'
    head+='<p>С начала, включая паузу: '+h(r["campaign_sessions"])+' сессий · '+h(r["campaign_items"])+' различных актуальных заданий · '+h(r["campaign_days"])+' учебных дней.</p>'
    head+='<p>Далее: '+h(actions[r["next_action"]])+'</p>'
    if r["next_action"]=="RESUME":head+='<p><a href="/attempt/'+h(r["active_attempt"])+'">Продолжить</a></p>'
    elif r["next_action"] in ("REVIEW","NEW","TRANSFER"):
        head+='<p><a href="/study?size='+h(r["size"])+'">Тренировка</a> · лимит миссии '+h(r["mission_cap"])+'; лимит сессии '+h(r["size"]*3)+' мин (не суточный таймер).</p>'
    if r["weak"]:head+='<p>Слабые модули: '+', '.join(h(x["module"])+': '+h(x["correct"])+'/'+h(x["total"]) for x in r["weak"])+'</p>'
    head+=form("EDIT",ids+'<label>Дата <input type="date" required name="target" min="'+h(r["today"])+'" max="'+h(r["max_target"])+'" value="'+h(row["target_day"])+'"></label> <label>Минуты <select name="minutes">'+options(r["budgets"],row["daily_minutes"])+'</select></label> <button>Обновить</button>')
    for action,label in ((("PAUSE","Пауза") if row["status"]=="ACTIVE" else ("RESUME","Продолжить")),("COMPLETE","Завершить кампанию (не сертификацию)"),("ARCHIVE","Архивировать")):
        head+=form(action,ids+'<button>'+h(label)+'</button>')
    return head+'</section>'
