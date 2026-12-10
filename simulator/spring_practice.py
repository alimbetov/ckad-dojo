"""Draft single-choice practice, independent from Oracle exam semantics."""
import sqlite3
import json
import secrets

class SpringPractice:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.db.execute("CREATE TABLE IF NOT EXISTS practice(id TEXT PRIMARY KEY, questions TEXT NOT NULL, answers TEXT NOT NULL DEFAULT '{}', finished INTEGER NOT NULL DEFAULT 0, revision INTEGER NOT NULL DEFAULT 0)")
        self.db.commit()
    def start(self,questions):
        if not questions or any(len(q["correct"])!=1 for q in questions):
            raise ValueError("Draft single-choice only")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            row=self.db.execute("SELECT id FROM practice WHERE finished=0").fetchone()
            if row:return row["id"]
            aid=secrets.token_urlsafe(18)
            self.db.execute("INSERT INTO practice(id,questions) VALUES(?,?)",(aid,json.dumps(questions,ensure_ascii=False)))
            return aid
    def get(self,aid):
        row=self.db.execute("SELECT * FROM practice WHERE id=?",(aid,)).fetchone()
        if not row:raise KeyError(aid)
        a=dict(row)
        for k in ("questions","answers"):a[k]=json.loads(a[k])
        return a
    def history(self):
        return [self.get(r["id"]) for r in self.db.execute("SELECT id FROM practice ORDER BY rowid DESC")]
    def finish(self,aid,revision,f):
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            a=self.get(aid)
            if a["finished"] or revision!=a["revision"]:raise ValueError("Stale attempt")
            answers={}
            for i,q in enumerate(a["questions"]):
                v=f["q"+str(i)]
                if len(v)!=1:raise ValueError("Single choice required")
                choice=int(v[0])
                if not 0<=choice<len(q["options"]["en"]):raise ValueError("Invalid choice")
                answers[str(i)]=choice
            self.db.execute("UPDATE practice SET answers=?,finished=1,revision=revision+1 WHERE id=?",(json.dumps(answers),aid))
    def score(self,a):
        if not a["finished"]:raise ValueError("Active attempt")
        return sum(a["answers"].get(str(i)) in q["correct"] for i,q in enumerate(a["questions"]))
    def close(self):self.db.close()
