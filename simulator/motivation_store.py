"""MOT-R1B/C: additive append-only SQLite ledger, replay reconciliation.

Single personal Java database; explicit opt-in. No writes to attempts or mastery.
"""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from motivation_adapters import candidates

POLICY_VERSION="MOT-R1-v1"
DAILY_CAP=1000

class Motivation:
    def __init__(self,store,items,pairs=None,timezone_name="Asia/Almaty"):
        self.store=store;self.db=store.db;self.items=items;self.pairs=pairs or {}
        self.zone=ZoneInfo(timezone_name)
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS motivation_activation(
          id INTEGER PRIMARY KEY CHECK(id=1), activated REAL NOT NULL);
        CREATE TABLE IF NOT EXISTS motivation_xp(
          id INTEGER PRIMARY KEY, track TEXT NOT NULL CHECK(track='ocp-java25'),
          source_key TEXT NOT NULL, reward_kind TEXT NOT NULL, attempt TEXT NOT NULL,
          qid TEXT NOT NULL, revision TEXT NOT NULL, points INTEGER NOT NULL,
          requested INTEGER NOT NULL CHECK(requested>=0), policy_version TEXT NOT NULL,
          occurred REAL NOT NULL, local_day TEXT NOT NULL, timezone TEXT NOT NULL,
          reason TEXT NOT NULL, reversal_of INTEGER UNIQUE REFERENCES motivation_xp(id),
          UNIQUE(track,source_key,reward_kind),
          CHECK((reversal_of IS NULL AND points>=0 AND points<=requested) OR
                (reversal_of IS NOT NULL AND points<0 AND requested=0)));
        CREATE INDEX IF NOT EXISTS motivation_xp_day ON motivation_xp(track,local_day);
        CREATE TRIGGER IF NOT EXISTS motivation_xp_no_update BEFORE UPDATE ON motivation_xp
          BEGIN SELECT RAISE(ABORT,'Append-only XP ledger'); END;
        CREATE TRIGGER IF NOT EXISTS motivation_xp_no_delete BEFORE DELETE ON motivation_xp
          BEGIN SELECT RAISE(ABORT,'Append-only XP ledger'); END;
        """)
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO motivation_activation VALUES(1,?)",(store.clock(),))
    def sync(self):
        # Expire due attempts using the existing engine, then read a consistent finalized snapshot.
        self.store.history()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            # No store.get() or history() inside the transaction: those may finalize and commit.
            import json
            history=[]
            for row in self.db.execute("SELECT * FROM attempt WHERE finished IS NOT NULL"):
                a=dict(row)
                for k in ("questions","answers","confidence","generation"):
                    a[k]=json.loads(a[k])
                history.append(a)
            activation=self.db.execute("SELECT activated FROM motivation_activation WHERE id=1").fetchone()[0]
            existing={(r[0],r[1]) for r in self.db.execute("SELECT source_key,reward_kind FROM motivation_xp")}
            totals=dict(self.db.execute("SELECT local_day,SUM(points) FROM motivation_xp WHERE points>0 GROUP BY local_day"))
            for e in candidates(self.items,history,self.pairs):
                key=(e["source_key"],e["reward_kind"])
                if key in existing:continue
                day=datetime.fromtimestamp(e["finished"],timezone.utc).astimezone(self.zone).date().isoformat()
                requested=e["points"];reason=e["reason"]
                if e["finished"]<=activation or e["started"]<activation:
                    points=0;reason="Pre-activation baseline; "+reason
                elif not e["current"]:
                    points=0;reason="Stale or unavailable revision; "+reason
                else:
                    points=min(requested,max(0,DAILY_CAP-totals.get(day,0)))
                    if points<requested:reason="Daily cap; "+reason
                self.db.execute("""INSERT INTO motivation_xp(track,source_key,reward_kind,attempt,qid,revision,
                    points,requested,policy_version,occurred,local_day,timezone,reason)
                    VALUES('ocp-java25',?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (e["source_key"],e["reward_kind"],e["attempt"],e["qid"],e["revision"],points,requested,
                     POLICY_VERSION,e["finished"],day,self.zone.key,reason))
                existing.add(key);totals[day]=totals.get(day,0)+points
    def reverse(self,entry_id,reason):
        """Operator-only technical correction; no web endpoint, no re-award."""
        if not isinstance(reason,str) or not reason.strip():raise ValueError("Correction reason required")
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            row=self.db.execute("SELECT * FROM motivation_xp WHERE id=? AND points>0 AND reversal_of IS NULL",(entry_id,)).fetchone()
            if row is None:raise ValueError("Positive entry required")
            existing=self.db.execute("SELECT id FROM motivation_xp WHERE reversal_of=?",(entry_id,)).fetchone()
            if existing:return existing[0]
            now=self.store.clock()
            day=datetime.fromtimestamp(now,timezone.utc).astimezone(self.zone).date().isoformat()
            c=self.db.execute("""INSERT INTO motivation_xp(track,source_key,reward_kind,attempt,qid,revision,
                points,requested,policy_version,occurred,local_day,timezone,reason,reversal_of)
                VALUES('ocp-java25',?,'CORRECTION',?,?,?,?,0,?,?,?,?,?,?)""",
                ("correction:"+str(entry_id),row["attempt"],row["qid"],row["revision"],-row["points"],
                 POLICY_VERSION,now,day,self.zone.key,reason.strip(),entry_id))
            return c.lastrowid
    def report(self):
        self.sync()
        balance=self.db.execute("SELECT COALESCE(SUM(points),0) FROM motivation_xp").fetchone()[0]
        rows=[dict(r) for r in self.db.execute("SELECT * FROM motivation_xp ORDER BY id DESC LIMIT 100")]
        return dict(balance=balance,rows=rows,policy=POLICY_VERSION,timezone=self.zone.key,
                    track="ocp-java25",readiness="NOT_ELIGIBLE_STUDY_BANK",spring="UNAVAILABLE")
