# R8.1D.2A–3 — targeted semantic gap audit (2026-12-11)

Reviewed revision: e5b00c3a4f04517af08f5161ab88c8809019b15a. Status: ASSISTED_DESK_REVIEW / PROVISIONAL / NOT_INDEPENDENTLY_QUALIFIED. No runtime tests performed. This report is additive and does not alter canonical material or admission status.

## Baseline / scope

Existing r81-provisional-objective-routing.json records 1000 IDs, 987 candidate-routed, 13 enrichment candidates, 24 provisional objectives and zero independent reviews. Current push workflow query returned 18 queued runs. Official MyLearn exam page https://mylearn.oracle.com/ou/exam/java-se-25-developer-professional-1z0-831/105037/161532/270890 returned no readable objective text; alternate https://education.oracle.com/java-se-25-developer-professional/pexam_1Z0-831 inaccessible. Secondary cross-check https://www.dbexam.com/oracle/oracle-1z0-831-certification-exam-syllabus and https://www.savemycert.com/cheat-sheet/oracle-java-se-developer/ cannot establish current official scope. Keep mapping provisional. No claim of 100% official coverage.

## 3.1 Object lifecycle

Read full canonical prompts for J03-005,008,011,039,012,013 and corresponding answer explanations. Existing four routes are relevant to nested objects and capture. Propose additional secondary candidate routes 3.1 for J03-012 (pass-by-value and parameter reference reassignment, A/C) and J03-013 (shared mutable referent, D); retain existing 3.2 and 3.4 routes. Do not change registry until provenance and scope adjudication.

Keyword screening for explicit garbage collection, garbage collector, eligibility, unreachable objects, strong reachability and System.gc calls across full J03/J04/J12 question files returned no matches. This is a limited search, not proof that no item anywhere in the bank covers these rules. Required next action: inspect remaining modules and Expert+ transfer scenarios; test aliases, cycles, retained outer references and GC request versus reclamation; do not ask candidates to predict exact collection timing or assume lexical scope equals liveness. JLS SE25 sections 12.5, 12.6.1: https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html. Existing R8.2A.1A drafts J03-005/008 are staged and must not be overwritten.

## 9.2 Serialization

Read full canonical prompts, code, options and English answer explanations for all 11 current candidate routes in J10. Desk-review expected key agrees with rule in each case; this is neither JDK25 execution nor independent reviewer acceptance.

| ID | Key | Primary tested rule | Finding |
|---|---|---|---|
| J10-003 | B | default field restoration; static/transient | retain |
| J10-006 | C | first nonserializable superclass initialization | overlaps 021 |
| J10-007 | D | inaccessible/missing no-arg superclass constructor | retain |
| J10-008 | A | nonserializable referent | contrast 050 |
| J10-009 | B | object handle reuse | overlaps 041 |
| J10-013 | C | reset and new snapshot | overlaps 041 |
| J10-014 | D | explicit UID lookup | no actual incompatible stream read |
| J10-021 | C | superclass initialization plus transient | planned L5 replacement |
| J10-023 | A | wrong cast after readObject | retain |
| J10-041 | A | handle reuse and reset combined | retain existing L5 |
| J10-050 | A | transient exclusion and actual referent type | planned L5 replacement |

Normative sources: https://docs.oracle.com/en/java/javase/25/docs/specs/serialization/input.html ; https://docs.oracle.com/en/java/javase/25/docs/specs/serialization/output.html ; https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Serializable.html .
Prioritize a scope-appropriate UID mismatch scenario (actual read across incompatible serial versions, not merely UID lookup), and identity preservation in shared graphs. Consider record canonical constructor serialization rules only after scope review. Overlap is not proof of semantic duplicate: preserve distinct progression where the cognitive task differs. Use existing planned 021/050 L5 replacements, not new IDs; do not count staged items as admitted. J10-014 is a candidate for later replacement, not approved.

## 13 enrichment candidates

Retain J11-061..070 (JDBC API) and J12-016..018 (preview/release comparisons) as ENRICHMENT_CANDIDATE. Exclude from official-aligned readiness scoring pending scope adjudication. The latter test rejection in standard mode; they are not necessarily out of scope solely because they discuss preview. Do not delete, force-route or label official exclusion confirmed.

## L5 and readiness

Existing plan r82a1-l5-replacement-plan.json is authoritative for the 21 selected IDs: current L5 29, first seven drafts staged, 14 remaining; target 50 only upon admission. The next seven planned IDs are J05-087/092, J06-102/104, J08-005/010/046. The final seven are J08-057, J09-034/057, J10-021/050, J11-058, J12-040. Existing staging qualification is path-filtered and not present in the queried current push workflow list. Do not claim 14/14. Preserve 1000 canonical IDs, five independent 50-item mocks >=90% each, >=85% adequately sampled domains. Reserve real authored/admitted counts remain 0/250 according to docs/SIM-R6-ARCHITECTURE.md; private custody and independent human review required.

## Acceptance boundaries

- Source-backed desk review: 6 lifecycle/aliasing prompts and 11 serialization prompts, with candidate classifications above.
- Mapping updates, semantic reviewer decisions, translations, execution evidence, CI completion and canonical admission remain open.
- Next: R8.1D.2A-RQ full-bank GC coverage search and scoped route review; R8.1D.2B-RQ serialization UID and graph gap adjudication; R8.2A.1A-RQ exact-SHA execution evidence before atomic admission; stage the remaining plan IDs.
