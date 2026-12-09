# J12 — R4.6 release matrix / Матрица совместимости

All 80 original questions remain standard-mode questions. Twenty supplemental cases compile with JDK 25 using --release 17, 21 and 25 into distinct directories; successful older targets execute on JDK 25, not on an older runtime. Two separate preview-isolation cases test JEP 507 with explicit flags. They are not standard exam questions. Expected outcomes, not CI evidence.

Все 80 вопросов остаются в standard mode. 20 дополнительных сценариев компилируются JDK 25 с --release 17/21/25 в отдельные каталоги. Успешные старые targets запускаются на JDK 25, а не на старых JVM. Два изолированных сценария JEP 507 не являются экзаменационными вопросами. Ниже ожидания, не доказательства CI.

| J12 ID | Compile 17 / 21 / 25 | Expected stdout |
|---|---|---|
| 001 | PASS / PASS / PASS | "1" |
| 004 | FAIL / PASS / PASS | "1" |
| 005 | PASS / PASS / PASS | "1" |
| 006 | FAIL / PASS / PASS | "3" |
| 007 | FAIL / PASS / PASS | "1" |
| 008 | FAIL / PASS / PASS | "[0, 1, 2]" |
| 009 | FAIL / PASS / PASS | "true" |
| 010 | FAIL / FAIL / PASS | "[2, 6]" |
| 012 | FAIL / FAIL / PASS | "6" |
| 013 | PASS / PASS / PASS | "3" |
| 014 | FAIL / FAIL / FAIL | null |
| 015 | FAIL / FAIL / PASS | "" |
| 018 | PASS / PASS / PASS | "Value: A" |
| 020 | PASS / PASS / PASS | "OK" |
| 025 | FAIL / FAIL / PASS | "A" |
| 027 | PASS / PASS / PASS | "A" |
| 033 | PASS / PASS / PASS | "I" |
| 037 | FAIL / FAIL / PASS | "" |
| 038 | FAIL / FAIL / PASS | "java.base" |
| 050 | PASS / PASS / PASS | "0:5" |

## Preview isolation

016: long switch, 017: primitive instanceof. Standard 17/21/25 compilation must fail. JDK 25 with --enable-preview compiles; launch without the flag fails with UnsupportedClassVersionError; launch with the flag prints 1 or 3 respectively.

## References

[Oracle language changes](https://docs.oracle.com/en/java/javase/25/language/java-language-changes-summary.html) · [JEP 511](https://openjdk.org/jeps/511) · [JEP 512](https://openjdk.org/jeps/512) · [JEP 513](https://openjdk.org/jeps/513) · [JEP 507](https://openjdk.org/jeps/507) · [JEP 456](https://openjdk.org/jeps/456) · [JEP 440](https://openjdk.org/jeps/440) · [JEP 441](https://openjdk.org/jeps/441)
