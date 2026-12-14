# CERT-DOJO-GAZ-REPOSITORY-CONSOLIDATION-R1

## Migration baseline

- Previous main: `21f2945b138d1f659375bb2648cf4e9bab245d4f`.
- Qualified R12: `6aceaf41dc573401ae2b6fbf01919dac25bf386d`; 21 push + 19 pull request workflows successful.
- Previous development ref: `feat/certification-dojo-r0`, ahead 335, behind 0 relative to previous main.
- Historical staging heads: `0a588de128623c54824597dbf5e41f44933f9cce` (spring-r2-1-objective-routing) and `c6b3c72616cb0eb79234e4f1dae234612f7f7005` (spring-r1-7b-3-mc80). Both are ancestors of qualified R12.

## Governance

Main is the only intended permanent development branch. Keep history intact (fast-forward, no force). All 22 workflow definitions target main on push; existing path filters, jobs, matrix, permissions, tests and PR policies are retained. Manual GHCR publish checks now target refs/heads/main. Source code, study bank and database are unchanged by this migration.

Before branch cleanup, require actual main Exact-SHA qualification (all applicable required workflows) and verify all former branch tips are ancestors of main. Preserve qualified R12 as tag `v1.0.0-r12` (creation requires authorized GitHub UI or CLI if connector does not support tag operations). Do not claim a tag exists until verified. Close PR #1 only after verifying integrated history. Delete only verified merged branches. Protect main against force pushes/deletion; require appropriate green checks for future admissions and use temporary PR branches when necessary. No branch protection or deletion is implied by this document.

Stable source archive: https://github.com/alimbetov/ckad-dojo/archive/6aceaf41dc573401ae2b6fbf01919dac25bf386d.zip
Current main archive: https://github.com/alimbetov/ckad-dojo/archive/refs/heads/main.zip

For local updating: save uncommitted work and back up SQLite, then `git fetch origin --prune`, `git switch main`, `git pull --ff-only origin main`. Do not delete user data or Docker volumes. Main HEAD is not automatically a qualified release; inspect its actual workflow evidence.
