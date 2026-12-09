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
