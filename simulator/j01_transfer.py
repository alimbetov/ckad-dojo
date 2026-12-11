"""J01 exact transfer fixture binding; never executes code."""
from exposure_corpus import FENCE,edit_once,require

def core_source(q,case,module):
    identity=q["id"]
    require(q["module"]==module and case["id"]==identity,identity+": source identity")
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

def j01_source(q,case):
    return core_source(q,case,"J01")

J01_HEADING="What happens when this Java SE 25 transfer exercise is compiled and run without preview? Output options are JSON strings (\\n denotes a line feed). Select one."
J01_CONTRACT_HEADING="Which statement is guaranteed by Java SE 25 about this boxing example, rather than merely observed on one JVM? Select one."

def j01_outcome(case):
    import json
    e=case["expected"]
    if e["kind"]=="allowed_stdout":
        require(case["id"]=="OCP25-J01-014" and set(e["values"])=={"true\n","false\n"},"Unreviewed allowed outcome")
        return "Either true or false is permitted; identity is not guaranteed"
    if e["kind"]=="compile_error":return "Compilation fails"
    if e["kind"]=="exception":
        return "Uncaught main exception: "+e["exception"]+("; no stdout" if e["stdout"]=="" else "; stdout: "+json.dumps(e["stdout"],ensure_ascii=False))
    require(e["kind"]=="stdout","Unknown J01 outcome")
    return "Normal completion; no output" if e["stdout"]=="" else "Output: "+json.dumps(e["stdout"],ensure_ascii=False)
