"""Draft single and multiple-choice practice, independent from Oracle exam semantics."""
import sqlite3
import json
import secrets


def answer_choices(answer):
    """Read legacy scalar single-choice answers and new JSON array answers."""
    if type(answer) is int:return (answer,)
    if isinstance(answer,list) and all(type(x) is int for x in answer) and len(set(answer))==len(answer):return tuple(answer)
    return ()


def answer_correct(q,answer):
    selected=answer_choices(answer)
    return bool(selected) and set(selected)==set(q["correct"])

class SpringPractice:
    def __init__(self,path):
        self.db=sqlite3.connect(path)
        self.db.row_factory=sqlite3.Row
        self.db.execute("CREATE TABLE IF NOT EXISTS practice(id TEXT PRIMARY KEY, questions TEXT NOT NULL, answers TEXT NOT NULL DEFAULT '{}', finished INTEGER NOT NULL DEFAULT 0, revision INTEGER NOT NULL DEFAULT 0)")
        self.db.commit()
    def start(self,questions):
        if not questions or any(not q["correct"] or len(set(q["correct"]))!=len(q["correct"]) or any(type(k) is not int or not 0<=k<len(q["options"]["en"]) for k in q["correct"]) for q in questions):
            raise ValueError("Invalid Spring question key")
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
                single=len(q["correct"])==1
                v=f["q"+str(i)] if single else f.get("q"+str(i),[])
                if single and len(v)!=1:raise ValueError("Single choice required")
                choices=[int(x) for x in v]
                if len(set(choices))!=len(choices) or any(not 0<=k<len(q["options"]["en"]) for k in choices):raise ValueError("Invalid choice")
                # Preserve scalar shape for single-choice, array shape for multiple-choice.
                answers[str(i)]=choices[0] if single else sorted(choices)
            self.db.execute("UPDATE practice SET answers=?,finished=1,revision=revision+1 WHERE id=?",(json.dumps(answers),aid))
    def score(self,a):
        if not a["finished"]:raise ValueError("Active attempt")
        return sum(answer_correct(q,a["answers"].get(str(i))) for i,q in enumerate(a["questions"]))
    def close(self):self.db.close()
