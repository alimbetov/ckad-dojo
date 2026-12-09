"""Consistent online SQLite backup; refuses overwriting existing files."""
import argparse
import os
from pathlib import Path
import sqlite3
import tempfile

def backup(source, destination):
    source=Path(source).resolve(strict=True)
    destination=Path(destination).absolute()
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(destination)
    if not destination.parent.is_dir():
        raise FileNotFoundError(destination.parent)
    fd,tmp=tempfile.mkstemp(prefix=".dojo-backup-",dir=destination.parent)
    os.close(fd)
    try:
        with sqlite3.connect(source.as_uri()+"?mode=ro",uri=True,timeout=30) as src:
            with sqlite3.connect(tmp) as dst:
                src.backup(dst)
                if dst.execute("PRAGMA integrity_check").fetchall()!=[("ok",)]:
                    raise RuntimeError("Backup integrity check failed")
            dst.close()
        src.close()
        # Publish atomically and never replace a preexisting backup.
        os.link(tmp,destination)
    finally:
        os.unlink(tmp)
    return destination

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path);p.add_argument("destination",type=Path)
    args=p.parse_args()
    print(backup(args.source,args.destination))
