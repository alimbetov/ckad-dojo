# OCP Java SE 25 — P0

Target: 1Z0-831 (verify the current official objectives in MyLearn). This is a provisional learning map, not an official syllabus. Use JDK 25 without preview features by default; mark preview exercises separately.

## Curriculum and sequence
| ID | Topic | Practice target | Status |
|---|---|---:|---|
| J01 | Primitives, wrappers, operators, casts, String, text blocks | 30 | Planned |
| J02 | if, loops, switch expressions and pattern matching | 30 | Planned |
| J03 | Classes, constructors, initialization, records, enums | 40 | Planned |
| J04 | Inheritance, interfaces, sealed classes, polymorphism | 40 | Planned |
| J05 | Arrays, generics, collections, comparators | 40 | Planned |
| J06 | Lambdas, functional interfaces, streams, collectors, Optional | 50 | Planned |
| J07 | Exceptions, try-with-resources, suppression | 30 | Planned |
| J08 | Date/time, localization, number and message formatting | 30 | Planned |
| J09 | Concurrency, executors, virtual threads, synchronization | 40 | Planned |
| J10 | I/O, NIO.2, serialization where applicable | 30 | Planned |
| J11 | Modules, services, packaging; JDBC if in current objectives | 30 | Planned |
| J12 | Java 21–25 delta and combined mocks | 40 | Planned |

Targets are planned original questions, not existing questions. First reconcile each row against Oracle objectives.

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
