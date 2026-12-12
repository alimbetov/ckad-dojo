# R1.1 — provisional objective routing; R1.2A — Security foundation
Date: 2026-12-11. Status: AUTHOR DRAFT, not independent qualification.
Official exam format: https://www.broadcom.com/support/education/software/certification/exams/spring-pro-develop-exam
Official curriculum overview: https://spring-academy.broadcom.com/learning-path
A 26 January 2024 guide copy at https://studylib.net/doc/27721429/spring-professional-develop-exam-guide--2024- provides provisional objective numbers and historical references. Direct official guide was not retrievable; do not claim verified full blueprint or current version alignment. Historical references: Framework 5.3, Boot 2.5, Data 2021.0. Security 5.5.8 reference used as teaching baseline: https://docs.spring.io/spring-security/site/docs/5.5.8/reference/html5/

| Internal module | Candidate guide objectives | Current gap |
|---|---|---|
| S01 | 1.1–1.6 | configuration, profiles, lifecycle, AOP; cache is supplemental |
| S02 | 2.1–2.3 | JDBC, transactional tests, data repositories |
| S03 | 3.1–3.2 | REST lifecycle, deployment, RestTemplate |
| S04 | 5.1–5.3 | basic security, request authorization, method authorization |
| S05 | 4.1–4.2 | JUnit 5, Spring integration, slices, MockMvc, databases |
| S06 | 6.1–6.3 | dependency management, external configuration, autoconfiguration, Actuator health/metrics/security |

Original Security items SPR-S04-002 through SPR-S04-026: candidate objectives 5.1–5.3, single choice with bilingual rule, option-specific reasoning and transfer prompt. All remain DRAFT. No exam dumps; no official weighting inferred. Existing IDs, answers and explanations unchanged. No independent semantic or runtime acceptance asserted. Transfer prompts are explanatory, not scored variants.
Next: S04 26 → 60, testing, Boot and MVC gaps. Multi-select and timed 60-question exam require separate runtime qualification. 600 is a planning target, not a sufficiency claim.

## R1.2B–R1.4A — second author increment
Security: 26 → 60; Testing: 2 → 26; Boot: 6 → 35. New original single-choice items are version-pinned draft material. Scope-based OAuth2, security testing, and operational observability are included as supplemental learning where the official objective mapping is not verified. Each item has bilingual rule, option feedback and a transfer prompt. No claim of independent review, executable examples, exact exam weighting or multi-select support. Sources: https://docs.spring.io/spring-security/site/docs/5.5.8/reference/html5/, https://docs.spring.io/spring-framework/docs/5.3.24/reference/html/testing.html, https://docs.spring.io/spring-boot/docs/2.5.7/reference/htmlsingle/. Prior questions unchanged.

## R1.3B–C — Testing author closure
54 original bilingual single-choice drafts SPR-S05-027–080, Testing total 80. Historical Framework 5.3 / Boot 2.5 documentation references, explicit per-option feedback and changed-case prompts. Existing 231 items preserved. No independent semantic review or executable qualification; author difficulty labels provisional.

## R1.4B / R1.5A — Boot and MVC expansion
Boot 35 → 65; MVC 9 → 19. Original EN/RU single-choice drafts with individual misconception feedback, version-pinned documentation and transfer prompts. Config data, binding, conditions, startup, actuator, MVC arguments, negotiation, exception handling and REST client. Prior 285 items preserved. No independent semantic or executable qualification. Remaining: Boot 55, MVC 61.

## R1.4C–D — Boot author closure
55 original EN/RU drafts SPR-S06-066–120. Config precedence, binding, conditional configuration, data and MVC integration, packaging and Actuator health/metrics/security. Version-specific Boot 2.5.7 documentation; these are historical exam-study examples, not production version recommendations. All earlier 325 items unchanged. Author difficulty and coverage are provisional; no semantic independence or executed examples claimed.

## R1.5B–D — MVC author closure and Boot source correction
61 original EN/RU drafts SPR-S03-020–080. Servlet dispatch, mappings and binding, validation, exception resolution, views, interceptors, converters, multipart, asynchronous MVC, CORS, HTTP semantics, RestTemplate and traditional deployment. All remain DRAFT; level labels provisional; no independent semantic or executed-example qualification. Corrected SPR-S06-102 against Boot 2.5.7 Actuator reference section 2.2: default web exposure is health only (not health and info). The previous answer snapshot remains historical; current revision changes appropriately. Remaining original 379 questions unchanged.

## R1.6D — Data author closure
38 original EN/RU drafts SPR-S02-063–100. JDBC callbacks, parameter binding, exception translation, transaction resource synchronization and propagation, transaction events, Spring Data queries, locking and persistence context. Historical Framework 5.3 / Data JPA 2.5 references; individual distractor feedback and transfer prompts. Existing 441 items unchanged. No independent semantic or executable qualification.

## R1.6A — Core container and lifecycle
40 original EN/RU drafts SPR-S01-040–079: Java configuration, component scanning, dependency resolution, scope, lifecycle, factory beans and cycles. Existing 479 items unchanged. Version-pinned Framework 5.3.24; independent semantic and executable qualification pending.

## R1.6B — Core configuration and framework facilities
40 original EN/RU drafts SPR-S01-080–119: profiles, property sources, placeholders, SpEL, resources, localization, event publication, conversion, validation and hierarchy boundaries. All prior 519 items preserved. Historical Framework 5.3.24; all author drafts, independent qualification pending.

## R1.6C — 600-item author inventory closure
41 original EN/RU drafts SPR-S01-120–160: AspectJ pointcuts, advice ordering and binding, proxy limitations, scheduling and async execution, cache key selection and error handling. Historical Framework 5.3.24. All prior 559 items preserved. All six module counts now meet author targets (160/100/80/60/80/120). No independent semantic review, exam weighting claim or executable acceptance. Scheduling, async and provider-specific caching concepts are supplemental until official mapping is verified.

## R1.7A — Multiple Choice Runtime foundation
Three recent draft items (SPR-S01-158, SPR-S01-159, SPR-S02-100) deliberately revised into two-key pilots; total and module counts unchanged. Correctness is exact-set equality with no partial credit. Legacy scalar single-choice answers remain readable; new multi answers use JSON arrays in the same SQLite column. Single-choice remains required; multi may be skipped and counts as wrong. Completed snapshot grading is preserved, and changed question revisions do not inherit old current-revision evidence. Author pilot only; exact-SHA CI and independent semantic acceptance pending.

## R1.7B.1 — First six-module multiple-choice author tranche
Seven existing draft IDs revised into explicit two-answer questions: SPR-S02-040, SPR-S04-041, SPR-S05-042, SPR-S06-041, SPR-S03-040, SPR-S01-040, SPR-S01-042. Inventory stays 600 (590 single / 10 multiple). Each revised item has bilingual per-option feedback and a transfer prompt; source references retained. The 120 multi target is an internal training quota, not an official exam weighting. Official exam page reconfirmed 60 questions / 130 minutes / English / single and multiple choice / scaled passing score 300. Independent semantic review and exact-SHA CI remain open; this is not a release acceptance.

## R1.7B.2 — Multiple-choice author tranche 10 → 40
Thirty original existing IDs revised across all six modules (five per module): SPR-S01-044, SPR-S01-045, SPR-S01-046, SPR-S01-049, SPR-S01-051, SPR-S02-044, SPR-S02-046, SPR-S02-047, SPR-S02-052, SPR-S02-053, SPR-S03-044, SPR-S03-048, SPR-S03-049, SPR-S03-052, SPR-S03-055, SPR-S04-044, SPR-S04-045, SPR-S04-047, SPR-S04-048, SPR-S04-052, SPR-S05-044, SPR-S05-046, SPR-S05-049, SPR-S05-051, SPR-S05-053, SPR-S06-044, SPR-S06-046, SPR-S06-048, SPR-S06-052, SPR-S06-055. Each uses a two-key exact-set bilingual prompt, independently worded option feedback, retained source references and transfer prompt. Answer positions distributed over all six possible two-key combinations. Existing 570 other items unchanged; 600 total, 560 single and 40 multiple. Author review only; transfer prompts and historical baseline metadata retained; independent semantic, runtime and official blueprint qualification remain pending.

## R1.7B.2-RQ — CI recovery
Exact SHA 4f490b6d: 134 unittest cases, one error (missing original example on adapted SPR-S02-040); browser expected four checkboxes but S02 now has seven multiple-choice questions (28 controls). Restore both original EN/RU example fields from SHA 000d9313, retain current keys and source metadata. Browser assertions now derive radio/checkbox inventory from S02 and validate per-question control groups, independent selections and deselection; no test bypass. No new multiple-choice conversions in this recovery commit. Fresh exact-SHA qualification pending.

## R1.7B.3 — staged Multiple Choice 40 → 80
Forty existing IDs revised: SPR-S01-056, SPR-S01-057, SPR-S01-058, SPR-S01-059, SPR-S01-060, SPR-S01-061, SPR-S01-062, SPR-S01-063, SPR-S01-064, SPR-S01-065, SPR-S01-066, SPR-S02-056, SPR-S02-057, SPR-S02-058, SPR-S02-059, SPR-S02-060, SPR-S02-061, SPR-S03-056, SPR-S03-057, SPR-S03-058, SPR-S03-059, SPR-S03-060, SPR-S04-056, SPR-S04-057, SPR-S04-058, SPR-S05-056, SPR-S05-057, SPR-S05-058, SPR-S05-059, SPR-S05-060, SPR-S06-056, SPR-S06-057, SPR-S06-058, SPR-S06-059, SPR-S06-060, SPR-S06-061, SPR-S06-062, SPR-S06-063, SPR-S06-064, SPR-S06-065. Total remains 600, 520 single and 80 multiple. Module MC counts: S01 20, S02 13, S03 11, S04 9, S05 11, S06 16. Across all 80 two-key items, position combinations are 13 or 14 each. All original source metadata, examples, references and transfer prompts retained on revised questions. Author-stage structural validation only; activation is subject to recovery exact-SHA admission, and independent semantic and executable qualification remain open.

## R1.7B.4 — staged Multiple Choice 80 → 120
Forty existing IDs revised across six modules: SPR-S01-067, SPR-S01-068, SPR-S01-069, SPR-S01-070, SPR-S01-071, SPR-S01-072, SPR-S01-073, SPR-S01-074, SPR-S01-075, SPR-S01-076, SPR-S01-077, SPR-S01-078, SPR-S02-063, SPR-S02-064, SPR-S02-065, SPR-S02-066, SPR-S02-067, SPR-S02-068, SPR-S02-069, SPR-S03-061, SPR-S03-062, SPR-S03-063, SPR-S03-064, SPR-S03-065, SPR-S04-053, SPR-S04-054, SPR-S04-059, SPR-S05-061, SPR-S05-062, SPR-S05-063, SPR-S05-064, SPR-S05-065, SPR-S06-066, SPR-S06-067, SPR-S06-068, SPR-S06-069, SPR-S06-070, SPR-S06-071, SPR-S06-072, SPR-S06-073. Total 600, 480 single, 120 multiple. Internal module targets 32/20/16/12/16/24; each of six canonical two-key position combinations occurs exactly 20 times across 120 items. Original topic, module, reference, source metadata, examples, transfer prompts and difficulty labels retained; independent semantic review, transfer quality, objective routing review after content changes, and exact-SHA CI still required. Staged alongside provisional exam form generator; no exam readiness asserted.
