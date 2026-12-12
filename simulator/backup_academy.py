"""Offline three-database snapshot/restore. Stop all writers first.

The restore target must not exist. Never overwrite live databases.
A directory rename publishes the complete set on the same filesystem.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import tempfile
from backup_sqlite import backup

FILES=("attempts.sqlite3","attempts-spring.sqlite3","attempts-spring-timed.sqlite3")

def sha(path):
    with path.open("rb") as stream:return hashlib.file_digest(stream,"sha256").hexdigest()

def verify(path,name):
    with sqlite3.connect(path.resolve().as_uri()+"?mode=ro",uri=True) as db:
        if db.execute("PRAGMA integrity_check").fetchall()!=[("ok",)]:raise ValueError("Integrity check: "+name)
        tables={r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if name=="attempts-spring.sqlite3":
            if "practice" not in tables or "attempt" in tables:raise ValueError("Wrong practice database")
        else:
            if "attempt" not in tables or "practice" in tables:raise ValueError("Wrong exam database")
            op="<>" if name=="attempts-spring-timed.sqlite3" else "="
            if db.execute("SELECT 1 FROM attempt WHERE form "+op+" 32 LIMIT 1").fetchone():raise ValueError("Wrong exam form database")
        return True

def publish(source,target,restore=False):
    source=Path(source).resolve(strict=True)
    target=Path(target).absolute()
    if target.exists() or target.is_symlink():raise FileExistsError(target)
    if not target.parent.is_dir():raise FileNotFoundError(target.parent)
    if source==target or source in target.parents:raise ValueError("Target must be outside source")
    manifest=None
    if restore:
        manifest=json.loads((source/"manifest.json").read_text(encoding="utf-8"))
        if manifest.get("schema")!=1 or set(manifest.get("sha256",{}))!=set(FILES):raise ValueError("Invalid manifest")
    for name in FILES:
        p=source/name
        if p.is_symlink() or not p.is_file():raise ValueError("Missing database: "+name)
        if restore and sha(p)!=manifest["sha256"][name]:raise ValueError("Checksum mismatch: "+name)
        verify(p,name)
    stage=Path(tempfile.mkdtemp(prefix=".dojo-set-",dir=target.parent))
    try:
        for name in FILES:
            if restore:
                shutil.copyfile(source/name,stage/name)
                os.chmod(stage/name,0o600)
                if sha(stage/name)!=manifest["sha256"][name]:raise ValueError("Copied checksum mismatch")
            else:
                backup(source/name,stage/name)
            verify(stage/name,name)
        if not restore:
            (stage/"manifest.json").write_text(json.dumps({"schema":1,"sha256":{n:sha(stage/n) for n in FILES}},indent=2)+"\n",encoding="utf-8")
            os.chmod(stage/"manifest.json",0o600)
        if target.exists() or target.is_symlink():raise FileExistsError(target)
        stage.rename(target)
    finally:
        if stage.exists():shutil.rmtree(stage)
    return target

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("backup","restore"));p.add_argument("source");p.add_argument("target")
    args=p.parse_args();print(publish(args.source,args.target,args.mode=="restore"))
