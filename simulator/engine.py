"""SQLite persistence; exact-set scoring and server-side deadline enforcement."""
import json
import sqlite3
import time
from collections import defaultdict
from pathlib import Path
import secrets

DURATION=120*60
CONFIDENCE=("UNSET","SURE","UNSURE","GUESS")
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
        self.db.commit()
    def start(self,form,questions):
        size=len(questions)
        if (form not in range(6) or (form==0 and not 1<=size<=20) or (form!=0 and size!=50)
                or len({x["id"] for x in questions})!=size):
            raise ValueError("Invalid practice/adaptive form")
        t=self.clock();id=secrets.token_urlsafe(18)
        with self.db:
            self.db.execute("INSERT INTO attempt(id,form,started,deadline,questions) VALUES(?,?,?,?,?)",
                (id,form,t,t+(DURATION if form else size*180),json.dumps(questions,ensure_ascii=False)))
        return id
    def get(self,id):
        row=self.db.execute("SELECT * FROM attempt WHERE id=?",(id,)).fetchone()
        if not row: raise KeyError(id)
        a=dict(row)
        if a["finished"] is None and self.clock()>=a["deadline"]:
            with self.db: self.db.execute("UPDATE attempt SET finished=deadline WHERE id=? AND finished IS NULL",(id,))
            a["finished"]=a["deadline"]
        for k in ("questions","answers","flags","confidence"):a[k]=json.loads(a[k])
        return a
    def save(self,id,index,choices,flag=False,confidence=None,position=None):
        a=self.get(id)
        if a["finished"] is not None:return False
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
            result=self.db.execute("UPDATE attempt SET answers=?,flags=?,confidence=?,position=? WHERE id=? AND finished IS NULL AND deadline>?",
             (json.dumps(a["answers"]),json.dumps(sorted(flags)),json.dumps(a["confidence"]),position,id,now))
        return result.rowcount==1
    def finish(self,id):
        self.get(id)
        with self.db:self.db.execute("UPDATE attempt SET finished=min(?,deadline) WHERE id=? AND finished IS NULL",(self.clock(),id))
        return self.get(id)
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
