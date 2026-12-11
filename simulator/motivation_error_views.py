"""Error Revenge view, no answer keys or active result leakage."""
from html import escape
from engine import form_label
from motivation_ux import recovery_summary
def h(v):return escape(str(v),quote=True)
def error_html(r,token):
    body='<section id="error-revenge"><h1>Error Revenge / Работа над ошибками</h1><p>Current question revisions only. Recovery requires two eligible spaced advances after the error (stage 3); due refresh and regression remain visible. / Только текущие редакции. Устранение ошибки требует двух интервальных подтверждений после ошибки, а не одного ответа.</p><p><a href="/motivation">Motivation</a> · <a href="/study">Study / Тренировка</a></p>'
    body+='<p>Affected questions / Вопросы с ошибками: '+h(r["affected"])+' · Episodes / Эпизоды: '+h(r["episodes"])+' · Historical recoveries / Исторические восстановления: '+h(r["historical_recoveries"])+'</p>'
    body+=recovery_summary(r["counts"])
    for state,n in r["counts"].items():body+='<p data-error-state="'+h(state)+'">'+h(state)+': '+h(n)+'</p>'
    body+='<p>Eligible / Доступно: '+h(r["eligible"])+' · Deferred / Отложено: '+h(r["deferred"])+' · Busy / В работе: '+h(r["busy"])+'</p>'
    if r["active"]:body+='<p><a href="/attempt/'+h(r["active"])+'">Resume existing practice / Продолжить текущую тренировку</a></p>'
    elif r["eligible"]:
        for size in (10,20):
            body+='<form method="post" action="/motivation/errors/start"><input type="hidden" name="csrf" value="'+h(token)+'"><button name="size" value="'+h(size)+'">Review up to / Повторить до '+h(size)+'</button></form>'
    else:body+='<p>No eligible error review now / Сейчас нет доступных повторений.</p>'
    body+='<div class="table-scroll"><table><thead><tr><th>Item</th><th>Topic</th><th>State</th><th>Stage</th><th>Episodes</th></tr></thead><tbody>'
    for row in r["rows"]:
        body+='<tr data-error-item="'+h(row["qid"])+'"><td>'+h(row["qid"])+'</td><td>'+h(row["topic"])+'</td><td>'+h(row["state"])+'</td><td>'+h(row["stage"])+'</td><td>'+h(row["episode_count"])+'</td></tr>'
    body+='</tbody></table></div><h2>Comparable Personal Records / Сопоставимые рекорды</h2><p>Same question IDs, revisions, generation, duration and local exposure count. Only complete, timely submitted practice. No speed ranking or exam readiness. / Только сопоставимые завершённые тренировки.</p><div class="table-scroll"><table><thead><tr><th>Mode</th><th>Fresh / Size</th><th>Attempts</th><th>Best</th><th>Change</th></tr></thead><tbody>'
    for rec in r["records"]:
        b=rec["best"]
        body+='<tr><td>'+h(form_label(b["form"]))+'</td><td>'+h(b["fresh"])+'/'+h(b["total"])+'</td><td>'+h(rec["attempts"])+'</td><td><a href="/attempt/'+h(b["attempt"])+'">'+h(b["correct"])+'/'+h(b["total"])+'</a></td><td>'+h("N/A" if rec["improvement"] is None else rec["improvement"])+'</td></tr>'
    return body+'</tbody></table></div></section>'
