# SIM-R3 technical audit — Full bank & journey

Baseline: 9987ecb6711a372de107a20c4e6f1e6eb4f180a0. Both Exam simulator qualification workflows passed (push 48284117218, PR 48284127862). Both J11 workflows failed on case J11-013 (push 48284117392, PR 48284127668), unrelated to the simulator engine. Actual push job 148234104958: javac exit 0, java exit 1, stdout includes "java.lang.module.FindException: Module lib not found, required by app"; stderr empty. Fix the diagnostic-channel assertion, not the question, answer or exit criterion.

| Finding | Severity | Disposition |
|---|---|---|
| Five fixed forms expose 250/1000 | High for study coverage | R3b: 20 disjoint 50-question forms, stable per-ID assignment and module stratification |
| Repeated Start creates another timer | Medium | R3b: transactionally resume active fixed form |
| No current-version unique bank coverage | High for learning metrics | R3b: assigned, finalized, answered, correct-once and confident-correct counters |
| Correct guesses/unsure not scheduled | Medium | R3c: schedule newly ingested uncertainty without changing exact-set scores |
| Old revisions bias current topic/module accuracy | Medium | R3c: current revision statistics, historical error journal preserved |
| Full exam journey not exercised by HTTP test | High for release evidence | R3c: real 50-question flow, partial review, stale write/submit, restart, finalization, timeout |
| J11-013 diagnostic channel mismatch | High for bank CI | Correct manifest assertion using supported stdout contains; preserve nonzero exit requirement |
| Browser JS/layout not exercised | Open | Browser qualification required |
| Independent unseen reserve absent | Open | Practice-only; no readiness decision |

R3b commit 65aab765a17130aced767d6ec0b5649aa8301635: actual simulator workflows succeeded (push 48284520839, PR 48284532867). R3c content commit 6dcaf4c1b60d474c2c04d41c1e553c8e9bcb8dda: exact-SHA simulator result pending when inspected. This audit commit requires successor CI acceptance. No local test execution or manual browser acceptance is claimed. Fixed inventory: 1000 study IDs, 1170 qualification cases (J11 remains 85). No independent reserve added. Existing already-ingested uncertainty events are not replayed; previous attempt snapshots remain unchanged.

Remaining scope: UI/browser qualification, explicit independent reserve admission, official scope reconciliation, module/expert/custom practice and additional study metrics. No paid-exam readiness claim. 
