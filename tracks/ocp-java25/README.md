# OCP Java SE 25 — P0

Target: [1Z0-831](https://mylearn.oracle.com/ou/exam/java-se-25-developer-professional-1z0-831/105037/161532/270890). The official exam identity and format are confirmed by [Dev.java](https://dev.java/learn/java-cert-overview/); detailed MyLearn objectives were not retrievable and remain pending. This is a provisional learning map, not an official syllabus. Use JDK 25 without preview features by default; mark preview exercises separately.

## Curriculum and sequence
| ID | Topic | Practice target | Status |
|---|---|---:|---|
| [J01](modules/J01/README.md) | Primitives, wrappers, operators, casts, String, text blocks | 80 | Authored (80/80); historical JDK25 CI GREEN |
| [J02](modules/J02/README.md) | if, loops, switch expressions and pattern matching | 80 | Authored (80/80); historical successor GREEN |
| [J03](modules/J03/README.md) | Classes, constructors, initialization, records, enums | 90 | Authored (90/90); CI pending |
| [J04](modules/J04/README.md) | Inheritance, interfaces, sealed classes, polymorphism | 90 | Authored (90/90); CI pending |
| [J05](modules/J05/README.md) | Arrays, generics, collections, comparators | 100 | Authored (100/100); CI pending |
| [J06](modules/J06/README.md) | Lambdas, functional interfaces, streams, collectors, Optional | 110 | Authored (110/110); CI pending |
| J07 | Exceptions, try-with-resources, suppression | 70 | Planned |
| J08 | Date/time, localization, number and message formatting | 70 | Planned |
| J09 | Concurrency, executors, virtual threads, synchronization | 90 | Planned |
| J10 | I/O, NIO.2, serialization where applicable | 70 | Planned |
| J11 | Modules, services, packaging; JDBC if in current objectives | 70 | Planned |
| J12 | Java 21–25 delta and combined mocks | 80 | Planned |

See [bank index](BANK-INDEX.md) for authored counts; other targets are planned. First reconcile each row against Oracle objectives.

## Java 21 → 25
Read JDK release notes and classify features as final/preview/incubator. Practice final features: module import declarations, compact source files and instance main methods, flexible constructor bodies, stream gatherers. Compare with Java 21 records, pattern matching for switch, record patterns, virtual threads, sequenced collections. Do not assume a feature is an exam topic simply because it is in JDK 25.

## Run
```sh
java -version
javac --release 25 labs/Diagnostic.java
java -cp labs Diagnostic
```
Run from this track directory. Expected output is documented in diagnostic answers. Use separate snippets for compile-error questions.

[Questions](diagnostic.md) · [Answers](answers.md) · [Java SE 25 docs](https://docs.oracle.com/en/java/javase/25/) · [MyLearn](https://mylearn.oracle.com/)

## Exam assurance
[Standard v2.0](../../docs/EXAM-ASSURANCE.md): 1000 study items + 250 distinct unseen mock items. Legacy J01 items need reclassification; J01 is fully authored (80/80); historical JDK25 CI GREEN on 41fa063; current-head regression and independent review pending.
