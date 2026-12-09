# Exam Assurance Standard v2.0 — First-attempt risk reduction

## Purpose / Цель
EN: Reduce costly retakes by testing transferable understanding, not memorization. No preparation system guarantees a pass. All tasks are original and specification-based; difficulty distribution is an internal design choice, not a measured distribution of live exam items.
RU: Снизить риск дорогостоящей пересдачи за счёт понимания правил и переноса знаний, а не запоминания. Гарантии сдачи нет. Все задания оригинальны и опираются на спецификации; распределение сложности — наш стандарт, а не статистика реального экзамена.

## Difficulty and inventory

The approved [fixed-inventory policy](OCP25-FIXED-INVENTORY-POLICY.md) caps the study bank at 1000 and separate unseen mock reserve at 250. Advanced tasks and examination-English traps are integrated by revision/replacement, not by adding extra banks.
| Level | Meaning | OCP25 practice target |
|---|---|---:|
| L1 | Foundation: one rule | 100 |
| L2 | Intermediate: two related rules | 200 |
| L3 | Exam-style: plausible distractors, reasoning | 350 |
| L4 | Advanced: subtle traps, multi-rule analysis | 250 |
| L5 | Expert: combined rules and boundary cases | 100 |
| Total | Study bank | 1000 |

Separate reserve: 250 original questions across five non-overlapping 50-question mock forms; never counted in the 1000 study items. Reserve questions must be unseen by the candidate until a timed attempt. This public GitHub repository cannot guarantee secrecy; use a trusted reviewer to administer unseen forms or generate fresh independent forms and withhold explanations until completion. No reserve forms exist yet. Keep advanced out-of-scope questions marked ENRICHMENT and separate from objective-aligned mock scoring.

## Realistic question design
- Match published exam objective, version, permitted language/API features and published format; use original scenarios, not leaked or reconstructed live exam items.
- Mix exact output, compile failures, runtime exceptions, code replacement, valid/invalid statements, multiple correct options, negative phrasing and guaranteed/possible outcomes. Explicit selection count, 4–6 plausible options as appropriate. No accidental ambiguity or artificial typo traps.
- At L3+ combine rules or use realistic boundary cases. Distractors must encode plausible misconceptions. At L5 include cross-topic tasks; keep unrelated complexity limited.
- Answer pages: correct English answer; step-by-step EN and RU explanations, every wrong option explained, rule citation, trap classification, counterexample or variant where useful. Do not expose difficulty/trap tags on mock question pages.
- Record source version, objective ID, difficulty, trap tags, expected compile/execute result, reviewer, verification evidence. Review legacy items and reclassify; authored ≠ verified.
- Verify snippets on the exam JDK (JDK 25 here) without preview unless official objective requires it. Confirm negative compilation tests separately, exception classes and partial stdout, and multi-select alternatives independently. For nondeterminism, prove allowed outcomes using specifications rather than assuming one run is exhaustive.

## Language strategy
English questions and options remain primary. After answering, explain the prompt in Russian and highlight decisive qualifiers when relevant:
| Phrase | Meaning / Интерпретация |
|---|---|
| Which statement is NOT true? | Choose false / выберите неверное |
| All ... EXCEPT | Choose the exception / исключение из правила |
| Must / guaranteed | Every legal case / обязательно во всех допустимых случаях |
| May / possible | At least one legal case / возможен хотя бы один случай |
| Compiles successfully | Compile-time only / только компиляция |
| Prints before throwing | Partial output matters / важен вывод до исключения |
| Choose two / three | Exact cardinality / точное число вариантов |
| Given the complete class | No omitted imports or declarations / не предполагать скрытые объявления |

RU translation must distinguish "может" from "обязан", "компилируется" from "выполняется успешно". No Russian hints in timed English mocks; bilingual rationale follows.

## Paid-exam GO/NO-GO
Official OCP25 format: [Dev.java](https://dev.java/learn/java-cert-overview/) — 50 questions, 120 minutes, 68% passing threshold; recheck before booking. Exact MyLearn objectives still pending.
- GO only after 100% of official objectives mapped and all required modules independently reviewed and verified.
- Five distinct unseen timed mocks, no notes, IDE, compiler, internet, AI or answer key; each >= 45/50 (90%); target >= 48/50 (96%). Score multi-select all-or-nothing internally; official scoring mechanics may differ.
- Across the five forms, each official objective group >=85% with adequate sampling (at least 10 scored items per group, otherwise add independent targeted tests). No repeated unresolved rule or language error.
- Aim to finish initial pass in 100 minutes, reserve 20 minutes for review, never exceed official time. Reassess weak domains with new questions and require fresh independent evidence.
- Record scores, elapsed time, unseen status, group scores, uncertain guesses, errors, retest date and evidence. Guess-correct items still require remediation.
- NO-GO if any gate fails, source version changes materially or objective coverage remains unknown. These are conservative internal thresholds, not guarantees or official requirements.
- For CKAD/CKA/CKS use official time/version and fresh practical scenarios, state-based checks, no unsafe production access; five unseen mocks >=90% and each adequately sampled domain >=85%; follow official permitted resources. For other exams adapt format and prereqs, retaining risk-reduction principles.

## Error journal
Use errors: RULE, COMPILE, RUNTIME, ORDER, LANGUAGE, MULTI_SELECT, TIME, GUESS. Write the missed rule in EN/RU, counterexample, confidence, and repeat after 1/3/7/14 days on different examples. Do not include a repeated item in unseen readiness evidence.
