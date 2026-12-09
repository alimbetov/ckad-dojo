# SIM-R5 — Mastery Dashboard and Learning Transfer

Baseline efc816e094c598aa95a05ef87093ccf39a27bae7: 26/26 workflows succeeded, both simulator (38 tests) and Chromium jobs accepted. R5 does not change the canonical 1000 questions or 1170 Java cases.

| Increment | Scope | Status |
|---|---|---|
| R5.1 | Derived current-revision recall state and spaced evidence | Implemented |
| R5.2 | Read-only bank/module/topic/question dashboard, filters and paging | Implemented |
| R5.3 | Empirical confidence accuracy, first/all separation, missing/unanswered handling | Implemented |
| R5.4 | Rule-based graph | Open |
| R5.5 | Independent changed-task transfer evidence | Open |
| R5.6 | Recommendations and mastery-due integration | Open |
| R5.7 | Retention analytics | Open |
| R5.8 | Consolidated exact-SHA acceptance | Pending |

Operational recall states are not proof of understanding. Promotion to UNDERSTOOD requires two non-overlapping explicit SURE correct responses, spaced by at least one day; RETAINED requires five spaced by 1/3/7/14 days. Refresh due after 30 days. Wrong/uncertain resets; blank after answered evidence resets; missing confidence cannot promote/refresh. Unseen uses finalized attempt evidence (active sessions excluded). No TRANSFERRED or MASTERED promotion until qualified changed-task evidence. No official readiness or independent reserve claim. No new schema or mutation of historical attempts. Existing adaptive scheduler is separate from recall chain, so due integration remains open. Test suite covers no-history, active exclusion, repeat inflation, intervals, uncertainty/reset, old revisions, overlapping starts, persistence, HTTP filter and mobile browser dashboard. Actual successor CI pending; no local test run claimed.

## R5.4–5.5 published paired practice pilot

Nine curated concept links use existing JDK 25 cases, without changing canonical inventory. Reference index is exact metadata grouping only; no inferred prerequisite/equivalence edges. Separate form 30, revision-pinned manifest and history, eligible after source answered, first-pair evidence separate from repeats. Because these variants are public and sometimes discussed in original explanations, no TRANSFERRED/MASTERED promotion and no independent reserve credit. Runtime qualification and expansion to independently authored novel tasks remain open. R5.1–5.3 predecessor CI was still running at inspection.

R5.4–5.5 qualification: direct source study and idempotent resume, manifest/revision validation, reference coverage, separate scoring/coverage/learning, first-attempt evidence, HTTP end-to-end pair, mobile reference graph screenshot. Actual successor CI pending; no local execution claimed. Nine paired exercises are not a 250-question independent reserve. R5.5 remains a pilot, not independent transfer qualification.

## R5.6–5.7 implementation

Unified adaptive selection and daily study view, revision-aware P0–P4 ordering and future-due fence, active exclusion, separate optional P5 lane, generated form 31 resume. Retention counters by scheduled gap, first eligible outcome only, current/overdue retained and recall regressions; no predictive readiness or transfer promotion. Existing schema and canonical bank unchanged. R5.4–5.5 predecessor CI was pending when inspected. Successor qualification required.

R5.6–5.7 qualification additions: priority and cooldown, current revision and active exclusion, generated resume and actual budget, P5 lane and isolation, retention first-opportunity and overdue/regression semantics, early-start rejection, HTTP daily plan and Chromium mobile study page. Previous R5.4–5.5 exact candidate ef9ea175b44bc18c45ff6f4c83d8702fcc3f2e88 simulator and browser jobs both passed on push/PR (48288205748, 48288220350). Remaining full repository predecessor results and successor actual tests require inspection. No local test execution claimed.

## R5.8 final candidate acceptance

Candidate b00ca0ee5c1a52461d9e65d7ebc60dfd5bc9e612: 13/13 push and 13/13 PR workflows succeeded. Simulator jobs 148250532615 and 148250581634 each ran 57 tests; browser jobs 148250533141 and 148250582502 passed the Chromium desktop/mobile journey and uploaded seven files each (artifacts 16275157325, 16276515209). Structural artifacts 16275842400 and 16274268521 were published. R5 is accepted for local study use; qualification does not imply independent question review or paid-exam readiness. R6 begins outside the canonical study inventory.
