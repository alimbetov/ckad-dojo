"""MOT-R7: named published expert challenges using existing form 27.

No independent reserve access. No extra XP, no new scoring or timers.
Challenge identity and eligible pool digest are frozen in attempt generation.
"""
from hashlib import sha256
import json
import re
from generation import generate,EXPERT_LEVELS
from engine import score
from learning import revision

POLICY="MOT-R7-v1"
CLASSIFICATION="PUBLISHED_EXPERT_CHALLENGE"
DEFINITIONS={
 "GENERICS":dict(title="Generics Guardian",module="J05",sizes=(10,20)),
 "STREAMS":dict(title="Stream Overlord",module="J06",sizes=(10,20)),
 "CONCURRENCY":dict(title="Concurrency Titan",module="J09",sizes=(10,20)),
 "JAVA_FINAL":dict(title="Java Final Boss",module=None,sizes=(10,20,50)),
}
def pool_for(items,code):
    if code not in DEFINITIONS:raise ValueError("Unknown challenge")
    module=DEFINITIONS[code]["module"]
    if len({q["id"] for q in items})!=len(items):raise ValueError("Duplicate bank identity")
    return [q for q in items if q["id"].startswith("OCP25-") and q.get("level") in EXPERT_LEVELS and
            (module is None or q["module"]==module)]

def pin(pool):
    return sha256(json.dumps(sorted((q["id"],revision(q),q["module"],q["level"]) for q in pool),
                             separators=(",",":")).encode()).hexdigest()
def config(items,code,size):
    pool=pool_for(items,code)
    if type(size) is not int or size not in DEFINITIONS[code]["sizes"]:raise ValueError("Challenge size")
    return dict(mode="expert",size=size,modules=[],boss=code,policy=POLICY,classification=CLASSIFICATION,pool_pin=pin(pool))

def recognized(a):
    c=a.get("generation") or {};code=c.get("boss")
    if not isinstance(code,str) or code not in DEFINITIONS:return False
    d=DEFINITIONS[code];qs=a["questions"]
    return (a["form"]==27 and set(c)=={"mode","size","modules","boss","policy","classification","pool_pin"}
            and c["mode"]=="expert" and c["modules"]==[] and c["policy"]==POLICY and c["classification"]==CLASSIFICATION
            and type(c["size"]) is int and c["size"] in d["sizes"] and c["size"]==len(qs)
            and isinstance(c["pool_pin"],str) and re.fullmatch("[0-9a-f]{64}",c["pool_pin"]) is not None
            and len({q["id"] for q in qs})==len(qs)
            and all(q["id"].startswith("OCP25-") and q.get("level") in EXPERT_LEVELS and
                    (d["module"] is None or q["module"]==d["module"]) for q in qs))

def exposed(history,a=None):
    return {(q["id"],revision(q)) for old in history if a is None or
            (old["id"]!=a["id"] and old["started"]<=a["started"]) for q in old["questions"]}

def result(a,history):
    if not recognized(a) or a["finished"] is None:raise ValueError("Not a finalized challenge")
    s=score(a);seen=exposed(history,a)
    fresh=sum((q["id"],revision(q)) not in seen for q in a["questions"])
    exposure="ALL_FRESH_IN_LOCAL_HISTORY" if fresh==s["total"] else "MIXED" if fresh else "REPEATED"
    passed=(s["completion"]=="SUBMITTED" and 5*s["correct"]>=4*s["total"] and
            all(len(a["answers"].get(str(i),[]))==len(q["correct"]) for i,q in enumerate(a["questions"])))
    c=a["generation"]
    return dict(attempt=a["id"],code=c["boss"],size=s["total"],correct=s["correct"],percent=s["percent"],
        completion=s["completion"],passed=passed,fresh=fresh,exposure=exposure,pool_pin=c["pool_pin"],
        policy=c["policy"],finished=a["finished"],readiness="NOT_ELIGIBLE_STUDY_BANK")

class Bosses:
    def __init__(self,store,items):self.store=store;self.items=items
    def start(self,code,size):
        cfg=config(self.items,code,size)
        history=self.store.history()
        # Single live challenge in personal HTTPServer. Same request resumes its original timer.
        active=[a for a in history if a["finished"] is None and recognized(a)]
        if active:
            a=active[0]
            if a["generation"]["boss"]==code and a["generation"]["size"]==size:return a["id"]
            raise ValueError("Resume existing challenge before starting another")
        if any(a["finished"] is None for a in history):raise ValueError("Resume existing practice before starting challenge")
        pool=pool_for(self.items,code)
        if len(pool)<size:raise ValueError("Not enough L4-L5 questions")
        qs=generate(pool,history,cfg)
        return self.store.start_generated(27,qs,cfg)
    def report(self):
        history=self.store.history();seen=exposed(history)
        rows=[result(a,history) for a in history if recognized(a) and a["finished"] is not None]
        rows.sort(key=lambda r:(r["finished"],r["attempt"]),reverse=True)
        # No cross-size, cross-blueprint or cross-exposure record comparison.
        records={}
        for r in rows:
            if not r["passed"]:continue
            key=(r["code"],r["size"],r["pool_pin"],r["policy"],r["exposure"])
            if key not in records or r["correct"]>records[key]["correct"]:records[key]=r
        defs=[]
        for code,d in DEFINITIONS.items():
            pool=pool_for(self.items,code);current=pin(pool)
            defs.append(dict(code=code,**d,pool=len(pool),fresh=sum((q["id"],revision(q)) not in seen for q in pool),
                wins=sum(r["passed"] for r in rows if r["code"]==code),
                current_wins=sum(r["passed"] for r in rows if r["code"]==code and r["pool_pin"]==current),
                records=[r for k,r in records.items() if k[0]==code and k[2]==current]))
        active=next((a["id"] for a in history if a["finished"] is None),None)
        return dict(definitions=defs,history=rows[:30],active=active,policy=POLICY,readiness="NOT_ELIGIBLE_STUDY_BANK")
