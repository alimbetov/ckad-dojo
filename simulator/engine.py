"""SQLite persistence; exact-set scoring and server-side deadline enforcement."""
import json
import sqlite3
import time
from collections import defaultdict
from pathlib import Path
import secrets

DURATION=120*60
class Store:
    def __init__(self,path,clock=time.time):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.clock=clock
        self.db.execute("""CREATE TABLE IF NOT EXISTS attempt(
            id TEXT PRIMARY KEY, form INTEGER NOT NULL, started REAL NOT NULL,
            deadline REAL NOT NULL, finished REAL, questions TEXT NOT NULL,
            answers TEXT NOT NULL DEFAULT '{}', flags TEXT NOT NULL DEFAULT '[]')""")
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
        for k in ("questions","answers","flags"):a[k]=json.loads(a[k])
        return a
    def save(self,id,index,choices,flag=False):
        a=self.get(id)
        if a["finished"] is not None:return False
        if not 0<=index<len(a["questions"]):raise ValueError("Question index")
        q=a["questions"][index]
        if len(choices)!=len(set(choices)) or not set(choices)<=q["options"].keys():
            raise ValueError("Invalid selections")
        if len(choices)>len(q["correct"]):raise ValueError("Too many selections")
        a["answers"][str(index)]=choices
        flags=set(a["flags"]);flags.discard(index)
        if flag:flags.add(index)
        now=self.clock()
        with self.db:
            result=self.db.execute("UPDATE attempt SET answers=?,flags=? WHERE id=? AND finished IS NULL AND deadline>?",
             (json.dumps(a["answers"]),json.dumps(sorted(flags)),id,now))
        return result.rowcount==1
    def finish(self,id):
        self.get(id)
        with self.db:self.db.execute("UPDATE attempt SET finished=min(?,deadline) WHERE id=? AND finished IS NULL",(self.clock(),id))
        return self.get(id)
    def history(self):
        return [self.get(r["id"]) for r in self.db.execute("SELECT id FROM attempt ORDER BY started DESC").fetchall()]
    def close(self): self.db.close()

def score(a):
    if a["finished"] is None:raise ValueError("Attempt not finished")
    domains=defaultdict(lambda:[0,0]); details=[]
    for i,q in enumerate(a["questions"]):
        chosen=a["answers"].get(str(i),[])
        ok=set(chosen)==set(q["correct"])
        domains[q["module"]][0]+=int(ok);domains[q["module"]][1]+=1
        details.append(dict(question=q,chosen=chosen,correct=ok))
    n=sum(x["correct"] for x in details);total=len(details)
    return dict(correct=n,total=total,percent=100*n/total,domains=dict(domains),details=details,
        elapsed=max(0,a["finished"]-a["started"]),readiness="NOT_ELIGIBLE_STUDY_BANK")
