"""Bilingual campaign UI; native forms and server-derived estimates."""
from html import escape

def campaign_html(r,token):
    def h(v):return escape(str(v),quote=True)
    csrf='<input type="hidden" name="csrf" value="'+h(token)+'">'
    def options(values,selected):
        return "".join('<option value="'+h(v)+'"'+(" selected" if v==selected else "")+'>'+h(v)+'</option>' for v in values)
    def form(action,body):
        return '<form method="post" action="/motivation/campaign" style="margin:8px 0">'+csrf+'<input type="hidden" name="action" value="'+h(action)+'">'+body+'</form>'
    row=r["campaign"];head='<section id="certification-campaign"><h2>Certification Campaign / Кампания сертификации</h2><p>OCP Java SE 25 · Practice only / Только практика. Independent exam assurance is separate / Независимый допуск отдельно.</p>'
    if row is None or row["status"] in ("COMPLETED","ARCHIVED"):
        if row:head+='<p>Last campaign / Последняя кампания: '+h(row["status"])+' · '+h(row["target_day"])+'</p>'
        selector='<label>Minutes/day / Минут в день <select name="minutes">'+options(r["budgets"],120)+'</select></label>'
        return head+form("CREATE_PRESET",'<label>Days / Дней <select name="preset">'+options(r["presets"],42)+'</select></label> '+selector+' <button>Start / Начать</button>')+form("CREATE_CUSTOM",'<label>Target / Цель <input type="date" required name="target" min="'+h(r["today"])+'" max="'+h(r["max_target"])+'"></label> '+selector+' <button>Start custom / Начать свой план</button>')+'</section>'
    ids='<input type="hidden" name="cid" value="'+h(row["id"])+'"><input type="hidden" name="version" value="'+h(row["version"])+'">'
    phases={"DIAGNOSTICS":"Диагностика","FOUNDATIONS":"Фундамент","WEAK_AREAS":"Слабые темы","ADVANCED_PRACTICE":"Продвинутая практика","EXAM_PRACTICE":"Пробные экзамены"}
    actions={"CAMPAIGN_INACTIVE":"Кампания на паузе","TARGET_PASSED":"Дата цели прошла — измените её или завершите кампанию","RESUME":"Продолжить активную тренировку","REST":"Запланированный отдых","REVIEW":"Повторить слабые знания","NEW":"Новые вопросы","TRANSFER":"Дополнительная практика переноса","NO_ELIGIBLE_TASKS":"Нет доступных заданий"}
    s=r["summary"];first=str(s["first_correct"])+"/"+str(s["first_total"])
    head+='<p><strong>'+h(row["status"])+'</strong> · '+h(row["start_day"])+' → '+h(row["target_day"])+' · '+h(row["daily_minutes"])+' min/day</p>'
    head+='<p>Remaining / Осталось: '+h(r["remaining_days"])+' calendar days, '+h(r["planned_days"])+' planned days, '+h(round(r["budget_minutes"]/60,1))+' h.</p>'
    head+='<p>Stage / Этап: '+h(phases[r["phase"]])+' · '+h(r["phase"])+'</p>'
    head+='<p>Current bank / Текущий банк: '+h(s["answered"])+'/'+h(s["total"])+' answered · First score / Первый результат: '+h(first)+' · Due reviews / К повторению: '+h(r["due"])+'</p>'
    head+='<progress max="'+h(max(1,s["total"]))+'" value="'+h(s["answered"])+'" aria-label="Bank coverage"></progress>'
    head+='<p>Current workload range / Диапазон текущей нагрузки: '+h(r["workload_min"])+'–'+h(r["workload_max"])+' tasks (unanswered and due may overlap). Estimated capacity / Оценка ресурса: '+h(r["capacity"])+' slots at 3 min. Possible gap / Возможный дефицит: '+h(r["capacity_gap"])+'–'+h(r["potential_gap"])+'</p>'
    head+='<p>Planning estimate, not a prediction; future reviews, reading, labs and exams need additional time. / Это оценка бюджета, не прогноз сдачи; будущие повторения, теория и экзамены требуют времени.</p>'
    head+='<p>Since creation incl. pauses / С начала, включая паузу: '+h(r["campaign_sessions"])+' sessions · '+h(r["campaign_items"])+' distinct current items · '+h(r["campaign_days"])+' practice days.</p>'
    head+='<p>Next / Далее: '+h(actions[r["next_action"]])+'</p>'
    if r["next_action"]=="RESUME":head+='<p><a href="/attempt/'+h(r["active_attempt"])+'">Resume / Продолжить</a></p>'
    elif r["next_action"] in ("REVIEW","NEW","TRANSFER"):
        head+='<p><a href="/study?size='+h(r["size"])+'">Open study / Тренировка</a> · mission cap / лимит миссии '+h(r["mission_cap"])+'; existing session limit '+h(r["size"]*3)+' min (not a daily timer).</p>'
    if r["weak"]:head+='<p>Weak modules / Слабые модули: '+', '.join(h(x["module"])+': '+h(x["correct"])+'/'+h(x["total"]) for x in r["weak"])+'</p>'
    head+=form("EDIT",ids+'<label>Target / Дата <input type="date" required name="target" min="'+h(r["today"])+'" max="'+h(r["max_target"])+'" value="'+h(row["target_day"])+'"></label> <label>Minutes / Минуты <select name="minutes">'+options(r["budgets"],row["daily_minutes"])+'</select></label> <button>Update / Обновить</button>')
    for action,label in ((("PAUSE","Pause / Пауза") if row["status"]=="ACTIVE" else ("RESUME","Resume / Продолжить")),("COMPLETE","Finish campaign / Завершить кампанию (not certification)"),("ARCHIVE","Archive / Архивировать")):
        head+=form(action,ids+'<button>'+h(label)+'</button>')
    return head+'</section>'
