"""Generated practice forms: no independent exam-readiness claims."""
from collections import defaultdict
import random
from learning import revision

MODES={"module":26,"expert":27,"balanced":28,"mistakes":29}
SIZES=(10,20,50)
EXPERT_LEVELS=("L4","L5")

def configuration(mode,size,modules,items):
    known={q["module"] for q in items}
    if mode not in MODES or size not in SIZES:
        raise ValueError("Invalid exam mode or size")
    if len(modules)!=len(set(modules)) or not set(modules)<=known:
        raise ValueError("Invalid modules")
    if mode=="module" and not modules:raise ValueError("Select at least one module")
    if mode!="module" and modules:raise ValueError("Modules apply only to Module Exam")
    return dict(mode=mode,size=size,modules=sorted(modules))

def latest_outcomes(items,history):
    current={(q["id"],revision(q)) for q in items}
    latest={}
    for a in sorted((a for a in history if a["finished"] is not None),key=lambda a:(a["finished"],a["started"],a["id"])):
        for i,q in enumerate(a["questions"]):
            key=(q["id"],revision(q))
            if key not in current:continue
            choice=a["answers"].get(str(i),[])
            latest[key]=(set(choice)==set(q["correct"]),a.get("confidence",{}).get(str(i),"UNSET"),a["finished"])
    return latest

def generate(items,history,config,rng=None):
    rng=rng or random.SystemRandom()
    config=configuration(config["mode"],config["size"],config["modules"],items)
    mode=config["mode"];size=config["size"]
    pool=sorted(items,key=lambda q:q["id"])
    if len(pool)!=len({q["id"] for q in pool}):raise ValueError("Duplicate bank IDs")
    keys={q["id"]:(q["id"],revision(q)) for q in pool}
    if mode=="mistakes":
        outcomes=latest_outcomes(items,history)
        pool=[q for q in pool if keys[q["id"]] in outcomes and
              (not outcomes[keys[q["id"]]][0] or outcomes[keys[q["id"]]][1] in ("GUESS","UNSURE"))]
        if not pool:raise ValueError("No current mistakes or uncertain answers")
        # Prefer wrong outcomes, then uncertain correct outcomes, oldest first.
        rng.shuffle(pool)
        pool.sort(key=lambda q:(outcomes[keys[q["id"]]][0],outcomes[keys[q["id"]]][2]))
        chosen=pool[:size];rng.shuffle(chosen);return chosen
    if mode=="module":pool=[q for q in pool if q["module"] in config["modules"]]
    if mode=="expert":pool=[q for q in pool if q.get("level") in EXPERT_LEVELS]
    if len(pool)<size:raise ValueError("Not enough eligible questions; choose a smaller size")
    assigned={(q["id"],revision(q)) for a in history for q in a["questions"]}
    groups=defaultdict(list)
    for q in pool:groups[q["module"]].append(q)
    # Largest-remainder quotas from eligible inventory, random tie breaks.
    # Freshness is a preference inside each quota, not an unseen guarantee.
    quotas={m:size*len(g)//len(pool) for m,g in groups.items()}
    order=sorted(groups);rng.shuffle(order)
    order.sort(key=lambda m:-(size*len(groups[m])%len(pool)))
    for m in order[:size-sum(quotas.values())]:quotas[m]+=1
    chosen=[]
    for m in sorted(groups):
        g=groups[m];rng.shuffle(g)
        g.sort(key=lambda q:keys[q["id"]] in assigned)
        chosen.extend(g[:quotas[m]])
    rng.shuffle(chosen)
    if len(chosen)!=size or len({q["id"] for q in chosen})!=size:
        raise ValueError("Generated exam invariant")
    return chosen
