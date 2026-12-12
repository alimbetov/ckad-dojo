# J03 — Object-oriented programming, records and constructors

Java SE 25 standard mode. Original questions, provisional objective mapping. No exam dumps.

## J03.1 — Fields and methods
EN: Fields receive default values; locals require definite assignment. Static members belong to the class, instance members to each object. Parameters and locals may shadow fields; use this.x for instance qualification. Java passes values, including copied reference values. Final references do not make objects immutable. Return type is not part of method signature; varargs declaration is array-typed.
RU: Поля получают значения по умолчанию; локальные требуют definite assignment. Static-члены принадлежат классу, instance — объекту. Параметры затеняют поля; this.x уточняет поле. Java передаёт значения, включая копии ссылок. Final-ссылка не делает объект неизменяемым. Возвращаемый тип не входит в сигнатуру; varargs имеет тип массива.

## J03.2 — Initialization order
EN: Active use triggers class initialization, superclass first. Static initializers run in textual order once; constant variables, class literals and arrays may not trigger initialization. Instance fields start at default values. In a traditional constructor, superclass construction precedes instance initializers and constructor epilogue. Virtual dispatch during superclass construction may observe subclass defaults. Simple-name forward field references are restricted.
RU: Активное использование запускает инициализацию класса, сначала родителя. Static-инициализаторы идут по тексту один раз; константы, литералы класса и массивы могут не запускать её. Поля экземпляра начинают со значений по умолчанию. В традиционном конструкторе родительский конструктор предшествует инициализаторам и эпилогу. Виртуальный вызов при конструировании родителя может видеть нули подкласса. Прямые ссылки простым именем ограничены.

## J03.3 — Constructors
EN: Declaring any constructor suppresses the implicit default constructor. Constructors are not inherited. this(...) delegates, super(...) invokes a direct superclass constructor; cycles are prohibited. Blank final fields must be definitely assigned on every normal exit, not twice. Overload resolution uses the same strict, loose, then variable-arity phases as method invocation.
RU: Любой объявленный конструктор отменяет неявный default constructor. Конструкторы не наследуются. this(...) делегирует, super(...) вызывает непосредственного родителя; циклы запрещены. Пустые final-поля требуют definite assignment на нормальном выходе без повторного присваивания. Перегрузки выбираются по фазам strict, loose, varargs.

## J03.4 — Records and enums
EN: Records have final component fields and accessors; immutability is shallow. A compact canonical constructor may normalize parameters; implicit assignments occur after its body. Noncanonical constructors must delegate. No extra instance fields. Enum constructors are private; constants have identity, declaration order and optional constant-specific class bodies.
RU: Record имеет final-поля компонентов и accessors; неизменяемость поверхностная. Компактный канонический конструктор может нормализовать параметры; неявные присваивания после тела. Неканонические конструкторы делегируют. Дополнительные instance-поля запрещены. Конструкторы enum private; константы имеют идентичность, порядок и собственные тела класса при необходимости.

## J03.5 — Flexible constructor bodies (JEP 513)
EN: Java 25 finalizes statements before explicit super/this; the prologue and invocation arguments are early construction context. Locals, static members and validation are allowed. Simple assignment to a field declared in the current class with no declaration initializer is permitted, including blank final fields before super. Reads of own instance fields, inherited instance access, compound assignments, instance calls and publishing this are forbidden. No explicit invocation means implicit super first. A prologue cannot return normally before the invocation; it may throw. A noncanonical record constructor can compute arguments before this(...).
RU: Java 25 финализирует инструкции до явных super/this; пролог и аргументы вызова — early construction context. Разрешены локальные, static-члены, валидация. Допустимо простое присваивание собственному полю без инициализатора объявления, включая blank final перед super. Запрещены чтение полей создаваемого объекта, доступ к унаследованным instance-членам, составные присваивания, instance-вызовы и публикация this. Без явного вызова сначала implicit super. Пролог не может сделать нормальный return до вызова; throw допустим. Неканонический record может вычислять аргументы перед this(...).

| Feature | Java 21 standard | Java 25 standard |
|---|---|---|
| Statements before explicit constructor invocation | No | Yes, restricted |
| Simple assignment to eligible own field before super | No | Yes |
| Read own field before super | No | No |
| Implicit super first without explicit call | Yes | Yes |

## Study order
15 + 15 + 20 + 20 + 20 questions. Attempt [English bank](questions.en.md) then [EN/RU answer key](answers.en-ru.md). Distinguish compile errors, partial output, exceptions and initialization order. Reproduce variants. Do not count familiar questions as unseen mock evidence.

## References
[JLS 25 §8](https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html) · [§12](https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html) · [§15](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html) · [§16](https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html) · [JEP 513](https://openjdk.org/jeps/513) · [Oracle flexible constructor bodies](https://docs.oracle.com/en/java/javase/25/language/flexible-constructor-bodies.html).

Status: AUTHORED. CI and independent review pending.

Bank format: 82 single-answer + 8 multi-select. 101 executable cases, including 9 checks compiled with JDK25 --release 21. Historical base-case CI GREEN; expanded successor qualification pending.
