"""Allowlisted local demo identities; no authentication or HTTP session yet."""
from pathlib import Path
import json
import re
from catalog import track_for
from engine import Store

def profiles():
    data=json.loads(Path(__file__).with_name("profiles.json").read_text(encoding="utf-8"))
    entries=data["profiles"]
    if data["schema"]!=1 or data["mode"]!="LOCAL_TRUSTED_DEMO" or len(entries)!=20:
        raise ValueError("Profile registry")
    ids={p["id"] for p in entries}
    if ids!={f"avenger-{i:02}" for i in range(1,21)} or len({p["name"] for p in entries})!=20:
        raise ValueError("Profile IDs")
    return {p["id"]:p["name"] for p in entries}

def database_path(root, profile_id, track_id):
    if profile_id not in profiles():
        raise KeyError(profile_id)
    track_for(track_id)
    root=Path(root).resolve()
    path=root/profile_id/(track_id+".sqlite3")
    # Reject existing symlink escapes before opening any database.
    if not path.resolve().is_relative_to(root) or path.parent.is_symlink() or path.is_symlink():
        raise ValueError("Profile storage escape")
    return path

def open_ocp_store(root, profile_id):
    path=database_path(root,profile_id,"ocp-java25")
    path.parent.mkdir(parents=True,exist_ok=True)
    return Store(path)
