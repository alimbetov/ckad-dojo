"""Pure JPMS transfer reconstruction and presentation; never executes commands."""
import json
import re
from pathlib import PurePosixPath
from exposure_corpus import NAMED,SHELL,edit_once,require

HEADING_EN="What is the result of the following modified Java SE 25 files and commands? Use a fresh Linux workspace without preview; stop after the first failed command. Select one."
HEADING_RU="Каков результат изменённых файлов и команд Java SE 25? Используйте чистую рабочую директорию Linux без preview; остановитесь после первой неуспешной команды. Выберите один ответ."
FENCE="\x60"*3

def reconstruct_project(q,case):
    identity=q["id"]
    require(q["module"]=="J11" and case["id"]==identity,identity+": JPMS identity")
    pairs=NAMED.findall(q["prompt"])
    files={name:source.strip() for name,source in pairs}
    require(files and len(files)==len(pairs),identity+": named source files")
    for name in files:
        p=PurePosixPath(name)
        require(not p.is_absolute() and ".." not in p.parts and p.suffix==".java",identity+": invalid file path")
    commands=[line for chunk in SHELL.findall(q["prompt"]) for line in chunk.strip().splitlines()]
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
    require(all(isinstance(c,str) and c.strip() and "\n" not in c and "\r" not in c for c in commands),identity+": invalid command")
    return files,commands

def project_prompt(files,commands,language="en"):
    if language not in ("en","ru"):
        raise ValueError("JPMS language")
    heading=HEADING_EN if language=="en" else HEADING_RU
    sections=[heading]
    for name,source in files.items():
        sections.append(name+"\n\n"+FENCE+"java\n"+source+"\n"+FENCE)
    sections.append(("Commands:" if language=="en" else "Команды:")+"\n\n"+FENCE+"sh\n"+"\n".join(commands)+"\n"+FENCE)
    return "\n\n".join(sections)

def project_outcome(case):
    """Stable answer contract; no guessed full output from regex-only tool cases."""
    e=case["expected"];kind=e["kind"]
    if kind=="stdout":
        return "Normal completion; no output" if e["value"]=="" else "Output: "+json.dumps(e["value"],ensure_ascii=False)
    if kind=="compile_error":return "Compilation fails"
    if kind=="launch_error":return "Launch fails during module resolution"
    if kind=="runtime_error":
        if e["pattern"]=="no main manifest attribute":
            return "Launch fails: no main manifest attribute"
        m=re.fullmatch(r'Exception in thread "main" ([\w.\\]+)',e["pattern"])
        require(m is not None,case["id"]+": unsupported runtime diagnostic")
        name=m.group(1).replace("\\.","." ).rsplit(".",1)[-1]
        stdout=e.get("stdout","")
        return "Uncaught main exception: "+name+("; no stdout" if stdout=="" else "; stdout: "+json.dumps(stdout,ensure_ascii=False))
    if kind=="module_list":
        return "Dependency modules: "+", ".join(sorted(e["modules"]))
    if kind=="linked_modules":
        return "Linked modules: "+", ".join(sorted(e["modules"]))
    if kind=="tool_output":
        # Explicit reviewed semantic labels for the two regex-based tool cases.
        labels={"OCP25-J11-055":"Descriptor reports requires lib, not exports p",
                "OCP25-J11-056":"Automatic module name: sample.lib"}
        require(case["id"] in labels,case["id"]+": tool outcome needs editorial label")
        return labels[case["id"]]
    raise ValueError(case["id"]+": unsupported JPMS outcome")
