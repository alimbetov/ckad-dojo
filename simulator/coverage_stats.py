"""Study coverage of the current content revision; never a readiness score."""
from collections import defaultdict
from learning import revision

def bank_coverage(items,history):
    current={(q["id"],revision(q)):q for q in items}
    groups=defaultdict(lambda:dict(total=0,assigned=0,finalized=0,answered=0,correct=0,confident=0))
    assigned=set();finalized=set();answered=set();correct=set();confident=set()
    for a in history:
        for i,q in enumerate(a["questions"]):
            key=(q["id"],revision(q))
            if key not in current:continue
            assigned.add(key)
            if a["finished"] is None:continue
            finalized.add(key)
            choices=a["answers"].get(str(i),[])
            if choices:answered.add(key)
            if set(choices)==set(q["correct"]):
                correct.add(key)
                if a.get("confidence",{}).get(str(i))=="SURE":confident.add(key)
    for key,q in current.items():
        g=groups[q["module"]];g["total"]+=1
        for name,keys in (("assigned",assigned),("finalized",finalized),("answered",answered),("correct",correct),("confident",confident)):
            g[name]+=int(key in keys)
    return dict(total=len(current),assigned=len(assigned),finalized=len(finalized),answered=len(answered),
                correct=len(correct),confident=len(confident),modules=dict(groups))
