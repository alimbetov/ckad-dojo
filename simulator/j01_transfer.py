"""J01 exact transfer fixture binding; never executes code."""
from exposure_corpus import FENCE,edit_once,require

def j01_source(q,case):
    identity=q["id"]
    require(q["module"]=="J01" and case["id"]==identity,identity+": source identity")
    require(case["source_prompt"]==q["prompt"],identity+": canonical prompt drift")
    require(case["transfer"]=={l:q["expert"][l]["transfer"] for l in ("en","ru")},identity+": transfer text drift")
    if case["origin"]=="CANONICAL_EDIT":
        sources=FENCE.findall(q["prompt"])
        require(len(sources)==1 and case["edits"],identity+": canonical edit inventory")
        fragment=sources[0]
        for old,new in case["edits"]:
            fragment=edit_once(fragment,old,new,identity)
        require(fragment==case["fragment"],identity+": fragment drift")
    elif case["origin"]=="TRANSFER_EXERCISE":
        require(not case["edits"] and bool(case["fragment"].strip()),identity+": explicit exercise")
        fragment=case["fragment"]
    else:
        raise ValueError(identity+": unknown source origin")
    import re
    full=bool(re.match(r"^\s*(?:public\s+)?class Test\b",fragment))
    source=fragment if full else "class Test {\npublic static void main(String[] args) throws Exception {\n"+fragment+"}\n}\n"
    require(source==case["source"],identity+": executable source drift")
    return source
