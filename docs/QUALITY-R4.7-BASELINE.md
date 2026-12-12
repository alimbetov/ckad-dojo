# R4.7 — Consolidated quality baseline

Audited SHA: `9cf6a28e83c4fc6d6b409bb8f84857e0fa97e136`. All 1000 answer blocks mechanically inspected at the pinned SHA, split into three JSON evidence files. Prompt and manifest consistency is covered by the existing simulator CI; targeted prompt inspection J10–J12 only. No independent semantic acceptance or exhaustive duplicate scan claimed. No question, answer or manifest modified. CI snapshot refers to audited SHA, not this documentation commit.

## Measured distribution

| Module | Questions | L1 | L2 | L3 | L4 | L5 | Multi | A | B | C | D | Missing exact rule marker |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| J01 | 80 | 4 | 23 | 36 | 14 | 3 | 6 | 16 | 21 | 20 | 17 | 0 |
| J02 | 80 | 0 | 28 | 39 | 13 | 0 | 8 | 4 | 23 | 9 | 36 | 80 |
| J03 | 90 | 4 | 31 | 41 | 14 | 0 | 8 | 20 | 19 | 22 | 21 | 90 |
| J04 | 90 | 2 | 31 | 37 | 20 | 0 | 8 | 20 | 20 | 22 | 20 | 90 |
| J05 | 100 | 4 | 32 | 47 | 17 | 0 | 10 | 21 | 24 | 24 | 21 | 0 |
| J06 | 110 | 4 | 44 | 50 | 10 | 2 | 10 | 28 | 27 | 24 | 21 | 0 |
| J07 | 70 | 2 | 21 | 35 | 11 | 1 | 8 | 17 | 17 | 12 | 16 | 0 |
| J08 | 70 | 3 | 37 | 21 | 9 | 0 | 8 | 16 | 15 | 14 | 17 | 0 |
| J09 | 90 | 2 | 46 | 30 | 11 | 1 | 12 | 18 | 21 | 20 | 19 | 0 |
| J10 | 70 | 3 | 42 | 25 | 0 | 0 | 8 | 13 | 17 | 16 | 16 | 0 |
| J11 | 70 | 3 | 29 | 27 | 11 | 0 | 8 | 17 | 13 | 17 | 15 | 0 |
| J12 | 80 | 0 | 28 | 38 | 14 | 0 | 8 | 18 | 19 | 19 | 16 | 0 |
| Total | 1000 | 31 | 392 | 426 | 144 | 7 | 102 | 208 | 236 | 219 | 235 | 260 |

A–D counts are single-answer items only. 1000 nonempty EN/RU pairs, zero below 100 characters (heuristic, includes supplementary explanations), zero missing parsed keys. Difficulty is editorial metadata, not psychometric calibration. Existing simulator inventory: 1170 cases (including 2 isolated preview cases), 1000 questions, reserve 0/250 independent mocks. The absence of an exact marker does not necessarily mean absence of a reference in other formatting.

## Provisional objective map

Oracle Dev.java confirms 1Z0-831, 50 questions, 120 minutes, 68%. Direct detailed Oracle MyLearn objective text unavailable; secondary syllabus summaries provide the candidate ten-domain map, not official acceptance. No domain weights asserted.

| Domain | Modules | Residual review |
|---|---|---|
| Values, text, date/time | J01/J08/J12 | Check DST and text blocks |
| Control flow | J02/J12 | Review answer skew and rule references |
| OOP | J03/J04/J12 | Review constructors, nested classes, GC, patterns |
| Exceptions | J07/J12 | Review checked exceptions and suppression |
| Arrays and collections | J05/J12 | Review generics, sequenced collections |
| Streams and lambdas | J06/J12 | Review advanced reductions and gatherers |
| Packaging/deployment | J11/J12 | Review multi-file source launch and module migration |
| Concurrency | J09/J12 | Review ScopedValue and locks |
| I/O | J10 | Canonical serialization and console gap |
| Localization | J08 | Review bundles, formatting, currency/percent |

## Defect register — all OPEN

| ID | Priority | Finding | Evidence | Required closure |
|---|---|---|---|---|
| R47-01 | P0 | Independent review | Author register reports 0/1000 independent accepted; all 1000 answer sections inspected mechanically, not independently adjudicated. | Independent reviewer per item: rule, key, each distractor, code and version. |
| R47-02 | P0 | Independent mocks | BANK-INDEX reserve 0/250; simulator forms draw from existing study bank. | Create 250 distinct unseen questions, isolate and check semantic overlap. |
| R47-03 | P1 | Official scope | Oracle MyLearn/education detail not retrievable; 10 domains mapped provisionally using secondary summaries. | Capture dated official objectives; item-by-item mapping and acceptance. |
| R47-04 | P1 | Serialization | J10 canonical prompts keyword hits 0; supplemental labs do not count as questions. | Replace weak J10 questions in place; include UID mismatch and nonserializable parent constructor. |
| R47-05 | P1 | Multi-file source launcher | J11/J12 lexical source-launch hits 0; lexical scan not exhaustive. | Inspect and add java Main.java dependent-source scenarios in place if missing. |
| R47-06 | P1 | Difficulty | L5=7; J10 no L4/L5; J05 no L5; labels editorial not calibrated. | Rewrite weak items in place, validate difficulty against actual pilot. |
| R47-07 | P1 | Answer position | J02 D 36/72 single-answer items; A only 4. | Review distractors and position balance; preserve correct semantic answer. |
| R47-08 | P1 | Rule traceability | 260 answers lack exact inline **Rule:**/**Reference:** markers in J02-J04; J01 topic metadata not detected by standard marker. | Inspect alternate reference formatting and add consistent per-item source references and topics. |
| R47-09 | P1 | Explanation quality | 0 missing pairs and 0 below 100 chars by mechanical threshold; no independent correctness/distractor parity assessment. | Review all pairs, every distractor and bilingual transfer quality. |
| R47-10 | P2 | JDBC scope | 10 J11 items explicitly tagged JDBC API; not a separate domain in provisional OCP25 map. | Keep as supplementary or replace weak canonical slots after official confirmation. |
| R47-11 | P1 | Console / localization | J10 console keyword hits 0; J08 has 10 locale/bundle items, 15 formatting items by topic labels. | Inspect console read/write, bundle fallback, currency, percent and DST; use fixed inventory. |
| R47-12 | P2 | Documentation drift | BANK-INDEX historical runtime 920 and README historic acceptance; current CI separate. | Link this dated snapshot; do not conflate historical and current SHA. |
| R47-13 | P1 | Semantic duplicates | No full prompt/code near-duplicate scan performed in this pass. | Run normalized and semantic comparison with manual triage; do not assume duplicates absent. |

## CI snapshot

- [Exam simulator qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684335): success
- [J10 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684521): success
- [J11 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684382): success
- [J03 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684394): success
- [J02 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684473): success
- [J05 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684565): success
- [J04 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684317): success
- [J01 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684485): success
- [J06 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684433): success
- [J09 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684376): success
- [J08 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684365): success
- [J12 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684323): success
- [J07 Java 25 qualification](https://github.com/alimbetov/ckad-dojo/actions/runs/48273684363): success

## Evidence

- [J01–J03](quality-r4.7/J01-J03.json)
- [J04–J08](quality-r4.7/J04-J08.json)
- [J09–J12](quality-r4.7/J09-J12.json)
- [Targeted prompts and defect data](quality-r4.7/summary.json)
- [Oracle Dev.java](https://dev.java/learn/java-cert-overview/)
- [Oracle MyLearn](https://mylearn.oracle.com/ou/exam/java-se-25-developer-professional-1z0-831/105037/161532/270890) (details not accessible)
- [Enthuware syllabus summary](https://enthuware.com/pass-java-1z0-817-certification-exam/114-resources/ocajp-ocpjp-resources)
- [Secondary study plan](https://www.savemycert.com/guides/ocp-java-se-25-study-plan/)

Decision: GO for study and targeted remediation; NO-GO for full qualification or exam-readiness inference from familiar questions.
