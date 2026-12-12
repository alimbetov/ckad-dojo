# SIM-R4 — Intelligent Exam Generation and Personal Learning Analytics

Baseline d6ee5f692ca7c01434db97c32d4132f20dd2e455: actual simulator push/PR both success (48284801741, 48284810675); J11 push/PR both success (48284801509, 48284810725). Other Java qualification workflows were still in progress when inspected.

| Increment | Implementation | Evidence |
|---|---|---|
| R4.1 | Module selection, validated configuration and quotas | 94b40bd3c84a1e2d9a27668e73593d62e573bda1 |
| R4.2 | Expert current L4/L5 pool | same |
| R4.3 | Balanced proportional random sampling, fresh preference | same |
| R4.4 | Latest current-revision mistakes and uncertainty; no filler | same |
| R4.5 | Server-issued view stamp, observed accepted-save intervals, analytics | 5d562a9a48008a659aa201fddeb42c43f8f9870d |
| R4.6 | Separate real Chromium desktop/mobile CI job and screenshots | this commit, runtime pending |
| R4.7 | Exact-SHA consolidated admission | PENDING |

Fixed study bank 1000 IDs, 1170 qualification cases, unchanged canonical question content. Existing SQLite attempts preserved; new columns generation and observed_seconds migrate automatically. Existing fixed and adaptive sessions remain supported. Generated form IDs 26–29; 10/20/50 requests, mistake pool may yield fewer; duration 144 seconds per actual question. Generated configurations resume active matching attempts. No Oracle weighting claim; author-assessed L4/L5 levels. No independent mock reserve and no readiness promotion.

Timing is observed server-render-to-accepted-save time, not active thinking time. It may include idle and omit unsaved visits; missing samples are unknown. The application is local and not a proctored security boundary. Browser tests require Playwright only in qualification; no local browser execution is claimed. Runtime acceptance requires actual success on final SHA for both simulator and browser jobs; all existing Java CI also remains a separate gate.

## R4.7-RQ1 — observed browser environment regression

Candidate 22e839e826f426586c03691e9b92dc2971683ed6: PR workflow 48285626123, browser job 148239390385, pip installation succeeded but browser installation failed with `ERROR: Playwright does not support chromium on ubuntu26.04-x64`. Checkout was the PR merge ref da5321453b9226b6a82940360cdbc8efad8c656e. The browser journey was skipped, not a functional UI failure. Recovery pins only the browser runner to ubuntu-24.04 (compatible runner family for the pinned Playwright version), leaves Playwright 1.51.0 and test assertions unchanged, checks out the explicit PR head/push SHA in both simulator jobs and checks git rev-parse against the expected SHA. Manual workflow_dispatch is available for qualification. This intentionally qualifies the candidate tree, not PR merge compatibility; the other Java workflows are unchanged. Successor actual CI and screenshot artifact acceptance remain pending; do not infer browser pass from this environment fix.

## R4.7-RQ2 — actual Chromium execution and CSP-safe timer qualification

Candidate b4b207090276adb1328d6cc1541ea60818da77f3: both exact-head simulator jobs succeeded (push job 148241029670 and PR job 148241074344), each ran 38 tests, OK. Structural audit artifacts exist (16272873856, 16272824287). Push browser job 148241030194 successfully installed Chromium and reached the real exam page; failed in qualify_browser.py at the timer polling call with Page.wait_for_function EvalError because the application CSP disallows unsafe-eval. This is a test mechanism incompatibility, not evidence of a defective timer. Replace wait_for_function with Playwright locator not_to_have_text polling; keep the 5-second timeout and original assertion that the displayed time changes. Do not add unsafe-eval or bypass CSP. Other browser assertions and the runtime application are unchanged. Actual screenshot and browser pass on successor SHA remain required. No R5 implementation or independent reserve promotion.

## R4 final acceptance (2026-12-09)

Accepted candidate efc816e094c598aa95a05ef87093ccf39a27bae7: 13/13 push and 13/13 PR workflows succeeded, including J12 (48286327826, 48286335621), simulator jobs (148241895391, 148241923151; 38 tests each), Chromium jobs (148241895104, 148241923712), and browser artifact uploads (16274471011, 16274725870). Actual Chromium desktop/mobile journey PASS. Four screenshot files per archive; screenshot review accepted in preceding audit. This is historical evidence for that candidate, not an acceptance of successor R5 content. No independent reserve or exam readiness promotion.
