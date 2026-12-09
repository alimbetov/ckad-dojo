"""Local-only server-rendered exam UI. No external requests or JS frameworks."""
import argparse
from http.server import HTTPServer,BaseHTTPRequestHandler
from urllib.parse import urlparse,parse_qs
from html import escape
import secrets
import time
from pathlib import Path
from bank import load_bank,practice_forms
from engine import Store,score

CSS="""*{box-sizing:border-box}body{font:16px system-ui,sans-serif;color:#172033;background:#f4f6fa;margin:0}main{max-width:1050px;margin:30px auto;padding:0 20px}h1{font-size:26px}h2{font-size:20px}section{background:white;border:1px solid #d9e0eb;border-radius:12px;padding:22px;margin:16px 0}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:14px ui-monospace,monospace;background:#f2f4f8;padding:16px;border-radius:6px}button,.btn{display:inline-block;background:#245b9e;color:white;padding:10px 16px;border:0;border-radius:7px;text-decoration:none;cursor:pointer;font:inherit}button.secondary{background:#506078}label.option{display:flex;gap:12px;align-items:flex-start;padding:12px;border:1px solid #d9e0eb;border-radius:6px;margin:10px 0;overflow-wrap:anywhere}label.option input{margin-top:5px;flex:none}.nav{display:flex;flex-wrap:wrap;gap:7px}.nav button{padding:7px 11px;background:#65758b}.nav button.done{background:#28734f}.nav button.current{outline:3px solid #111827}.nav button.flagged{border:2px solid #b97500}.bar{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}.muted{color:#56657b}.warn{background:#fff6e1;border:1px solid #e8c97c;padding:12px;border-radius:6px}.ok{color:#17603b}.bad{color:#a22c30}table{border-collapse:collapse;width:100%}td,th{text-align:left;padding:9px;border-bottom:1px solid #d9e0eb}a{color:#245b9e}.timer{font:700 23px monospace}details{padding:12px 0;border-bottom:1px solid #d9e0eb}summary{cursor:pointer}"""
def h(x):return escape(str(x),quote=True)
def page(title,body):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+h(title)+'</title><style>'+CSS+'</style></head><body><main><div class="bar"><a href="/">CERT DOJO / OCP25</a><span class="muted">LOCAL PRACTICE</span></div>'+body+'</main></body></html>'
def hidden(k,v):return f'<input type="hidden" name="{h(k)}" value="{h(v)}">'
def csrf(token):return hidden("csrf",token)
def home(store,token):
    body='<h1>OCP Java 25 — Exam Simulator</h1><p class="warn">Practice forms use the existing study bank. They are not unseen, independently qualified mock exams and cannot establish paid-exam readiness.</p><section><h2>Practice forms</h2><p>50 questions · 120 minutes · exact-set scoring for multiple answers · English only during the attempt.</p>'
    for i in range(1,6):
        body+=f'<form method="post" action="/start" style="display:inline-block;margin:5px">{csrf(token)}{hidden("form",i)}<button>Start form {i}</button></form>'
    body+='</section><section><h2>Attempt history</h2>'
    for a in store.history():
        url=f'/attempt/{a["id"]}'
        if a["finished"] is None:label=f'Resume form {a["form"]} — {len([v for v in a["answers"].values() if v])}/50 answered'
        else:label=f'Form {a["form"]} — {score(a)["correct"]}/50 — practice only'
        body+=f'<p><a href="{url}">{h(label)}</a></p>'
    return page("Exam Dojo",body+'</section>')
def question(a,index,token,now):
    q=a["questions"][index];selected=a["answers"].get(str(index),[]);seconds=max(0,int(a["deadline"]-now))
    url=f'/attempt/{a["id"]}';count=len(q["correct"])
    body=f'<div class="bar"><h1>Form {a["form"]} — Question {index+1}/50</h1><span class="timer" id="clock" data-seconds="{seconds}"></span></div>'
    body+=f'<form method="post" action="{url}">{csrf(token)}{hidden("index",index)}<section><div class="muted">Choose {count} answer{"s" if count!=1 else ""}.</div><pre>{h(q["prompt"])}</pre>'
    for k,v in q["options"].items():
        typ="radio" if count==1 else "checkbox";checked=" checked" if k in selected else ""
        body+=f'<label class="option"><input type="{typ}" name="choice" value="{h(k)}"{checked}><span>{h(k)}. {h(v)}</span></label>'
    body+=f'<p><label><input type="checkbox" name="flag" value="1"{" checked" if index in a["flags"] else ""}> Mark for review</label></p>'
    body+='<div class="bar">'
    if index>0:body+=f'<button class="secondary" name="next" value="{index-1}">Previous</button>'
    body+=f'<button name="next" value="{index}">Save answer</button>'
    if index<49:body+=f'<button name="next" value="{index+1}">Next</button>'
    body+='</div></section><section><h2>Question navigator</h2><div class="nav">'
    for i in range(50):
        cls=("done " if a["answers"].get(str(i)) else "")+("current " if i==index else "")+("flagged" if i in a["flags"] else "")
        body+=f'<button name="next" value="{i}" class="{cls.strip()}">{i+1}</button>'
    body+='</div><p class="muted">Green = answered; amber border = flagged. Navigation saves the current selection. Use Save before closing.</p><button name="finish" value="1" onclick="return confirm(\'Submit the exam? Unanswered questions are incorrect.\')">Finish exam</button></section></form>'
    body+='<script>const el=document.getElementById("clock");const end=Date.now()+Number(el.dataset.seconds)*1000;function tick(){const s=Math.max(0,Math.ceil((end-Date.now())/1000));el.textContent=String(Math.floor(s/60)).padStart(3,"0")+":"+String(s%60).padStart(2,"0");if(s===0)location.reload();}tick();setInterval(tick,1000);</script>'
    return page("Exam in progress",body)
def results(a):
    s=score(a);body=f'<h1>Result — {s["correct"]}/50 ({s["percent"]:.0f}%)</h1><p class="warn">Practice only — NOT eligible for independent exam readiness. Internal benchmark: 45/50; no pass guarantee.</p><section><h2>Domain results</h2><p>Elapsed: {int(s["elapsed"]//60)} min {int(s["elapsed"]%60)} sec</p><table><tr><th>Module</th><th>Correct</th></tr>'
    for m,(n,t) in sorted(s["domains"].items()):body+=f'<tr><td>{h(m)}</td><td>{n}/{t}</td></tr>'
    body+='</table></section><section><h2>Answer review — EN/RU</h2>'
    for i,x in enumerate(s["details"],1):
        q=x["question"];body+=f'<details><summary class="{"ok" if x["correct"] else "bad"}">{i}. {h(q["id"])} — {"Correct" if x["correct"] else "Incorrect"}</summary><pre>{h(q["prompt"])}</pre>'
        for k,v in q["options"].items():body+=f'<p>{h(k)}. {h(v)}</p>'
        body+=f'<p>Your answer: {h(", ".join(x["chosen"]) or "Unanswered")} · Correct: {h(", ".join(q["correct"]))}</p><h3>Explanation (English)</h3><pre>{h(q["en"])}</pre><h3>Пояснение (Русский)</h3><pre>{h(q["ru"])}</pre></details>'
    return page("Exam results",body+'</section>')
def make_server(store,forms,port=8765):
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
                if u.path=="/":return self.send_html(home(store,token))
                if not u.path.startswith("/attempt/"):raise KeyError(u.path)
                a=store.get(u.path.split("/")[-1])
                if a["finished"] is not None:return self.send_html(results(a))
                i=int(parse_qs(u.query).get("q",["0"])[0])
                if not 0<=i<50:raise ValueError("Index")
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
                if self.path=="/start":
                    i=int(f["form"][0])
                    if not 1<=i<=5:raise ValueError("Form")
                    return self.redirect("/attempt/"+store.start(i,forms[i-1]))
                if not self.path.startswith("/attempt/"):raise KeyError("Path")
                id=self.path.split("/")[-1];i=int(f["index"][0]);a=store.get(id)
                if a["finished"] is not None:return self.redirect("/attempt/"+id)
                store.save(id,i,f.get("choice",[]),"flag" in f)
                if "finish" in f:store.finish(id);return self.redirect("/attempt/"+id)
                nxt=int(f.get("next",[str(i)])[0])
                if not 0<=nxt<50:raise ValueError("Next")
                self.redirect(f"/attempt/{id}?q={nxt}")
            except (KeyError,ValueError,UnicodeError):
                self.send_html(page("Invalid submission",'<p>Invalid request or too many selections. <a href="/">Return home</a> and resume your attempt.</p>'),400)
    return HTTPServer(("127.0.0.1",port),Handler)
def main():
    p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=8765);p.add_argument("--db",type=Path,default=Path.home()/".cert-dojo"/"attempts.sqlite3");args=p.parse_args()
    items,cases=load_bank();forms=practice_forms(items)
    args.db.parent.mkdir(parents=True,exist_ok=True);store=Store(args.db)
    server=make_server(store,forms,args.port)
    print(f"Loaded {len(items)} study questions / {cases} cases. Open http://127.0.0.1:{server.server_port}",flush=True)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close();store.close()
if __name__=="__main__":main()
