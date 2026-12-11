"""Read-only certification dashboard and taxonomy membership map.

No invented mastery values or dependency edges. No changes to learning, exam
storage or score calculation. Spring timed history is not yet ingested.
"""
from html import escape
from math import cos,sin,pi
from mastery_zones import NAMES, metrics, group_rows, percentage, zone, evidence, href

DESIGN_CSS="""
.cert-design{--cert-bg:#f8fafc;--cert-panel:#fff;--cert-ink:#172033;--cert-muted:#475569;--cert-edge:#d7e0eb;--cert-accent:#245b9e;--cert-track:#e2e8f0;--cert-coverage:#6d52c5;color:var(--cert-ink);background:var(--cert-bg);border:1px solid var(--cert-edge);border-radius:16px;padding:clamp(12px,3vw,30px)}
.cert-design[data-theme=dark]{--cert-bg:#101827;--cert-panel:#1e293b;--cert-ink:#f1f5f9;--cert-muted:#b8c6da;--cert-edge:#46566d;--cert-accent:#a9ceff;--cert-track:#3b4a60;--cert-coverage:#bca7ff;color-scheme:dark}
.cert-design h1,.cert-design h2,.cert-design h3{color:var(--cert-ink);margin-top:0}
.cert-design .cert-muted{color:var(--cert-muted);font-size:14px}
.cert-design a:not(.btn){color:var(--cert-accent)}
.cert-design a:focus-visible,.cert-design button:focus-visible{outline:3px solid var(--cert-accent);outline-offset:3px}
.cert-design section,.cert-card{background:var(--cert-panel);border:1px solid var(--cert-edge);border-radius:12px;padding:clamp(12px,2vw,22px);min-width:0;overflow-wrap:anywhere}
.cert-header,.cert-actions{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.cert-header{justify-content:space-between;margin-bottom:16px}
.cert-header h1{margin:0}
.cert-eyebrow{color:var(--cert-muted);font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.cert-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
.cert-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:16px 0}
.cert-stat{border:1px solid var(--cert-edge);border-radius:9px;padding:10px;min-width:0}
.cert-stat span{display:block;color:var(--cert-muted);font-size:12px}
.cert-stat strong{display:block;font-size:clamp(18px,3vw,26px);font-variant-numeric:tabular-nums}
.cert-meter{height:8px;border-radius:6px;background:var(--cert-track);overflow:hidden;margin:10px 0}
.cert-meter>span{display:block;background:var(--cert-coverage);height:100%}
.cert-galaxy{width:100%;max-width:660px;display:block;margin:0 auto;height:auto}
.cert-galaxy text{fill:var(--cert-ink);font-family:system-ui,sans-serif}
.cert-galaxy .edge{stroke:var(--cert-muted);stroke-opacity:.35}
.cert-galaxy .hub{fill:var(--cert-panel);stroke:var(--cert-accent);stroke-width:2}
.cert-galaxy .node{fill:var(--zone-bg);stroke:var(--zone-edge);stroke-width:2}
.cert-galaxy .node-label{fill:var(--zone-text);font-weight:700}
.cert-galaxy a:focus-visible .node,.cert-galaxy a:hover .node{stroke:var(--cert-accent);stroke-width:4}
.cert-node-list{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:14px}
.cert-node-list a{display:block;background:var(--zone-bg);color:var(--zone-text)!important;border:1px solid var(--zone-edge);border-radius:8px;padding:10px;text-decoration:none;overflow-wrap:anywhere}
.cert-node-list small{display:block;font-size:12px}
@media(max-width:700px){.cert-grid{grid-template-columns:1fr}.cert-node-list{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:440px){.cert-stats{grid-template-columns:1fr}.cert-node-list{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.cert-design *{scroll-behavior:auto!important;transition:none!important}}
"""
SCRIPT="""<script>
(() => {
 const root=document.querySelector('.cert-design'), button=document.getElementById('cert-theme');
 if(!root||!button)return;
 let theme='light';try{if(localStorage.getItem('cert-design-theme')==='dark')theme='dark';}catch(e){}
 function apply(){root.dataset.theme=theme;button.textContent=theme==='dark'?'Light mode':'Dark mode';button.setAttribute('aria-pressed',String(theme==='dark'));}
 button.addEventListener('click',()=>{theme=theme==='dark'?'light':'dark';try{localStorage.setItem('cert-design-theme',theme);}catch(e){}apply();});apply();
})();
</script>"""

def h(v):return escape(str(v),quote=True)

def shell(title,body):
    return ('<div class="cert-design" data-theme="light"><header class="cert-header"><div>'
            '<div class="cert-eyebrow">CERT DOJO · Certification Academy</div>'
            f'<h1>{h(title)}</h1></div><button id="cert-theme" type="button" class="secondary" aria-pressed="false">Dark mode</button></header>'
            +body+'</div>'+SCRIPT)

def link(url,label,button=False):
    cls=' class="btn"' if button else ''
    return f'<a{cls} href="{h(url)}">{h(label)}</a>'

def stat(label,value):
    return f'<div class="cert-stat"><span>{h(label)}</span><strong>{h(value)}</strong></div>'

def meter(m):
    value=100*m["answered"]/m["total"] if m["total"] else 0
    return f'<div class="cert-meter" role="progressbar" aria-label="Coverage" aria-valuemin="0" aria-valuemax="100" aria-valuenow="{value:.2f}"><span style="width:{value:.2f}%"></span></div>'

def track_card(report,spring=False):
    m=metrics(report["rows"])
    title="Spring Professional" if spring else "OCP Java SE 25"
    code="2V0-72.22" if spring else "1Z0-831"
    body=f'<article class="cert-card" data-track="{"spring" if spring else "java"}"><p class="cert-eyebrow">{code} · Study bank</p><h2>{title}</h2><div class="cert-stats">'
    body+=stat("Questions",m["total"])+stat("Answered",f'{m["answered"]}/{m["total"]}')+stat("Latest accuracy",percentage(m["latest"],m["finalized"]))+'</div>'
    body+=meter(m)+f'<p class="cert-muted">First accuracy: {percentage(m["first"],m["finalized"])} · Finalized current questions: {m["finalized"]}/{m["total"]}</p>'
    if spring:
        body+='<p class="cert-muted">Untimed practice evidence only for the accuracy above.</p><div class="cert-actions">'+link("/spring","Spring practice",True)+link("/spring/exam","Timed exam")+link("/spring/zones","Knowledge zones")+'</div>'
        if "timed" in report:
            from spring_timed_evidence import combined_coverage
            c=combined_coverage(report,report["timed"])
            body+=f'<p data-spring-combined>Combined answered: {c["answered"]}/{c["total"]} · timed: {c["timed"]} · overlap: {c["overlap"]}</p>'
    else:
        body+=f'<p class="cert-muted">Retained, not overdue: {m["retained"]}/{m["total"]}</p><div class="cert-actions">'+link("/","Java simulator",True)+link("/study","Daily plan")+link("/zones","Knowledge zones")+'</div>'
    return body+'</article>'

def dashboard_html(java,spring,daily):
    body='<p class="cert-muted">Персональная подготовка · текущие редакции вопросов · результаты завершённых попыток. Accuracy не является вероятностью сдачи.</p><div class="cert-grid">'+track_card(java)
    if spring is not None:body+=track_card(spring,True)
    else:body+='<article class="cert-card"><h2>Spring Professional</h2><p class="cert-muted">Персональный Spring не включён в этом режиме.</p></article>'
    body+='</div><section><h2>Today / План подготовки</h2><div class="cert-stats">'+stat("Due for review",daily["due"])+stat("Scheduled",daily["scheduled"])+stat("Review cycles completed",daily["mastered"])+'</div>'
    body+='<p class="cert-muted">Java adaptive review counters, not exam readiness or a fixed daily quota.</p><div class="cert-actions">'+link("/study","Open daily plan",True)+link("/galaxy","Knowledge Galaxy")+link("/heatmap","Interactive heatmap")+link("/code-lab","Engineering Code Lab")+link("/analytics","Learning performance")+link("/learning","Error journal")+'</div></section>'
    return shell("Certification Dashboard",body)

def map_track(report,spring=False,progression=None):
    groups=group_rows(report["rows"],"module")
    title="Spring Professional" if spring else "Java SE 25"
    base="/spring/zones" if spring else "/zones"
    nodes=[]
    for i,(module,rows) in enumerate(groups.items()):
        angle=-pi/2+2*pi*i/len(groups)
        x=200+151*cos(angle);y=200+151*sin(angle)
        m=metrics(rows);color,label=zone(m);_,sample=evidence(m)
        nodes.append((module,m,color,label,sample,x,y))
    body=f'<section data-galaxy="{"spring" if spring else "java"}"><h2>{title}</h2><svg class="cert-galaxy" viewBox="0 0 400 400" role="group" aria-label="{title} module membership map">'
    for _,_,_,_,_,x,y in nodes:body+=f'<line class="edge" x1="200" y1="200" x2="{x:.2f}" y2="{y:.2f}"/>'
    body+='<circle class="hub" cx="200" cy="200" r="38"/><text x="200" y="196" text-anchor="middle" font-size="12" font-weight="700">'+("SPRING" if spring else "JAVA 25")+'</text><text x="200" y="212" text-anchor="middle" font-size="10">Modules</text>'
    for module,m,color,label,sample,x,y in nodes:
        url=href(base,module,spring)
        overlay=""
        if progression is not None and module in progression["modules"]:
            g=progression["modules"][module]
            length=2*pi*32;filled=length*(g["coverage"] or 0)/100
            overlay=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="32" fill="none" stroke="var(--cert-track)" stroke-width="3"/><circle cx="{x:.2f}" cy="{y:.2f}" r="32" fill="none" stroke="var(--cert-coverage)" stroke-width="3" stroke-dasharray="{filled:.2f} {length:.2f}" transform="rotate(-90 {x:.2f} {y:.2f})" data-galaxy-ring="{h(module)}"/>'
            if g["due"]:
                overlay+=f'<text x="{x:.2f}" y="{y+23:.2f}" text-anchor="middle" font-size="8" font-weight="700">D:{g["due"]}</text>'
            sample+=f' · coverage {g["answered"]}/{g["total"]} · due {g["due"]}'
        body+=f'<a href="{h(url)}" class="zone-{color}" aria-label="{h(module+" "+NAMES.get(module,module)+" · "+sample)}"><title>{h(module+" · "+sample)}</title><circle class="node" cx="{x:.2f}" cy="{y:.2f}" r="28"/><text class="node-label" x="{x:.2f}" y="{y-3:.2f}" text-anchor="middle" font-size="12">{h(module)}</text><text class="node-label" x="{x:.2f}" y="{y+11:.2f}" text-anchor="middle" font-size="9">{h(percentage(m["latest"],m["finalized"]))}</text>{overlay}</a>'
    body+='</svg><div class="cert-node-list">'
    for module,m,color,label,sample,_,_ in nodes:
        body+=f'<a class="zone-{color}" href="{h(href(base,module,spring))}"><strong>{h(module+" · "+NAMES.get(module,module))}</strong><small>Accuracy: {h(percentage(m["latest"],m["finalized"]))} · {m["latest"]}/{m["finalized"]}</small><small>Coverage: {m["answered"]}/{m["total"]}</small><small>{h(sample)}</small></a>'
    body+='</div>'
    if spring:body+='<p class="cert-muted">Spring: untimed practice evidence only.</p>'
    return body+'</section>'

def galaxy_html(java,spring,progression=None,selected="all"):
    body='<p class="cert-muted">Линии означают принадлежность модуля к треку, а не зависимости между правилами. Цвет использует существующий порог достаточности выборки Knowledge Zones; серый — нет или мало данных. Выберите модуль для матрицы тем и сложности.</p><p>'+link("/dashboard","Return to dashboard")+'</p><div class="cert-grid">'+map_track(java,progression=progression)
    if spring is not None:body+=map_track(spring,True)
    body+='</div>'
    if progression is not None:
        from motivation_galaxy_views import details
        body+=details(progression,selected)
        if spring is not None:body+='<p>Spring motivation progression: unavailable / Недоступно; existing practice map remains available.</p>'
    return shell("Knowledge Galaxy",body)
