"""Pure release-target matrix presentation; never compiles in the web process."""
import json
from exposure_corpus import reconstruct,require

HEADING_EN="For each listed release target, compile this modified program with JDK 25 javac --release, without preview, then run successful builds with Java 25 in separate fresh Linux workspaces (UTF-8, UTC). Use the shown application arguments. Select one."
HEADING_RU="Для каждой указанной целевой версии скомпилируйте изменённую программу компилятором JDK 25 javac --release без preview, затем запустите успешные сборки на Java 25 в отдельных чистых рабочих директориях Linux (UTF-8, UTC). Используйте указанные аргументы программы. Выберите один ответ."

def release_prompt(q,case,language="en"):
    require(q["module"]=="J12" and q["id"]==case["id"],"Release identity")
    require(language in ("en","ru"),"Release language")
    expected={"21","25"} if int(q["id"][-3:])<=20 else {"25"}
    require(set(case["expected"])==expected,"Release targets")
    require(isinstance(case["args"],list) and all(isinstance(x,str) for x in case["args"]),"Release args")
    sources,components,_=reconstruct(q,case)
    require(len(sources)==1 and not components,"Release source")
    labels=", ".join(sorted(expected,key=int))
    args=json.dumps(case["args"],ensure_ascii=False,separators=(",",":"))
    heading=HEADING_EN if language=="en" else HEADING_RU
    details=("Release targets: "+labels+"\nApplication arguments (JSON): "+args if language=="en" else "Целевые версии: "+labels+"\nАргументы программы (JSON): "+args)
    return heading+"\n\n"+details+"\n\n"+"\x60"*3+"java\n"+sources[0]+"\x60"*3

def release_outcome(case):
    from knowledge import exact_outcome
    return " | ".join("Release "+r+": "+exact_outcome(e) for r,e in sorted(case["expected"].items(),key=lambda x:int(x[0])))
