# Certification Dojo — educational content standard v2.0

**Purpose:** study guides and original exam-preparation banks, not a software product. No training UI/backend/database is required.

## Language contract
- Study guides: English and Russian paired by subsection.
- Questions, scenarios, answer options and canonical answer keys: English only.
- Detailed answer explanations: English first, then Russian; explain incorrect alternatives as well as correct choices.
- Code, commands, identifiers and expected output: preserve original English syntax.
- Glossary: English term, Russian equivalent, explanation and usage example.
- Mock exams: English questions; separate bilingual explanations; no answer leakage.
- CKAD/CKA/CKS: English practical task and acceptance checks; English solution commands and bilingual rationale, not primarily MCQ.

## Unit of delivery
Each exam has a versioned objective map, module sequence, source register and bank index. Each module has README.md (theory, rules, worked examples, traps, references), questions.en.md (no answers), answers.en-ru.md (same IDs, correct answer in English and independent English/Russian explanations), optional labs, and review status. IDs are permanent (e.g. OCP25-J01-001), never reused. Difficulty: L1–L5; existing items require reclassification. See [Exam Assurance Standard](EXAM-ASSURANCE.md) for advanced traps, language and readiness requirements. Explicit selection count for MCQ; options must be independent when stated. A question must distinguish compilation failure, runtime exception and exact output.

## Editorial admission gate
1. Unique IDs; matching question and answer counts; answer labels exist and match cardinality.
2. Technical review against version-pinned primary documentation. Every module references primary sources; exam objective alignment recorded separately.
3. Original scenarios only, no exam dumps or claims of real exam questions.
4. Every incorrect option receives a rationale, individually or as an explicitly identified group. Russian mirrors the substance rather than being a literal translation.
5. Runtime verification where relevant: JDK/Oracle/Kubernetes version, expected compile status/output/exception/resource state. Never claim an execution that did not happen.
6. Mark AUTHORED, REVIEWED, VERIFIED and MOCK_READY independently; bank coverage is not learner progress. Track new vs previously seen questions in mocks.

## Priority and target volume
OCP25 1000 study questions + 250 separate unseen mock items → CKAD 100 practical tasks → Oracle SQL 300 → PL/SQL 300 → CKA → Spring → AWS. Java 21 is a comparison supplement. All counts are planning targets, not published content. Expand only after primary topics are covered and qualified.

## Learner method
Read theory in English, use Russian to resolve ambiguity, attempt English questions under time limit, read bilingual explanations, reproduce counterexamples, record mistakes, revisit after 1/3/7/14 days. Never count repeated memorized questions as unseen mock evidence. Paid-exam GO/NO-GO is governed by [Exam Assurance Standard](EXAM-ASSURANCE.md).
