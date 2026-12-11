# CERT-DOJO-GAZ-MOTIVATION
## Professional Learning Motivation, Gamification & Certification Campaign

**Техническое задание / MOT-R0 · v1.0 · 2026-12-11**
Статус: PROPOSED / кандидат к согласованию; документ не свидетельствует о реализации или прохождении CI.
Рабочая ветка: `feat/certification-dojo-r0`. Платформа: Python 3.12+, SQLite, server-rendered HTML, progressive enhancement, существующий Docker Compose.
Треки: OCP Java SE 25 (первый), Spring Professional (адаптер с явно ограниченными возможностями).

## 1. Цель и границы

Создать добровольную систему ежедневной профессиональной тренировки: видимая динамика знаний, достижимые миссии, исправление ошибок, регулярность, перенос знаний и подготовка к выбранной дате сертификации. Вознаграждается подтверждённая учебная деятельность, а не количество кликов, время открытой страницы или механическое повторение ключей.

Критерии продукта: ученик видит следующее полезное действие и его причину; может начать короткую тренировку с одного экрана; видит прогресс отдельно по трекам; возвращается к сложным навыкам по расписанию; может отключить геймификацию и отдыхать без штрафов. XP — условная внутренняя единица активности/достижений, НЕ процент знания, вероятность сдачи, уровень должности или официальная квалификация.

Не входит: расширение основного банка (Java 1000, Spring 600 по README), изменение ключей/экзаменационного скоринга, раскрытие независимого резерва, публичные рейтинги, покупки, случайные призы, штрафы за отдых, облачные аккаунты, обязательный AI, исполнение произвольного кода. Независимый экзаменационный допуск регулируется [EXAM-ASSURANCE.md](EXAM-ASSURANCE.md), не этим документом.

## 2. Baseline и интеграция

Ссылки: [Simulator README](../simulator/README.md), [Adaptive](../simulator/ADAPTIVE.md), [Exam Assurance](EXAM-ASSURANCE.md), [Deployment](../deploy/cert-dojo/README.md).
- Java: существующие immutable finalized attempts, prompt/options/key revisions, exact-set scoring, confidence, error journal, adaptive /study, mastery (/mastery), retention, published paired practice, /zones, module/expert/balanced modes и 20 practice marathon forms. Мотивация потребляет эти данные; не заменяет расписание и не повышает mastery самостоятельно.
- Spring: собственный SQLite-файл, practice exact-set scoring и zones. В README отмечено отсутствие достаточного timestamp/confidence/transfer evidence в аналитике Spring. До подтверждённого адаптера доступны только доказуемые метрики; unsupported отображается как «Недоступно / Not available», не как 0 и не как успешное достижение. Не синтезировать время/уверенность для старой истории.
- Java и Spring: один доверенный персональный пользователь, отдельные хранилища, существующая изоляция профилей и режимов доступа сохраняется. Не объединять чужие профили. Aggregate dashboard — read-only объединение явно доступных проекций с разбивкой по трекам; не cross-database транзакция.
- Legacy docs могут отставать от кода; перед каждым ACT-инкрементом подтвердить фактические schema/routes/capabilities на pinned SHA. При расхождении — update contract и тесты, не дублировать функциональность.

## 3. Пользовательский опыт и UX

Главная точка входа — Motivation Dashboard (предлагаемый /motivation; существующий /dashboard получает компактную карточку). Прогресс: уникальное first-attempt coverage, first accuracy с числителем/знаменателем, due/retained/overdue, исправленные ошибки, XP, личные рекорды, campaign week, missions, active streak. «Освоено» не равно «правильно один раз»; явно показывать источник и недостаточность выборки. Не суммировать Java/Spring accuracy без раскрытия знаменателя.

Daily focus: 15/45–60/90–120 мин; 120 мин exam practice — отдельный режим. Это бюджет, не фактически измеренное время. CTA: «Продолжить активную тренировку», иначе «Начать следующую полезную тренировку». После занятия — результат, причины ошибок, полученные XP, следующий шаг; никаких подсказок, статусов правильности, тегов trap или наград во время экзамена.

EN/RU, existing theme tokens, desktop + mobile 390px, keyboard navigation, reduced motion, screen reader labels, no color-only indicators. Геймификация опциональна: hide/pause, без потери истории и доступа к учебному материалу. Отсутствие данных — явное состояние. Пользователь может настроить бюджет, дни отдыха и дату цели, не теряя прогресс.

## 4. Архитектурный контракт

Existing learning core -> normalized evidence adapter -> deterministic motivation policy -> transactional XP ledger + mission/achievement projections -> read-only UI. Все мотивационные правила версионируются (policy_version). Только server-side finalized immutable evidence; не доверять браузерным XP, confidence-derived score, client time или completion flags. Использовать существующие eligibility rules для due/transfer; состояние экзаменов read-only для мотивационного слоя.

Предлагаемые модули (имена уточняются после code inventory): simulator/motivation.py, motivation_policy.py, motivation_store.py, motivation_adapters.py, motivation_views.py. Существующие app/engine/bank — минимальные точки интеграции; no new mandatory dependency.

### 4.1 Доменная модель (логическая, не утверждение существующей схемы)

| Entity | Ключ / существенные поля | Инвариант |
|---|---|---|
| LearningCampaign | id, profile_scope, track, goal_date, start_date, daily_budget, rest_days, status, version | Не более одной ACTIVE кампании на scope+track; дата не означает готовность |
| MotivationPolicy | version, immutable rules, effective_from | Версионирование, изменения не переписывают историю |
| LearningEvidence | source_type, source_id, track, question_id, revision, event_kind, finalized_at_utc, confidence, qualification | Уникальный стабильный источник; eligibility фиксируется по authoritative evidence |
| KnowledgeXpLedger | entry_id, scope, track, source_key, reward_kind, points, policy_version, occurred_at_utc, local_day, reason, reversal_of | Append-only; уникальность (scope, track, source_key, reward_kind); политика не сбрасывает дедупликацию |
| DailyMission | id, day, scope, track, definition_version, target, achieved, status, evidence_refs | Определение/target фиксируются при создании; прогресс подтверждён данными |
| WeeklyGoal | id, ISO_week, target, status, evidence_refs | Не начислять повторно за пересчёт |
| TrainingDay | scope, local_day, activity_evidence, timezone, planned_rest | Derived from qualified unique evidence, not browser presence |
| AchievementDefinition/Grant | achievement_code, version, threshold, scope, track, evidence_refs, granted_at | One grant per stable milestone; no regrant on policy bump |
| BossChallenge | id, track, module, level_filter, blueprint_version, attempt_id, status | Existing engine; frozen snapshot, practice-only |
| PersonalRecord | comparable_mode_key, score, sample_size, source_attempt, achieved_at | Сравнивать только сопоставимые попытки |
| ErrorEpisode | track, item/revision, source_error_id, recovery_evidence, state | Повтор ошибки не создаёт бесконечный XP; историческая и текущая оценка различаются |

UTC для событий, IANA timezone для calendar date; default Asia/Almaty для персонального сценария, configurable. Local day хранится в момент event recognition; смена timezone действует перспективно, не переигрывает историю. Серверное время, ISO week Monday–Sunday. До поддержки времени Spring календарные миссии/серии не начислять по его старым данным.

### 4.2 Журнал начислений и отказоустойчивость

- Один transaction per ingestion: immutable source + ledger entries + derived completion markers, либо отдельная recoverable reconciliation из finalized attempts, если общий transaction невозможен. Выбрать и задокументировать в R1.
- UNIQUE constraint + insert-on-conflict no-op; retry/restart/reload/backfill не дублируют reward. Источник идентифицируется по track, scope, stable question ID и qualifying episode/chain step/attempt; display permutation и policy_version не образуют новый источник.
- Backfill по умолчанию не начисляет ретроспективные XP: baseline snapshot исторических знаний отдельно, new rewards после activation watermark. Явное opt-in изменение стратегии требует тестов и audit. Reconciliation восстанавливает пропущенные новые события.
- Content revision: существующий mastery invalidation respected; XP за первый ответ/retained milestone не повторять только из-за косметической/содержательной редакции ID. Старые исторические начисления сохраняются; текущая qualification badge может стать stale. Для genuinely new canonical ID — новый источник.
- Исправление ошибочного начисления только compensating entry с причиной и ссылкой, не UPDATE/DELETE; исправление не меняет exam score. Баланс = SUM(points), включая corrections. Не штрафовать за ошибку/пропуск; correction — техническая операция.
- Crash boundary test: before finalization, after finalization before ingestion, after ledger insert before response. Restart/retry must converge; stale submissions reject via existing fences. Single SQLite writer model; busy timeout/short transactions; migration additive, backup prior to migrate.

## 5. XP policy v1 (проектные значения, tunable)

| Reward | XP | Qualification / anti-farming |
|---|---:|---|
| First confident correct L1 / L2 / L3 / L4 / L5 | 5 / 10 / 20 / 35 / 50 | First finalized answered outcome on stable canonical ID, correct exact set, SURE where supported, valid current revision and difficulty; later retakes not first |
| Error recovered | 25 | First qualified recovery milestone per stable item, initial wrong/uncertain followed by two eligible spaced SURE-correct outcomes; not same-session memorization |
| Spaced recall | 30 | Actual mastery chain advancement per due step; once per stable ID + step, no new reward for reset cycle |
| Published transfer practice | 25 | First qualified confident pair result per stable pair; explicitly PRACTICE_TRANSFER, not independent transfer |
| Independently qualified novel transfer | 75 | Only future validated independent evidence; absent -> unavailable |
| Retained knowledge | 100 | First RETAINED milestone per stable item using existing mastery rule, not proof of full competence |
| Independent exam >=90% | 500 | Only admitted unseen source under Exam Assurance; practice-only forms NEVER eligible; feature disabled until independent source exists |

XP recognition for first correct may be lower than actual correct count because missing confidence is unknown. Spring can receive separately labeled first-correct practice XP only via an explicit versioned rule and audited adapter, without pretending SURE or retained. Difficulty metadata absent -> no level XP, show unsupported. Proposed policy: cap positive XP per track/day at 1000 (deterministic source order finalized_at + source_id, partial remaining cap allowed, audit zero/capped outcome so replay cannot award later); cap must not truncate learning, mastery or missions. No XP for opening explanations, self-reported time, blank/incorrect/guessed answer, early recall, reloading, repeating known forms or changing campaign. Mission completion and ranks give cosmetic recognition only (no double bonus XP in v1). No negative reinforcement. All values are internal design choices; adjust after pilot under a new policy version.

## 6. Functional requirements by increment

### MOT-R0 — specification and architecture contracts [P0]
This document, ADR-level decisions (read-only learning core, event identity, policy version, per-track capabilities, readiness isolation); inventory actual existing hooks, schema and routes; threat model and acceptance matrix. R0 author-done only after reviewable document committed; R0-RQ requires owner review and agreed decisions. No runtime code or CI acceptance implied.

### MOT-R1 — Knowledge XP Ledger [P0]
Implement evidence adapters, reward evaluator, SQLite additive migration, idempotent ingestion, balance and history projection. MVP Java only for confidence-based rewards; Spring unsupported until capability proven. Show balance and why each reward received; include capped/excluded reason without key leakage. AC: deterministic test vectors for all tiers, wrong/guess/blank/early retry, duplicate event, revision change, old DB migration, crash/restart, multi-device stale request, policy upgrade and cross-track collision; reconciliation exact sum; no exam score mutation.

### MOT-R2 — Daily Missions & Weekly Goals [P0]
Use existing /study queue, due recall and error modes. Persist daily mission snapshot (versioned target based on available pool and budget) and weekly goals. Types: new first attempts, due reviews, qualified recoveries, transfer practice, optional study reading (self-reported and non-XP). Targets adapt to eligible inventory and planned rest, never fabricate tasks. No eligible due cards -> NOT_APPLICABLE, denominator excludes it; no forced extra repetitions. Daily states PLANNED/ACTIVE/COMPLETED/PARTIAL/REST/NOT_APPLICABLE; weekly same without punitive expiry. AC: zero inventory, partially completed day, midnight, restart, same attempt cannot count twice for same goal, active attempt resume; no new scheduler or premature reviews.

### MOT-R3 — Training Streak & Activity Heatmap [P0]
Qualified day: at least one finalized learning session with >=5 distinct eligible answered items, OR completed smaller eligible due/transfer mission (where applicable). Planned rest neutral; missed day not shameful, no XP loss. Display current/longest streak, rolling 7/30 planned-day consistency and 12-week heatmap; planned rest distinct from inactivity; count actual evidence not idle duration. Current day not marked missed until closed. Prospective rest scheduling (no retroactive streak manipulation). AC: UTC/day boundary Asia/Almaty, timezone/DST, leap date, no evidence, recovery after break, planned rest, duplicates. Spring only with valid server timestamps.

### MOT-R4 — Certification Campaign [P0]
Create/pause/resume/complete/archive campaign (21/30/42/60 days or custom target date; configurable 15–180 min budget and weekly rest). Diagnostic -> Foundations -> Weak Areas -> Advanced -> Practice Exams -> Independent Assurance when admitted. Plan uses current inventory, due, weak modules and measured first accuracy; explicit budget estimates and backlog, no guarantee by date. Never schedule reserve as ordinary practice. Replan on backlog, missed days or changed goal; do not rewrite finalized history. AC: target passed, pause, resume, rest, changing date, scarce pool, active exam, track isolation, unsupported capabilities. No automatic paid exam booking.

### MOT-R5 — Career Rank & Achievements [P1]
Internal study ranks Explorer/Apprentice/Practitioner/Advanced/Expert/Mastery Candidate; avoid titles implying employment level or Oracle certification. Rank is versioned AND gate, XP plus coverage/retention/transfer where available; show unmet requirements and sample size. Initial target 12–20 meaningful achievements, extend to 40–60 only after pilot. Examples: seven qualified practice days, first 100 unique items, 20 validated recoveries, 50 retained, module coverage 100%, qualified published transfer. Earned historical award preserved but current evidence may be stale; distinguish current rank qualification. Official credential recorded only via separate user-confirmed fact, not unlocked by XP; verification status explicit. AC: threshold edges, idempotent grants, stale content, unsupported track, no direct readiness implication.

### MOT-R6 — Knowledge Galaxy Progression [P1]
Extend existing Galaxy and /zones: track -> module -> canonical skill/concept, not guessed synonym edges. Each node shows current coverage, first accuracy, sample size, retained and transfer when supported; due overlays separate. Reuse existing zones minimum evidence threshold; insufficient sample neutral. Node click -> relevant existing training route. EN/RU labels, accessible text/table alternative, reduced-motion, mobile. AC: unknown/empty/partial/full/overdue/revised nodes, no mastery inferred from coverage, graph and drilldown parity.

### MOT-R7 — Boss Battle Engine [P1]
Practice challenges using existing generator and frozen snapshots: Generics Guardian J05, Stream Overlord J06, Concurrency Titan J09, mixed Java challenge. Configurable 10/20/50 initially, no new timer rules; prefer previously unseen current practice revisions, use L4/L5 when enough items, explicit shortage rather than pad/relabel. Internal challenge pass >=80% and valid complete attempt; scores still practice-only. Show per-mode best and improvement after submission. No access to independent reserve, no hints or reward feedback during active timed exam. AC: eligibility shortage, mixed difficulty, deadline/restart, duplicate start, exact-set score, active attempt isolation, no answer leakage.

### MOT-R8 — Error Revenge & Personal Records [P1]
Reuse error journal and mastery chains. Track unresolved, recovering, recovered, regressed by current canonical revision; separate historical records. A recovery requires existing qualified spaced evidence (section 5); transfer is additional evidence, not automatic independent mastery. Compare records only within same track, mode, size, blueprint/content version and comparable exposure status; report first vs repeated separately; confidence calibration visible. Time metric label observed dwell time not active thinking; speed badges only if accuracy threshold met, no speed pressure. AC: regression, guessed correct, revised questions, old timestamps, unequal sample size, mixed modes, zero history, no duplicate credit.

### MOT-R9 — Smart Learning Coach [P2]
Deterministic local recommendations first: next due task, weak module, error pattern, budget-aware plan; explain why and source counts. Example: “J05: 6/12 first answers correct; 3 reviews due; start 10-item practice.” User may dismiss. Optional AI future integration opt-in, no sending exam reserve, raw credentials or private data, no automated certification predictions. No network dependency for MVP. AC: insufficient evidence, competing priorities, no tasks, opt-out, no leakage, deterministic replay.

### MOT-R10 — Desktop, Mobile & Docker Qualification [P0]
Exact-SHA unit/HTTP/browser qualification (desktop + 390px mobile) and actual unified Compose journey. Verify Python launch unchanged, login protection, backend not public, CSRF/Host protections, profile isolation, persistent volume, backup/restore for both track DBs, old DB migration, restart with active attempts, same shared instance on two devices; no cloud-sync claim. Responsive EN/RU, keyboard, no JS essential actions, reduced motion. Regression all existing Java/Spring simulator tests and relevant bank/CI contracts. Record actual runner, image/version, SHA, artifact hashes and results. If platform unsupported, explicit NOT TESTED (not PASS). P0 gate before release; test increments as developed rather than postpone all testing.

### MOT-RQ — Independent Acceptance [P0]
Independent reviewer verifies actual code + data model + release exact SHA, tests, replay/recovery, sample UX and readiness boundaries. Separate product and pedagogy sign-off; no self-approval. Pilot 14–28 days with voluntary daily use; report sample size, return rate, qualified sessions, due review completion, first-attempt accuracy and retained trends, XP integrity and subjective usefulness. Compare baseline descriptive only; no causal effectiveness claim without controlled study. Findings severity and remediation register; unresolved P0/P1 -> NO-GO. Full acceptance does not qualify official exam bank.

## 7. Roadmap and dependencies

| Increment | Target | Priority | Prerequisite |
|---|---|---|---|
| MOT-R0 | Specification, domain and contracts | P0 | Existing branch inventory |
| MOT-R1 | Knowledge XP Ledger | P0 | R0 agreement |
| MOT-R2 | Daily Missions & Weekly Goals | P0 | R1 |
| MOT-R3 | Training Streak & Activity Heatmap | P0 | R1–R2 |
| MOT-R4 | Certification Campaign | P0 | R2–R3 |
| MOT-R5 | Career Rank & Achievements | P1 | R1–R4 |
| MOT-R6 | Knowledge Galaxy Progression | P1 | R1, mastery/zone contracts |
| MOT-R7 | Boss Battle Engine | P1 | R1, existing generator |
| MOT-R8 | Error Revenge & Personal Records | P1 | R1, existing error/mastery contracts |
| MOT-R9 | Smart Learning Coach | P2 | R2–R4, R8 |
| MOT-R10 | Desktop, Mobile & Docker Qualification | P0 | All release-scope increments |
| MOT-RQ | Independent Acceptance | P0 | R10 exact-SHA + pilot/review |

Release A MVP: R0–R4 + corresponding R10 subset + scoped RQ. Release B: R5–R8 + full R10/RQ for B. R9 optional, separate release C. Preserve all user-requested increment IDs; do not block useful MVP on P2. Each increment has ACT -> RQ -> ACCEPTED or REMEDIATION, with evidence on exact candidate SHA. Author-done ≠ accepted. P0 exam content qualification remains parallel priority; no motivation release changes its status.

## 8. Cross-cutting acceptance tests (minimum)

| ID | Scenario | Expected |
|---|---|---|
| M-01 | Repeat finalized event 10 times / restart | Identical ledger/projections, single award |
| M-02 | Crash after finalized attempt before ingest | Reconcile once; immutable attempt |
| M-03 | Wrong/blank/guess/early recall | No unsupported reward; original score preserved |
| M-04 | Stable ID revision and policy version bump | No repeated first XP; stale mastery visible |
| M-05 | Daily cap / multiple equal timestamps | Deterministic cap, auditable decision |
| M-06 | Java and Spring same item/attempt numeric IDs | Namespaced, isolated, no collision |
| M-07 | Legacy Spring no timestamps/confidence | Explicit unavailable; no fabricated evidence |
| M-08 | Midnight, timezone change, planned rest | Correct calendar accounting; no retroactive mutation |
| M-09 | Active exam with mission/achievement pending | No key, hint, trap, feedback or timing change |
| M-10 | Study-bank score 100%, huge XP | Independent readiness unchanged |
| M-11 | Old DB + backup/restore + container restart | Data preserved; idempotent additive migration |
| M-12 | Two browser tabs / stale revisions | Existing revision fences, no duplicate award |
| M-13 | 390px, EN/RU, keyboard, no JS | Core journeys readable/usable, no color-only status |
| M-14 | No eligible tasks / rest / opt-out | No coercion, usable training, correct N/A |
| M-15 | Corrected ledger entry | Append-only correction; balance reconciles, scores unchanged |
| M-16 | Revision regression / changed challenge mode | Historical achievements separate; comparable records only |

Tests: unit deterministic policy/clock; integration SQLite migration/concurrency/reconciliation; HTTP CSRF/Host/access/active attempt; browser desktop/mobile; Compose backup and restore; existing regression suites. Suggested execution (verify actual script names on implementation SHA): python -m unittest discover -s simulator -p 'test_*.py' -v; python simulator/bank.py; existing Playwright and deploy qualification scripts. No invented test counts or GREEN statuses.

## 9. Metrics and definition of done

Product metrics: active practice days / planned days, unique current-revision first attempts, first correct / first answered, due completion / eligible due, recoveries / eligible errors, retained current / eligible inventory, published transfer first-pass / attempted pairs, weekly goal completion / applicable goals. All denominators and exposure status displayed. XP is secondary; do not optimize for session volume alone. Pilot success hypothesis: more consistent practice and review completion without degrading accuracy or introducing excessive workload; numerical targets to set after baseline, not fabricate now.

Release DoD: approved scope and schema migration; traceable requirements to tests; exact-SHA actual CI evidence; no P0/P1 defects; replay and backup restore demonstrated; accessible responsive bilingual UX; documentation and rollback procedure; independent sign-off with limitations. Rollback: disable motivation via feature flag; keep additive tables/history; restore backup only with explicit operator decision (avoid losing subsequent learning events).

## 10. Decisions requiring owner confirmation

D1: use same working branch and additive Python/SQLite design; no new service.
D2: default Asia/Almaty, configurable rest and optional gamification.
D3: approve provisional XP coefficients, 1000/day/track cap, no retroactive XP, no mission bonus double counting.
D4: MVP Java first, Spring capability-gated; no cross-track database writes.
D5: release A R0–R4 first, full exam assurance remains independent.
D6: no independent reserve or official credential unlock through XP; use practice-only label.
D7: proposed internal rank names and initial 12–20 awards, not official professional titles.
D8: pilot 14–28 days, no causal or pass-probability claim.

## 11. Next implementation package

**CERT-DOJO-GAZ-MOTIVATION-R0-RQ / R1A–D — Contract Acceptance, Evidence Adapter, Durable XP Ledger & Anti-Farming Qualification.**

R1A actual source/schema inventory and evidence contract; R1B migration + ledger + transaction/reconciliation; R1C reward policy + dashboard read model + feature flag; R1D test matrix + exact-SHA qualification. After acceptance, R2 missions and weekly goals. No implementation status asserted by this specification.
