"""Opt-in trusted local profile switching, not password authentication."""
from dataclasses import dataclass
from html import escape
from http.cookies import SimpleCookie, CookieError
import secrets
import time
import json
from pathlib import Path
from catalog import TRACKS, spring_seed
from profile_store import profiles, open_ocp_store, database_path
from spring_practice import SpringPractice
from spring_library import SpringLibrary
from learning import Learning
from expert_explanation import validate_expert
from answer_review import answer_option_html, review_legend

@dataclass
class Session:
    sid: str
    profile: str
    track: str
    csrf: str
    expires: float
    store: object = None
    learning: object = None

class SpringWorkspace:
    def spring_page(self,page,session,path="/"):
        if path=="/spring/library" or path.startswith("/spring/library/"):
            return page("Spring Knowledge Library",self.library.render(path))
        store=session.store
        csrf='<input type="hidden" name="csrf" value="'+escape(session.csrf)+'">'
        body='<h1>Spring Professional — Draft practice / Учебный черновик</h1><p>Not an official mock or readiness assessment.</p>'
        if path in ("/","/spring"):
            body+=f'<section><h2>Spring study banks / Учебные банки</h2><p>{len(self.seed)} practice questions · {len(self.library.cards)} study cards · {len(self.library.labs)} labs</p><p><a class="btn" href="/spring/library">Knowledge Library / Библиотека знаний</a> <a class="btn" href="/spring/library/assets/labs">Labs / Лаборатории</a></p></section>'
            body+='<form method="post" action="/spring/start">'+csrf+'<button>Start / Resume practice</button></form>'
            for a in store.history():body+='<p><a href="/spring/attempt/'+escape(a["id"])+'">'+escape(a["id"])+'</a> — '+("Finished" if a["finished"] else "Active")+'</p>'
            return page("Spring practice",body)
        if not path.startswith("/spring/attempt/"):raise KeyError(path)
        a=store.get(path.split("/")[-1])
        if a["finished"]:
            body+='<h2>Result: '+str(store.score(a))+'/'+str(len(a["questions"]))+'</h2>'+review_legend()
        else:body+='<form method="post" action="'+escape(path)+'">'+csrf+'<input type="hidden" name="revision" value="'+str(a["revision"])+'">'
        for i,q in enumerate(a["questions"]):
            body+='<section><h2>'+escape(q["id"])+'</h2><p>'+escape(q["prompt"]["en"])+'</p><p>'+escape(q["prompt"]["ru"])+'</p>'
            for k,opt in enumerate(q["options"]["en"]):
                label=escape(opt)+" / "+escape(q["options"]["ru"][k])
                if a["finished"]:body+=answer_option_html(chr(65+k),label,k in q["correct"],a["answers"].get(str(i))==k)
                else:body+='<label class="option"><input type="radio" required name="q'+str(i)+'" value="'+str(k)+'">'+label+'</label>'
            if a["finished"]:
                body+='<p>Correct / Верно: '+escape(", ".join(q["options"]["en"][k] for k in q["correct"]))+'</p>'
                for lang in ("en","ru"):
                    e=q["explanation"][lang]
                    body+='<p>'+escape(e["rule"])+'</p>'
                    for field in ("reasoning","example"):
                        if e.get(field):body+='<p>'+escape(e[field])+'</p>'
                    body+='<ol>'
                    for opt in e["options"]:body+='<li>'+escape(opt)+'</li>'
                    body+='</ol><p>'+escape(e["transfer"])+'</p>'
                body+='<p>'+escape(q["reference"])+'</p>'
            body+='</section>'
        if not a["finished"]:body+='<button>Submit / Завершить</button></form>'
        return page("Spring practice",body)
    def spring_post(self,session,path,f):
        if path=="/spring/start":return "/spring/attempt/"+session.store.start(self.seed)
        if not path.startswith("/spring/attempt/"):raise KeyError(path)
        aid=path.split("/")[-1]
        session.store.finish(aid,int(f["revision"][0]),f)
        return path

class PersonalSpring(SpringWorkspace):
    """Single local learner; uses a separate SQLite DB and independent CSRF."""
    def __init__(self,path):
        self.seed=spring_seed()
        self.library=SpringLibrary()
        path=Path(path)
        path.parent.mkdir(parents=True,exist_ok=True)
        self.session=Session("","","spring-professional",secrets.token_urlsafe(32),0,SpringPractice(path))
    def close(self):self.session.store.close()

class Academy(SpringWorkspace):
    def __init__(self,root):
        self.root=Path(root)
        self.sessions={}
        self.stores={}
        self.spring_stores={}
        self.names=profiles()
        self.seed=spring_seed()
        self.library=SpringLibrary()
    def session(self,header):
        try:
            c=SimpleCookie();c.load(header)
            sid=c["dojo_session"].value if "dojo_session" in c else ""
        except CookieError:return None
        s=self.sessions.get(sid)
        if s and s.expires>time.monotonic():return s
        if s:self.sessions.pop(sid,None)
        return None
    def new(self,profile="",track=""):
        now=time.monotonic()
        self.sessions={k:v for k,v in self.sessions.items() if v.expires>now}
        if len(self.sessions)>=256:raise ValueError("Session capacity")
        s=Session(secrets.token_urlsafe(32),profile,track,secrets.token_urlsafe(32),now+12*3600)
        if track=="ocp-java25":
            if profile not in self.stores:
                store=open_ocp_store(self.root,profile)
                self.stores[profile]=(store,Learning(store))
            s.store,s.learning=self.stores[profile]
        elif track=="spring-professional":
            if profile not in self.spring_stores:
                path=database_path(self.root,profile,track)
                path.parent.mkdir(parents=True,exist_ok=True)
                self.spring_stores[profile]=SpringPractice(path)
            s.store=self.spring_stores[profile]
        self.sessions[s.sid]=s
        return s
    def cookie(self,s):
        return "dojo_session="+s.sid+"; Path=/; HttpOnly; SameSite=Strict; Max-Age=43200"
    def select(self,header,f):
        old=self.session(header)
        if old is None or not secrets.compare_digest(f.get("csrf",[""])[0],old.csrf):
            raise ValueError("Session selection CSRF")
        profile=f["profile"][0];track=f["track"][0]
        if profile not in self.names or track not in TRACKS:raise ValueError("Invalid selection")
        self.sessions.pop(old.sid,None)
        return self.new(profile,track)
    def home(self,page,header):
        s=self.session(header)
        if s is None:raise ValueError("Bootstrap session required")
        body='<h1>Certification Dojo / Учебные профили</h1><p>Trusted local demo — выбор профиля без пароля.</p><form method="post" action="/academy/select">'
        body+=f'<input type="hidden" name="csrf" value="{escape(s.csrf)}"><label>Profile / Профиль <select name="profile">'
        for k,v in self.names.items():body+=f'<option value="{escape(k)}"'+(' selected' if k==s.profile else '')+f'>{escape(v)}</option>'
        body+='</select></label><label> Track / Экзамен <select name="track">'
        for k,t in TRACKS.items():body+=f'<option value="{escape(k)}"'+(' selected' if k==s.track else '')+f'>{escape(k+" "+t.exam+" "+t.state)}</option>'
        return page("Academy",body+'</select></label><button>Continue / Продолжить</button></form>')
    def close(self):
        for store,_ in self.stores.values():store.close()
        for store in self.spring_stores.values():store.close()
        self.spring_stores.clear();self.stores.clear();self.sessions.clear()

def expert_html(q,render):
    entry=q.get("expert")
    if entry is None:return ""
    validate_expert(entry,q["options"])
    body='<section class="expert-lesson"><h3>Expert lesson / Углублённый микроурок</h3>'
    labels={"en":["Theory","Rule","Reasoning","Example"],"ru":["Теория","Правило","Ход решения","Пример"]}
    for lang in ("en","ru"):
        e=entry[lang]
        for field,label in zip(("theory","rule","reasoning","example"),labels[lang]):
            body+='<h4>'+label+'</h4>'+render(e[field])
        for key,value in e["distractors"].items():body+='<p><strong>'+escape(key)+'</strong></p>'+render(value)
        body+='<details><summary>'+escape(e["transfer"]["question"])+'</summary>'+render(e["transfer"]["answer"])+'</details>'+render(e["reference"])
    return body+'</section>'
