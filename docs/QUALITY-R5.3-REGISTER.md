# R5.3 — Advanced Generics, Streams and Concurrency

Baseline: `1052c23ba6957d4c13c23f8c8b8e3410d5056ce8`. Fixed inventory: 1000 canonical question IDs, 1170 qualification cases, 102 multi-select questions. Exactly 30 single-answer L2 items replaced in place; 24 now provisionally L4, six L5. No relabel-only changes. Retired texts preserved in each module's RETIRED-R53.md; not in canonical inventory, old evidence historical. All new keys, bilingual explanations, cases and editorial records replaced together. Structural key-to-option checks performed for all 300 questions across J05/J06/J09. Author-reviewed, independent PENDING. Difficulty is provisional, not psychometric calibration.

| Module | IDs | Case count retained |
|---|---|---:|
| J05 | 017,023,026,027,028,030,031,041,047,055 | 107 |
| J06 | 021,025,061,064,065,068,069,071,102,104 | 122 |
| J09 | 002,005,031,032,034,036,042,068,071,074 | 113 |

J05: erasure clash, leftmost bound, delayed casts, target type, generic varargs, capture and PECS. J06: overload specificity, collector characteristics, reduction identity/associativity/compatibility, ordered mutable reduction, downstream filtering and Gatherers. J09: start/join and Future publication, deterministically forced lost update vs atomic update, lock ownership, CAS identity, virtual-thread daemon and inheritance, ScopedValue binding isolation.

Invalid reductions use direct algebraic counterexamples, not predictions of unspecified parallel partition results. Concurrency examples use synchronization and joins rather than timing/sleeps. Preview features are not enabled. Reference links point to JLS or Java SE 25 API. Scope of new API topics remains subject to official objective reconciliation.

## Previous exact-SHA CI snapshot
- J11 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275667149
- J02 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666848
- J03 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666839
- J05 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666929
- J06 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666846
- J10 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275667058
- J07 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275667001
- J08 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666880
- J04 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666831
- J09 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666830
- J12 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666916
- Exam simulator qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666857
- J01 Java 25 qualification: success https://github.com/alimbetov/ckad-dojo/actions/runs/48275666979

## Acceptance
R47-06 partially remediated; 30 real replacements, not full difficulty closure. R47-01,02,03,09,13 remain open. New cases require actual JDK25 successor CI; no local execution claimed. Recompute full-bank baseline after CI and further remediation, preserve independent mock reserve.
