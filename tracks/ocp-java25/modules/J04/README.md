# J04 — Inheritance, polymorphism, overload resolution and interfaces

Java SE 25 standard mode. Original study material; official objective mapping and independent review pending.

## J04.1 — Inheritance and polymorphism
EN: First check the declared type for accessible members. Fields and static methods are selected using compile-time type; overridable instance methods dispatch on actual object. Casting changes static type, not identity. Private methods are not overridden. Reference casts can compile and fail at runtime; null casts succeed. Arrays are covariant and runtime component type checks stores.
RU: Сначала проверяйте объявленный тип и доступные члены. Поля и static-методы выбираются по типу компиляции; переопределяемые instance-методы — по фактическому объекту. Cast меняет статический тип, не идентичность. Private-методы не override. Cast может компилироваться и падать при выполнении; cast null успешен. Массивы ковариантны и проверяют запись по runtime-типу компонента.

## J04.2 — Overloading and overriding
EN: Overload resolution first uses strict invocation, then loose invocation (boxing/unboxing), then variable arity. Within an applicable phase choose most specific; unrelated reference overloads may be ambiguous for null. Overriding happens after signature selection. Covariant reference returns and narrower checked exceptions are allowed; reduced access, broader checked exceptions, incompatible primitive returns, overriding final and static/instance signature clashes are rejected.
RU: Перегрузки выбираются по фазам strict, loose (boxing/unboxing), varargs. В применимой фазе — наиболее специфичный; несвязанные ссылочные перегрузки для null могут быть неоднозначны. Override происходит после выбора сигнатуры. Допустимы ковариантные ссылочные результаты и сужение checked exceptions; запрещены уменьшение доступа, расширение checked exceptions, несовместимые примитивные результаты, override final и конфликт static/instance.

## J04.3 — Abstract classes and interfaces
EN: Abstract classes can have constructors and concrete methods. A concrete subclass must implement inherited abstract methods. Interface fields are public static final; abstract methods public. Concrete superclass methods win over defaults; more specific interface defaults win; unrelated defaults require explicit resolution. Interface static and private methods are not inherited by implementing classes.
RU: Абстрактные классы могут иметь конструкторы и конкретные методы. Конкретный подкласс реализует унаследованные абстрактные методы. Поля интерфейса public static final; абстрактные методы public. Конкретный метод класса приоритетнее default; более специфичный default выигрывает; несвязанные defaults требуют разрешения. Static/private методы интерфейса не наследуются реализующим классом.

## J04.4 — Sealed hierarchy and access
EN: Permitted direct subtypes of a sealed class/interface must declare or implicitly have final, sealed or non-sealed status (interfaces cannot be final). A non-sealed subtype reopens inheritance. A sealed hierarchy can permit inference in the same compilation unit. Exhaustive pattern switches can cover permitted subtypes but need explicit null handling. Access is a separate compile-time check; private access inside the same enclosing top-level class is special and is not evidence of inheritance. Protected across packages has additional qualifying-type restrictions; same-package examples do not exercise those rules.
RU: Разрешённые непосредственные подтипы sealed обязаны иметь явный или неявный final/sealed/non-sealed (интерфейс не final). Non-sealed открывает наследование. Permits может выводиться в одной единице компиляции. Исчерпывающий pattern switch покрывает разрешённые типы, но null требует отдельной обработки. Доступ — отдельная проверка компиляции; private внутри общего top-level класса — особый случай, не доказательство наследования. Protected между пакетами имеет дополнительные ограничения типа квалификатора; примеры одного пакета не проверяют эти правила.

## J04.5 — Combined traps
EN: Use the order: compilation and access → selected overload → checked exceptions and return expression type → runtime receiver and override → actual output/exception. For constructors, remember dynamic dispatch can observe not-yet-initialized fields; Java 25 early assignment changes the trace only where legal.
RU: Порядок: компиляция и доступ → выбранная перегрузка → checked exceptions и тип результата → runtime receiver и override → фактический вывод/исключение. При конструкторах динамический вызов может видеть ещё не инициализированные поля; раннее присваивание Java 25 меняет трассу только там, где разрешено.

## Exam English
- "Declared type" — объявленный тип ссылки.
- "Actual/runtime type" — фактический класс объекта.
- "Most specific applicable method" — наиболее специфичный применимый метод.
- "Hides" vs "overrides" — скрывает vs переопределяет.
- "Covariant return" — ковариантный возвращаемый ссылочный тип.
- "Checked exception" — проверяемое исключение.
- "Permitted direct subtype" — разрешённый непосредственный подтип.

## Study order
20 + 20 + 20 + 15 + 15 questions. [Questions](questions.en.md) → [Answers EN/RU](answers.en-ru.md) → trace altered receiver types and signatures → independent practice. Never count already seen questions as unseen mock evidence.

## References
[JLS 25 §6](https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html), [§8](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html), [§9](https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html), [§10](https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html), [§12](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html), [§15](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html), [JEP 409](https://openjdk.org/jeps/409), [JEP 513](https://openjdk.org/jeps/513).

Status: AUTHORED, JDK25 and independent content review pending.

Bank format: 82 single-answer + 8 multi-select. 93 executable cases. Historical base-case CI GREEN; expanded successor qualification pending.
