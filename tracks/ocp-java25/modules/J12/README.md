# J12 — Java 21–25 evolution and cross-domain questions

80 original questions: 20 version comparisons, 20 module imports/compact sources/launch rules, 40 combined questions. Questions use Java SE 25 standard mode only. Comparison uses JDK 25 javac --release 17/21/25, not separate older runtimes. Two supplementary preview-isolation probes are separately labelled and are not exam questions. A failed launch is distinct from compile failure. The command shown is part of the question.

## Language/API evolution
EN: Records and pattern switch, virtual threads and sequenced collections are standard by Java 21. Unnamed variables/patterns are final in 22; Gatherers in 24; module imports, compact sources/instance main, flexible constructors and ScopedValue in 25. Primitive patterns/generalized primitive switch are preview in 25; string templates were not finalized. Feature availability does not establish exam scope.
RU: Records и pattern switch, virtual threads и sequenced collections стандартны к Java 21. Unnamed variables/patterns стабильны в 22; Gatherers в 24; module imports, compact sources/instance main, flexible constructors и ScopedValue в 25. Primitive patterns/обобщённый primitive switch остаются preview в 25; string templates не финализированы. Наличие возможности не доказывает экзаменационный scope.

## Imports and launch
EN: Module import exposes accessible public types exported by a module and transitive readability dependencies; ambiguity may require explicit type import or qualification. Compact sources implicitly import exported java.base types and must declare a candidate main. Ordinary classes need imports. Java 25 candidate main is nonprivate void, with no args or String[]; a String[] candidate wins. Instance launch requires eligible zero-argument constructor; static launch does not.
RU: Module import открывает доступные public-типы экспортов модуля и транзитивных зависимостей; неоднозначность разрешается явным import или квалификацией. Compact sources неявно импортируют экспортированные java.base типы и обязаны объявлять candidate main. Обычным классам нужны import. Candidate main Java 25 nonprivate void, без аргументов или String[]; String[] приоритетен. Instance launch требует допустимого конструктора без аргументов; static launch нет.

## R4.6 release matrix

[Release compatibility labs / Матрица совместимости](RELEASE-MATRIX.md)

## Combined method
EN: Analyze in order: syntax and declared types → applicable overload and checked exceptions → initialization and receiver dispatch → API contract → normal/abrupt completion → observable result. For concurrent cases assert deterministic invariants after synchronization. Avoid extrapolating from implementation-specific output.
RU: Анализируйте по порядку: синтаксис и объявленные типы → перегрузки и checked exceptions → инициализация и диспетчеризация receiver → API-контракт → нормальное/аварийное завершение → наблюдаемый результат. Для concurrency проверяйте детерминированные инварианты после синхронизации. Не экстраполируйте implementation-specific вывод.

[Questions](questions.en.md) · [Answers EN/RU](answers.en-ru.md) · [Java language changes](https://docs.oracle.com/en/java/javase/25/language/java-language-changes-summary.html) · [JLS 7](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) · [JLS 12](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html) · [JLS 17](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html)

Status: AUTHORED; CI and independent review pending. Not part of the independent mock reserve.

Exam hardening: 8 multiple-answer items per module; question commands do not disclose expected compile/launch success. Successor CI and independent content review pending.
