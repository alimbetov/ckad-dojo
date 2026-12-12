# Exam Simulator v1 — local Python Web UI

Python 3.12+ / SQLite / stdlib HTTP / server-rendered HTML and minimal JavaScript.
No pip dependencies, accounts, network APIs, Docker or database server.

From repository root:

```sh
python simulator/app.py
```

On Windows use `py -3.12 simulator/app.py` if necessary. Open http://127.0.0.1:8765.
Use --port 8766 to change port; --db PATH to choose storage. Default ~/.cert-dojo/attempts.sqlite3. Ctrl+C stops the server. Localhost only, not a production web service.

## Docker Compose — Java + Spring

Для защищённого персонального запуска в контейнерах (Windows, macOS, Linux, VPS) см. [инструкцию Docker Compose](../deploy/cert-dojo/README.md). Dashboard локального Python: http://127.0.0.1:8765/dashboard. Docker Dashboard: http://127.0.0.1:8080/dashboard. Базы Python и Docker раздельные; миграция не автоматическая.

## Modes
Five fixed, nonoverlapping practice forms sampled from the 1000 existing questions, 50 each, 120 minutes. Internal exact-set multi-select scoring. Navigation saves answers and review flags; Save before closing the tab. The server enforces deadlines across restart; unfinished sessions can be resumed. No answers or bilingual rationale rendered before submission. Results show module scores and full EN/RU review. Question snapshots and attempts persist in SQLite.

These forms are **not independent unseen mocks**. No paid-exam readiness approval is implemented or inferred. Scope reconciliation and independent review remain required. Later import a separately administered, qualified reserve of 250 unseen questions; keep it outside this public repository if secrecy matters.

## Architecture
bank.py imports canonical Markdown (including all three J01 partitions), validates IDs/keys/EN/RU and case coverage, and samples disjoint practice forms. engine.py persists attempt snapshots and exact-set scores. app.py renders the UI. HTML is escaped; loopback binding, Host allowlist, per-process CSRF and no-cache headers are used. The trusted local operator can access the underlying bank/database, so this is not a proctored or tamper-proof exam.

## Tests and audit
```sh
python simulator/bank.py
python -m unittest discover -s simulator -p 'test_*.py' -v
```
Audit checks structure only, not semantic correctness, distractor quality or linguistic independence. CI runs these tests. No runtime execution of candidate-submitted Java code.

## Adaptive learning
See [FA.08-R1](ADAPTIVE.md). Existing SQLite databases are migrated automatically. First-attempt accuracy and repeated practice are shown separately. All adaptive sessions are practice-only.

## Exam Simulator R2 — exam session experience

- Start any of the five 50-question practice forms; 120-minute server deadline, no pause.
- Choose the required number of answers and optionally record confidence (Sure / Unsure / Guess). Save or navigate; resume opens the most recently saved destination. Unsaved edits in a closed tab are not persisted.
- Review before submission: complete, partial, unanswered, flagged and confidence status. Partial multi-select does not count as complete. Return to any question while time remains. Explicit final confirmation is required; timeout finalizes automatically on next request.
- Results show reference thresholds 34/50 (68%), 45/50 (90%) and 48/50 (96%) for full practice forms, module accuracy, correct guesses, correct-but-unsure answers and EN/RU review. Adaptive attempts do not show these exam thresholds.
- Existing SQLite files migrate in place; old attempts have unknown confidence and position zero. No keys or explanations in active review pages. All results remain practice-only. Independent reserve and readiness admission are separate future work.

## Exam Simulator R3 — professional workspace

Responsive two-column workspace, horizontally scrollable code blocks with language labels and adjustable code size, sticky time/progress on desktop, accessible question navigation, optional browser fullscreen and Alt+Left/Right outside input controls. The UI uses no external dependencies. Fullscreen is optional and may exit on page navigation (server-rendered pages); it is not proctoring. JavaScript is progressive enhancement; all exam actions are ordinary POST/redirect/GET. Unsaved edits are not persisted; the browser can warn before leaving. At timeout only saved answers count.

Review filters: all, incomplete, unanswered, partial, complete, flagged, unsure/guess. Review jumps persist the target position without modifying answers. A revision field fences stale form submissions: a superseded page receives HTTP 409 and cannot overwrite newer answers or finalize an outdated snapshot. Existing SQLite files migrate automatically. The server clock and deadline remain authoritative. No correctness indicators or rationales on active pages. Results remain study-bank practice only.

## SIM-R3b — full-bank exam marathon and revision-aware coverage

All 1,000 canonical questions can now be taken in 20 deterministic, mutually disjoint, module-stratified forms of 50 questions (120 minutes each). Each form contains floor/ceil(module inventory / 20) questions per module; the union is exactly the canonical bank. IDs remain in the same form after content-only edits. Legacy forms 1–5 remain unchanged and can overlap the marathon. Marathon forms use stored form IDs 6–25. They are study-bank practice, not independent mocks. Start resumes an existing unfinished fixed form instead of creating a second timer; after submission/expiration explicit retake creates a new attempt. Attempts preserve the original snapshot. Old-content attempts are labeled accordingly.

Coverage counts unique current question revisions across all modes: assigned (including active sessions), finalized, answered (any selection in a finalized attempt), correct at least once, correct and self-reported sure at least once. Partial selections count as answered, but not correct. Unanswered finalized items do not count as answered. Changed prompt/options/key invalidate previous coverage for that item. Correct once is not mastery or exam readiness.

## SIM-R3c — audit corrections and qualification

For newly ingested attempts, explicit Guess/Unsure answers schedule review even when correct; the exact-set exam score is unchanged, and correct uncertainty does not increment the mistake counter. An uncertain answer resets the review cycle. Earlier already-ingested learning events are not replayed. Accuracy and adaptive ranking use current question revisions, while the error journal retains historical records. Full journey HTTP tests cover all 50 questions, review filters, stale form conflicts, restart/resume, confirmation, exact-set scoring, post-submit immutability and timeout. These tests do not execute browser JavaScript.

## SIM-R4.1–4.4 — intelligent exam generation

Module Exam (choose one or more modules), Expert Exam (current L4/L5 pool, not a hardcoded count), Random Balanced Exam and Mistakes & Guesses Exam are available on the home page. Choose 10/20/50 questions. Generated forms use 144 seconds/question (50 = 120 minutes); targeted modes do not show Oracle reference thresholds. Balanced mixed 50-question forms show practice-only reference thresholds. Module/expert/balanced use largest-remainder proportional module quotas with randomized ties and prefer current question revisions never assigned before within each quota. Mistakes mode uses latest finalized wrong/unsure/guess outcomes for current revisions, prioritizes wrong over uncertain-correct and older outcomes, and may contain fewer questions than requested rather than padding. Empty/invalid pools are rejected. A repeat start with the same mode, size and module configuration resumes a live attempt. Existing forms and snapshots remain intact; generated configurations are stored in SQLite. No answer-key or independent readiness claim.

## SIM-R4.5 — observed question time

A server-issued signed view stamp binds attempt, question index, revision and timestamp. Each accepted save records the interval from that render to the save, with revision fencing against replay and a cap at the elapsed attempt budget. Multiple accepted visits accumulate. Existing attempts and missing stamps have unknown timing, not zero. Results show per-question time, measured sample count, total and mean; learning analytics shows means by module for current finalized question revisions. This includes idle time, excludes unsaved views and review-screen time, and is not active thinking time. No client clock is trusted; this local practice app is not tamper-proof or proctored.

## SIM-R4.6 — browser qualification

A separate Playwright Chromium CI job runs the real local HTTP app against the canonical bank, checks the desktop and 390px mobile viewport, timer movement, 50-question navigator, multi-select client limit, persisted flags/selection and code size, filtered review, final submission, observed timing, bilingual answer review and generated Expert Exam. Screenshots are uploaded as CI evidence. This qualification is separate from the dependency-free unittest suite. To run locally: `python -m pip install playwright==1.51.0`, `python -m playwright install chromium`, `python simulator/qualify_browser.py`. Playwright is a test-only dependency; ordinary use requires only Python 3.12+.

R4.7-RQ1: the browser CI runner is explicitly Ubuntu 24.04 rather than floating ubuntu-latest, following an observed Ubuntu 26.04/Playwright 1.51.0 installation incompatibility. Both simulator CI jobs assert exact candidate checkout (PR head or push SHA). This does not change runtime dependencies or guarantee a passing browser journey.

## SIM-R5.1–5.3 — mastery evidence and confidence

Open /mastery from the home page or Learning analytics. The read-only dashboard derives evidence from finalized, immutable attempt snapshots of the current prompt/options/key revision, without changing SQLite schema, exam scores, historical attempts or the adaptive scheduler. Question and module/topic inventory includes unseen items. Per-question filters and pagination are available.

Operational recall states: UNSEEN (no finalized attempt), ATTEMPTED (only blank attempts, a first confident success, or a correct answer without confidence), LEARNING (wrong/uncertain outcome), UNDERSTOOD (at least two qualified confident correct attempts), RETAINED (five qualified confident correct attempts). The first success starts a chain; subsequent successes require attempt start strictly after the previous outcome and at least 1, 3, 7 and 14 days after the respective qualifying completion. Early successes do not advance or refresh due times. Wrong or uncertain outcomes reset the chain; unanswered after prior answered evidence resets it too. Missing confidence never advances a chain. RETAINED has a 30-day refresh due date; overdue is explicit, not a new state. These are conservative internal study proxies, not actual proof of comprehension. TRANSFERRED and MASTERED remain unearned until separately qualified learning transfer. The existing adaptive review schedule is distinct and does not yet select all mastery-due questions.

Calibration reports SURE/UNSURE/GUESS/UNSET accuracy by answered samples, confident wrong and uncertain correct counts, and confidence coverage, with first finalized attempt per current question separated from all attempts. Unanswered samples are reported separately. No numeric probability interpretation or official readiness claim.

## SIM-R5.4–5.5 — reference graph and paired practice pilot

Open /knowledge. The index groups all canonical questions by exact module/topic/reference metadata, exposes unmapped items, and reports current mastery evidence. Shared citations are not inferred semantic equivalence or prerequisite edges. Nine explicit concepts across J05/J06/J08/J09/J10 link canonical source questions to existing executable changed fixtures in tracks/ocp-java25/transfer-pairs.json. The manifest pins source prompt/options/key and exact source/variant fixtures; a changed binding fails closed. The pilot is published study material: no independent transfer or mastery promotion. A source needs a finalized answered attempt before paired practice. Each variant is a separate single-question 144-second practice attempt with English prompt, options, and post-submission EN/RU rationale. Form 30 uses existing persistence, revision/deadline protection and exact-set scoring. Paired results never enter canonical adaptive learning or coverage. First confident pair requires a prior correct SURE source outcome and correct SURE on the first pair attempt; repeats do not replace first evidence. Existing canonical questions and Java cases are unchanged. Independent novel task admission remains open.

## SIM-R5.6–5.7 — daily plan and observed retention

Open /study or use Adaptive 10/20 on the home page. Both use the same canonical queue. A matching active generated study session (form 31) resumes with its original snapshot and 180 seconds per actual question; fewer than requested are allowed, never padded with premature reviews. No schema change. Active current question revisions are excluded from new recommendations. P0 confident wrong, P1 due spaced recall or general confidence/ordinary review, P2 advanced incorrect/unanswered, P3 uncertain correct, P4 unseen questions ranked by smoothed module first-attempt accuracy. Priorities apply to eligible items; a wrong/uncertain/missing-confidence outcome requires at least a one-day cooldown. The earlier of legacy and mastery due dates can trigger review, subject to that cooldown. Only the mastery engine can advance its spaced chain. P5 is a separate optional lane of up to two published pairs; active pairs resume, incorrect/uncertain pairs wait one day, confident correct latest pairs stop being recommended. Preview is recomputed from current history at start; no claim of a persisted calendar quota. The planned size is a per-session limit, not a daily maximum. 

Retention analytics distinguish current vs overdue RETAINED, regressions from a chain with at least two successes, due now/next 24h/following six days, and the first eligible outcome of each 1/3/7/14/30-day review opportunity (correct, explicit SURE correct, blank). No early or overlapping outcomes count; unanswered is counted as unsuccessful, missing confidence cannot establish confirmed recall. The intervals label the scheduled gap, not exact measured elapsed time. No estimated forgetting probability or independent readiness claim.

## SIM-R5 display maintenance — compact Java readability

Compact single-line Java fences are rendered with conservative presentation-only spacing and indentation, with an Original source checkbox to switch back. The original prompt, key, question revision, stored snapshots and executable qualification cases are unchanged. Existing multiline code, comments, Unicode escapes, text blocks and unsupported tokens retain original formatting. This is a lexical readability aid, not a Java parser; use Original source for syntax-sensitive tasks. No new dependency or schema change.

## SIM-UI-R1 — shared code presentation and full inventory audit

All explicitly fenced blocks in questions and bilingual post-submit explanations use one escaped renderer with line numbers. Java/JShell, SQL, XML and shell receive local lexical coloring (no semantic hints, network or extra dependency). Java formatting now covers eligible multiline fragments as well as compact snippets, with exact original view whenever changed; sensitive line references, comments, text blocks, Unicode escapes and unsupported forms retain layout. Non-Java layout and unmarked prose/option text remain exact. Explicit inline backtick snippets render as inline code. The standalone `python simulator/audit_code.py` enumerates every canonical prompt and EN/RU explanation and nine paired variants, validates rendered code text and lexical equality on formatted blocks, counts options, and reports preserved layouts and unmatched fence markers. CI uploads the report. This is not proof of JLS semantic equivalence or manual review of all screens; Java executable fixtures remain unchanged. Actual successor evidence pending.

## SIM-UI-R2 — Learning Mode offline bilingual pilot

Full bank marathon, Module Exam, Mistakes & Guesses, adaptive and paired practice support EN / RU / EN + RU with browser-local preference. Legacy practice forms, Expert and Random Balanced remain English-only. The sidecars cover all 1,000 canonical questions, 4,111 options and nine published paired exercises (36 more options) in Russian draft translations. Literal output, code and API names are intentionally retained. Source snapshots and fenced code are checked by the full localization audit. Missing or stale translations fall back explicitly to English; code appears once in bilingual view and is identical to canonical fenced source. Exact source prompt/options binding, no translated answers key, no DB schema change, no effect on attempt deadline, position or choices. Translation accuracy requires independent review. Core navigation and dashboard labels are localized; some explanatory paragraphs, dynamic metrics, technical states and accessibility labels remain English. No network or extra dependency. Actual successor CI pending.

### Learning Mode UI localization

EN uses English chrome; RU and EN + RU use Russian core question and review controls. The browser updates only explicitly selected chrome text nodes, never question/code/choice nodes; no request or timer restart on switch. Home, results and dashboards also expose the language selector and translate core headings/actions. Both explanation languages remain visible after submission. Some explanatory paragraphs, dynamic metrics and accessibility/status strings remain English. Existing English-only practice/expert/balanced forms are unchanged.

Run `python simulator/audit_localization.py` for complete source binding and rendering inventory (1000+9 items, 4147 options). CI uploads simulator-localization-audit.json. Structural qualification does not constitute independent semantic review; all translations are DRAFT_TRANSLATION. No canonical prompt, key or executable fixture changes.

## Personal web deployment

See [deploy/ocp/README.md](../deploy/ocp/README.md) for isolated Docker Compose, password-protected Nginx, loopback/SSH or optional host HTTPS and consistent SQLite backup. Local startup remains unchanged. This is single-user deployment only; no public backend port or per-user accounts. Actual deployment qualification pending.

## UI-NAV-R1 — certification catalog and personal Spring workspace

Normal local launch (`python simulator/app.py`) now shows top-level navigation for OCP Java 25, Spring Professional and the certification catalog. Java stays at `/`; Spring practice at `/spring`, cards at `/spring/library`, labs at `/spring/library/assets/labs`. Existing Java progress remains in the selected `--db` file. Personal Spring uses a separate sibling file named `<db-stem>-spring.sqlite3` (default `~/.cert-dojo/attempts-spring.sqlite3`), opened lazily. No migration or profile selection required. Spring remains draft practice, not an independently qualified mock. CKAD and Oracle SQL/PLSQL are catalog entries for starter materials, not interactive exam banks. Save answers before switching; existing Java timers continue running. Trusted Academy profiles remain opt-in with isolated stores; private reverse-proxy mode remains OCP-only and does not enable personal Spring or Academy. Local-only deployment, no authentication.

## UI answer review colors

After final submission or Java timeout only, correct options are green and incorrect options red. Explicit bilingual text distinguishes selected correct, missed correct, selected wrong and unselected wrong. Color is a presentation layer over stored canonical answer keys, including shuffled Java options, multi-select and historical snapshots; no scoring or schema change. Active exams and pre-submit review never render these status attributes or answer labels. Spring uses the same presentation on completed attempts. No new dependencies.

## UI comfort pass

The Java home page now starts with active attempts and short adaptive sessions, followed by direct section links. Exam mode forms are arranged in a responsive grid. Completed Java and Spring sessions have counts and filters for errors, unanswered and correct responses, plus expand/collapse for the visible questions. Filters run locally in the browser without altering results; all answers remain available without JavaScript. Java result screens also expose the existing code font size control. Spring starts with 10/20/50/all questions and optional module selection, preferring unseen IDs; one existing active session is resumed as before. Spring still saves answers only on final submission, clearly stated in the UI. No database migration or scoring changes.

## Personal knowledge zones

Java /zones (module query) and Spring /spring/zones (module path) are read-only learning heatmaps, also shown on each home page. Current-revision unique question evidence only, finalized attempts only; accuracy is latest finalized outcome per question (blanks wrong), first score separate; coverage is unique answered / inventory. Color requires min(group size, max(3, ceil(20% of group size))) distinct answered questions. Accuracy color and purple coverage band are independent; evidence labels distinguish no inventory, no data, insufficient sample, small sample (<10 answered), preliminary coverage (<80%) and broad coverage. A green accuracy zone with limited evidence is not mastery. All nonempty groups can color when fully answered. Java retention counts fresh RETAINED states from the existing spaced evidence engine; Transfer counts published variant first outcomes separately, not unseen evidence. Module/topic/level cells show sample denominators; training buttons use existing practice routes and preserve active attempts. Daily Java trend is cumulative first score and unique answered coverage by UTC day (last 30 observed days); Spring has no timestamp/confidence/transfer evidence and explicitly omits these metrics. No scoring changes or database migration.

## Spring Multiple Choice R1.7A
Spring supports radio single-choice and checkbox multiple-choice questions with exact-set scoring (no partial credit); multi questions can be skipped and score zero. Bilingual instruction indicates the number of expected choices. Legacy integer answers are still readable, new multi answers are sorted arrays in the same JSON column; no schema migration. Completed attempts grade their immutable snapshots, and zones use the same exact-set evaluator. Three pilot questions remain DRAFT; this is not a timed or scaled official exam simulation.

## Motivation interface (R11 candidate)

Personal Java: `python simulator/app.py --motivation` (or `CERT_DOJO_MOTIVATION=1`). Home, dashboard, study and motivation show the evidence-based command center. Home/dashboard preview uncommitted missions without freezing them. Finalized Java results show ledger XP attributed to that attempt and present-day progress. Active attempts and Spring/Academy remain outside motivation feedback. The flag remains off by default; no historical XP is fabricated. Opening study or motivation, or starting adaptive training, freezes eligible mission targets under the existing policy; passive home/dashboard and result views do not.
