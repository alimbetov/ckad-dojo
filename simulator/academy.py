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
from spring_practice import SpringPractice, answer_choices, answer_correct
from spring_library import SpringLibrary
from learning import Learning
from expert_explanation import validate_expert
from answer_review import answer_option_html, review_legend
from usability import review_tools, review_script, question_state, result_metrics, spring_selection
from mastery_zones import spring_evidence, zone_overview, zone_detail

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
        if path=="/spring/zones" or path.startswith("/spring/zones/"):
            module=path.rsplit("/",1)[-1] if path!="/spring/zones" else "all"
            try:return page("Spring knowledge zones",zone_detail(spring_evidence(self.seed,store.history()),module,session.csrf,"/spring/zones",spring=True))
            except ValueError:raise KeyError(path)
        if path in ("/","/spring"):
            body+=f'<section><h2>Spring study banks / Учебные банки</h2><p>{len(self.seed)} practice questions · {len(self.library.cards)} study cards · {len(self.library.labs)} labs</p><p><a class="btn" href="/spring/library">Knowledge Library / Библиотека знаний</a> <a class="btn" href="/spring/library/assets/labs">Labs / Лаборатории</a></p></section>'
            history=store.history()
            active=next((a for a in history if not a["finished"]),None)
            body+='<section class="dojo-quick"><h2>Practice / Тренировка</h2>'
            if active:
                body+=f'<p>Active session / Текущая сессия: {len(active["questions"])} questions</p><a class="btn" href="/spring/attempt/{escape(active["id"])}">Resume / Продолжить</a>'
            else:
                body+='<form method="post" action="/spring/start">'+csrf+'<label>Questions / Вопросы <select name="size"><option>10</option><option>20</option><option>50</option><option value="all">All / Все</option></select></label> <label>Module / Модуль <select name="module"><option value="all">All / Все</option>'
                names={"S01":"Core, DI, AOP","S02":"Data & Transactions","S03":"MVC & REST","S04":"Security","S05":"Testing","S06":"Boot & Actuator"}
                for module in sorted({q["module"] for q in self.seed}):
                    body+=f'<option value="{escape(module)}">{escape(module+" — "+names.get(module,module))}</option>'
                body+='</select></label> <button>Start / Resume practice</button></form><p class="muted">New sessions prefer unseen questions. Small modules may contain fewer questions. / Сначала неизученные вопросы; в малых модулях заданий может быть меньше.</p>'
            body+='<p class="warn">Answers are saved only on final submission. / Ответы сохраняются только при завершении сессии.</p></section><section><h2>History / История</h2>'
            for a in history:
                label=f'{store.score(a)}/{len(a["questions"])} — Finished / Завершено' if a["finished"] else f'{len(a["questions"])} — Active / Активно'
                body+='<p><a href="/spring/attempt/'+escape(a["id"])+'">'+escape(label)+'</a></p>'
            body+='</section>'
            body+=zone_overview(spring_evidence(self.seed,history),"/spring/zones",spring=True)
            return page("Spring practice",body)
        if not path.startswith("/spring/attempt/"):raise KeyError(path)
        a=store.get(path.split("/")[-1])
        if a["finished"]:
            states=[question_state(answer_correct(q,a["answers"].get(str(i))),bool(answer_choices(a["answers"].get(str(i))))) for i,q in enumerate(a["questions"])]
            body+='<section class="answer-review" data-review-root><h2>Result: '+str(store.score(a))+'/'+str(len(a["questions"]))+'</h2>'+review_legend()+result_metrics(states)+review_tools(states)
        else:body+='<p class="warn">Answers are saved only on final submission. / Ответы сохраняются только при завершении сессии.</p><form method="post" action="'+escape(path)+'">'+csrf+'<input type="hidden" name="revision" value="'+str(a["revision"])+'">'
        for i,q in enumerate(a["questions"]):
            if a["finished"]:
                state=states[i]
                body+=f'<details data-review-kind="{state}"><summary class="{"ok" if state=="correct" else "bad"}">{i+1}. {escape(q["id"])} — {"Correct / Верно" if state=="correct" else "Incorrect / Неверно"}</summary>'
            else:body+=f'<section><h2>{i+1}/{len(a["questions"])} · {escape(q["id"])}</h2>'
            body+='<p>'+escape(q["prompt"]["en"])+'</p><p>'+escape(q["prompt"]["ru"])+'</p>'
            multi=len(q["correct"])>1
            if not a["finished"] and multi:body+=f'<p class="muted">Select {len(q["correct"])} answers / Выберите {len(q["correct"])} ответа. Exact set only; skipped = incorrect. / Балл только за точный набор; пропуск — ошибка.</p>'
            selected=answer_choices(a["answers"].get(str(i)))
            for k,opt in enumerate(q["options"]["en"]):
                label=escape(opt)+" / "+escape(q["options"]["ru"][k])
                if a["finished"]:body+=answer_option_html(chr(65+k),label,k in q["correct"],k in selected)
                else:
                    control='checkbox' if multi else 'radio'
                    required='' if multi else ' required'
                    body+=f'<label class="option"><input type="{control}"{required} name="q{i}" value="{k}">{label}</label>'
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
            body+='</details>' if a["finished"] else '</section>'
        if not a["finished"]:body+='<button>Submit / Завершить</button></form>'
        else:body+='</section>'+review_script()
        return page("Spring practice",body)
    def spring_post(self,session,path,f):
        if path=="/spring/start":
            size=f.get("size",["all"])[0];module=f.get("module",["all"])[0]
            questions=spring_selection(self.seed,session.store.history(),size,module)
            return "/spring/attempt/"+session.store.start(questions)
        if not path.startswith("/spring/attempt/"):raise KeyError(path)
        aid=path.split("/")[-1]
        session.store.finish(aid,int(f["revision"][0]),f)
        return path

class PersonalSpring(SpringWorkspace):
    """Single local learner; uses a separate SQLite DB and independent CSRF."""
    def __init__(self,path,clock=time.time):
        self.seed=spring_seed()
        self.library=SpringLibrary()
        path=Path(path)
        path.parent.mkdir(parents=True,exist_ok=True)
        self.session=Session("","","spring-professional",secrets.token_urlsafe(32),0,SpringPractice(path))
        self.timed_path=path.with_name(path.stem+"-timed.sqlite3")
        self.timed_clock=clock
        self._timed=None
    def timed(self):
        if self._timed is None:
            from spring_timed_exam import SpringTimedExam
            self._timed=SpringTimedExam(self.timed_path,self.timed_clock)
        return self._timed
    def spring_page(self,page,session,path="/"):
        if path=="/spring":
            def with_link(title,body):
                return page(title,'<section><h2>Timed Spring Exam</h2><p>60 questions · 130 minutes · English · Draft practice</p><a class="btn" href="/spring/exam">Open timed exam</a></section>'+body)
            return super().spring_page(with_link,session,path)
        return super().spring_page(page,session,path)
    def close(self):
        try:
            if self._timed is not None:self._timed.close()
        finally:self.session.store.close()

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
