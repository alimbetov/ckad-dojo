"""Offline Russian draft sidecar; never changes canonical question snapshots."""
import json
from bank import TRACK
from code_display import FENCE,INLINE

LEARNING_FORMS={0,*range(6,26),26,29,30,31}

def blocks(text):
    return [(m[1],m[2]) for m in FENCE.finditer(text)]

def matches(q,t):
    return (q["prompt"]==t["source_prompt"] and q["options"]==t["source_options"]
        and blocks(q["prompt"])==blocks(t["prompt_ru"])
        and set(q["options"])==set(t["options_ru"]))

def load_translations(items,track=TRACK):
    byid={q["id"]:q for q in items};result={};seen=set()
    for path in sorted((track/"localization"/"ru").glob("*.json")):
        data=json.loads(path.read_text(encoding="utf-8"))
        if data.get("schema")!=1 or data.get("status") not in ("DRAFT_TRANSLATION","REVIEWED_TRANSLATION"):
            raise ValueError("Translation schema")
        for i,t in data["entries"].items():
            if i in seen:raise ValueError("Duplicate translation "+i)
            seen.add(i)
            if i not in byid:continue
            if (not isinstance(t["prompt_ru"],str) or not t["prompt_ru"].strip()
                or not isinstance(t["options_ru"],dict) or not all(isinstance(v,str) and v.strip() for v in t["options_ru"].values())):
                raise ValueError("Incomplete translation "+i)
            if matches(byid[i],t):result[i]={**t,"status":data["status"]}
    return result

def translation_for(q,translations):
    t=(translations or {}).get(q["id"])
    return t if t and matches(q,t) else None

def paired_parts(en,ru):
    """Return corresponding prose and common code; same code displayed once."""
    if blocks(en)!=blocks(ru):raise ValueError("Translated code differs")
    em=list(FENCE.finditer(en));rm=list(FENCE.finditer(ru));e=r=0
    for a,b in zip(em,rm):
        yield ("prose",en[e:a.start()],ru[r:b.start()])
        yield ("code",a[1] or "code",a[2])
        e=a.end();r=b.end()
    yield ("prose",en[e:],ru[r:])
