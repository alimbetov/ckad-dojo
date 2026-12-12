# OCP25 — approved fixed-inventory quality policy (2026-12-09)

Decision: exactly **1000 core study questions + 250 original independent mock questions = 1250**. No separate 200-item Expert Bank or 100-item Exam English Bank; the earlier 1550 proposal is superseded. No count expansion to compensate for weak content.

## Core engineering

- Keep canonical module totals and unique question IDs. Rework or replace weak tasks within those allocations; log the old and new content fingerprints, objective, reason, changed key/source, difficulty and evidence. Retain Git history. A substantive replacement invalidates prior question-specific learner mastery and runtime/semantic acceptance until requalified.
- Every question requires precise English stem and selection count, plausible distinct alternatives, correct key, step-by-step EN/RU reasoning, each distractor rationale, JLS/API reference pinned to Java 25, and explicit compile/execute/partial-output/exception/guarantee semantics. Explain decisive English qualifiers in RU after answering; no hints in exam mode.
- Prefer realistic multi-rule tasks, controlled one-line variants, and actual semantic boundary cases to artificial syntax mistakes or random exception names. Internal difficulty target in EXAM-ASSURANCE remains a calibration guide, not a reason to inflate labels or claim knowledge of Oracle's live exam distribution.
- At 760 reviewed, L1=27, L2=313, L3=313, L4=103, L5=4. L2 already exceeds the historical target of 200; L4/L5 total 107. Review the final 240, then replace low-value items based on official coverage and difficulty. Do not raise labels to hit quotas.
- Official detailed objective mapping remains open; candidate gaps (nested/inner/anonymous classes, protected cross-package, ResourceBundle/MessageFormat, serialization/console, module migration) require confirmation before replacement. New Java features are not automatically exam objectives. Mark unconfirmed enrichment explicitly and exclude from objective-aligned scoring.
- Distinguish AUTHOR_REVIEWED, INDEPENDENT_REVIEWED and VERIFIED_EXACT_SHA. The editor is not an independent reviewer. Preserve old evidence as historical only. Compile-negative fixtures should test the intended diagnostic and include a positive counterexample where feasible; nondeterministic outcomes require a spec-based proof in addition to probes.

## R4 acceptance sequence

| Package | Scope | Completion condition |
|---|---|---|
| QR.10 | J01 (80) | All three source/key file pairs reviewed; no duplicate IDs |
| QR.11 | J02 (80) | Switch, pattern dominance, guards, flow scope, definite assignment |
| QR.12 | J12 (80) | Combined scenarios, final vs preview, explicit Java 21/25 comparison |
| QR.13 | Coverage and difficulty recovery | Confirm objectives; replace weak tasks within 1000; maintain revision ledger |
| QR.14 | Full regression and independent review | Exact-SHA 1085 baseline scenarios or updated manifest-derived count; all 1000 keys, 2000 explanations and distractors independently accepted |
| FA.07 | Separate mock reserve | 250 new original, non-overlapping items in 5 forms; independent unseen administration |
| FA.08–09 | Simulator and readiness | 50 items/120 min per form, no answer hints; all five unseen scores >=45/50, objective group >=85% with adequate samples, no recurring rule/language errors |

Public GitHub cannot guarantee reserve secrecy. Do not commit unseen reserve answer keys or forms to a public branch accessible to the candidate before an attempt; use trusted independent administration or fresh withheld forms. A simulator practice run is not readiness evidence. No pass guarantee, no mock items authored in this revision, no readiness admission.


## R4 editorial status
QR.10–12 completed at author-review level: 1000/1000. [QUALITY-R4 register](QUALITY-R4-REGISTER.md) documents recalibrated counts and QR.13–14 backlog. Fixed inventory and mock secrecy policy remain unchanged.
