# OCP25 bank index

| Module | Topic | Target | Authored | Runtime verified |
|---|---|---:|---:|---:|
| [J01](modules/J01/README.md) | Primitives, wrappers, operators, variables, strings, text blocks | 80 | 80 | 80 |
| [J02](modules/J02/README.md) | Control flow, switch, patterns | 80 | 80 | 80 |
| [J03](modules/J03/README.md) | Classes, constructors, initialization, records, enums | 90 | 90 | 90 |
| [J04](modules/J04/README.md) | Inheritance, interfaces, sealed classes, polymorphism | 90 | 90 | 90 |
| [J05](modules/J05/README.md) | Arrays, generics, collections, comparators | 100 | 100 | 100 |
| [J06](modules/J06/README.md) | Lambda, streams, collectors, Optional, Gatherers | 110 | 110 | 110 |
| [J07](modules/J07/README.md) | Exceptions and resources | 70 | 70 | 70 |
| [J08](modules/J08/README.md) | Date/time, localization, formatting | 70 | 70 | 70 |
| [J09](modules/J09/README.md) | Concurrency and virtual threads | 90 | 90 | 90 |
| [J10](modules/J10/README.md) | I/O and NIO.2 | 70 | 70 | 70 |
| [J11](modules/J11/README.md) | Modules, services, packaging, JDBC API | 70 | 70 | 70 |
| [J12](modules/J12/README.md) | Java 21–25 delta and mixed questions | 80 | 80 | 0 |
| Total | | 1000 | 1000 | 920 |

Exam 1Z0-831: [Dev.java overview](https://dev.java/learn/java-cert-overview/) confirms 50 questions / 120 minutes / 68%. Exact official objective-by-objective reconciliation remains pending. Previous 10 short diagnostic prompts are legacy warm-up, not part of the 1000 canonical bank items.

Separate mock reserve target: 250, authored 0. J01: 30 baseline + 12 advanced/combined + 38 exam-style; difficulty classification of baseline pending. J01 authored target reached; historical exact-SHA JDK25 CI GREEN; independent review pending. All targets provisional pending official objectives.

J01 qualification manifest covers 80 question IDs / 106 executable cases; historical JDK25 workflow GREEN on 41fa0632c0624088b6d1606d2ccf5ed03c5d90cc; current-head regression pending. Spec-only assertions require review independently of runtime.

J02: 80 authored questions, 91 executable cases; historical successor CI GREEN; independent review pending.

J01 historical evidence: [run 48245004135](https://github.com/alimbetov/ckad-dojo/actions/runs/48245004135), [run 48244995493](https://github.com/alimbetov/ckad-dojo/actions/runs/48244995493), both GREEN. J02 historical 79/80 on d166973; corrected Q027; successor GREEN.

J02 structure: 80 unique headings, 80 answer keys, 80 EN/RU explanation pairs, 8 multiple-answer items, 91 executable scenarios. Structural validation also enforced by successor CI.

Historical exact-SHA f26fb87 acceptance: [J01](https://github.com/alimbetov/ckad-dojo/actions/runs/48246043227) and [J02](https://github.com/alimbetov/ckad-dojo/actions/runs/48246043244) GREEN. J03: historical 90-case JDK25 CI GREEN; expanded successor pending.

J04: historical 90-case JDK25 CI GREEN; expanded successor pending. J03–J04 authored target reached; JDK25 qualification and independent review pending.

Historical exact-SHA base evidence: J03 [48246737718](https://github.com/alimbetov/ckad-dojo/actions/runs/48246737718) and J04 [48246737871](https://github.com/alimbetov/ckad-dojo/actions/runs/48246737871) GREEN on d3ce7538060e7d456e8277267094465cf86c15c7. Runtime verified column refers to base-question evidence on historical SHA, not new multi-select variants or current-head admission. Current J03/J04 manifests: 101/93 cases, 8 multi-select each; expanded successor pending.

Exact-SHA e1b227bc5165dc4103cdffb8402a8e366efc29d3: all eight J01–J04 runs GREEN; 391 executable cases across 340 question IDs. [J01](https://github.com/alimbetov/ckad-dojo/actions/runs/48246999851), [J02](https://github.com/alimbetov/ckad-dojo/actions/runs/48246999782), [J03](https://github.com/alimbetov/ckad-dojo/actions/runs/48246999870), [J04](https://github.com/alimbetov/ckad-dojo/actions/runs/48246999929). Independent review remains pending. J05 authored 100/100; initial exact-SHA CI GREEN.

J06 authored 110/110; initial CI 108/110, two target-typing errors corrected. Gatherers objective scope provisional; distinguish JDK observations from API guarantees.

J05 historical base acceptance: [48247697893](https://github.com/alimbetov/ckad-dojo/actions/runs/48247697893), [48247689061](https://github.com/alimbetov/ckad-dojo/actions/runs/48247689061), both GREEN on 1820ca08687a1da9a788117d622bd23934fab371. J05/J06 expanded 10 multi-select each, manifests 107/122 cases. Expanded CI pending. Independent review not implied by execution.

J06 historical [48247999556](https://github.com/alimbetov/ckad-dojo/actions/runs/48247999556): 108/110 on c5c0416; Q082/Q083 corrected with explicit typed-result variants. Current J06 122 cases; successor pending.

J07 authored 70/70; CI pending.

J08 authored 70/70; CI pending.

J09 authored 90/90; historical base CI GREEN. Concurrency probes do not prove absence of races.

Historical exact-SHA acceptance 3d6b56316d867fc548453d03ca56278036773d4c: all 12 J01–J06 CI runs GREEN, 620 cases, 550 questions. [J05](https://github.com/alimbetov/ckad-dojo/actions/runs/48248281395), [J06](https://github.com/alimbetov/ckad-dojo/actions/runs/48248281394). J07 base [GREEN](https://github.com/alimbetov/ckad-dojo/actions/runs/48248666575), J08 base [GREEN](https://github.com/alimbetov/ckad-dojo/actions/runs/48248854429). J09 historical base acceptance confirmed. Expanded J07/J08/J09 cases: {"J07":{"questions":70,"multi":8,"cases":74},"J08":{"questions":70,"multi":8,"cases":74},"J09":{"questions":90,"multi":12,"cases":97}}. All new multi-select/variant checks require successor CI; independent review remains pending.

## Consolidated historical evidence — J01–J09
Exact SHA `ed3314342970846b110ef9da3317158d51633998`: all 18 workflow runs completed successfully; 780 question IDs / 850 executable cases. [J07](https://github.com/alimbetov/ckad-dojo/actions/runs/48249097863), [J08](https://github.com/alimbetov/ckad-dojo/actions/runs/48249097975), [J09](https://github.com/alimbetov/ckad-dojo/actions/runs/48249097783). Runtime-verified counts refer to historical base evidence only. Expanded revision `cc8d092ad933c0731665fd30c3e14fe623fee2ea`: 865 scenarios, including 15 additional J07–J09 scenarios and 28 multi-select questions; successor CI is pending at registration. Independent specification review, objective mapping and unseen mock qualification remain open.

J10 authored 70/70; isolated working directory per scenario; CI pending.

J11 authored 70/70; real multi-file compilation, launches and tool probes; JDBC API only. CI pending.

J12 authored 80/80. Canonical authored target 1000/1000 reached; J10–J12 runtime qualification and independent methodical review pending. Mock reserve remains 0/250.

## Consolidated evidence — final bank
J07–J09 expanded exact SHA `386484deabc46b8e205a0a414f4b3f9ebfcf9406`: all 18 GREEN; 865 cases. J10 base [GREEN](https://github.com/alimbetov/ckad-dojo/actions/runs/48249912957) at f0922ed; J11 base [GREEN](https://github.com/alimbetov/ckad-dojo/actions/runs/48250146177) at 7891689. 920 historical runtime-verified IDs; 1000 authored. J12 base CI pending. J10–J12 exam hardening: 24 multi-select items, neutral conditional compile/launch display. All successor checks and independent reviews pending. Mock reserve remains 0/250.

## Editorial quality progress (not runtime acceptance)
760/1000 author-reviewed across J03–J11; 1520 explanations, 808 retained scenarios. See [QUALITY-R3.1](../../docs/QUALITY-R3.1-REGISTER.md). Core inventory fixed at 1000, separate reserve 0/250; [approved policy](../../docs/OCP25-FIXED-INVENTORY-POLICY.md). Current SHA CI, independent review, official objective mapping and R4 remain open.

## R4 completed author-review scope
1000/1000 author-reviewed in 12 module registers, 2000 EN/RU sections revised or augmented, 329 distractors replaced, 1085 retained manifest entries. See [QUALITY-R4 register](../../docs/QUALITY-R4-REGISTER.md). Independent acceptance 0/1000, detailed official scope and exact-SHA CI pending, reserve 0/250, readiness NO-GO.

## R5.4 candidate

Prior exact SHA `335dfcef94c82b7db56a863f88547580d92a5264`: 13 push and 13 pull-request workflow runs reported success (all J01–J12 and simulator). Historical evidence only; R5.4 successor checks require separate acceptance. The earlier runtime column is a historical snapshot. See [R5.4 register](../../docs/QUALITY-R5.4-REGISTER.md). Mock reserve remains 0/250; readiness NO-GO.

## R5.5 candidate

R5.4 exact SHA `e04141792ecc0918997fd5b96df1d34922f7c16c`: 26/26 workflow runs succeeded. R5.5 replaces 60 L2 items in J03/J04/J11/J12 without changing inventory. On content snapshot `1e9aba30c81f3432a9b99cf8395e776650988c3f`, 1000 distinct question IDs and 1170 manifest entries were recounted across all twelve modules. Editorial distribution: L1=30, L2=262, L3=436, L4=243, L5=29. See [R5.5 register](../../docs/QUALITY-R5.5-REGISTER.md). Successor CI pending; independent review and official scope reconciliation open; mock reserve 0/250.
