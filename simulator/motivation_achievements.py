"""MOT-R5: internal study ranks and immutable achievement grants.

Current evidence can regress. A grant records an observed milestone, not an
official qualification. All thresholds are provisional personal-study policy.
"""
import hashlib
import json
from learning import revision
from mastery import mastery_report
from knowledge import pair_report
from motivation_adapters import PRACTICE_FORMS

POLICY="MOT-R5-v1"
# Gates are cumulative AND conditions; percentage accuracy uses first outcomes,
# including blanks, and a minimum sample size. Coverage uses existing mastery.
RANKS=(
 ("EXPLORER","Java Explorer",{}),
 ("APPRENTICE","Java Apprentice",dict(xp=100,coverage=5,first_total=20,accuracy=60)),
 ("PRACTITIONER","Java Practitioner",dict(xp=500,coverage=25,first_total=100,accuracy=70,fresh=10)),
 ("ADVANCED","Java Advanced",dict(xp=1500,coverage=50,first_total=250,accuracy=75,fresh=25,pairs=5)),
 ("EXPERT","Java Expert",dict(xp=3500,coverage=75,first_total=500,accuracy=80,fresh=50,pairs=10)),
 ("MASTERY_CANDIDATE","Java Mastery Candidate",dict(xp=6000,coverage=95,first_total=750,accuracy=85,fresh=100,pairs=25)),
)
# stable code, English title, Russian title, metric, threshold
ACHIEVEMENTS=(
 ("DAY_1","First step","Первый шаг","days",1),
 ("DAY_7","Consistent practice","7 учебных дней","days",7),
 ("DAY_30","Monthly discipline","30 учебных дней","days",30),
 ("STREAK_7","Seven-day rhythm","Серия из 7 дней","longest",7),
 ("COVERAGE_100","First century","100 вопросов","answered",100),
 ("COVERAGE_250","Quarter bank","250 вопросов","answered",250),
 ("COVERAGE_500","Half bank","500 вопросов","answered",500),
 ("COVERAGE_1000","Full bank practice","1000 вопросов","answered",1000),
 ("FRESH_10","Recall foundation","10 свежих retained","fresh",10),
 ("FRESH_50","Recall builder","50 свежих retained","fresh",50),
 ("FRESH_100","Recall specialist","100 свежих retained","fresh",100),
 ("RECOVERY_20","Error recovery","20 подтверждённых восстановлений","recoveries",20),
 ("PAIR_10","Transfer practice","10 уверенных пар","pairs",10),
 ("PAIR_25","Transfer explorer","25 уверенных пар","pairs",25),
 ("J05_COVERAGE","Generics practice","Практика Generics","module_J05",1),
 ("J06_COVERAGE","Streams practice","Практика Streams","module_J06",1),
 ("J09_COVERAGE","Concurrency practice","Практика Concurrency","module_J09",1),
)
def gate(metrics,requirements):
    return all(metrics.get(k) is not None and metrics[k]>=v for k,v in requirements.items())

def rank_report(metrics):
    index=0
    for i,(_,_,requirements) in enumerate(RANKS):
        if not gate(metrics,requirements):break
        index=i
    code,title,requirements=RANKS[index]
    nxt=RANKS[index+1] if index+1<len(RANKS) else None
    return dict(code=code,title=title,index=index,requirements=requirements,
        next=None if not nxt else dict(code=nxt[0],title=nxt[1],requirements=[
            dict(metric=k,actual=metrics.get(k),target=v,met=gate(metrics,{k:v})) for k,v in nxt[2].items()]))

def evidence(items,history,now,xp,activity,recoveries,pairs):
    # Keep an earlier active pair in the ordering fence; only finalized evidence
    # contributes to mastery and achievement counters.
    eligible=[a for a in history if a["started"]<=now and a["form"] in PRACTICE_FORMS | {30}
              and (a["finished"] is None or a["finished"]<=now)]
    admitted=[a for a in eligible if a["finished"] is not None]
    master=mastery_report(items,admitted,now);s=master["summary"]
    fresh=sum(r["state"]=="RETAINED" and not r["overdue"] for r in master["rows"])
    byid={r["id"]:r for r in master["rows"]}
    current={q["id"]:revision(q) for q in items}
    recoveries={qid for qid,rev in recoveries if current.get(qid)==rev and byid[qid]["stage"]>=3 and not byid[qid]["overdue"]}
    confirmed=sum(r["first_confident_pair"] for r in pair_report(pairs,items,eligible,now))
    metrics=dict(xp=xp,answered=s["answered"],inventory=s["total"],
        coverage=100*s["answered"]/s["total"] if s["total"] else None,
        first_total=s["first_total"],first_correct=s["first_correct"],
        accuracy=100*s["first_correct"]/s["first_total"] if s["first_total"] else None,
        fresh=fresh,pairs=confirmed,recoveries=len(recoveries),
        days=activity["qualified_days"],longest=activity["longest_streak"])
    for m in ("J05","J06","J09"):
        g=master["modules"].get(m)
        metrics["module_"+m]=int(bool(g and g["total"]>=5 and g["answered"]==g["total"] and g["first_total"]>=g["total"] and 100*g["first_correct"]>=80*g["first_total"]))
    # No keys/options in award evidence. Content/attempt fingerprints make the
    # observed aggregate reproducible against retained immutable snapshots.
    fingerprints=dict(bank=hashlib.sha256(json.dumps(sorted(current.items())).encode()).hexdigest(),
        attempts=hashlib.sha256(json.dumps(sorted(str(a["id"]) for a in admitted)).encode()).hexdigest(),
        attempt_count=len(admitted),
        active_fence=hashlib.sha256(json.dumps(sorted(str(a["id"]) for a in eligible if a["finished"] is None)).encode()).hexdigest())
    return metrics,fingerprints

class Achievements:
    def __init__(self,motivation):
        self.m=motivation;self.db=motivation.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS motivation_achievement_grant(
          track TEXT NOT NULL CHECK(track='ocp-java25'), code TEXT NOT NULL,
          policy TEXT NOT NULL, recognized REAL NOT NULL, evidence_json TEXT NOT NULL,
          PRIMARY KEY(track,code));
        CREATE TRIGGER IF NOT EXISTS motivation_grant_no_update BEFORE UPDATE ON motivation_achievement_grant
          BEGIN SELECT RAISE(ABORT,'Append-only achievement grant'); END;
        CREATE TRIGGER IF NOT EXISTS motivation_grant_no_delete BEFORE DELETE ON motivation_achievement_grant
          BEGIN SELECT RAISE(ABORT,'Append-only achievement grant'); END;
        """)
    def report(self,xp_report,activity_report):
        now=self.m.store.clock()
        # Recovery evidence comes from valid non-reversed recognized XP milestones.
        # Zero-cap/baseline entries do not claim an award; conservative by design.
        recoveries=self.db.execute("""SELECT qid,revision FROM motivation_xp AS x
            WHERE reward_kind='ERROR_RECOVERED' AND points>0 AND NOT EXISTS
            (SELECT 1 FROM motivation_xp AS y WHERE y.reversal_of=x.id)""").fetchall()
        metrics,pins=evidence(self.m.items,self.m.store.history(),now,xp_report["balance"],activity_report,recoveries,self.m.pairs)
        rank=rank_report(metrics)
        eligible={code for code,_,_,metric,target in ACHIEVEMENTS if gate(metrics,{metric:target})}
        eligible.update("RANK_"+r[0] for r in RANKS[1:rank["index"]+1])
        payload=json.dumps(dict(metrics=metrics,**pins),ensure_ascii=False,sort_keys=True,separators=(",",":"))
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            for code in sorted(eligible):
                self.db.execute("INSERT OR IGNORE INTO motivation_achievement_grant VALUES('ocp-java25',?,?,?,?)",(code,POLICY,now,payload))
            grants={r["code"]:dict(r) for r in self.db.execute("SELECT * FROM motivation_achievement_grant WHERE track='ocp-java25'")}
        gallery=[]
        for code,en,ru,metric,target in ACHIEVEMENTS:
            grant=grants.get(code);qualified=code in eligible
            gallery.append(dict(code=code,en=en,ru=ru,metric=metric,target=target,actual=metrics.get(metric),
                state="CURRENT" if qualified else "HISTORICAL" if grant else "LOCKED",
                recognized=None if not grant else grant["recognized"]))
        best=max((i for i,r in enumerate(RANKS) if i==0 or "RANK_"+r[0] in grants),default=0)
        return dict(policy=POLICY,rank=rank,best_rank=RANKS[best][1],metrics=metrics,gallery=gallery,
            earned=sum(r["recognized"] is not None for r in gallery),total=len(gallery),
            readiness="NOT_ELIGIBLE_STUDY_BANK")
