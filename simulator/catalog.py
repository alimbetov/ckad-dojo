"""Separate track catalog. A draft track must not enter the OCP exam engine."""
from dataclasses import dataclass
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

@dataclass(frozen=True)
class Track:
    id: str
    exam: str
    state: str
    directory: Path

TRACKS = {
    "ocp-java25": Track("ocp-java25", "1Z0-831", "STUDY", ROOT/"tracks/ocp-java25"),
    "spring-professional": Track("spring-professional", "2V0-72.22", "DRAFT", ROOT/"tracks/spring-professional"),
}

def track_for(track_id):
    return TRACKS[track_id]

def spring_seed():
    data=json.loads((TRACKS["spring-professional"].directory/"bank-seed.json").read_text(encoding="utf-8"))
    if data["schema"]!=1 or data["status"]!="DRAFT" or data["exam"]!=TRACKS["spring-professional"].exam:
        raise ValueError("Spring draft contract")
    seen=set()
    for q in data["questions"]:
        if not q["id"].startswith("SPR-"+q["module"]+"-") or q["id"] in seen:
            raise ValueError("Spring ID")
        seen.add(q["id"])
        size=len(q["options"]["en"])
        if size<4 or size!=len(q["options"]["ru"]) or not q["correct"] or len(set(q["correct"]))!=len(q["correct"]) or any(type(i) is not int or not 0<=i<size for i in q["correct"]):
            raise ValueError("Spring answer contract")
        for lang in ("en","ru"):
            e=q["explanation"][lang]
            if not q["prompt"][lang].strip() or not all(o.strip() for o in q["options"][lang]) or not e["rule"].strip() or not e["transfer"].strip() or len(e["options"])!=size or not all(x.strip() for x in e["options"]):
                raise ValueError("Spring explanation contract")
    return data["questions"]
