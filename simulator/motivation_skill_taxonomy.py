"""MOT-R6C: versioned author-routed skill families, never semantic equivalence.

Exact aliases only; no fuzzy matching. Unmapped module fallback remains visible.
Specific skills not in the explicit family registry remain separate authored leaves.
"""
from hashlib import sha256
import json
from pathlib import Path
VERSION="MOT-SKILL-v3"
J01=json.loads(Path(__file__).with_name("motivation_j01_skills.json").read_text(encoding="utf-8"))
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
FAMILIES.update({
  "J02": {
    "FLOW": [
      "flow"
    ],
    "SWITCH": [
      "switch"
    ],
    "PATTERNS": [
      "pattern"
    ],
    "RECORDS": [
      "record"
    ],
    "VERSION": [
      "version"
    ]
  },
  "J03": {
    "INITIALIZATION": [
      "Initialization Order",
      "Class initialization through inherited static fields",
      "Constructor dispatch before subclass initialization",
      "Static constant and class initialization",
      "Arrays and active class use",
      "Superclass and subclass initialization order"
    ],
    "CONSTRUCTORS": [
      "Constructors, this, super",
      "Constructor delegation and shadowing"
    ],
    "NESTED_TYPES": [
      "Nested class and captured outer instance",
      "Local class captures reference not immutable object",
      "Anonymous class field shadowing"
    ],
    "RECORD_ENUM": [
      "Records and Enums",
      "Record compact constructor normalization",
      "Record auxiliary constructor and canonical normalization",
      "Nested record static context and explicit outer reference",
      "Enum constant-specific implementation and construction"
    ],
    "FLEXIBLE_CONSTRUCTORS": [
      "Java 25 Flexible Constructor Bodies",
      "Flexible constructor prologue and delegation"
    ]
  },
  "J04": {
    "DISPATCH": [
      "Inheritance & Polymorphism",
      "Overload selection versus virtual dispatch",
      "Private methods versus overriding",
      "Static hiding and virtual override",
      "Covariant return and field hiding"
    ],
    "OVERLOAD": [
      "Overloading & Overriding",
      "Widening, boxing, varargs precedence",
      "Null, overload specificity and cast",
      "Generic overload and erasure-sensitive selection",
      "Varargs fixed-arity null and explicit casts",
      "Covariant override and narrowed checked exceptions"
    ],
    "INTERFACES": [
      "Abstract Classes & Interfaces",
      "Interface default specificity and super call",
      "Class method wins over interface default"
    ],
    "SEALED": [
      "Sealed Classes & Access Modifiers",
      "Sealed hierarchy and exhaustive switch",
      "Sealed interface with nonsealed extension and inherited default"
    ]
  },
  "J07": {
    "EXCEPTION_HIERARCHY": [
      "Hierarchy, checked and unchecked"
    ],
    "HANDLING": [
      "Try, catch, finally, multi-catch"
    ],
    "RESOURCES": [
      "Try-with-resources, suppressed exceptions"
    ],
    "COMBINED": [
      "Combined traps"
    ]
  },
  "J08": {
    "CALENDAR": [
      "LocalDate, LocalTime, LocalDateTime",
      "Calendar arithmetic"
    ],
    "DURATION_PERIOD": [
      "Duration, Period, Instant",
      "Period normalization",
      "Negative Duration decomposition"
    ],
    "ZONES": [
      "ZonedDateTime, DST and time zones",
      "Period and Duration across DST",
      "DST overlap and instant equality",
      "Zone conversion semantics",
      "OffsetDateTime comparison"
    ],
    "FORMATTING": [
      "DateTimeFormatter and NumberFormat",
      "Strict year resolution",
      "SMART versus LENIENT parsing",
      "Localized partial number parsing",
      "MessageFormat quotation"
    ],
    "LOCALIZATION": [
      "Locale and ResourceBundle",
      "ResourceBundle parent chain"
    ]
  },
  "J10": {
    "STREAM_IO": [
      "Byte and character streams",
      "Buffered streams, readers and writers",
      "Line boundaries and EOF",
      "Reader and terminal stream consumption",
      "BufferedReader mark/reset",
      "Line boundaries and stream lifecycle",
      "UTF-8 and UTF-16"
    ],
    "SERIALIZATION": [
      "Object serialization",
      "Deserialization constructors and transient initialization",
      "Serialization object handles and reset",
      "Serialization graph and transient fields"
    ],
    "PATHS": [
      "Path and Files",
      "Normalize and relativize composition",
      "Absolute resolve and sibling",
      "Lexical normalization and actual existence",
      "Component matching versus string prefix"
    ],
    "FILES": [
      "File traversal, attributes and resource management",
      "Copy collision, replace and append",
      "Shallow directory copy and walk",
      "Walk depth and find filtering",
      "Deletion and nonempty directories",
      "File attributes and encoded byte length"
    ],
    "CONSOLE": [
      "Console I/O",
      "PrintWriter and checked I/O errors"
    ]
  },
  "J11": {
    "MODULE_ACCESS": [
      "JPMS fundamentals",
      "Exports, opens, transitive and static",
      "Transitive readability with qualified export",
      "Readability is not accessibility",
      "Non-transitive requires and add-reads",
      "Opens allows deep reflection without ordinary export",
      "Exports does not open private members",
      "Qualified export overridden for one consumer",
      "Open module and absence of exports"
    ],
    "MODULE_RESOLUTION": [
      "Compile-time optional module absent at runtime",
      "Optional dependency explicitly resolved",
      "Runtime mandatory dependency missing"
    ],
    "SERVICES": [
      "Services and ServiceLoader",
      "Service provider not exported and no direct requires",
      "Named module service use declaration required",
      "Service provider factory in named module"
    ],
    "PACKAGING": [
      "JAR, modular JAR, jlink, jdeps",
      "Multi-file source launch"
    ],
    "JDBC": [
      "JDBC API (no external driver)"
    ]
  },
  "J12": {
    "MODERN_MAIN": [
      "Module imports, compact sources and main",
      "Compact source instance fields and overload selection",
      "Compact source implicit imports and stream collector",
      "Compact source field initialization and method reference",
      "Explicit class instance main and static initialization",
      "Candidate main preference and argument count",
      "Instance main with inherited method and constructor"
    ],
    "FLEXIBLE_CONSTRUCTORS": [
      "Flexible constructor body, local validation and epilogue",
      "Flexible constructor delegation and instance initialization"
    ],
    "MODULE_IMPORTS": [
      "Module import and sequenced collection and reversed view",
      "Module import and generic collector target type",
      "Single-type import resolves module-import collision"
    ],
    "CROSS_DOMAIN": [
      "Cross-domain combined problems",
      "Cross-topic sealed records, pattern matching and streams"
    ]
  }
})

# Explicit remaining labels from source inventory. Combined topics are broad.
ADDITIONAL={
  "J03": {
    "MEMBER_CONTRACTS": [
      "Classes, Fields, Methods"
    ],
    "REFERENCE_ALIASING": [
      "Final reference and record aliasing"
    ]
  },
  "J04": {
    "ARRAY_COVARIANCE": [
      "Array covariance and caught store failure"
    ],
    "PATTERN_GUARDS": [
      "Record pattern guard and fallback"
    ],
    "COMBINED": [
      "Expert Combined Traps"
    ]
  },
  "J05": {
    "ARRAYS": [
      "Arrays, Covariance, Reified Types"
    ],
    "TYPE_INFERENCE": [
      "Type inference and target type"
    ],
    "COLLECTIONS": [
      "List, Set, Map, Queue, Deque"
    ],
    "ORDERING": [
      "Comparable, Comparator, Sequenced Collections"
    ]
  },
  "J06": {
    "FUNCTIONAL_INTERFACES": [
      "Lambdas and Functional Interfaces"
    ],
    "PIPELINES": [
      "Stream Pipelines, Laziness, Short-Circuiting"
    ],
    "OPTIONAL_PRIMITIVES": [
      "Optional, Primitive Streams"
    ]
  },
  "J09": {
    "CONCURRENT_COLLECTIONS": [
      "Concurrent collections"
    ],
    "SCOPED_VALUE": [
      "ScopedValue dynamic extent and ordinary thread isolation"
    ],
    "COMBINED": [
      "Expert concurrency traps"
    ]
  },
  "J11": {
    "PROTECTED_ACCESS": [
      "Protected access through subclass receiver across modules",
      "Protected receiver restriction despite exported package"
    ]
  },
  "J12": {
    "JAVA_EVOLUTION": [
      "Java 21–25 evolution"
    ],
    "LAMBDA_REDUCTION": [
      "Unnamed lambda parameter, target typing and stream reduction"
    ],
    "GATHERERS": [
      "Gatherer windowFixed, flattening and partial final window"
    ],
    "SCOPED_VALUE": [
      "ScopedValue nested binding and restoration"
    ]
  }
}
for module,families in ADDITIONAL.items():
    for code,labels in families.items():
        if code in FAMILIES[module]:raise ValueError("Duplicate family code")
        FAMILIES[module][code]=labels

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
def skill(module,topic,q=None):
    if module=="J01" and q is not None:
        entry=J01.get(q["id"])
        if entry and entry["prompt"]==q["prompt"] and entry["options"]==q["options"] and entry["correct"]==sorted(q["correct"]):
            code=entry["family"]
            return dict(id=module+":"+code,label=code.replace("_"," ").title(),status="AUTHOR_FAMILY")
        return dict(id=module+":UNMAPPED",label="Unmapped / Требует классификации",status="UNMAPPED")
    if not topic or topic==module:
        return dict(id=module+":UNMAPPED",label="Unmapped / Требует классификации",status="UNMAPPED")
    code=ALIASES.get((module,topic))
    if code:return dict(id=module+":"+code,label=code.replace("_"," ").title(),status="AUTHOR_FAMILY")
    digest=sha256(json.dumps([module,topic],ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    return dict(id=module+":TOPIC:"+digest,label=topic,status="AUTHORED_TOPIC")
