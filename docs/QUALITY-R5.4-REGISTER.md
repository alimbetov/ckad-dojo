# QUALITY-R5.4 — learning route, localization and I/O

Baseline 335dfcef94c82b7db56a863f88547580d92a5264. Fixed inventory: 1000 canonical IDs, 1170 qualification entries and 102 multi-select items. Thirty single-answer L2 items replaced in place. J08 commit 28d0cd94ce2092070b1d8c44c81078f498439879; J10 commit d8ee48247f37a6da935ea6543b2c4fc306e9fce3. Prior texts, keys and cases archived in RETIRED-R54.md for each module; archival cases are not part of the active bank. Structural key-to-option checks ran for all 140 J08/J10 items, with counts unchanged.

| Module | Replaced | Cases retained | IDs |
|---|---:|---:|---|
| J08 | 12 | 74 | 004,005,007,010,011,013,017,020,041,046,057,067 |
| J10 | 18 | 102 | 010,017,018,019,021,026,033,035,037,040,041,047,048,049,050,053,060,062 |

J08: DST, time-line conversion, parsing/resolution, Period and Duration, comparison, localized number parsing, MessageFormat and bundle fallback. J10: encoding, line boundaries, reader buffering, serialization constructors/transient/handle reset, writer errors, path algebra, file replacement, traversal depth, attributes and stream lifecycle. All new tasks have expected stdout, English/Russian reasoning and distractor explanations. API scope remains provisional until detailed official Oracle objective reconciliation, particularly serialization and localization subtopics.

## Learning route
The 24 route entries were checked against their actual question source. Two obsolete mutation instructions were found at J06-065 and J09-002; both repaired here with corresponding English/Russian worked variants. Other 22 source snippets matched before the edits. Repeat the route check on final SHA. No new core questions.

## Difficulty recalibration
- OCP25-J05-017: L4 → L3
- OCP25-J06-065: L5 → L3
- OCP25-J09-032: L4 → L3
- OCP25-J08-004: L4 → L3
- OCP25-J08-017: L4 → L3
- OCP25-J10-018: L4 → L3
After these adjustments 30 replacements are provisionally 26 L4, one L5 and three L3. Expected full-bank distribution: L1 30, L2 322, L3 436, L4 199, L5 13; verify against all module registers. Difficulty is editorial, not psychometric calibration. All independent reviews remain PENDING.

## Acceptance
No local JDK25 execution claimed. New exact-SHA CI and route verification required. Official objective reconciliation, independent review and 250 unseen mock items remain open. Paid exam readiness NO-GO. Prior 26 successful workflow runs apply to 335dfcef94c82b7db56a863f88547580d92a5264, not this successor.

## Exact-SHA CI acceptance (subsequent observation)
All 13 push and 13 pull_request workflow runs succeeded on e04141792ecc0918997fd5b96df1d34922f7c16c. Runtime CI gate for R5.4 is accepted on that exact snapshot. This is not independent semantic review, official objective reconciliation or paid-exam readiness.
