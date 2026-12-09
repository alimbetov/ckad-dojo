"""SQLite persistence; exact-set scoring and server-side deadline enforcement."""
import json
import sqlite3
import time
from collections import defaultdict
from pathlib import Path
import secrets

DURATION=120*60
LEGACY_FORM_COUNT=5
FULL_BANK_FORM_COUNT=20
MAX_FORM=LEGACY_FORM_COUNT+FULL_BANK_FORM_COUNT

def form_label(form):
    if form==0:return "Adaptive"
    if form<=LEGACY_FORM_COUNT:return f"Form {form}"
    return f"Full bank {form-LEGACY_FORM_COUNT:02d}"
CONFIDENCE=("UNSET","SURE","UNSURE","GUESS")
REVIEW_FILTERS=("all","incomplete","unanswered","partial","complete","flagged","uncertain")
class StaleAttempt(ValueError):
    """The rendered attempt revision has been superseded."""
class Store:
    def __init__(self,path,clock=time.time):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.clock=clock
        self.db.execute("""CREATE TABLE IF NOT EXISTS attempt(
            id TEXT PRIMARY KEY, form INTEGER NOT NULL, started REAL NOT NULL,
            deadline REAL NOT NULL, finished REAL, questions TEXT NOT NULL,
            answers TEXT NOT NULL DEFAULT '{}', flags TEXT NOT NULL DEFAULT '[]')""")
        columns={r[1] for r in self.db.execute("PRAGMA table_info(attempt)")}
        with self.db:
            if "position" not in columns:
                self.db.execute("ALTER TABLE attempt ADD COLUMN position INTEGER NOT NULL DEFAULT 0")
            if "confidence" not in columns:
                self.db.execute("ALTER TABLE attempt ADD COLUMN confidence TEXT NOT NULL DEFAULT '{}'")
            if "revision" not in columns:
                self.db.execute("ALTER TABLE attempt ADD COLUMN revision INTEGER NOT NULL DEFAULT 0")
        self.db.commit()
    @staticmethod
    def validate_form(form,questions):
        size=len(questions)
        if (form not in range(MAX_FORM+1) or (form==0 and not 1<=size<=20) or (form!=0 and size!=50)
                or len({x["id"] for x in questions})!=size):
            raise ValueError("Invalid practice/adaptive form")
    def _insert(self,form,questions,t):
        aid=secrets.token_urlsafe(18)
        self.db.execute("INSERT INTO attempt(id,form,started,deadline,questions) VALUES(?,?,?,?,?)",
            (aid,form,t,t+(DURATION if form else len(questions)*180),json.dumps(questions,ensure_ascii=False)))
        return aid
    def start(self,form,questions):
        self.validate_form(form,questions)
        with self.db:return self._insert(form,questions,self.clock())
    def start_fixed(self,form,questions):
        """A repeated Start click resumes a live fixed form, not a second timer."""
        self.validate_form(form,questions)
        if form==0:raise ValueError("Fixed form required")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            now=self.clock()
            self.db.execute("UPDATE attempt SET finished=deadline WHERE form=? AND finished IS NULL AND deadline<=?",(form,now))
            row=self.db.execute("SELECT id FROM attempt WHERE form=? AND finished IS NULL ORDER BY started DESC,id LIMIT 1",(form,)).fetchone()
            if row:return row["id"]
            return self._insert(form,questions,now)
    def get(self,id):
        row=self.db.execute("SELECT * FROM attempt WHERE id=?",(id,)).fetchone()
        if not row: raise KeyError(id)
        a=dict(row)
        if a["finished"] is None and self.clock()>=a["deadline"]:
            with self.db: self.db.execute("UPDATE attempt SET finished=deadline WHERE id=? AND finished IS NULL",(id,))
            a["finished"]=a["deadline"]
        for k in ("questions","answers","flags","confidence"):a[k]=json.loads(a[k])
        return a
    def save(self,id,index,choices,flag=False,confidence=None,position=None,expected_revision=None):
        a=self.get(id)
        if a["finished"] is not None:return False
        if expected_revision is not None and expected_revision!=a["revision"]:
            raise StaleAttempt("Attempt changed; reload before saving")
        if not 0<=index<len(a["questions"]):raise ValueError("Question index")
        q=a["questions"][index]
        if len(choices)!=len(set(choices)) or not set(choices)<=q["options"].keys():
            raise ValueError("Invalid selections")
        if len(choices)>len(q["correct"]):raise ValueError("Too many selections")
        if confidence is not None and confidence not in CONFIDENCE:
            raise ValueError("Invalid confidence")
        if position is None: position=index
        if not 0<=position<len(a["questions"]):raise ValueError("Position")
        previous=a["answers"].get(str(index),[])
        a["answers"][str(index)]=choices
        if confidence is not None:
            a["confidence"][str(index)]=confidence if choices else "UNSET"
        elif not choices or set(previous)!=set(choices):
            a["confidence"][str(index)]="UNSET"
        flags=set(a["flags"]);flags.discard(index)
        if flag:flags.add(index)
        now=self.clock()
        with self.db:
            result=self.db.execute("UPDATE attempt SET answers=?,flags=?,confidence=?,position=?,revision=revision+1 WHERE id=? AND finished IS NULL AND deadline>? AND revision=?",
             (json.dumps(a["answers"]),json.dumps(sorted(flags)),json.dumps(a["confidence"]),position,id,now,a["revision"]))
        if result.rowcount==0:
            latest=self.get(id)
            if latest["finished"] is None:raise StaleAttempt("Attempt changed; reload before saving")
        return result.rowcount==1
    def navigate(self,id,position,expected_revision=None):
        """Persist a review-to-question jump without changing answers or flags."""
        a=self.get(id)
        if a["finished"] is not None:return False
        if expected_revision is not None and expected_revision!=a["revision"]:
            raise StaleAttempt("Attempt changed; reload before navigating")
        if not 0<=position<len(a["questions"]):raise ValueError("Position")
        with self.db:
            result=self.db.execute("UPDATE attempt SET position=?,revision=revision+1 WHERE id=? AND finished IS NULL AND deadline>? AND revision=?",
                                   (position,id,self.clock(),a["revision"]))
        if result.rowcount==0 and self.get(id)["finished"] is None:
            raise StaleAttempt("Attempt changed; reload before navigating")
        return result.rowcount==1
    def finish(self,id,expected_revision=None):
        a=self.get(id)
        if a["finished"] is not None:return a
        if expected_revision is not None and expected_revision!=a["revision"]:
            raise StaleAttempt("Attempt changed; review again before submission")
        with self.db:
            result=self.db.execute("UPDATE attempt SET finished=min(?,deadline),revision=revision+1 WHERE id=? AND finished IS NULL AND revision=?",
                                   (self.clock(),id,a["revision"]))
        latest=self.get(id)
        if result.rowcount==0 and latest["finished"] is None:
            raise StaleAttempt("Attempt changed; review again before submission")
        return latest
    def history(self):
        return [self.get(r["id"]) for r in self.db.execute("SELECT id FROM attempt ORDER BY started DESC").fetchall()]
    def close(self): self.db.close()

def review_summary(a):
    """Only completion metadata, not correctness or answer keys."""
    rows=[]
    for i,q in enumerate(a["questions"]):
        chosen=a["answers"].get(str(i),[])
        state="complete" if len(chosen)==len(q["correct"]) else "partial" if chosen else "unanswered"
        rows.append(dict(index=i,state=state,flagged=i in a["flags"],
                         confidence=a.get("confidence",{}).get(str(i),"UNSET")))
    return dict(rows=rows,total=len(rows),
                complete=sum(x["state"]=="complete" for x in rows),
                partial=sum(x["state"]=="partial" for x in rows),
                unanswered=sum(x["state"]=="unanswered" for x in rows),
                flagged=sum(x["flagged"] for x in rows))

def review_rows(summary,filter_name="all"):
    if filter_name not in REVIEW_FILTERS:raise ValueError("Review filter")
    def matches(row):
        if filter_name=="all":return True
        if filter_name=="incomplete":return row["state"]!="complete"
        if filter_name=="flagged":return row["flagged"]
        if filter_name=="uncertain":return row["confidence"] in ("UNSURE","GUESS")
        return row["state"]==filter_name
    return [row for row in summary["rows"] if matches(row)]

def score(a):
    if a["finished"] is None:raise ValueError("Attempt not finished")
    domains=defaultdict(lambda:[0,0]); details=[]
    for i,q in enumerate(a["questions"]):
        chosen=a["answers"].get(str(i),[])
        ok=set(chosen)==set(q["correct"])
        domains[q["module"]][0]+=int(ok);domains[q["module"]][1]+=1
        details.append(dict(question=q,chosen=chosen,correct=ok,confidence=a.get("confidence",{}).get(str(i),"UNSET")))
    n=sum(x["correct"] for x in details);total=len(details)
    return dict(correct=n,total=total,percent=100*n/total,domains=dict(domains),details=details,
        elapsed=max(0,a["finished"]-a["started"]),readiness="NOT_ELIGIBLE_STUDY_BANK",
        guessed_correct=sum(x["correct"] and x["confidence"]=="GUESS" for x in details),
        unsure_correct=sum(x["correct"] and x["confidence"]=="UNSURE" for x in details),
        confidence_recorded=sum(x["confidence"]!="UNSET" for x in details),
        threshold=(dict(pass_reference=n>=34,internal_target=n>=45,stretch_target=n>=48)
                   if a["form"]!=0 and total==50 else None),
        completion="TIME_EXPIRED" if a["finished"]>=a["deadline"] else "SUBMITTED")
