# R2.1A — Objective routing preflight

600 ID-level candidate routes against the January 2024 historical guide copy; not a verified current blueprint. Official Broadcom exam page confirms 60 questions, 130 minutes, English and scaled passing score 300. The linked official guide was not retrievable on 2026-12-11. Do not treat the provisional map as authoritative or as semantic review. Cross-module routes are deliberate for transaction tests and security tests. Supplemental topics remain useful study material but are not default exam-generator candidates. No official weights inferred. The map is sidecar metadata; the bank itself is unchanged.

## Primary route inventory

| Candidate | Items |
|---|---:|
| 1.1 | 2 |
| 1.2.1 | 4 |
| 1.2.2 | 4 |
| 1.2.3 | 1 |
| 1.2.4 | 6 |
| 1.2.5 | 8 |
| 1.3.1 | 6 |
| 1.3.2 | 3 |
| 1.3.3 | 7 |
| 1.4.1 | 3 |
| 1.4.2 | 1 |
| 1.4.3 | 2 |
| 1.4.4 | 1 |
| 1.5.1 | 6 |
| 1.5.2 | 4 |
| 1.5.3 | 9 |
| 1.5.4 | 3 |
| 1.5.5 | 7 |
| 1.6.1 | 3 |
| 1.6.2 | 4 |
| 1.6.3 | 8 |
| 1.6.4 | 8 |
| 2.1.1 | 9 |
| 2.1.2 | 3 |
| 2.1.3 | 2 |
| 2.2.1 | 18 |
| 2.2.2 | 13 |
| 2.2.3 | 8 |
| 2.2.4 | 11 |
| 2.3.1 | 26 |
| 2.3.2 | 20 |
| 3.1.1 | 2 |
| 3.1.2 | 43 |
| 3.1.3 | 5 |
| 3.1.4 | 1 |
| 3.2.1 | 20 |
| 3.2.2 | 9 |
| 4.1.1 | 3 |
| 4.1.2 | 19 |
| 4.1.3 | 3 |
| 4.1.4 | 8 |
| 4.2.1 | 10 |
| 4.2.2 | 8 |
| 4.2.3 | 15 |
| 4.2.4 | 6 |
| 5.1 | 13 |
| 5.2 | 31 |
| 5.3 | 9 |
| 6.1.1 | 16 |
| 6.1.2 | 2 |
| 6.2.1 | 33 |
| 6.2.2 | 21 |
| 6.2.3 | 12 |
| 6.3.1 | 20 |
| 6.3.2 | 5 |
| 6.3.3 | 7 |
| 6.3.4 | 4 |
| Supplemental | 65 |

## Admission

1. Retrieve and pin official guide and current version statement.
2. Independently review each item against objective, answer, distractors, EN/RU and version-specific references.
3. Resolve sparse objectives and supplemental status before exam allocation.
4. Preserve the 600 item inventory. Any subsequent revision must retain routing metadata or explicitly requalify it.

## R2.1B / R2.4A — blueprint cross-check and draft form generator

2026-12-11: official exam page reconfirmed English, 60 questions, 130 minutes, single and multiple choice, scaled score 300. Direct official study-guide URL returned an unreadable shell; historical 2024-01-26 guide copy was readable. Its 57 leaf identifiers match the provisional taxonomy; item-level semantic routing remains unverified. Examples requiring review: SPR-S01-057 (autowire-candidate exclusion versus configuration best practices), SPR-S03-078 (context path versus deployment), SPR-S06-063 (health aggregation versus defining custom health indicators). Do not equate identifier coverage with objective mastery.

Draft generator (not exposed via HTTP) uses six objective-section quotas 12/12/9/8/6/13 and MC quotas 2/2/2/2/1/3. These are internal training assumptions, not Broadcom weights. Exactly 60 distinct items, 48 single and 12 multiple; supplemental items excluded. Hard exclusions fail closed on insufficient inventory. Deterministic seeded selection favors objective diversity, with shuffled question order and coherent EN/RU option, feedback and key permutation. Private snapshot contains keys and must never be rendered in an active session. Bank and routing hashes captured for evidence; these hashes do not independently qualify semantics or guarantee routing freshness after changes. Timer duration is metadata only; actual deadline, persistence, navigation, review and English-only UI are separate increments. No official score equivalence or reserve readiness claim.

Tests cover 20 seeded forms, exact section quotas, key remapping, bilingual parity, hard exclusion, deterministic output, no bank mutation and stale topic detection. Tests authored, not yet executed in GitHub Actions.

## R2.4A.1 — Revision-bound admission

Baseline: 0a588de128623c54824597dbf5e41f44933f9cce. All 600 original questions and routes remain author drafts. The revision binding covers the complete question, route and blueprint metadata using canonical UTF-8 JSON SHA-256. Edits invalidate the binding even when topic/module is unchanged. Rebinding must accompany deliberate route review; it does not certify the content. The default DRAFT_PRACTICE mode retains the provisional training generator. QUALIFIED_EXAM requires a verified official guide hash, matching blueprint review and per-ID independent evidence for all eight checks; eligible pools fail closed, without draft fallback. The checked-in ledger is empty and the blueprint remains provisional, so strict admission is blocked. Tests use synthetic review records only. Reviewer identity authentication, protected evidence ingestion, HTTP/public DTO boundary and timer/session persistence remain open; this generator is not a public API. Internal quotas and raw scores are not official Broadcom weights or scaled scores. Exact-SHA CI pending.

## R2.4B.1–3 — shared timed session foundation

SpringTimedExam reuses the existing Store persistence, deadline, revision fencing, navigation and exact-set scorer via an explicit English A–D adapter over the private Spring form. New sessions are 60 questions / 7800 seconds, fixed to DRAFT_PRACTICE; no qualified exam activation. Dedicated SQLite path required, independent of Java and untimed Spring practice. Repeated starts resume the original active snapshot; expired attempts finalize on access or next start. Public state uses an explicit allowlist (English prompt/options, selection cardinality, review metadata, time); no keys, rationale, permutation or seed until finalization. Results use raw internal scores and provisional objective groups, never Oracle thresholds or Broadcom scaled equivalence. Existing Java duration defaults and legacy Spring practice remain unchanged. No HTTP/UI route, automatic background deadline job, multi-user authentication or trusted review ingestion is implemented. New tests exercise actual-bank forms, restart, stale revisions, exact-set grading, idempotent finish, expiry, DTO and store isolation. Exact-SHA CI pending.

## R2.4C–D candidate — local timed Spring workspace

Personal local Spring adds /spring/exam with English-only active question DTO, 60-question navigator, timer, save/clear, review flags, confirmation and bilingual final explanations with provisional objective scores. All POST actions remain under existing personal Spring CSRF and loopback Host protections. Timed history uses a third SQLite database beside the existing Spring practice DB. Academy profiles and private-proxy deployment are unchanged; no public activation or strict qualification. Browser journey added for 390px and desktop; new exact-SHA acceptance pending. Unsaved choices are not persisted; timeout finalizes server-side on access.
