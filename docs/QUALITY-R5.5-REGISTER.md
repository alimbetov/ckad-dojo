# QUALITY-R5.5 — Advanced OOP, JPMS, Java 25 and cross-topic engineering

Baseline: e04141792ecc0918997fd5b96df1d34922f7c16c. R5.4 actual exact-SHA CI accepted: 26/26 successful (13 push, 13 PR). R5.5 content snapshot: 1e9aba30c81f3432a9b99cf8395e776650988c3f.

## Fixed inventory and replacement ledger

| Module | Count | Retained cases | Replacement IDs | Content commit |
|---|---:|---:|---|---|
| J03 | 15 | 101 | 002,003,004,005,008,011,013,015,023,029,033,035,036,039,044 | 89f0dd7f5b0626ea8f27ce7fd41ba3aac35d3589 |
| J04 | 15 | 93 | 005,006,007,009,010,013,015,018,020,026,028,036,061,064,065 | a77d013b922da265de4d08a124cb03205547933c |
| J11 | 15 | 85 | 005,006,007,009,010,011,012,013,014,019,020,025,047,048,049 | 10a9ec46e7abb11e9c5fc076dc32090895c7354e |
| J12 | 15 | 102 | 003,011,019,022,023,024,026,028,029,032,034,035,039,040,042 | 1e9aba30c81f3432a9b99cf8395e776650988c3f |

60 single-answer L2 tasks replaced in place; 44 provisional L4 and 16 L5. Previous texts, keys and scenarios are archived in each module's RETIRED-R55.md; they are not active inventory. The 330 question-key records across the four changed modules were checked against available answer letters; all 1000 unique editorial IDs and 1170 manifest entries covering 1000 distinct IDs were recounted. Single/multiple-select format preserved (baseline 102 multi-select). All new explanations contain EN/RU reasoning and rationales for wrong choices. No leaked exam material.

J03: active class initialization, default values during virtual dispatch, constructor delegation, local/anonymous/inner classes, record normalization, enum behavior, flexible constructor prologues.
J04: static overload vs runtime dispatch, primitive widening/boxing/varargs, covariance, access/default methods, sealed pattern matching.
J11: qualified exports, transitive/static readability, deep reflection, protected receiver constraints, actual service binding/provider factories, compile-time and runtime resolution boundaries. Negative checks include targeted diagnostic fragments where used.
J12: no-preview comparisons, unnamed variables, Gatherers, compact source and instance main, module imports, flexible constructors, ScopedValue, combined sealed/record/stream tasks.

Technical references: [JLS SE25](https://docs.oracle.com/javase/specs/jls/se25/html/), [Java SE25 API](https://docs.oracle.com/en/java/javase/25/docs/api/), JEP 456, 485, 506, 511, 512 and 513. Actual Oracle objective scope remains provisional; do not treat all JPMS tooling or advanced Java APIs as confirmed exam objectives.

## Learning route

All eight route entries in the changed modules were checked against actual question source after the replacements; zero missing mutation anchors. Other sixteen entries and their source modules are unchanged from the R5.4 accepted snapshot. No route edits required.

## Difficulty distribution

| Level | R5.4 | R5.5 | Internal target |
|---|---:|---:|---:|
| L1 | 30 | 30 | 100 |
| L2 | 322 | 262 | 200 |
| L3 | 436 | 436 | 350 |
| L4 | 199 | 243 | 250 |
| L5 | 13 | 29 | 100 |
| Total | 1000 | 1000 | 1000 |

L4/L5: 272/350 = 77.7% of internal target; 27.2% of bank. Labels are author-assessed, not measured exam difficulty. Independent acceptance remains 0/1000.

## Admission

New runtime expectations not locally executed. R5.5 successor exact-SHA CI must complete successfully before runtime acceptance. Independent semantic review, detailed official objectives and five distinct unseen mock forms (0/250) remain open. Paid exam readiness: NO-GO. 
