# Adaptive learning — FA.08-R1

Separate practice (50 / 120 min) and adaptive (10 or 20 / 3 min per item; fewer if the eligible pool is exhausted). All study attempts remain ineligible for independent readiness.

## Scheduling
A completed wrong/unanswered item creates or resets a review card, due +1 day. A correct answer in an attempt started at/after the due time advances to +3, +7, +14 days, then completes the cycle. Early correct answers do not advance. Each finished attempt is ingested transactionally once, including expired attempts. Old databases migrate additively; attempt snapshots remain unchanged. A content fingerprint isolates revised questions. Historical cards remain in the DB but only current bank revisions enter the queue.

Due reviews first, then previously unseen questions in weaker modules using topic-level first-attempt accuracy shrunk toward module accuracy; fallback to previously seen eligible items. Future-due cards are excluded. This is a transparent heuristic, not psychometric calibration or proof of mastery.

## Analytics
First-attempt vs all-attempt accuracy, module scores, current due/scheduled/completed cards, last 100 errors. Learner classifies errors: RULE, COMPILE, RUNTIME, ORDER, LANGUAGE, MULTI_SELECT, TIME, GUESS, OTHER; default UNCLASSIFIED. TIME is prefilled for unanswered expired attempts; user may correct classification. No automatic inference of cognitive cause. Classifications belong to the particular attempt. Local timestamps use system timezone.

## Scope and limitations
One trusted local learner, one running server per database. No independent mocks, exam eligibility, multi-track adapters, cloud, or proctoring. Review uses original questions plus fresh questions from weak modules, not independently generated variants. Full history remains in SQLite; UI limits journal/schedule to 100 rows. Correct-but-guessed review workflow remains open.

HTTP integration tests exercise real localhost requests, classification, navigation and CSRF/Host rejection. Rule anchors are persisted where present; missing metadata is explicitly unmapped. Topic analytics groups legacy items without metadata by module.
