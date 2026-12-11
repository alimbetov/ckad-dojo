"""MOT-R6C: versioned author-routed skill families, never semantic equivalence.

Exact aliases only; no fuzzy matching. Unmapped module fallback remains visible.
Specific skills not in the explicit family registry remain separate authored leaves.
"""
from hashlib import sha256
import json
VERSION="MOT-SKILL-v1"
# Broad curriculum families, not assertions that all listed topics are synonymous.
FAMILIES={
 "J05":{
  "ERASURE":("Generics, Bounds, Type Erasure","Erasure and overloads","Erasure and bounds","Intersection bounds and erasure","Heap pollution and bridge casts","Generic varargs and heap pollution"),
  "WILDCARDS":("Wildcards, PECS, Capture","Capture conversion","Capture helper","PECS and inference","PECS incompatible bounds"),
 },
 "J06":{
  "TARGET_TYPING":("Method References, Target Typing","Target typing and overload resolution","Target typing and primitive specialization"),
  "REDUCTION":("Collectors, Grouping, Partitioning, Reduction","Collector identity finisher","Collector concurrency and ordering","Reduction associativity and identity","Three-argument reduce compatibility","Parallel mutable reduction","Downstream filtering and grouping"),
  "GATHERERS":("Gatherers and Java 21–25 Differences","Gatherers scan and short circuit","Gatherers composition and windows"),
 },
 "J09":{
  "THREAD_LIFECYCLE":("Thread lifecycle, Runnable, Callable","Thread start and join happens-before"),
  "EXECUTORS":("ExecutorService and Future","Executor submission and Future publication"),
  "LOCKS_ATOMICS":("Synchronization, Locks and Atomic Types","Volatile compound update and lost updates","Atomic read-modify-write","Reentrant lock ownership and hold count","Lock ownership across threads","AtomicReference identity and CAS"),
  "VIRTUAL_THREADS":("Virtual threads and Java 21–25","Virtual thread lifecycle and daemon contract","Virtual threads and inheritable thread-local snapshot"),
 },
}
def index():
    result={}
    for module,families in FAMILIES.items():
        for code,labels in families.items():
            for label in labels:
                key=(module,label)
                if key in result:raise ValueError("Duplicate skill alias")
                result[key]=code
    return result
ALIASES=index()
def skill(module,topic):
    if not topic or topic==module:
        return dict(id=module+":UNMAPPED",label="Unmapped / Требует классификации",status="UNMAPPED")
    code=ALIASES.get((module,topic))
    if code:return dict(id=module+":"+code,label=code.replace("_"," ").title(),status="AUTHOR_FAMILY")
    digest=sha256(json.dumps([module,topic],ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    return dict(id=module+":TOPIC:"+digest,label=topic,status="AUTHORED_TOPIC")
