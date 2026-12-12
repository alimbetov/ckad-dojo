# FA.02–FA.06 — Content quality register

Sources: [Oracle Dev.java certification overview](https://dev.java/learn/java-cert-overview/), [Oracle exam page](https://education.oracle.com/java-se-25-developer-professional/pexam_1Z0-831), [JLS 25](https://docs.oracle.com/javase/specs/jls/se25/html/index.html), [Java SE 25 API](https://docs.oracle.com/en/java/javase/25/docs/api/index.html). Dev.java confirms 10 broad domains and format; no official weights asserted. Detailed MyLearn objective wording is not independently captured. Candidate gaps below are audit hypotheses, not confirmed omissions from the exam.

| Domain | Bank | Audit priorities |
|---|---|---|
| Numeric, boolean, text, date/time | J01/J08 | casts, floating-point, calendar arithmetic |
| Flow control | J02 | dominance, exhaustiveness, scope |
| OOP | J03/J04/J12 | nested classes, object lifecycle, initialization |
| Exceptions | J07 | precise rethrow, suppression |
| Arrays/collections | J05 | generic inference, view contracts |
| Streams/lambdas | J06 | collector contracts, side-effect guarantees |
| Packaging/deployment | J11/J12 | migration, unnamed/automatic modules, source launch |
| Concurrency | J09 | JMM, atomicity, virtual threads |
| I/O | J10 | serialization, console I/O, provider-sensitive behavior |
| Localization | J08 | MessageFormat, bundle candidate/fallback fixtures |

## Audit gates
FA.02 broad mapping established; objective-level reconciliation open. FA.03/05 structural import and key checks are automated; independent semantic review 0/1000 and bilingual review 0/2000. FA.04 report missing difficulty/inline references and short explanations as heuristic flags only. Review each distractor for plausibility, no ambiguous answer, version assumptions, English/Russian equivalence and JLS/API anchor. FA.06 replace low-value items after official scope verification; retain stable ID with revision fingerprint and successor CI. JDBC/Gatherers/ScopedValue scope remains provisional until verified against detailed objectives. No additional count target until gaps are assessed.

FA.07 independent bank 0/250; FA.09 NO-GO. Historical and current CI status must be separately recorded.

## Targeted lexical gap screening (not a semantic audit)
Source bank at 8f3c4fbdca6a74160d27cab8282eef6bfc43b6ac; question-text case-insensitive search by module, not proof of absence in other modules or of official scope.

| Module | Search evidence | Recovery candidate |
|---|---|---|
| J03 (90) | No matches for nested, inner, anonymous, garbage collection | Explicit nested/inner/anonymous class and object eligibility cases |
| J08 (70) | No MessageFormat, getBundle, Locale.setDefault, ResourceBundle.Control matches | Message formatting, bundle candidate selection, default locale categories |
| J10 (70) | No ObjectOutputStream, ObjectInputStream, Serializable, transient, Console, System.console matches | Serialization/deserialization and console contract |
| J11 (70) | Automatic, unnamed and classpath references exist; no migration or --add-reads or source-file keyword | Migration and mixed module/classpath fixtures |

MyLearn detail extraction remains blocked (page has no readable objective text); official overview verifies only broad domains. No questions replaced in this pass; no independent reviews claimed. Next: inspect complete official objectives and select replacements with executable cases and EN/RU explanations, preserving question inventory and revision isolation.

## QUALITY-R2 editorial progress
See [QUALITY-R2 register](QUALITY-R2-REGISTER.md): 370/1000 author-reviewed, 740 revised explanations, 385 retained executable cases; independent review remains 0/1000 and final successor CI remains open. Core count unchanged. Expansion is a proposal only.

## QUALITY-R3 partial progress
See [QUALITY-R3 register](QUALITY-R3-REGISTER.md): 580/1000 author-reviewed, 1160 rewritten explanations, 614 preserved executable cases. J03/J04 still open. Independent review and final successor acceptance pending.

## QUALITY-R3.1 completed editorial scope
See [QUALITY-R3.1 register](QUALITY-R3.1-REGISTER.md): 760/1000 author-reviewed, 1520 EN/RU explanations rewritten, 304 changed distractors, 808 retained scenarios. R4 J01/J02/J12 remains open. Independent acceptance and final exact-SHA CI pending. [Approved fixed-inventory policy](OCP25-FIXED-INVENTORY-POLICY.md) supersedes the earlier expansion proposal; exactly 1000 + 250 independent mock questions.

## QUALITY-R4 author-review completion
1000/1000 author-reviewed; 2000 EN/RU explanation sections revised or augmented; 329 distractors replaced; 1085 retained cases. See [QUALITY-R4 register](QUALITY-R4-REGISTER.md). QR.13 coverage/difficulty recovery and QR.14 independent and exact-SHA acceptance remain open. Reserve 0/250; readiness NO-GO.
