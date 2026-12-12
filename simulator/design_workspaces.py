"""Read-only learning workspaces and optional exam focus controls."""
from difflib import SequenceMatcher
from urllib.parse import urlencode
from certification_dashboard import h, shell, link, stat
from mastery_zones import NAMES, LEVELS, group_rows, metrics, percentage, cell, href, legend, coverage_legend
from code_display import FENCE

WORKSPACE_CSS = """
.cert-filters{display:flex;flex-wrap:wrap;gap:10px;align-items:end}
.cert-filters label{display:flex;flex-direction:column;gap:5px;min-width:0;max-width:100%;font-weight:600;font-size:13px}
.cert-filters select{max-width:100%;min-width:100px;padding:8px;border:1px solid var(--cert-edge);border-radius:6px;background:var(--cert-panel);color:var(--cert-ink)}
.cert-filters input{max-width:100%}
.cert-design .zone-cell{display:block;white-space:normal}
.cert-design .heat-cell{display:block;text-decoration:none}
.cert-design .heat-cell:focus-visible .zone-cell,.cert-design .heat-cell:hover .zone-cell{outline:2px solid var(--cert-accent);outline-offset:1px}
.cert-design .lab-columns{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.cert-design .lab-pane{min-width:0;max-width:100%;border:1px solid var(--cert-edge);border-radius:8px;overflow:hidden}
.cert-design .lab-pane h3{padding:10px;margin:0;font-size:14px}
.cert-design .lab-source{overflow:auto;background:#111827;color:#e2e8f0;white-space:pre;font:13px/1.7 ui-monospace,monospace;padding:10px 0;margin:0;border-radius:0}
.cert-design .lab-line{display:block;min-height:1.7em;width:max-content;min-width:100%;padding:0 12px}
.cert-design .lab-line.removed{background:#522c36;color:#ffe0e4}
.cert-design .lab-line.added{background:#173e32;color:#d5ffe7}
.cert-design .lab-number{display:inline-block;width:4ch;text-align:right;margin-right:2ch;color:#bac8d8;user-select:none}
.cert-design .lab-marker{display:inline-block;width:2ch;font-weight:bold}
.cert-design table{color:var(--cert-ink)}
.cert-design td,.cert-design th{border-color:var(--cert-edge)}
.dojo-focus .dojo-brand,.dojo-focus .dojo-nav{display:none}
.dojo-focus main{max-width:1150px;margin-top:8px}
.dojo-focus .workspace{grid-template-columns:minmax(0,1fr)}
.dojo-focus .workspace aside{position:static}
.dojo-focus .workspace .nav{grid-template-columns:repeat(auto-fit,minmax(42px,1fr))}
.exam-focus-controls{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
@media(max-width:750px){.cert-design .lab-columns{grid-template-columns:1fr}.cert-filters label{flex:1 1 140px}}
"""

FOCUS_SCRIPT="""<script>
(() => {
 const header=document.querySelector('.exam-header');
 if(!header)return;
 const controls=document.createElement('div');controls.className='exam-focus-controls';
 const focus=document.createElement('button');focus.type='button';focus.className='secondary';focus.id='exam-focus';
 let enabled=false;try{enabled=sessionStorage.getItem('cert-exam-focus')==='1';}catch(e){}
 const apply=()=>{document.body.classList.toggle('dojo-focus',enabled);focus.textContent=enabled?'Exit focus mode':'Focus mode';focus.setAttribute('aria-pressed',String(enabled));};
 focus.addEventListener('click',()=>{enabled=!enabled;try{sessionStorage.setItem('cert-exam-focus',enabled?'1':'0');}catch(e){}apply();});
 controls.append(focus);
 if(!document.getElementById('fullscreen')&&document.fullscreenEnabled){
   const full=document.createElement('button');full.type='button';full.className='secondary';full.id='spring-fullscreen';full.textContent='Fullscreen';
   full.addEventListener('click',async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen();}catch(e){full.textContent='Fullscreen unavailable';}});
   document.addEventListener('fullscreenchange',()=>{full.textContent=document.fullscreenElement?'Exit fullscreen':'Fullscreen';});
   controls.append(full);
 }
 header.append(controls);apply();
})();
</script>"""

def one(query,key,default):
    value=query.get(key,[default])
    if not isinstance(value,list) or len(value)!=1:raise ValueError("Repeated filter")
    return value[0]

def select(name,label,options,value):
    return f'<label>{h(label)}<select name="{h(name)}">'+''.join(
        f'<option value="{h(k)}"{" selected" if k==value else ""}>{h(v)}</option>' for k,v in options)+'</select></label>'

def url(path,**params):
    return path+"?"+urlencode(params)

STATES={"all":"All evidence","unseen":"No finalized evidence","wrong":"Latest incorrect / blank","correct":"Latest correct","retained":"Retained (Java)","due":"Overdue (Java)"}

def state_match(row,state):
    return (state=="all" or state=="unseen" and row["first"] is None
            or state=="wrong" and row["latest"] is False
            or state=="correct" and row["latest"] is True
            or state=="retained" and row.get("retained",False)
            or state=="due" and row.get("due",False))

def heatmap_html(java,spring,query):
    track=one(query,"track","java")
    if track not in ("java","spring") or track=="spring" and spring is None:raise ValueError("Track unavailable")
    report=java if track=="java" else spring
    is_spring=track=="spring"
    groups=group_rows(report["rows"],"module")
    module=one(query,"module",next(iter(groups),"all"))
    topic=one(query,"topic","all");level=one(query,"level","all");state=one(query,"state","all")
    if module!="all" and module not in groups:raise ValueError("Unknown module")
    base_rows=report["rows"] if module=="all" else groups[module]
    all_topics=sorted({r["topic"] for r in report["rows"]})
    levels=list(LEVELS)+sorted({r["level"] for r in report["rows"]}-set(LEVELS))
    states={k:v for k,v in STATES.items() if not is_spring or k not in ("retained","due")}
    if topic!="all" and topic not in all_topics or level!="all" and level not in levels or state not in states:
        raise ValueError("Unknown heatmap filter")
    scoped=[r for r in base_rows if (topic=="all" or r["topic"]==topic) and (level=="all" or r["level"]==level)]
    matching=[r for r in scoped if state_match(r,state)]
    matching.sort(key=lambda r:(r["module"],r["topic"],r["level"],r["id"]))
    try:page=int(one(query,"page","1"))
    except (ValueError,TypeError):raise ValueError("Invalid page")
    pages=max(1,(len(matching)+49)//50)
    if not 1<=page<=pages:raise ValueError("Invalid page")
    filters=dict(track=track,module=module,topic=topic,level=level,state=state)
    m=metrics(scoped)
    body='<p class="cert-muted">Current revisions only. Active attempts excluded. Spring uses untimed practice only. Accuracy is not exam readiness.</p><div class="cert-actions">'+link("/dashboard","Dashboard")+link("/galaxy","Knowledge Galaxy")+link("/heatmap?track=java","Java heatmap",True)
    if spring is not None:body+=link("/heatmap?track=spring","Spring heatmap",True)
    body+='</div><section><h2>Filters</h2><form class="cert-filters" method="get" action="/heatmap">'
    body+=f'<input type="hidden" name="track" value="{track}">'
    body+=select("module","Module",[("all","All modules")]+[(k,k+" · "+NAMES.get(k,k)) for k in groups],module)
    body+=select("topic","Topic",[("all","All topics")]+[(t,t) for t in all_topics],topic)
    body+=select("level","Difficulty",[("all","All levels")]+[(l,l) for l in levels],level)
    body+=select("state","Question evidence",list(states.items()),state)+'<button>Apply filters</button>'+link("/heatmap?track="+track,"Reset")+'</form></section>'
    body+='<section><h2>Topic × difficulty</h2><p class="cert-muted">Evidence filter applies only to the question list, never to heatmap denominators. Coverage and accuracy remain separate.</p><div class="cert-stats">'+stat("Scoped questions",m["total"])+stat("Answered",f'{m["answered"]}/{m["total"]}')+stat("Latest accuracy",percentage(m["latest"],m["finalized"]))+'</div>'+legend()+coverage_legend()
    displayed_levels=levels if level=="all" else [level]
    grouped={}
    for r in scoped:grouped.setdefault((r["module"],r["topic"]),[]).append(r)
    body+='<div class="table-scroll"><table class="zone-table"><thead><tr><th>Module / Topic</th>'+''.join('<th>'+h(l)+'</th>' for l in displayed_levels)+'</tr></thead><tbody>'
    for (mod,t),rs in sorted(grouped.items()):
        body+=f'<tr><th scope="row">{h(mod)} · {h(t)}</th>'
        for l in displayed_levels:
            group=[r for r in rs if r["level"]==l]
            target=url("/heatmap",track=track,module=mod,topic=t,level=l,state=state)
            body+='<td>'+ (f'<a class="heat-cell" href="{h(target)}" aria-label="{h(mod+" "+t+" "+l)}">{cell(group)}</a>' if group else cell(group))+'</td>'
        body+='</tr>'
    body+='</tbody></table></div>'
    if not grouped:body+='<p>No questions match these topic and level filters.</p>'
    body+='</section><section><h2>Question drill-down</h2>'
    body+=f'<p id="heat-count">{len(matching)} matching questions · Page {page}/{pages}</p>'
    body+='<div class="table-scroll"><table><tr><th>ID</th><th>Topic</th><th>Level</th><th>Latest evidence</th></tr>'
    for r in matching[(page-1)*50:page*50]:
        result="No finalized evidence" if r["latest"] is None else "Correct" if r["latest"] else "Incorrect / blank"
        if r.get("retained"):result+=" · retained"
        if r.get("due"):result+=" · overdue"
        body+=f'<tr data-question-id="{h(r["id"])}"><td>{h(r["id"])}</td><td>{h(r["topic"])}</td><td>{h(r["level"])}</td><td>{h(result)}</td></tr>'
    body+='</table></div><div class="cert-actions">'
    if page>1:body+=link(url("/heatmap",**filters,page=page-1),"Previous page",True)
    if page<pages:body+=link(url("/heatmap",**filters,page=page+1),"Next page",True)
    if module!="all":
        body+=link(href("/spring/zones" if is_spring else "/zones",module,is_spring),"Open module training",True)
    body+='</div><p class="cert-muted">Module training uses the existing module pool, not the current topic/level filter. Question IDs are shown without answer keys.</p></section>'
    return shell("Interactive Knowledge Heatmap",body)

def single_java(prompt):
    blocks=list(FENCE.finditer(prompt))
    if len(blocks)!=1 or blocks[0].group(1).lower()!="java":return None
    return blocks[0].group(2)

def lab_pairs(pairs):
    result={}
    for key,p in pairs.items():
        source=single_java(p["source"]["prompt"]);variant=single_java(p["variant"]["prompt"])
        if source is not None and variant is not None and source!=variant:
            result[key]=(p,source,variant)
    return result

def diff_rows(source,variant):
    a=source.split("\n");b=variant.split("\n")
    left=[];right=[]
    for op,i,j,k,l in SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        left.extend((n+1,a[n],"same" if op=="equal" else "removed") for n in range(i,j))
        right.extend((n+1,b[n],"same" if op=="equal" else "added") for n in range(k,l))
    return left,right

def pane(title,rows):
    body=f'<div class="lab-pane"><h3>{h(title)}</h3><pre class="lab-source"><code>'
    for n,line,kind in rows:
        marker="−" if kind=="removed" else "+" if kind=="added" else " "
        body+=f'<span class="lab-line {kind}"><span class="lab-number">{n}</span><span class="lab-marker">{marker}</span>{h(line)}</span>'
    return body+'</code></pre></div>'

def code_lab_html(pairs,query):
    available=lab_pairs(pairs)
    modules=sorted({p["source"]["module"] for p,_,_ in available.values()})
    module=one(query,"module","all")
    if module!="all" and module not in modules:raise ValueError("Unknown module")
    scoped={k:v for k,v in available.items() if module=="all" or v[0]["source"]["module"]==module}
    body='<p class="cert-muted">Published study pairs only. Exact source display and line differences; no compiler or execution, no independent exam evidence. Multi-file and non-comparable prompts are excluded.</p><p>'+link("/dashboard","Dashboard")+' · '+link("/knowledge","Published paired practice")+'</p><section><form class="cert-filters" method="get" action="/code-lab">'
    body+=select("module","Module",[("all","All modules")]+[(m,m+" · "+NAMES.get(m,m)) for m in modules],module)
    body+='<button>Filter modules</button></form>'
    if not scoped:return shell("Engineering Code Lab",body+'<p>No comparable pairs available.</p></section>')
    key=one(query,"pair",next(iter(sorted(scoped))))
    if key not in scoped:raise ValueError("Unknown pair")
    p,source,variant=scoped[key]
    body+=f'<p>{len(scoped)} comparable pairs in this scope</p><form class="cert-filters" method="get" action="/code-lab"><input type="hidden" name="module" value="{h(module)}">'
    body+=select("pair","Published exercise",[(k,v[0]["source"]["id"]) for k,v in sorted(scoped.items())],key)+'<button>Compare source</button></form></section>'
    left,right=diff_rows(source,variant)
    body+=f'<section><h2>{h(p["source"]["id"])}</h2><p>− Original changed lines · + Modified changed lines. Predict the result before opening the paired practice.</p><div class="lab-columns">'+pane("Original source",left)+pane("Modified source",right)+'</div><p>'+link("/knowledge","Open paired practice",True)+'</p></section>'
    return shell("Engineering Code Lab",body)
