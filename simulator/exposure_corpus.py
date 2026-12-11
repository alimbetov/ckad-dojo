"""Published exposure corpus extensions. No Java/Python fixture is executed here."""
import ast
import json
import re
from pathlib import Path

# Current full manifests and one earlier, separately published J05 manifest.
# Missing inventory must fail closed; a new manifest requires explicit review.
MANIFESTS = {
    "j05/r724-exact-transfer.json": 46,
    "j05/r725-exact-transfer.json": 100,
    "j06/r725b-exact-transfer.json": 110,
    "j07/r725c-exact-transfer.json": 70,
    "j08/r725d-exact-transfer.json": 70,
    "j09/r727-exact-transfer.json": 90,
    "j10/r728-exact-transfer.json": 70,
    "j11/r729-exact-transfer.json": 70,
    "j12/r730-exact-transfer.json": 80,
}
FENCE = re.compile(r"\x60{3}(?:java)?[ \t]*\n(.*?)\x60{3}", re.S | re.I)
NAMED = re.compile(r"\*\*([^*\n]+)\*\*\s*\x60{3}java\n([\s\S]*?)\x60{3}")
SHELL = re.compile(r"\x60{3}sh\n([\s\S]*?)\x60{3}")

def require(ok, message):
    if not ok:
        raise ValueError(message)

def doc(identity, prompt="", code=(), components=()):
    return dict(id=identity, prompt=prompt, code=list(code), content=None,
                components=list(components))

def edit_once(source, old, new, identity):
    require(isinstance(old,str) and bool(old) and isinstance(new,str)
            and source.count(old)==1, identity+": nonunique or missing edit")
    return source.replace(old,new,1)

def expert_documents(items):
    result=[]
    for q in items:
        identity=q["id"]
        require("expert" in q, identity+": missing Expert+ exposure")
        for lang in ("en","ru"):
            e=q["expert"][lang]
            text="\n".join([e["theory"],e["rule"],e["reasoning"],
                            *e["distractors"].values(),e["example"],e["reference"]])
            transfer=e["transfer"]
            result.append(doc("EXPERT:"+identity+":"+lang,text,FENCE.findall(text)))
            # Separate question from answer so exact prompt comparison still works.
            result.append(doc("EXPERT-TRANSFER:"+identity+":"+lang,transfer["question"],
                              FENCE.findall(transfer["question"])))
            result.append(doc("EXPERT-ANSWER:"+identity+":"+lang,transfer["answer"],
                              FENCE.findall(transfer["answer"])))
    return result

def reconstruct(q, case):
    """Return reconstructed source(s) and command/argument context; never execute."""
    identity=q["id"]
    prompt=q["prompt"]
    if q["module"]=="J11":
        pairs=NAMED.findall(prompt)
        files={name:source.strip() for name,source in pairs}
        require(files and len(files)==len(pairs),identity+": named source files")
        commands=[line for chunk in SHELL.findall(prompt) for line in chunk.strip().splitlines()]
        require(commands,identity+": source commands")
        for change in case["edits"]:
            name=change["file"]
            files[name]=edit_once(files[name],change["old"],change["replacement"],identity)
        for change in case["command_edits"]:
            i=change["index"]
            require(type(i) is int and 0<=i<len(commands),identity+": command index")
            commands[i]=edit_once(commands[i],change["old"],change["replacement"],identity)
        if case.get("append_command"):
            commands.append(case["append_command"])
        sources=[v for _,v in sorted(files.items())]
        # One complete fixture for exact comparison, components for near-match only.
        return ["\n".join(sources)], sources if len(sources)>1 else [], "\n".join(commands)
    sources=FENCE.findall(prompt)
    require(len(sources)==1,identity+": expected one Java fence")
    source=sources[0]
    for old,new in case["edits"]:
        source=edit_once(source,old,new,identity)
    return [source], [], json.dumps(case.get("args",[]),ensure_ascii=False)

def exact_documents(items,track):
    root=track/"expert"/"qualification"
    found={p.relative_to(root).as_posix() for p in root.rglob("*exact-transfer.json")}
    require(found==set(MANIFESTS),"Exact transfer manifest inventory drift")
    byid={q["id"]:q for q in items}
    docs=[]
    for rel,count in sorted(MANIFESTS.items()):
        data=json.loads((root/rel).read_text(encoding="utf-8"))
        cases=data["cases"]
        ids={c["id"] for c in cases}
        module=rel[:3].upper()
        expected={q["id"] for q in items if q["module"]==module}
        if rel=="j05/r724-exact-transfer.json":
            expected={"OCP25-J05-%03d"%n for n in range(15,61)}
        require(data["schema"]==1 and len(cases)==count and ids==expected and len(ids)==count,
                rel+": exact transfer IDs")
        for c in cases:
            q=byid[c["id"]]
            if "transfer" in c:
                require(c["transfer"]=={l:q["expert"][l]["transfer"] for l in ("en","ru")},
                        c["id"]+": transfer text drift")
            source,components,context=reconstruct(q,c)
            # Bind full manifest entry including expected behavior and command/argument changes.
            docs.append(doc("EXACT:"+rel+":"+c["id"],
                            context+"\n"+json.dumps(c,sort_keys=True,ensure_ascii=False),
                            source,components))
    return docs

def other_published_documents(track):
    """Screen legacy source artifacts and publicly staged replacement drafts too."""
    docs=[]
    root=track/"expert"/"qualification"
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix not in (".java",".py",".md"):
            continue
        rel=path.relative_to(track).as_posix()
        text=path.read_text(encoding="utf-8")
        code=[text] if path.suffix==".java" else FENCE.findall(text)
        docs.append(doc("LEGACY:"+rel,text,code))
        if path.suffix==".py":
            # Existing J01 checks store Java bodies in literal CASES tuples.
            # Use AST only; never import/execute the fixture scripts.
            for node in ast.parse(text).body:
                if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="CASES" for t in node.targets):
                    cases=ast.literal_eval(node.value)
                    for case in cases:
                        require(len(case) in (4,5),rel+": legacy case shape")
                        if len(case)==4:
                            suffix,body,_,_=case
                            members=""
                        else:
                            suffix,members,body,_,_=case
                        source="class Test {\n"+members+"\npublic static void main(String[] args) {\n"+body+"\n}}\n"
                        docs.append(doc("LEGACY-CASE:"+rel+":"+suffix,code=[source,body]))
    for path in sorted((track/"assurance").glob("*-drafts.json")):
        data=json.loads(path.read_text(encoding="utf-8"))
        for i,item in enumerate(data["items"]):
            identity=path.name+":"+item["id"]
            docs.append(doc("STAGED:"+identity,
                            json.dumps(item,sort_keys=True,ensure_ascii=False),
                            [item["code"],*[c["code"] for c in item["cases"]]]))
            docs.append(doc("STAGED-PROMPT:"+identity,item["prompt"],[item["code"]]))
            for lang in ("en","ru"):
                e=item["expert"][lang]
                docs.append(doc("STAGED-TRANSFER:"+identity+":"+lang,
                                e["transfer"]["question"],FENCE.findall(e["example"])))
    return docs
