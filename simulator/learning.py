"""Local study analytics. Review scheduling is separate from exam readiness."""
import hashlib
import json
from collections import defaultdict, Counter
from engine import score
DAY=86400
INTERVALS=(1,3,7,14)
CATEGORIES=("UNCLASSIFIED","RULE","COMPILE","RUNTIME","ORDER","LANGUAGE","MULTI_SELECT","TIME","GUESS","OTHER")
def revision(q):
    # Stable across metadata-only edits; changed question/answer creates a new review card.
    return hashlib.sha256(json.dumps([q["prompt"],q["options"],sorted(q["correct"])],sort_keys=True,ensure_ascii=False).encode()).hexdigest()
class Learning:
    def __init__(self,store):
        self.store=store;self.db=store.db
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS learning_ingested(attempt TEXT PRIMARY KEY);
        CREATE TABLE IF NOT EXISTS learning_event(
          attempt TEXT NOT NULL, qid TEXT NOT NULL, revision TEXT NOT NULL,
          module TEXT NOT NULL, topic TEXT NOT NULL, finished REAL NOT NULL,
          correct INTEGER NOT NULL, answered INTEGER NOT NULL,
          category TEXT NOT NULL DEFAULT 'UNCLASSIFIED', rule TEXT NOT NULL DEFAULT '',
          PRIMARY KEY(attempt,qid));
        CREATE TABLE IF NOT EXISTS review_card(
          qid TEXT NOT NULL, revision TEXT NOT NULL, module TEXT NOT NULL,
          stage INTEGER NOT NULL, due REAL, mistakes INTEGER NOT NULL,
          PRIMARY KEY(qid,revision));
        """)
        if "rule" not in {r[1] for r in self.db.execute("PRAGMA table_info(learning_event)")}:
            with self.db:self.db.execute("ALTER TABLE learning_event ADD COLUMN rule TEXT NOT NULL DEFAULT ''")
    def sync(self):
        completed=[a for a in self.store.history() if a["finished"] is not None and a["form"]!=30]
        for a in sorted(completed,key=lambda x:(x["finished"],x["id"])):
            with self.db:
                inserted=self.db.execute("INSERT OR IGNORE INTO learning_ingested VALUES(?)",(a["id"],))
                if not inserted.rowcount:continue
                for x in score(a)["details"]:
                    q=x["question"];rev=revision(q);qid=q["id"];now=a["finished"]
                    ok=int(x["correct"]);answered=int(bool(x["chosen"]))
                    uncertain=x["confidence"] in ("GUESS","UNSURE")
                    category="GUESS" if not ok and x["confidence"]=="GUESS" else "TIME" if not answered and now>=a["deadline"] else "UNCLASSIFIED"
                    self.db.execute("INSERT INTO learning_event(attempt,qid,revision,module,topic,finished,correct,answered,category,rule) VALUES(?,?,?,?,?,?,?,?,?,?)",
                        (a["id"],qid,rev,q["module"],q.get("topic",q["module"]),now,ok,answered,category,q.get("rule","")))
                    card=self.db.execute("SELECT * FROM review_card WHERE qid=? AND revision=?",(qid,rev)).fetchone()
                    if not ok or uncertain:
                        self.db.execute("""INSERT INTO review_card VALUES(?,?,?,?,?,?)
                          ON CONFLICT(qid,revision) DO UPDATE SET stage=0,due=excluded.due,mistakes=review_card.mistakes+excluded.mistakes""",
                          (qid,rev,q["module"],0,now+DAY,int(not ok)))
                    elif card and card["due"] is not None and a["started"]>=card["due"]:
                        stage=card["stage"]+1
                        due=now+INTERVALS[stage]*DAY if stage<len(INTERVALS) else None
                        self.db.execute("UPDATE review_card SET stage=?,due=? WHERE qid=? AND revision=?",(stage,due,qid,rev))
    def classify(self,attempt,qid,category):
        if category not in CATEGORIES:raise ValueError("Unknown error category")
        self.sync()
        with self.db:
            changed=self.db.execute("UPDATE learning_event SET category=? WHERE attempt=? AND qid=? AND correct=0",(category,attempt,qid))
            if changed.rowcount!=1:raise ValueError("Only completed incorrect items may be classified")
    def category(self,attempt,qid):
        row=self.db.execute("SELECT category FROM learning_event WHERE attempt=? AND qid=?",(attempt,qid)).fetchone()
        return row[0] if row else "UNCLASSIFIED"
    def dashboard(self,items):
        self.sync();now=self.store.clock()
        current={(q["id"],revision(q)) for q in items}
        rows=[dict(r) for r in self.db.execute("SELECT * FROM learning_event ORDER BY finished DESC,attempt,qid")]
        cards=[dict(r) for r in self.db.execute("SELECT * FROM review_card") if (r["qid"],r["revision"]) in current]
        stats=defaultdict(lambda:[0,0]);first=defaultdict(lambda:[0,0]);topics=defaultdict(lambda:[0,0]);seen=set()
        # Only current revisions inform mastery and adaptive selection. The journal retains history.
        active_rows=[r for r in rows if (r["qid"],r["revision"]) in current]
        for r in active_rows:
            stats[r["module"]][0]+=r["correct"];stats[r["module"]][1]+=1
        for r in reversed(active_rows):
            key=(r["qid"],r["revision"])
            if key not in seen:
                seen.add(key);first[r["module"]][0]+=r["correct"];first[r["module"]][1]+=1
                t=(r["module"],r["topic"]);topics[t][0]+=r["correct"];topics[t][1]+=1
        return dict(stats=dict(stats),first=dict(first),topics=dict(topics),due=sum(c["due"] is not None and c["due"]<=now for c in cards),
                    scheduled=sum(c["due"] is not None and c["due"]>now for c in cards),
                    mastered=sum(c["due"] is None for c in cards),errors=[r for r in rows if not r["correct"]],
                    categories=dict(Counter(r["category"] for r in rows if not r["correct"])),cards=cards,seen=seen)
    def select(self,items,size=10):
        if size not in (10,20):raise ValueError("Adaptive size")
        d=self.dashboard(items);now=self.store.clock()
        by_key={(q["id"],revision(q)):q for q in items}
        keys={q["id"]:key for key,q in by_key.items()}
        due=sorted((c for c in d["cards"] if c["due"] is not None and c["due"]<=now),key=lambda c:(c["due"],-c["mistakes"],c["qid"]))
        chosen=[by_key[c["qid"],c["revision"]] for c in due[:size]]
        used={q["id"] for q in chosen};blocked={c["qid"] for c in d["cards"] if c["due"] is not None and c["due"]>now}
        def topic(q):return (q["module"],q.get("topic",q["module"]))
        counts=Counter(topic(q) for q in chosen)
        def rank(q):
            correct,n=d["first"].get(q["module"],(0,0))
            prior=(correct+1)/(n+2)
            tc,tn=d["topics"].get(topic(q),(0,0))
            # Topic accuracy shrunk toward the module prior; diversify equal-risk topics.
            return ((tc+2*prior)/(tn+2),counts[topic(q)],q["id"])
        for fresh in (True,False):
            while len(chosen)<size:
                pool=[q for q in items if q["id"] not in used and q["id"] not in blocked
                      and (keys[q["id"]] not in d["seen"])==fresh]
                if not pool:break
                q=min(pool,key=rank);chosen.append(q);used.add(q["id"]);counts[topic(q)]+=1
        if not chosen:raise ValueError("No eligible questions; return when a review is due")
        return chosen
