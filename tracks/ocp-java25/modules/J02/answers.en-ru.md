# J02 — Answer key and detailed explanations

Sources: JLS SE 25 and JEP links in README.md. Authored; independent review and JDK 25 qualification pending.

## OCP25-J02-001

**Correct answer: D — 5**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.3

### Explanation (English)
Colon groups fall through from 2 to 3; break skips default. 2 assumes arrow behavior; 9 assumes default runs.

### Пояснение (Русский)
Группы с двоеточием проваливаются из 2 в 3; break пропускает default. 2 предполагает стрелку; 9 — выполнение default.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-002

**Correct answer: B — 2**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.3

### Explanation (English)
Arrow rules do not fall through. Only case 2 executes; the other values belong to different rules or fall-through.

### Пояснение (Русский)
Стрелочные правила не проваливаются. Выполняется только case 2; остальные значения относятся к другим правилам или проваливанию.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-003

**Correct answer: D — 6**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 15.28

### Explanation (English)
yield supplies the block result 6; 2 ignores multiplication; default is not selected; the syntax is legal.

### Пояснение (Русский)
yield задаёт результат блока 6; 2 игнорирует умножение; default не выбирается; синтаксис корректен.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J02-004

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 15.28.1

### Explanation (English)
A rule block in a switch expression cannot complete normally without a value. The local declaration is not a yield; default cannot rescue it.

### Пояснение (Русский)
Блок switch expression не может нормально завершиться без значения. Объявление не является yield; default не исправляет ошибку.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-005

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 15.28.1

### Explanation (English)
Exhaustiveness is required even if n currently equals 1; two int constants do not cover all int values. No implicit zero exists.

### Пояснение (Русский)
Исчерпываемость обязательна даже при n=1; две константы не покрывают int. Неявного нуля нет.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-006

**Correct answer: C — 0**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.2

### Explanation (English)
A traditional int switch statement need not be exhaustive; no label matches, so x stays 0. No exception is required.

### Пояснение (Русский)
Традиционный switch statement по int не обязан быть исчерпывающим; совпадений нет, x остаётся 0. Исключение не требуется.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J02-007

**Correct answer: D — 6:3**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 15.28.2

### Explanation (English)
The colon group increments n to 3 and falls through to yield 6; selector is not re-evaluated. Neither 4 nor default is produced.

### Пояснение (Русский)
Группа увеличивает n до 3 и проваливается к yield 6; селектор повторно не вычисляется. Ни 4, ни default не получаются.

**Verification expectation:** "6:3"; normal completion.

---

## OCP25-J02-008

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.11.1

### Explanation (English)
A switch block cannot mix arrow rules and colon groups. This is a source error, regardless of the selected case.

### Пояснение (Русский)
Нельзя смешивать стрелочные правила и группы с двоеточием в одном switch. Это ошибка исходного кода независимо от выбранной ветви.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-009

**Correct answer: D — 1**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1

### Explanation (English)
Both constants share the same rule; B selects 1. Default and an implicit zero are not used.

### Пояснение (Русский)
Обе константы используют одно правило; B выбирает 1. Default и неявный ноль не используются.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-010

**Correct answer: B — A, followed by NullPointerException**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.11.1.2,15.28.2

### Explanation (English)
A is printed first. Ordinary default does not handle null; the selector throws NPE before a result. No branch prints 1 or 2.

### Пояснение (Русский)
Сначала выводится A. Обычный default не обрабатывает null; селектор вызывает NPE до результата. Ни 1, ни 2 не выводятся.

**Verification expectation:** "A" then NullPointerException.

---

## OCP25-J02-011

**Correct answer: D — 7**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.11.1

### Explanation (English)
The special combined null/default label handles null and unmatched non-null values. The null selector selects 7.

### Пояснение (Русский)
Особая комбинированная метка null/default обрабатывает null и остальные значения. Null выбирает 7.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J02-012

**Correct answer: B — NullPointerException before any output**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.11.1.2

### Explanation (English)
A null selector does not match an ordinary constant or default. No print occurs; Integer is a valid selector type.

### Пояснение (Русский)
Селектор null не совпадает с обычной константой или default. Вывода нет; Integer допустим как тип селектора.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J02-013

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.11.1

### Explanation (English)
The labels have equal constant values 1. Different identifiers do not prevent duplicate-label rejection; no runtime exception occurs.

### Пояснение (Русский)
Метки имеют одинаковое константное значение 1. Разные имена не устраняют дублирование; runtime-исключения нет.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-014

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 4.12.4,14.11.1

### Explanation (English)
a is not a constant variable even if never reassigned. A numeric case needs a constant expression.

### Пояснение (Русский)
a не константная переменная, даже без переприсваивания. Числовой case требует константное выражение.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-015

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.11.1,5.2

### Explanation (English)
128 is outside byte range and incompatible with the selector. The compiler rejects the label even if it could never match.

### Пояснение (Русский)
128 вне диапазона byte и несовместимо с селектором. Компилятор отклоняет метку даже при невозможности совпадения.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-016

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.8,14.11.1

### Explanation (English)
An arrow rule in a switch statement needs a statement expression, block or throw; 2+3 is not a statement expression. In a switch expression it could be a result.

### Пояснение (Русский)
Стрелка switch statement требует statement expression, блок или throw; 2+3 не является statement expression. В switch expression это мог бы быть результат.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-017

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.15,15.28

### Explanation (English)
break cannot transfer control out of a switch expression or provide its value. Use yield; there is no implicit default value.

### Пояснение (Русский)
break не может выйти из switch expression или задать значение. Нужен yield; неявного значения нет.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-018

**Correct answer: B — IllegalArgumentException before any output**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 15.28.2

### Explanation (English)
A throw rule is allowed and completes abruptly; assignment and print never occur. Default is not a fallback after throw.

### Пояснение (Русский)
Правило throw допустимо и завершается аварийно; присваивания и вывода нет. Default не резервная ветвь после throw.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J02-019

**Correct answer: D — 2**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1.1

### Explanation (English)
All enum constants are covered, so no default is needed. B selects 2; there is no implicit zero.

### Пояснение (Русский)
Покрыты все константы enum, default не нужен. B выбирает 2; неявного нуля нет.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-020

**Correct answer: A, C — The expression is not exhaustive.; Adding case B -> 2; makes the expression exhaustive.**

**Difficulty:** L4 · **Topic:** switch · **JLS / JEP:** 14.11.1.1

### Explanation (English)
B is missing, so compilation fails. Adding B covers the enum; the initializer does not alter type coverage. Complete enum coverage needs no default. Rejected code has no runtime exception.

### Пояснение (Русский)
B не покрыта, поэтому компиляция невозможна. Добавление B покрывает enum; инициализатор не меняет покрытие типа. Полное покрытие не требует default. Отклонённый код не выбрасывает runtime-исключение.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-021

**Correct answer: D — 3**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 6.3.1,15.20.2

### Explanation (English)
Successful matching introduces s in the RHS of && and in the true branch. Length 3 exceeds 2.

### Пояснение (Русский)
Успешное совпадение вводит s в RHS && и истинной ветке. Длина 3 больше 2.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-022

**Correct answer: C, D — The original source fails compilation.; Replacing || with && makes the condition compile.**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 6.3.1.2

### Explanation (English)
RHS of || is entered when the match fails, so s is out of scope. && establishes s before RHS evaluation; here isEmpty is false and prints nothing. Runtime short-circuit cannot legalize invalid code; a plain type test introduces no s. No original runtime exception occurs.

### Пояснение (Русский)
RHS || выполняется при неудачном шаблоне, s вне области. && устанавливает s до RHS; здесь isEmpty ложно и вывода нет. Runtime-сокращение не исправляет код; обычная проверка типа не вводит s. Исходный код не выполняется.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-023

**Correct answer: D — ABC**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 6.3.2.2

### Explanation (English)
The nonmatching path throws. Reaching print guarantees s matched; the input becomes ABC.

### Пояснение (Русский)
Несовпадающий путь выбрасывает исключение. Достижение print гарантирует совпадение s; вход становится ABC.

**Verification expectation:** "ABC"; normal completion.

---

## OCP25-J02-024

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 6.3.2.2

### Explanation (English)
The nonmatching branch can complete normally, so scope cannot extend to the later print. Actual input is irrelevant to compile-time scope.

### Пояснение (Русский)
Несовпадающая ветвь может нормально завершиться, поэтому область не расширяется до следующего print. Фактический вход не влияет на область компиляции.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-025

**Correct answer: D — abc**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 6.3.1.2

### Explanation (English)
RHS of || follows a false negated pattern, which establishes s. Both conditions are false, and else can access s.

### Пояснение (Русский)
RHS || следует за ложным отрицанием шаблона, что устанавливает s. Оба условия ложны, else может использовать s.

**Verification expectation:** "abc"; normal completion.

---

## OCP25-J02-026

**Correct answer: B — N**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 15.20.2

### Explanation (English)
Top-level instanceof type matching fails on null; no cast or dereference occurs. Else prints N.

### Пояснение (Русский)
Верхнеуровневый instanceof не сопоставляет null; приведения или разыменования нет. Else выводит N.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-027

**Correct answer: B — x**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 15.20.2

### Explanation (English)
Java SE 25 permits this applicable String type pattern: the testing conversion from String to String is valid. The non-null value matches and prints x. The older redundant-pattern restriction must not be carried forward. The same source was also compiled and run on JDK 21 with --release 21; it prints x there too. If s were null, no output would occur.

### Пояснение (Русский)
Java SE 25 допускает этот применимый String-шаблон: проверочное преобразование String в String допустимо. Ненулевое значение совпадает, выводится x. Нельзя переносить устаревший запрет избыточного шаблона. Тот же код проверен на JDK 21 с --release 21, там тоже выводит x. При s=null вывода не было бы.

**Verification expectation:** "x"; normal completion. Historical JDK25 CI exposed the outdated key; correction requires successor CI.

---

## OCP25-J02-028

**Correct answer: C — ab:a**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 4.12.4,14.30

### Explanation (English)
Pattern variables are not implicitly final. Reassigning s to a new String does not change o or the old immutable string.

### Пояснение (Русский)
Переменные шаблона не неявно final. Переназначение s на новую строку не меняет o или старую неизменяемую строку.

**Verification expectation:** "ab:a"; normal completion.

---

## OCP25-J02-029

**Correct answer: D — 1**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1.2

### Explanation (English)
The first type and its guard match. A nonconstant guard does not dominate the later String pattern; only the first rule runs.

### Пояснение (Русский)
Первый тип и guard совпадают. Неконстантный guard не доминирует над последующим String; выполняется только первая ветвь.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-030

**Correct answer: B — 2**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1.2

### Explanation (English)
The first guard fails, so the later unguarded String rule matches. Default is not reached.

### Пояснение (Русский)
Первый guard ложен, поэтому совпадает последующий String без guard. Default не достигается.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-031

**Correct answer: A, B — The earlier CharSequence case dominates String.; Removing CharSequence makes the source compile and print 2.**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1

### Explanation (English)
CharSequence covers String; dominance is a compile-time error. Removing it leaves String and default, selecting 2. Removing default leaves the dominated case and lacks Object coverage. No original output is possible.

### Пояснение (Русский)
CharSequence покрывает String; dominance — ошибка компиляции. Удаление CharSequence оставляет String и default, выбирается 2. Удаление default сохраняет dominance и неполное покрытие Object. Исходного вывода нет.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-032

**Correct answer: A — Compilation fails**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1

### Explanation (English)
The earlier unguarded String dominates its guarded subset. The later guard cannot restore reachability.

### Пояснение (Русский)
Ранний String без guard доминирует над своим подмножеством с guard. Последующий guard не восстанавливает достижимость.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-033

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1

### Explanation (English)
A constant-true guard is treated like an unguarded pattern for dominance; the second String is dominated.

### Пояснение (Русский)
Константный guard true при dominance эквивалентен отсутствию guard; второй String доминируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-034

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1

### Explanation (English)
A constant-false guard is a compile-time error, not just a rule skipped at runtime.

### Пояснение (Русский)
Константный guard false — ошибка компиляции, а не просто пропускаемая ветвь.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-035

**Correct answer: D — Compilation fails**

**Difficulty:** L5 · **Topic:** pattern · **JLS / JEP:** 14.11.1

### Explanation (English)
An unconditional Object pattern and default are two match-all labels; the switch cannot contain both. Runtime value is irrelevant.

### Пояснение (Русский)
Безусловный Object и default — две match-all метки; нельзя иметь обе. Runtime-значение не влияет.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-036

**Correct answer: A, E — The expression is exhaustive by type coverage.; The original throws NullPointerException.**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1.1,15.28.2

### Explanation (English)
Object provides type coverage, not null handling. Without case null, NPE occurs. Adding default alongside the match-all pattern is illegal; ordinary default would not match null anyway.

### Пояснение (Русский)
Object покрывает типы, но не null. Без case null возникает NPE. Добавление default рядом с match-all запрещено; обычный default всё равно не сопоставляет null.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J02-037

**Correct answer: D — 0**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1.2

### Explanation (English)
case null explicitly handles null and Object covers the remaining values. Neither default nor an exception is required.

### Пояснение (Русский)
case null явно обрабатывает null, Object покрывает остальные значения. Default и исключение не требуются.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J02-038

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.2

### Explanation (English)
An enhanced pattern switch statement must be exhaustive. String does not cover Object, so the source fails.

### Пояснение (Русский)
Расширенный switch statement с шаблоном должен быть исчерпывающим. String не покрывает Object, код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-039

**Correct answer: D — 5**

**Difficulty:** L3 · **Topic:** record · **JLS / JEP:** 14.30.1

### Explanation (English)
The record is deconstructed and the exact int component patterns bind 2 and 3. Addition is numeric, not concatenation.

### Пояснение (Русский)
Record декомпозируется, точные int-шаблоны связывают 2 и 3. Сложение числовое, не конкатенация.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-040

**Correct answer: B — 8**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1

### Explanation (English)
The nested record pattern recursively deconstructs P, and var infers int. Multiplication yields 8, not addition or concatenation.

### Пояснение (Русский)
Вложенный record pattern рекурсивно декомпозирует P; var выводит int. Умножение даёт 8, а не сумму или конкатенацию.

**Verification expectation:** "8"; normal completion.

---

## OCP25-J02-041

**Correct answer: A, C — The outer P record must be non-null for a match.; The output is true.**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
The outer record is non-null. Its unconditional nested String pattern binds the null component, so the equality test prints true. A null record cannot be deconstructed. Binding null does not dereference it, and records may have null reference components.

### Пояснение (Русский)
Внешний record ненулевой. Безусловный вложенный String-шаблон связывает null-компонент, поэтому сравнение выводит true. Null-record нельзя декомпозировать. Связывание null не разыменовывает его; ссылочные компоненты могут быть null.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J02-042

**Correct answer: C — N**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
String is not unconditional for an Object component. Null fails this nested type pattern; matching fails normally.

### Пояснение (Русский)
String не безусловен для компонента Object. Null не совпадает с таким вложенным шаблоном; сопоставление нормально не проходит.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-043

**Correct answer: D — N**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
A record pattern cannot deconstruct null, including when nested. The outer record matches but the component record pattern fails.

### Пояснение (Русский)
Record pattern не декомпозирует null, в том числе вложенный. Внешний record совпадает, но вложенный шаблон не проходит.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-044

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1

### Explanation (English)
The pattern arity must equal record arity. P has two components, not one; ignoring a component still requires a pattern.

### Пояснение (Русский)
Арность шаблона должна совпадать с арностью record. У P два компонента; игнорирование компонента всё равно требует шаблон.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-045

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 6.3,14.30.1

### Explanation (English)
Component patterns cannot introduce duplicate variables in overlapping scopes. Repeating a does not mean a value equality test.

### Пояснение (Русский)
Шаблоны компонентов не могут вводить одинаковые переменные в пересекающейся области. Повтор a не означает проверку равенства.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-046

**Correct answer: B — 2**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1,18.5.5

### Explanation (English)
Record pattern type arguments are inferred from Box<String>; s is String, not raw Object. length is 2.

### Пояснение (Русский)
Аргументы типа record pattern выводятся из Box<String>; s имеет тип String, а не raw Object. Длина 2.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-047

**Correct answer: D — 2**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.11.1.2,14.30

### Explanation (English)
The first deconstruction succeeds but 1>2 is false. The unguarded P pattern then matches.

### Пояснение (Русский)
Первая декомпозиция успешна, но 1>2 ложно. Затем совпадает P без guard.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-048

**Correct answer: A — 1**

**Difficulty:** L5 · **Topic:** record · **JLS / JEP:** 14.30.2,14.11.1.2

### Explanation (English)
The nested unconditional String pattern binds null; the guard compares it safely. The selector itself is non-null.

### Пояснение (Русский)
Вложенный безусловный String-шаблон связывает null; guard безопасно сравнивает его. Сам селектор ненулевой.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-049

**Correct answer: D — MatchException before any output**

**Difficulty:** L5 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
Deconstruction invokes the accessor. Its exception is wrapped in MatchException with the original cause; no value is printed.

### Пояснение (Русский)
Декомпозиция вызывает accessor. Его исключение оборачивается в MatchException с исходной причиной; вывода нет.

**Verification expectation:** "" then MatchException.

---

## OCP25-J02-050

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1, JEP 507

### Explanation (English)
Without preview, a primitive component pattern must match its primitive component type exactly. int-to-long pattern matching is not standard widening here.

### Пояснение (Русский)
Без preview примитивный шаблон компонента должен точно соответствовать типу. Сопоставление int с long здесь не стандартное расширение.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-051

**Correct answer: D — 2**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.9,14.22

### Explanation (English)
if(false) is legal under reachability rules; else executes. Unlike while(false), the then branch is permitted.

### Пояснение (Русский)
if(false) допустим по правилам достижимости; выполняется else. В отличие от while(false), then разрешён.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-052

**Correct answer: A — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.22

### Explanation (English)
The while(false) body is unreachable by the JLS rules. The compiler rejects it; Y is never executed.

### Пояснение (Русский)
Тело while(false) недостижимо по JLS. Компилятор отклоняет код; Y не выполняется.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-053

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 4.12.4,14.22

### Explanation (English)
b is a false constant variable, so the basic for body is unreachable. No runtime behavior is possible.

### Пояснение (Русский)
b — константная переменная false, поэтому тело for недостижимо. Выполнение невозможно.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-054

**Correct answer: B — Y**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.12,14.22

### Explanation (English)
b is not a constant variable; reachability permits the body. At runtime the condition is false, so only Y prints.

### Пояснение (Русский)
b не константная переменная; достижимость допускает тело. При выполнении условие ложно, выводится только Y.

**Verification expectation:** "Y"; normal completion.

---

## OCP25-J02-055

**Correct answer: D — 0:1**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.13

### Explanation (English)
do executes once before testing; postfix prints 0 and increments to 1. The condition fails, followed by :1.

### Пояснение (Русский)
do выполняется до проверки; постфикс печатает 0 и увеличивает до 1. Условие ложно, затем :1.

**Verification expectation:** "0:1"; normal completion.

---

## OCP25-J02-056

**Correct answer: B, C — The output includes U1.; The final value of i is 3.**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.14.1,14.16

### Explanation (English)
continue transfers to the update expressions. B1 is skipped but U1 is printed; i advances. All three updates run, and the condition fails at i=3.

### Пояснение (Русский)
continue переходит к update. B1 пропускается, но U1 выводится; i увеличивается. Все три update выполняются, условие ложно при i=3.

**Verification expectation:** "B0U0U1B2U2"; normal completion.

---

## OCP25-J02-057

**Correct answer: D — 1**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.14.1,14.15

### Explanation (English)
break exits before the update at i=1. It does not increment to 2 or finish the full loop.

### Пояснение (Русский)
break выходит до update при i=1. Он не увеличивает до 2 и не завершает все итерации.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-058

**Correct answer: B — 2:2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.13,14.16

### Explanation (English)
continue in do reaches the condition. First iteration increments to 1 and continues; second increments to 2, prints 2 and exits.

### Пояснение (Русский)
continue в do переходит к условию. Первая итерация увеличивает до 1; вторая до 2, печатает 2 и выходит.

**Verification expectation:** "2:2"; normal completion.

---

## OCP25-J02-059

**Correct answer: D — 3**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.16

### Explanation (English)
Only j=0 increments for each outer iteration; j=1 continues the outer loop. Three outer iterations yield 3.

### Пояснение (Русский)
Только j=0 увеличивает на каждой внешней итерации; j=1 продолжает внешний цикл. Три итерации дают 3.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-060

**Correct answer: A — 2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.15

### Explanation (English)
At i=0, j=0 and j=1 increment. j=2 triggers the labeled break, exiting both loops.

### Пояснение (Русский)
При i=0, j=0 и j=1 увеличивают n. j=2 вызывает именованный break, завершая оба цикла.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-061

**Correct answer: D — 2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.7,14.15

### Explanation (English)
A labeled break may target a labeled block. It exits at n=2 and skips the addition of 10.

### Пояснение (Русский)
Именованный break может завершать помеченный блок. Выход при n=2 пропускает прибавление 10.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-062

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.16

### Explanation (English)
A labeled continue must target an iteration statement, not an arbitrary block. A labeled break would be legal.

### Пояснение (Русский)
Именованный continue обязан ссылаться на цикл, а не произвольный блок. Именованный break был бы допустим.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-063

**Correct answer: D — 32**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.15

### Explanation (English)
Unlabeled break exits only the switch. n++ occurs twice and n+=10 three times, totaling 32.

### Пояснение (Русский)
Неименованный break завершает только switch. n++ выполняется дважды, n+=10 трижды, итого 32.

**Verification expectation:** "32"; normal completion.

---

## OCP25-J02-064

**Correct answer: B — 22**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.16

### Explanation (English)
continue targets the enclosing loop, skipping n+=10 for i=1. Each of the other iterations contributes 11.

### Пояснение (Русский)
continue относится к окружающему циклу, пропуская n+=10 при i=1. Остальные итерации дают по 11.

**Verification expectation:** "22"; normal completion.

---

## OCP25-J02-065

**Correct answer: D — ab**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.14.2

### Explanation (English)
The loop variable copies a reference. append mutates the shared object; reassigning b does not replace the array slot.

### Пояснение (Русский)
Переменная цикла копирует ссылку. append меняет общий объект; переназначение b не заменяет ячейку массива.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J02-066

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 6.3

### Explanation (English)
j is scoped to the for initializer, condition, update and body; the later print cannot refer to it.

### Пояснение (Русский)
j видима в инициализаторе, условии, update и теле for; следующий print не может к ней обращаться.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-067

**Correct answer: D — 5**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.7

### Explanation (English)
Constant true establishes definite assignment after the if. There is no possible false outcome for this constant under DA rules.

### Пояснение (Русский)
Константа true устанавливает definite assignment после if. По правилам DA нет возможного ложного исхода для этой константы.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-068

**Correct answer: B, E — The original fails definite assignment.; Declaring b final makes it compile and print 5.**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.7

### Explanation (English)
The non-final boolean is not a constant variable; the false path leaves n unassigned under DA. final makes its true initializer a constant expression and establishes assignment. Locals have no automatic zero; rejected source never runs.

### Пояснение (Русский)
Boolean без final не константная переменная; ложный путь оставляет n неприсвоенной по DA. final делает true константным и устанавливает присваивание. Локальные не получают ноль автоматически; отклонённый код не запускается.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-069

**Correct answer: D — 3**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.11

### Explanation (English)
The do body runs before testing, and every normal exit assigns n. This differs from a while that might not execute.

### Пояснение (Русский)
Тело do выполняется до проверки, каждый нормальный выход присваивает n. Это отличается от while, который может не выполниться.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-070

**Correct answer: B — Compilation fails**

**Difficulty:** L5 · **Topic:** flow · **JLS / JEP:** 16.2.10

### Explanation (English)
A reachable break exits before n is assigned. DA requires assignment before every break that exits the loop.

### Пояснение (Русский)
Достижимый break выходит до присваивания n. DA требует присваивания перед каждым выходящим break.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-071

**Correct answer: D — 2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.7

### Explanation (English)
A blank final local can be assigned once on mutually exclusive branches. Both paths assign n; else selects 2.

### Пояснение (Русский)
Пустую final-локальную можно присвоить по разу во взаимоисключающих ветвях. Оба пути присваивают n; else выбирает 2.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-072

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.12

### Explanation (English)
The loop cannot guarantee that n is definitely unassigned before each write. A later iteration could assign final again; compilation fails.

### Пояснение (Русский)
Цикл не гарантирует definite unassignment перед каждой записью. Следующая итерация могла бы повторно присвоить final; ошибка компиляции.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-073

**Correct answer: D — 10**

**Difficulty:** L5 · **Topic:** flow · **JLS / JEP:** 16.2.9

### Explanation (English)
Both normal exits assign n, including the break path. DA holds; case 1 selects 10.

### Пояснение (Русский)
Оба нормальных выхода присваивают n, включая путь break. DA выполняется; case 1 выбирает 10.

**Verification expectation:** "10"; normal completion.

---

## OCP25-J02-074

**Correct answer: C — Compilation fails**

**Difficulty:** L5 · **Topic:** flow · **JLS / JEP:** 16.2.9

### Explanation (English)
A traditional non-exhaustive switch may match no label and leave n unassigned. The switch itself is legal, but the read fails DA.

### Пояснение (Русский)
Традиционный неисчерпывающий switch может не совпасть ни с одной меткой и оставить n неприсвоенной. Сам switch допустим, чтение нарушает DA.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-075

**Correct answer: C, D, E — JEP 507 is a preview feature in Java 25.; Using int n=1 and case 1 makes this a legal standard switch.; Standard Java 25 rejects the code without preview.**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.11, JEP 507

### Explanation (English)
Both standard versions reject long switch selectors. JEP 507 is third preview, not final. A standard int selector with an int case works. A default cannot fix the unsupported selector type.

### Пояснение (Русский)
Обе стандартные версии отвергают long-селектор. JEP 507 — третий preview, не стабильная возможность. int-селектор и int-case допустимы. Default не исправляет неподдерживаемый тип.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-076

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 15.20.2, JEP 507

### Explanation (English)
A top-level primitive pattern is a Java 25 preview feature. In standard mode use an Integer pattern instead.

### Пояснение (Русский)
Примитивный шаблон верхнего уровня — preview Java 25. В стандартном режиме используйте Integer.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-077

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.11, JEP 507

### Explanation (English)
Primitive boolean switch is unsupported without preview. Exhaustively listing true and false cannot legalize the selector.

### Пояснение (Русский)
Switch по примитивному boolean без preview не поддерживается. Перечисление true и false не делает селектор допустимым.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-078

**Correct answer: B — Y**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.30.1, JEP 456

### Explanation (English)
Unnamed pattern variable _ is final since Java 22 and legal in standard Java 25. Standard Java 21 rejects it without its preview.

### Пояснение (Русский)
Безымянная переменная шаблона _ финализирована в Java 22 и допустима в стандартной Java 25. Стандартная Java 21 без preview отклоняет её.

**Verification expectation:** "Y"; normal completion.

---

## OCP25-J02-079

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 6.1,14.30.1, JEP 456

### Explanation (English)
_ introduces no usable identifier. The declaration may be legal in Java 25, but using _ as an expression is not.

### Пояснение (Русский)
_ не вводит доступный идентификатор. Объявление допустимо в Java 25, но использование _ как выражения запрещено.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-080

**Correct answer: C — 3**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.30.1, JEP 456

### Explanation (English)
Unnamed pattern _ ignores the second component; x binds 3. The feature is final since Java 22 and needs preview in Java 21.

### Пояснение (Русский)
Безымянный шаблон _ игнорирует второй компонент; x связывает 3. Возможность финализирована в Java 22, в Java 21 требует preview.

**Verification expectation:** "3"; normal completion.
