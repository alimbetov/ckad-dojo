"""Evidence-oriented analytics. Read existing scheduling/learning models only.

Practice outcomes and independent exam qualification are deliberately separate.
No new mastery promotion, schedule, score threshold or prediction is introduced.
"""
from collections import Counter, defaultdict
from datetime import datetime, timezone
from math import cos, sin, pi
from certification_dashboard import h, shell, link, stat
from learning import DAY, revision
from mastery import mastery_report
from mastery_zones import NAMES, group_rows, metrics, percentage, evidence, zone, trend
from study import retention_report

ANALYTICS_CSS="""
.cert-design .analysis-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.cert-design .analysis-grid>section{margin:0;min-width:0}
.cert-design .analysis-timeline{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.cert-design .analysis-timeline .cert-stat{padding:12px 8px}
.cert-design .analysis-bar{height:9px;background:var(--cert-track);border-radius:5px;overflow:hidden;margin:7px 0}
.cert-design .analysis-bar>span{display:block;height:100%;background:var(--cert-coverage)}
.cert-design .analysis-radar{width:100%;max-width:460px;height:auto;display:block;margin:auto}
.cert-design .analysis-radar text{fill:var(--cert-ink);font:11px system-ui,sans-serif}
.cert-design .analysis-radar .guide{stroke:var(--cert-muted);stroke-opacity:.35;fill:none}
.cert-design .analysis-radar .marker{fill:var(--cert-accent)}
.cert-design .analysis-radar .unknown{stroke:var(--cert-muted);fill:var(--cert-panel);stroke-width:2}
.cert-design .analysis-note{border-left:3px solid var(--cert-accent);padding-left:10px;color:var(--cert-muted)}
@media(max-width:760px){.cert-design .analysis-grid{grid-template-columns:1fr}.cert-design .analysis-timeline{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""

def scheduled_buckets(rows, now):
    """Disjoint future buckets from real mastery deadlines, not synthetic milestones."""
    result={"due":0,"1":0,"3":0,"7":0,"14":0,"30":0,"later":0,"none":0}
    for row in rows:
        due=row["due"]
        if due is None:result["none"]+=1;continue
        delta=due-now
        if delta<=0:result["due"]+=1;continue
        key=next((str(d) for d in (1,3,7,14,30) if delta<=d*DAY),"later")
        result[key]+=1
    return result

def utc(ts):
    return datetime.fromtimestamp(ts,timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

def track_stats(report,title):
    m=metrics(report["rows"])
    return ('<section><h2>'+h(title)+'</h2><div class="cert-stats">'+stat("Unique answered",f'{m["answered"]}/{m["total"]}')
        +stat("First accuracy",percentage(m["first"],m["finalized"]))
        +stat("Latest accuracy",percentage(m["latest"],m["finalized"]))+'</div>'
        +f'<p class="cert-muted">Finalized current questions: {m["finalized"]}/{m["total"]}. Accuracy includes blank outcomes as incorrect.</p></section>')

def memory_html(rows, retention, now, cards):
    buckets=scheduled_buckets(rows,now)
    labels={"1":"Next 24h","3":">1–3 days","7":">3–7 days","14":">7–14 days","30":">14–30 days"}
    body='<section id="memory-timeline"><h2>Memory Timeline</h2><p class="cert-muted">Java mastery deadlines, disjoint rolling time windows. Adaptive review-card scheduler is separate and may also offer remediation.</p><div class="cert-stats">'
    body+=stat("Overdue / due",buckets["due"])+stat("No mastery deadline",buckets["none"])+stat("Beyond 30 days",buckets["later"])+'</div><div class="analysis-timeline">'
    body+=''.join(stat(label,buckets[key]) for key,label in labels.items())+'</div>'
    body+='<p class="cert-muted">Adaptive queue: '+h(sum(c["due"] is not None and c["due"]<=now for c in cards))+' due cards; not added to mastery counts (possible overlap).</p><h3>Observed delayed recall</h3><div class="table-scroll"><table><tr><th>Interval</th><th>Checks</th><th>Correct</th><th>Sure &amp; correct</th><th>Blank</th></tr>'
    for gap in (1,3,7,14,30):
        g=retention.get("gaps",{}).get(gap,{"checks":0,"correct":0,"confirmed":0,"blank":0})
        body+=f'<tr><th scope="row">{gap}d</th><td>{g["checks"]}</td><td>{percentage(g["correct"],g["checks"])} ({g["correct"]}/{g["checks"]})</td><td>{g["confirmed"]}</td><td>{g["blank"]}</td></tr>'
    body+='</table></div><p class="cert-muted">Observed first eligible checks, not a forecast or memory-decay curve. 30d is retained refresh.</p><h3>Next scheduled questions</h3><div class="table-scroll"><table><tr><th>Question ID</th><th>Stage</th><th>Due date</th></tr>'
    upcoming=sorted((r for r in rows if r["due"] is not None),key=lambda r:(r["due"],r["id"]))[:30]
    for r in upcoming:
        body+=f'<tr><td>{h(r["id"])}</td><td>{r["stage"]}</td><td>{h(utc(r["due"]))}</td></tr>'
    if not upcoming:body+='<tr><td colspan="3">No scheduled mastery checks yet.</td></tr>'
    return body+'</table></div><p>'+link("/study","Open daily review plan",True)+'</p></section>'

def radar_html(report, spring=False):
    groups=group_rows(report["rows"],"module")
    title="Spring" if spring else "Java"
    data=[]
    for mod,rs in groups.items():
        m=metrics(rs);status,_=evidence(m)
        eligible=status not in ("empty","none","insufficient")
        value=m["latest"]/m["finalized"] if eligible and m["finalized"] else None
        data.append((mod,m,status,value))
    n=len(data)
    body=f'<section data-radar="{"spring" if spring else "java"}"><h2>{title} Weakness Radar</h2><p class="cert-muted">Latest accuracy axes. Hollow markers mean insufficient evidence, not zero knowledge. Lower scores indicate weaker performance.</p>'
    if n:
        def point(i,r):
            angle=-pi/2+2*pi*i/n
            return 160+r*cos(angle),160+r*sin(angle)
        def points(r):
            return " ".join(f"{x:.2f},{y:.2f}" for x,y in (point(i,r) for i in range(n)))
        body+=f'<svg class="analysis-radar" viewBox="0 0 320 320" role="img" aria-label="{title} module accuracy radar; see data table below">'
        for radius in (30,60,90,120):body+=f'<polygon class="guide" points="{points(radius)}"/>'
        for i,(mod,m,status,value) in enumerate(data):
            x,y=point(i,120);lx,ly=point(i,140)
            body+=f'<line class="guide" x1="160" y1="160" x2="{x:.2f}" y2="{y:.2f}"/><text x="{lx:.2f}" y="{ly+4:.2f}" text-anchor="middle">{h(mod)}</text>'
        # Do not connect missing axes to zero or imply a complete polygon.
        if n>=3 and all(v is not None for _,_,_,v in data):
            path=" ".join(f"{x:.2f},{y:.2f}" for x,y in (point(i,120*row[3]) for i,row in enumerate(data)))
            body+=f'<polygon points="{path}" fill="#4779b5" fill-opacity=".15" stroke="#4779b5" stroke-width="2"/>'
        for i,(_,_,_,v) in enumerate(data):
            x,y=point(i,120 if v is None else 120*v)
            body+=f'<circle class="{"unknown" if v is None else "marker"}" cx="{x:.2f}" cy="{y:.2f}" r="4"/>'
        body+='</svg>'
    body+='<div class="table-scroll"><table><tr><th>Module</th><th>Accuracy</th><th>Coverage</th><th>Evidence</th></tr>'
    for mod,m,status,v in sorted(data,key=lambda d:(d[3] is None,d[3] if d[3] is not None else 0,d[0])):
        body+=f'<tr><th scope="row">{h(mod)}</th><td>{percentage(m["latest"],m["finalized"]) if v is not None else "—"}</td><td>{m["answered"]}/{m["total"]}</td><td>{h(status)}</td></tr>'
    return body+'</table></div></section>'

def error_html(items,errors):
    keys={(q["id"],revision(q)) for q in items}
    current=[r for r in errors if (r["qid"],r["revision"]) in keys]
    old=len(errors)-len(current)
    cats=Counter(r["category"] for r in current)
    repeats=Counter(r["qid"] for r in current)
    body='<section id="error-time-machine"><h2>Error Time Machine</h2><p class="cert-muted">Java incorrect/blank events, current question revisions. Historical revisions excluded from these counts.</p><div class="cert-stats">'
    body+=stat("Error events",len(current))+stat("Repeated IDs",sum(n>1 for n in repeats.values()))+stat("Older revision events",old)+'</div>'
    for key,n in sorted(cats.items(),key=lambda x:(-x[1],x[0])):
        body+=f'<div>{h(key)} · {n}<div class="analysis-bar"><span style="width:{100*n/len(current):.2f}%"></span></div></div>'
    body+='<h3>Latest error events (up to 30)</h3><div class="table-scroll"><table><tr><th>Time</th><th>Question ID</th><th>Category</th><th>Occurrences</th></tr>'
    for r in sorted(current,key=lambda r:(r["finished"],r["attempt"],r["qid"]),reverse=True)[:30]:
        body+=f'<tr><td>{h(utc(r["finished"]))}</td><td>{h(r["qid"])}</td><td>{h(r["category"])}</td><td>{repeats[r["qid"]]}</td></tr>'
    if not current:body+='<tr><td colspan="4">No current-revision error events.</td></tr>'
    return body+'</table></div><p>'+link("/learning","Open error journal",True)+'</p></section>'

def readiness_html(spring_available,registry=None):
    body='<section id="readiness-evidence"><h2>Exam Readiness Evidence</h2><p class="analysis-note">NO-GO for independent paid-exam readiness. Study scores do not open qualification gates.</p><p class="cert-muted">Live local registry projection, not an independent attestation. Reviewer identity and private reserve custody remain unverified.</p>'
    if registry is None:
        return body+'<p>Registry unavailable; all admission gates remain blocked.</p></section>'
    tracks=["java"]+(["spring"] if spring_available else [])
    body+='<div class="table-scroll"><table><tr><th>Gate</th><th>OCP Java</th>'+('<th>Spring</th>' if spring_available else '')+'</tr>'
    for label,key in (("Objective registry","registry"),("Candidate routing","routed"),("Candidate objectives","objectives"),("Revision pins","binding"),("Review ledger","review_records"),("Independent admission","admitted"),("Private unseen reserve","reserve")):
        body+=f'<tr><th scope="row">{label}</th>'
        for track in tracks:
            data=registry.get(track,{})
            value=data.get(key)
            if key in ("routed","admitted") and value is not None:value=f'{value}/{data["total"]}'
            body+=f'<td>{h(value if value is not None else "—")}</td>'
        body+='</tr>'
    return body+'</table></div><p>No probability of passing is computed.</p></section>'

def spring_combined_html(report):
    from spring_timed_evidence import combined_coverage
    timed=report["timed"];c=combined_coverage(report,timed)
    body='<section id="spring-combined-evidence"><h2>Spring combined knowledge evidence</h2><p class="cert-muted">Union of answered IDs across both modes. Accuracy remains separate because legacy untimed sessions lack timestamps. Timed events require full snapshot and source digest parity; untimed evidence uses the existing question revision contract.</p><div class="cert-stats">'
    body+=stat("Combined answered",f'{c["answered"]}/{c["total"]}')+stat("Timed answered",c["timed"])+stat("Overlap",c["overlap"])+'</div>'
    body+=f'<p>Excluded timed events (stale or invalid): {timed["excluded_events"]}</p><div class="table-scroll"><table><tr><th>Module</th><th>Combined coverage</th><th>Untimed latest</th><th>Timed latest</th></tr>'
    u=group_rows(report["rows"],"module");t=group_rows(timed["rows"],"module")
    for mod,rows in u.items():
        other=t.get(mod,[]);um=metrics(rows);tm=metrics(other)
        combined=combined_coverage({"rows":rows},{"rows":other})
        body+=f'<tr><th scope="row">{h(mod)}</th><td>{combined["answered"]}/{combined["total"]}</td><td>{percentage(um["latest"],um["finalized"])} ({um["latest"]}/{um["finalized"]})</td><td>{percentage(tm["latest"],tm["finalized"])} ({tm["latest"]}/{tm["finalized"]})</td></tr>'
    return body+'</table></div></section>'

def timed_html(timed):
    body='<section><h2>Spring Timed Exam History</h2><p class="cert-muted">Finalized draft sessions, separate from untimed current-revision evidence. Historical snapshot scores are raw exact-set scores, not scaled Broadcom results.</p>'
    body+=f'<p>Completed sessions: {len(timed)}</p><div class="table-scroll"><table><tr><th>Start UTC</th><th>Score</th><th>Completion</th><th>Elapsed</th></tr>'
    for r in sorted(timed,key=lambda r:(r["started"],r["id"]),reverse=True)[:20]:
        body+=f'<tr><td>{h(utc(r["started"]))}</td><td><a href="/spring/exam/attempt/{h(r["id"])}">{r["correct"]}/{r["total"]} ({r["percent"]:.1f}%)</a></td><td>{h(r["completion"])}</td><td>{int(r["elapsed"]//60)} min</td></tr>'
    if not timed:body+='<tr><td colspan="4">No completed timed exams.</td></tr>'
    return body+'</table></div></section>'

def analytics_html(items,history,now,java,spring,daily,timed,registry=None):
    history=[a for a in history if a["form"]!=30]
    mastery=mastery_report(items,history,now)
    retention=retention_report(items,history,now).get("ALL",{})
    body='<p class="cert-muted">Actual learning evidence, separated by track and practice type.</p><p>'+link("/dashboard","Dashboard")+' · '+link("/heatmap","Interactive heatmap")+'</p><div class="analysis-grid">'+track_stats(java,"Java Learning Performance")
    if spring is not None:body+=track_stats(spring,"Spring Untimed Performance")
    body+='</div><section><h2>Java performance trend</h2>'+trend(java["rows"])+'</section>'
    body+=memory_html(mastery["rows"],retention,now,daily["cards"])+'<div class="analysis-grid">'+radar_html(java)
    if spring is not None:body+=radar_html(spring,True)
    body+='</div>'+error_html(items,daily["errors"])
    if spring is not None:
        if "timed" in spring:body+=spring_combined_html(spring)
        body+=timed_html(timed)
    return shell("Learning Performance & Memory",body+readiness_html(spring is not None,registry))
