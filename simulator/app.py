"""Local-only server-rendered exam UI. No external requests or JS frameworks."""
import argparse
import re
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlparse,parse_qs
from html import escape
import secrets
import time
from pathlib import Path
from bank import load_bank,practice_forms
from engine import Store,score,review_summary,CONFIDENCE
from learning import Learning,CATEGORIES
from datetime import datetime

CSS="""*{box-sizing:border-box}body{font:16px system-ui,sans-serif;color:#172033;background:#f4f6fa;margin:0}main{max-width:1050px;margin:30px auto;padding:0 20px}h1{font-size:26px}h2{font-size:20px}section{background:white;border:1px solid #d9e0eb;border-radius:12px;padding:22px;margin:16px 0}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px ui-monospace,monospace;background:#f2f4f8;padding:16px;border-radius:6px}button,.btn{display:inline-block;background:#245b9e;color:white;padding:10px 16px;border:0;border-radius:7px;text-decoration:none;cursor:pointer;font:inherit}button.secondary{background:#506078}label.option{display:flex;gap:12px;align-items:flex-start;padding:12px;border:1px solid #d9e0eb;border-radius:6px;margin:10px 0;overflow-wrap:anywhere}label.option input{margin-top:5px;flex:none}.nav{display:flex;flex-wrap:wrap;gap:7px}.nav button{padding:7px 11px;background:#65758b}.nav button.done{background:#28734f}.nav button.partial{background:#245b9e}.nav button.current{outline:3px solid #111827}.nav button.flagged{border:2px solid #b97500}.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}.muted{color:#56657b}.warn{background:#fff6e1;border:1px solid #e8c97c;padding:12px;border-radius:6px}.ok{color:#17603b}.bad{color:#a22c30}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:9px;border-bottom:1px solid #d9e0eb}a{color:#245b9e}.timer{font:700 23px monospace}details{padding:12px 0;border-bottom:1px solid #d9e0eb}summary{cursor:pointer}"""
def h(x):return escape(str(x),quote=True)
def page(title,body):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+h(title)+'</title><style>'+CSS+'</style></head><body><main><div class="bar"><a href="/">CERT DOJO / OCP25</a><span class="muted">LOCAL PRACTICE</span></div>'+body+'</main></body></html>'
def prompt_html(text):
    parts=re.split(r"\x60\x60\x60(?:[A-Za-z0-9_.+-]+)?\n([\s\S]*?)\n\x60\x60\x60",text)
    return "".join(f'<pre>{h(p)}</pre>' if i%2 else f'<p style="white-space:pre-wrap">{h(p.strip())}</p>' for i,p in enumerate(parts) if p.strip())
def hidden(k,v):return f'<input type="hidden" name="{h(k)}" value="{h(v)}">'
def csrf(token):return hidden("csrf",token)
def home(store,token,learning=None,items=()):
    body='<h1>OCP Java 25 — Exam Simulator</h1><p class="warn">Practice forms use the existing study bank. They are not unseen, independently qualified mock exams and cannot establish paid-exam readiness.</p><section><h2>Practice forms</h2><p>50 questions · 120 minutes · exact-set scoring for multiple answers · English only during the attempt.</p>'
    for i in range(1,6):
        body+=f'<form method="post" action="/start" style="display:inline-block;margin:5px">{csrf(token)}{hidden("form",i)}<button>Start form {i}</button></form>'
    body+='</section>'
    if learning is not None:
        d=learning.dashboard(items)
        body+=f'<section><h2>Adaptive learning</h2><p>Due: {d["due"]} · Scheduled: {d["scheduled"]} · Review cycle completed: {d["mastered"]}</p>'
        for n in (10,20):
            body+=f'<form method="post" action="/adaptive" style="display:inline-block;margin:5px">{csrf(token)}{hidden("size",n)}<button>Adaptive {n} questions</button></form>'
        body+='<p><a href="/learning">Learning analytics & error journal</a></p></section>'
    body+='<section><h2>Attempt history</h2>'
    for a in store.history():
        url=f'/attempt/{a["id"]}'
        name=f'Form {a["form"]}' if a["form"] else "Adaptive"
        total=len(a["questions"])
        if a["finished"] is None:
            status=review_summary(a)
            label=f'Resume {name} — {status["complete"]}/{total} complete · {status["partial"]} partial'
        else:label=f'{name} — {score(a)["correct"]}/{total} — practice only'
        body+=f'<p><a href="{url}">{h(label)}</a></p>'
    return page("Exam Dojo",body+'</section>')
def question(a,index,token,now):
    q=a["questions"][index];selected=a["answers"].get(str(index),[]);seconds=max(0,a["deadline"]-now)
    total=len(a["questions"]);name=f'Form {a["form"]}' if a["form"] else "Adaptive"
    url=f'/attempt/{a["id"]}';count=len(q["correct"])
    body=f'<div class="bar"><h1>{name} — Question {index+1}/{total}</h1><span class="timer" id="clock" data-seconds="{seconds}"></span></div>'
    body+=f'<form method="post" action="{url}">{csrf(token)}{hidden("index",index)}<section><div class="muted">Choose {count} answer{"s" if count!=1 else ""}.</div>{prompt_html(q["prompt"])}'
    for k,v in q["options"].items():
        typ="radio" if count==1 else "checkbox";checked=" checked" if k in selected else ""
        body+=f'<label class="option"><input type="{typ}" name="choice" value="{h(k)}"{checked}><span>{h(k)}. {h(v)}</span></label>'
    body+=f'<p><label><input type="checkbox" name="flag" value="1"{" checked" if index in a["flags"] else ""}> Mark for review</label></p>'
    body+='<p><label>Confidence <select name="confidence">'
    current=a.get("confidence",{}).get(str(index),"UNSET")
    for value,label in (("UNSET","Not recorded"),("SURE","Sure"),("UNSURE","Unsure"),("GUESS","Guess")):
        body+=f'<option value="{value}"{" selected" if current==value else ""}>{label}</option>'
    body+='</select></label></p>'
    body+='<div class="bar">'
    if index>0:body+=f'<button class="secondary" name="next" value="{index-1}">Previous</button>'
    body+=f'<button name="next" value="{index}">Save answer</button><button class="secondary" name="clear" value="1">Clear answer</button>'
    if index<total-1:body+=f'<button name="next" value="{index+1}">Next</button>'
    body+='</div></section><section><h2>Question navigator</h2><div class="nav">'
    for row in review_summary(a)["rows"]:
        i=row["index"];state=row["state"]
        cls=("done " if state=="complete" else "partial " if state=="partial" else "")+("current " if i==index else "")+("flagged" if row["flagged"] else "")
        body+=f'<button name="next" value="{i}" class="{cls.strip()}" aria-label="Question {i+1}, {state}">{i+1}</button>'
    body+='</div><p class="muted">Green = complete; blue = partial; amber border = flagged. Navigation saves the current selection. Use Save before closing.</p><button name="review" value="1">Review before submission</button></section></form>'
    body+='<script>const el=document.getElementById("clock");const end=Date.now()+Number(el.dataset.seconds)*1000;function tick(){const s=Math.max(0,Math.ceil((end-Date.now())/1000));el.textContent=String(Math.floor(s/60)).padStart(3,"0")+":"+String(s%60).padStart(2,"0");if(s===0)location.reload();}tick();setInterval(tick,1000);</script>'
    return page("Exam in progress",body)
def review_page(a,token,now):
    summary=review_summary(a);url=f'/attempt/{a["id"]}'
    seconds=max(0,a["deadline"]-now)
    body=f'<div class="bar"><h1>Review before submission</h1><span class="timer" id="clock" data-seconds="{seconds}"></span></div>'
    body+=f'<section><p>Complete: {summary["complete"]}/{summary["total"]} · Partial: {summary["partial"]} · Unanswered: {summary["unanswered"]} · Flagged: {summary["flagged"]}</p>'
    if summary["partial"] or summary["unanswered"]:
        body+='<p class="warn">Incomplete selections and unanswered questions score zero. You may return to any question while time remains.</p>'
    body+='<table><tr><th>Question</th><th>Status</th><th>Review</th><th>Confidence</th></tr>'
    for row in summary["rows"]:
        i=row["index"]
        body+=f'<tr><td><a href="{url}?q={i}">{i+1}</a></td><td>{h(row["state"])}</td><td>{"Flagged" if row["flagged"] else "—"}</td><td>{h(row["confidence"])}</td></tr>'
    body+=f'</table><p><a class="btn" href="{url}?q={a["position"]}">Return to questions</a></p></section>'
    body+=f'<section><h2>Final submission</h2><p>Submission is final. Answer keys become visible only after submission or timeout.</p><form method="post" action="{url}">{csrf(token)}{hidden("submit_review","1")}<label><input type="checkbox" name="confirm" value="1" required> I confirm final submission</label> <button>Submit exam</button></form></section>'
    body+='<script>const el=document.getElementById("clock");const end=Date.now()+Number(el.dataset.seconds)*1000;function tick(){const s=Math.max(0,Math.ceil((end-Date.now())/1000));el.textContent=String(Math.floor(s/60)).padStart(3,"0")+":"+String(s%60).padStart(2,"0");if(s===0)location.reload();}tick();setInterval(tick,1000);</script>'
    return page("Review exam",body)

def results(a,learning=None,token=""):
    if learning is not None:learning.sync()
    s=score(a);body=f'<h1>Result — {s["correct"]}/{s["total"]} ({s["percent"]:.0f}%)</h1><p class="warn">Practice only — NOT eligible for independent exam readiness. No independent readiness claim.</p><section><h2>Domain results</h2><p>Elapsed: {int(s["elapsed"]//60)} min {int(s["elapsed"]%60)} sec</p><table><tr><th>Module</th><th>Correct</th></tr>'
    for m,(n,t) in sorted(s["domains"].items()):body+=f'<tr><td>{h(m)}</td><td>{n}/{t} ({100*n/t:.0f}%)</td></tr>'
    body+='</table></section>'
    body+=f'<section><h2>Attempt analysis</h2><p>Completion: {h(s["completion"])} · Confidence recorded: {s["confidence_recorded"]}/{s["total"]} · Correct guesses: {s["guessed_correct"]} · Correct but unsure: {s["unsure_correct"]}</p>'
    if s["threshold"] is not None:
        for k,label in (("pass_reference","68% reference (34/50)"),("internal_target","90% internal target (45/50)"),("stretch_target","96% stretch target (48/50)")):
            body+=f'<p>{label}: <strong>{"Reached" if s["threshold"][k] else "Not reached"}</strong></p>'
        body+='<p class="muted">Practice score comparison only. A correct guess is not evidence of transferable knowledge; no independent readiness claim.</p>'
    body+='</section><section><h2>Answer review — EN/RU</h2>'
    for i,x in enumerate(s["details"],1):
        q=x["question"];body+=f'<details><summary class="{"ok" if x["correct"] else "bad"}">{i}. {h(q["id"])} — {"Correct" if x["correct"] else "Incorrect"}</summary>{prompt_html(q["prompt"])}'
        for k,v in q["options"].items():body+=f'<p>{h(k)}. {h(v)}</p>'
        body+=f'<p>Your answer: {h(", ".join(x["chosen"]) or "Unanswered")} · Correct: {h(", ".join(q["correct"]))} · Confidence: {h(x["confidence"])}</p><h3>Explanation (English)</h3><pre>{h(q["en"])}</pre><h3>Пояснение (Русский)</h3><pre>{h(q["ru"])}</pre>'
        if learning is not None and not x["correct"]:
            category=learning.category(a["id"],q["id"])
            body+=f'<form method="post" action="/classify">{csrf(token)}{hidden("attempt",a["id"])}{hidden("qid",q["id"])}<label>Error category <select name="category">'
            for c in CATEGORIES:body+=f'<option value="{h(c)}"{" selected" if c==category else ""}>{h(c)}</option>'
            body+='</select></label> <button>Save category</button></form>'
        body+='</details>'
    return page("Exam results",body+'</section>')
def learning_page(learning,items):
    d=learning.dashboard(items)
    body=f'<h1>Learning analytics</h1><section><h2>Review queue</h2><p>Due now: {d["due"]} · Scheduled: {d["scheduled"]} · Completed cycles: {d["mastered"]}</p><p class="muted">1 → 3 → 7 → 14 days between successful due reviews. A wrong answer resets the cycle. Completion is not certification readiness.</p></section><section><h2>Module accuracy</h2><table><tr><th>Module</th><th>First attempt</th><th>All attempts</th></tr>'
    for m in sorted(d["stats"]):
        n,t=d["stats"][m];n1,t1=d["first"][m]
        body+=f'<tr><td>{h(m)}</td><td>{n1}/{t1} ({100*n1/t1:.0f}%)</td><td>{n}/{t} ({100*n/t:.0f}%)</td></tr>'
    body+='</table></section><section><h2>Topic accuracy (first attempts)</h2><table><tr><th>Module</th><th>Topic</th><th>Correct</th></tr>'
    for (m,t),(n,total) in sorted(d["topics"].items(),key=lambda x:(x[1][0]/x[1][1],x[0])):
        body+=f'<tr><td>{h(m)}</td><td>{h(t)}</td><td>{n}/{total} ({100*n/total:.0f}%)</td></tr>'
    body+='</table><p class="muted">Legacy items without topic metadata are grouped by module; sample sizes are shown.</p></section><section><h2>Error categories (self-reported)</h2>'
    for c,n in sorted(d["categories"].items()):body+=f'<p>{h(c)}: {n}</p>'
    body+='</section><section><h2>Review schedule</h2><table><tr><th>Question</th><th>Stage</th><th>Due (local)</th><th>Mistakes</th></tr>'
    for c in sorted(d["cards"],key=lambda x:(x["due"] is None,x["due"] or 0))[:100]:
        due=datetime.fromtimestamp(c["due"]).astimezone().strftime("%Y-%m-%d %H:%M %Z") if c["due"] is not None else "Cycle completed"
        body+=f'<tr><td>{h(c["qid"])}</td><td>{c["stage"]}/4</td><td>{h(due)}</td><td>{c["mistakes"]}</td></tr>'
    body+='</table><p class="muted">Showing up to 100 current review cards.</p></section><section><h2>Error journal (last 100)</h2>'
    for x in d["errors"][:100]:
        body+=f'<p><a href="/attempt/{h(x["attempt"])}">{h(x["qid"])}</a> · {h(x["topic"])} · {h(x["category"])} · {"Answered" if x["answered"] else "Unanswered"}<br>Rule: {h(x.get("rule") or "Unmapped — review required")}</p>'
    return page("Learning analytics",body+'</section>')

def make_server(store,forms,port=8765,items=None):
    items=items if items is not None else [q for form in forms for q in form]
    learning=Learning(store)
    token=secrets.token_urlsafe(32)
    class Handler(BaseHTTPRequestHandler):
        def send_html(self,body,status=200):
            data=body.encode("utf-8");self.send_response(status)
            self.send_header("Content-Type","text/html; charset=utf-8");self.send_header("Cache-Control","no-store")
            self.send_header("X-Content-Type-Options","nosniff");self.send_header("X-Frame-Options","DENY")
            self.send_header("Content-Security-Policy","default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.send_header("Content-Length",str(len(data)));self.end_headers();self.wfile.write(data)
        def allowed(self):
            return self.headers.get("Host") in (f"127.0.0.1:{self.server.server_port}",f"localhost:{self.server.server_port}")
        def redirect(self,url):
            self.send_response(303);self.send_header("Location",url);self.end_headers()
        def do_GET(self):
            if not self.allowed():return self.send_html(page("Forbidden","Forbidden"),403)
            u=urlparse(self.path)
            try:
                if u.path=="/":return self.send_html(home(store,token,learning,items))
                if u.path=="/learning":return self.send_html(learning_page(learning,items))
                if not u.path.startswith("/attempt/"):raise KeyError(u.path)
                a=store.get(u.path.split("/")[-1])
                if a["finished"] is not None:return self.send_html(results(a,learning,token))
                query=parse_qs(u.query)
                if query.get("review")==["1"]:
                    return self.send_html(review_page(a,token,store.clock()))
                i=int(query.get("q",[str(a["position"])])[0])
                if not 0<=i<len(a["questions"]):raise ValueError("Index")
                self.send_html(question(a,i,token,store.clock()))
            except KeyError:self.send_html(page("Not found","Attempt not found"),404)
            except ValueError:self.send_html(page("Bad request","Invalid question"),400)
        def do_POST(self):
            if not self.allowed():return self.send_html(page("Forbidden","Forbidden"),403)
            try:
                n=int(self.headers.get("Content-Length","0"))
                if not 0<n<=16000:raise ValueError("Length")
                f=parse_qs(self.rfile.read(n).decode("utf-8"))
                if not secrets.compare_digest(f.get("csrf",[""])[0],token):
                    return self.send_html(page("Forbidden","Refresh the page"),403)
                if self.path=="/adaptive":
                    qs=learning.select(items,int(f["size"][0]))
                    return self.redirect("/attempt/"+store.start(0,qs))
                if self.path=="/classify":
                    id=f["attempt"][0];learning.classify(id,f["qid"][0],f["category"][0])
                    return self.redirect("/attempt/"+id)
                if self.path=="/start":
                    i=int(f["form"][0])
                    if not 1<=i<=5:raise ValueError("Form")
                    return self.redirect("/attempt/"+store.start(i,forms[i-1]))
                if not self.path.startswith("/attempt/"):raise KeyError("Path")
                id=self.path.split("/")[-1];a=store.get(id)
                if a["finished"] is not None:return self.redirect("/attempt/"+id)
                if "submit_review" in f:
                    if f.get("submit_review")!=["1"] or f.get("confirm")!=["1"]:raise ValueError("Confirmation")
                    store.finish(id)
                    return self.redirect("/attempt/"+id)
                i=int(f["index"][0]);nxt=int(f.get("next",[str(i)])[0])
                if not 0<=nxt<len(a["questions"]):raise ValueError("Next")
                if not store.save(id,i,[] if "clear" in f else f.get("choice",[]),"flag" in f,
                                  f.get("confidence",["UNSET"])[0],nxt):
                    return self.redirect("/attempt/"+id)
                if "review" in f or "finish" in f:return self.redirect(f"/attempt/{id}?review=1")
                self.redirect(f"/attempt/{id}?q={nxt}")
            except (KeyError,ValueError,UnicodeError):
                self.send_html(page("Invalid submission",'<p>Invalid request or too many selections. <a href="/">Return home</a> and resume your attempt.</p>'),400)
    return HTTPServer(("127.0.0.1",port),Handler)
def main():
    p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=8765);p.add_argument("--db",type=Path,default=Path.home()/".cert-dojo"/"attempts.sqlite3");args=p.parse_args()
    items,cases=load_bank();forms=practice_forms(items)
    args.db.parent.mkdir(parents=True,exist_ok=True);store=Store(args.db)
    server=make_server(store,forms,args.port,items)
    print(f"Loaded {len(items)} study questions / {cases} cases. Open http://127.0.0.1:{server.server_port}",flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close();store.close()
if __name__=="__main__":main()
