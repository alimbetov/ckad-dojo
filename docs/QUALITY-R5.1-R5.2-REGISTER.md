# R5.1–R5.2 — Fixed inventory remediation

Baseline: `c6f732502106c8c5d302959d9f4dff3b386b2727`. All 1,000 canonical question IDs and 1,170 manifest cases retained; 102 multi-select items unchanged. Replacements use existing case IDs and no new canonical questions. Retired J10/J11 text preserved in RETIRED-R51.md (supplemental, not active bank). Former qualification evidence is historical; successor CI required.

## R5.1

- J10: 003,006,007,008,009,013,014,023 replaced by object serialization; 024,025 by console API. Eight serialization and two console questions. New L4: 003,006,007,009,013. Console probes are noninteractive and deterministic; actual console behavior and EOF/password input still need a terminal fixture. Cross-version serialVersionUID mismatch remains open.
- J11: 054,058,060 replaced by multi-file source launch: unnamed/package trees, program arguments, explicit --source 21 versus 25 with unnamed-variable syntax in a dependent source. JDBC retained because official scope is not directly verified. Retained other jar/jdeps/module questions.
- R47-04, R47-05, R47-11: partial remediation; pending JDK 25 CI and broader coverage assessment.

## R5.2

18 J02 single-answer positions swapped; no Java code or semantic correct option changed. EN/RU references to the swapped letters updated within explicitly selected explanation fragments. Structural checks verify every key resolves to exactly the same option text as in the rewritten answer; multi-select 8 unchanged.

| Option | Baseline | Candidate |
|---|---:|---:|
| A | 4 | 18 |
| B | 23 | 23 |
| C | 9 | 13 |
| D | 36 | 18 |

R47-07: position skew reduced; semantic distractor rewrite and independent review remain open. No changes to other distractor contents claimed.

## Admission

Author changes only; independent status remains PENDING. No official objective closure claimed. Local JDK25 execution not performed. Full qualification and new baseline reconciliation depend on exact-SHA CI; do not claim readiness from familiar bank results. 
