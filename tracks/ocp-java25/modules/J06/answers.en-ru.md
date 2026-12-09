# J06 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See guide for references.

## OCP25-J06-001

**Correct answer: A — true**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Predicate takes one input and returns boolean; 3 satisfies x>2.


### Пояснение (Русский)
Predicate принимает один аргумент и возвращает boolean; 3 удовлетворяет x>2.


**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-002

**Correct answer: B — N2**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Function maps Integer to String; string concatenation produces N2.


### Пояснение (Русский)
Function преобразует Integer в String; конкатенация даёт N2.


**Verification expectation:** "N2"; normal completion.

---

## OCP25-J06-003

**Correct answer: A, C — The lambda is valid for Consumer<String>.; The length result is discarded.**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L4 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
s.length() is a statement expression and therefore void-compatible. accept returns void; the int result is discarded and D alone prints. B/D/E confuse expression evaluation with the functional return type.

### Пояснение (Русский)
s.length() — statement expression и потому void-совместим. accept возвращает void; int отбрасывается, печатается только D. B/D/E путают вычисление выражения с типом результата интерфейса.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-004

**Correct answer: C — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Arithmetic x+1 is not a statement expression; the expression body is not void-compatible.
The other runtime alternatives cannot occur: compilation fails.

### Пояснение (Русский)
Арифметика x+1 не statement expression; тело несовместимо с void.
Остальные runtime-варианты невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-005

**Correct answer: D — 3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
A value-compatible block returns a value on every normal path; Supplier has no arguments.


### Пояснение (Русский)
Value-compatible блок возвращает значение на каждом нормальном пути; Supplier не принимает аргументы.


**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-006

**Correct answer: A — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
The block can complete normally without returning a value, incompatible with Function's result.
The other runtime alternatives cannot occur: compilation fails.

### Пояснение (Русский)
Блок может нормально завершиться без результата, несовместим с результатом Function.
Остальные runtime-варианты невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-007

**Correct answer: B — 5**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
All parameters consistently use var, inferred as Integer; unboxing allows numeric addition.


### Пояснение (Русский)
Все параметры согласованно используют var, выводится Integer; распаковка даёт сложение.


**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-008

**Correct answer: B — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Lambda parameters cannot mix var and implicitly typed identifiers.
The other runtime alternatives cannot occur: compilation fails.

### Пояснение (Русский)
Нельзя смешивать var и неявно типизированные идентификаторы параметров lambda.
Остальные runtime-варианты невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-009

**Correct answer: C — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Explicitly typed and var lambda parameter styles cannot be mixed.
The other runtime alternatives cannot occur: compilation fails.

### Пояснение (Русский)
Явные типы и var нельзя смешивать в списке параметров lambda.
Остальные runtime-варианты невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-010

**Correct answer: D — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
A lambda is a poly expression requiring a target functional-interface type; var alone supplies none.
The other runtime alternatives cannot occur: compilation fails.

### Пояснение (Русский)
Lambda — poly expression, требует целевой functional-interface тип; var его не предоставляет.
Остальные runtime-варианты невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-011

**Correct answer: A — 3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
n is effectively final and may be captured; evaluation adds one.


### Пояснение (Русский)
n effectively final и допускается захват; вычисление прибавляет один.


**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-012

**Correct answer: B, C, E — The source fails compilation.; The later increment makes n non-effectively-final.; Removing n++ makes the code compile.**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L4 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Effective finality is checked across the variable's scope, not just at lambda creation. Removing reassignment restores capture eligibility. A/D wrongly assume local mutation/capture works.

### Пояснение (Русский)
Effectively final проверяется во всей области переменной, не только при создании lambda. Удаление изменения восстанавливает захват. A/D ошибочно предполагают допустимость изменения или захвата локальной по ссылке.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-013

**Correct answer: B — 3:4**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
The captured array reference stays effectively final; mutating its element is permitted.


### Пояснение (Русский)
Захваченная ссылка на массив effectively final; изменение элемента разрешено.


**Verification expectation:** "3:4"; normal completion.

---

## OCP25-J06-014

**Correct answer: C — 3:3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
The effectively-final restriction applies to captured locals, not static fields.


### Пояснение (Русский)
Ограничение effectively final относится к захваченным локальным, не static-полям.


**Verification expectation:** "3:3"; normal completion.

---

## OCP25-J06-015

**Correct answer: D — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
A lambda parameter cannot redeclare a local variable in the enclosing scope.
The other runtime alternatives cannot occur: compilation fails.

### Пояснение (Русский)
Параметр lambda не может повторно объявить локальную переменную внешней области.
Остальные runtime-варианты невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-016

**Correct answer: D — false**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Short-circuit && skips the dereference when s is null.


### Пояснение (Русский)
Короткое замыкание && пропускает разыменование при null.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-017

**Correct answer: A — false**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
and requires both predicates true; the first fails for -2 and the second is skipped.


### Пояснение (Русский)
and требует оба true; первый ложен для -2, второй пропускается.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-018

**Correct answer: B — 8:7**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
andThen runs f then g; compose runs g then f. Order changes the arithmetic.


### Пояснение (Русский)
andThen выполняет f затем g; compose — g затем f. Порядок меняет арифметику.


**Verification expectation:** "8:7"; normal completion.

---

## OCP25-J06-019

**Correct answer: C — 6**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Default/static methods do not count as abstract methods; F has one abstract method.


### Пояснение (Русский)
Default/static методы не считаются абстрактными; F имеет один abstract-метод.


**Verification expectation:** "6"; normal completion.

---

## OCP25-J06-020

**Correct answer: C — 5**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8,15.27; java.util.function

### Explanation (English)
Abstract declarations matching public Object methods do not count toward the SAM; only f remains.


### Пояснение (Русский)
Абстрактные объявления, совпадающие с public-методами Object, не считаются SAM; остаётся только f.


**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-021

**Correct answer: D — 3**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Unbound instance reference uses the Function argument as receiver.


### Пояснение (Русский)
Несвязанная ссылка на instance-метод использует аргумент Function как receiver.


**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-022

**Correct answer: A — 3**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Bound receiver is captured when the reference is created, so no argument is needed.


### Пояснение (Русский)
Связанный receiver захватывается при создании ссылки, аргумент не нужен.


**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-023

**Correct answer: A, C, D — The source compiles.; The bound reference creation throws NullPointerException.; Replacing s::length with ()->s.length() defers dereference.**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
A bound method reference evaluates and checks its receiver at creation, so D is not reached. Lambda body evaluation is delayed, so replacing the reference permits D without invoking get. B/E confuse bound creation and invocation.

### Пояснение (Русский)
Bound method reference вычисляет и проверяет receiver при создании, D недостижим. Тело lambda отложено, замена позволяет вывести D без get. B/E путают создание и вызов.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-024

**Correct answer: B — D**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Lambda body is evaluated only when invoked; the null dereference is deferred.


### Пояснение (Русский)
Тело lambda вычисляется только при вызове; разыменование null отложено.


**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-025

**Correct answer: C — 13**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Static parseInt parses then boxes the int result; later +1 unboxes it.


### Пояснение (Русский)
Static parseInt парсит и упаковывает int; последующее +1 распаковывает.


**Verification expectation:** "13"; normal completion.

---

## OCP25-J06-026

**Correct answer: D — ab**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
First parameter supplies receiver; second supplies concat argument.


### Пояснение (Русский)
Первый параметр — receiver; второй — аргумент concat.


**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-027

**Correct answer: A — false**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Each constructor invocation creates a distinct list; the supplier is not a cached instance.


### Пояснение (Русский)
Каждый вызов конструктора создаёт отдельный список; Supplier не кэширует экземпляр.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-028

**Correct answer: A — 4**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Array constructor reference takes the desired length and allocates an array.


### Пояснение (Русский)
Ссылка на конструктор массива принимает длину и выделяет массив.


**Verification expectation:** "4"; normal completion.

---

## OCP25-J06-029

**Correct answer: B — 5**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Target typing selects an applicable valueOf overload; the result is the string 5.


### Пояснение (Русский)
Target typing выбирает применимую перегрузку valueOf; результат строка 5.


**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-030

**Correct answer: C — A**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
The target supplies String parameter and void return; the bound PrintStream prints A.


### Пояснение (Русский)
Целевой тип задаёт String и void; связанный PrintStream выводит A.


**Verification expectation:** "A"; normal completion.

---

## OCP25-J06-031

**Correct answer: D — Compilation fails**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
A method reference needs a functional-interface target; var does not establish it.
The other runtime alternatives cannot occur: compilation fails.

### Пояснение (Русский)
Ссылка на метод требует целевого functional interface; var его не задаёт.
Остальные runtime-варианты невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-032

**Correct answer: D — NullPointerException**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
The unbound receiver is supplied at invocation; passing null causes instance dereference then.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
Несвязанный receiver передаётся при вызове; null вызывает разыменование тогда.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-033

**Correct answer: A — false**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
Target Predicate<String> matches the unbound receiver and boolean return.


### Пояснение (Русский)
Цель Predicate<String> соответствует несвязанному receiver и boolean-результату.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-034

**Correct answer: B — 5**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
The target selects the int overload after unboxing inputs; result boxes to Integer.


### Пояснение (Русский)
Целевой тип выбирает int-перегрузку после распаковки; результат упаковывается в Integer.


**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-035

**Correct answer: C — B**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13,15.12,18

### Explanation (English)
A bound reference preserves receiver B; overriding still dispatches dynamically.


### Пояснение (Русский)
Связанная ссылка сохраняет receiver B; override по-прежнему динамически диспетчеризуется.


**Verification expectation:** "B"; normal completion.

---

## OCP25-J06-036

**Correct answer: C — D**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Intermediate operations are lazy; without a terminal operation no mapping executes.


### Пояснение (Русский)
Промежуточные операции ленивы; без терминальной map не выполняется.


**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-037

**Correct answer: D — [4, 6]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Filter keeps 2 and 3; map doubles the survivors; toList preserves encounter order.


### Пояснение (Русский)
filter оставляет 2 и 3; map удваивает; toList сохраняет порядок обхода.


**Verification expectation:** "[4, 6]"; normal completion.

---

## OCP25-J06-038

**Correct answer: A — [1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Mapping produces 1,2,1; ordered distinct retains the first occurrence of each value.


### Пояснение (Русский)
map даёт 1,2,1; ordered distinct сохраняет первое вхождение каждого значения.


**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-039

**Correct answer: B — [1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Sorting precedes limiting; take the first two sorted elements.


### Пояснение (Русский)
Сортировка предшествует limit; берутся первые два отсортированных элемента.


**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-040

**Correct answer: B — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Limit first selects 3 and 1; only that prefix is sorted.


### Пояснение (Русский)
limit сначала выбирает 3 и 1; сортируется только этот префикс.


**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-041

**Correct answer: C — [3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
skip drops first two; limit retains one remaining element.


### Пояснение (Русский)
skip отбрасывает первые два; limit оставляет один оставшийся элемент.


**Verification expectation:** "[3]"; normal completion.

---

## OCP25-J06-042

**Correct answer: D — [1, -1, 2, -2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
flatMap concatenates each mapped substream in encounter order, not a stream of streams.


### Пояснение (Русский)
flatMap объединяет вложенные потоки по порядку обхода, а не создаёт поток потоков.


**Verification expectation:** "[1, -1, 2, -2]"; normal completion.

---

## OCP25-J06-043

**Correct answer: A — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Stream.flatMap treats a null mapped stream as an empty stream by contract.


### Пояснение (Русский)
Stream.flatMap по контракту трактует null mapped stream как пустой поток.


**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-044

**Correct answer: A — [1, 2, -2, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
mapMulti can emit zero or more values for each input; here all inputs and extra -2 are emitted.


### Пояснение (Русский)
mapMulti может выдавать ноль или больше значений; здесь все входы и дополнительное -2.


**Verification expectation:** "[1, 2, -2, 3]"; normal completion.

---

## OCP25-J06-045

**Correct answer: B — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
The predicate is tested before each emitted value, excluding 5.


### Пояснение (Русский)
Предикат проверяется перед выдачей каждого значения, исключая 5.


**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-046

**Correct answer: C — [2, 2, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
generate is potentially infinite, but limit bounds the requested elements.


### Пояснение (Русский)
generate потенциально бесконечен, но limit ограничивает выдачу элементов.


**Verification expectation:** "[2, 2, 2]"; normal completion.

---

## OCP25-J06-047

**Correct answer: B, C, E — The output is [1, 2].; takeWhile uses the longest matching prefix for ordered input.; Replacing takeWhile with filter would retain the last 1.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
The first failing element 3 ends the prefix; later 1 is excluded. filter would test each element independently, including the last 1. A/D confuse prefix and elementwise selection.

### Пояснение (Русский)
Первый неподходящий элемент 3 завершает префикс; последняя 1 исключена. filter проверяет каждый элемент независимо, включая последнюю 1. A/D путают префикс и поэлементный отбор.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-048

**Correct answer: D — [3, 1]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
dropWhile removes only the matching prefix; subsequent 1 remains.


### Пояснение (Русский)
dropWhile удаляет только подходящий префикс; последующая 1 остаётся.


**Verification expectation:** "[3, 1]"; normal completion.

---

## OCP25-J06-049

**Correct answer: A — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Universal quantification over an empty stream is vacuously true; predicate is not evaluated.


### Пояснение (Русский)
Универсальная квантификация по пустому потоку истинна; предикат не вычисляется.


**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-050

**Correct answer: B — false**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Existential matching requires an element; empty stream has none.


### Пояснение (Русский)
Экзистенциальное совпадение требует элемент; пустой поток его не имеет.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-051

**Correct answer: C — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
There is no matching element, so noneMatch returns true on empty input.


### Пояснение (Русский)
Нет совпадающего элемента, поэтому noneMatch на пустом входе true.


**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-052

**Correct answer: A — The final boolean is true; exact predicate side effects are not a portable guarantee.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
anyMatch is short-circuiting existential matching; the result is true. Behavioral-parameter side effects are not generally guaranteed. Do not use exact predicate traces as portable assertions. The runtime probe checks only the final boolean.

### Пояснение (Русский)
anyMatch — сокращённая экзистенциальная проверка; результат true. Побочные эффекты behavioral parameters в общем случае не гарантируются. Точная трасса предиката не переносима. Runtime проверяет итоговый boolean.

**Verification expectation:** true as suffix (other output allowed).

---

## OCP25-J06-053

**Correct answer: B — A stream must not be reused; this implementation detects reuse and throws IllegalStateException.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
The first count consumes the stream. The API forbids reuse and permits detection with IllegalStateException; not every misuse must be detected. The JDK25 probe expects first count 2 followed by IllegalStateException.

### Пояснение (Русский)
Первый count потребляет поток. API запрещает повторное использование и допускает обнаружение через IllegalStateException; не каждое нарушение обязательно обнаруживается. JDK25 probe ожидает 2 и IllegalStateException.

**Verification expectation:** implementation probe: 2 followed by IllegalStateException.

---

## OCP25-J06-054

**Correct answer: A — 3**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
findFirst honors encounter order on an ordered stream even in parallel; it is not min or findAny.


### Пояснение (Русский)
findFirst учитывает порядок обхода ordered stream даже параллельно; это не min и не findAny.


**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-055

**Correct answer: B — [3, 1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
forEachOrdered processes elements in encounter order and orders actions by happens-before.


### Пояснение (Русский)
forEachOrdered обрабатывает элементы в порядке обхода и упорядочивает действия happens-before.


**Verification expectation:** "[3, 1, 2]"; normal completion.

---

## OCP25-J06-056

**Correct answer: B — UnsupportedOperationException**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Stream.toList returns an unmodifiable List; add is prohibited.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
Stream.toList возвращает неизменяемый List; add запрещён.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J06-057

**Correct answer: C — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Stream.toList can contain null elements, unlike List.of and toUnmodifiableList.


### Пояснение (Русский)
Stream.toList может содержать null, в отличие от List.of и toUnmodifiableList.


**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-058

**Correct answer: D — NullPointerException**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
findFirst cannot represent a selected null as Optional; it throws NPE.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
findFirst не может представить выбранный null в Optional; выбрасывает NPE.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-059

**Correct answer: A — [1, 2, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Concatenation emits first stream then second for ordered inputs.


### Пояснение (Русский)
Конкатенация выдаёт первый поток, затем второй для ordered входов.


**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J06-060

**Correct answer: A, C, D — The final boolean is true.; peek invocation may be elided for a size-preserving pipeline followed by count.; The exact preceding peek output is not guaranteed.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java 25 API Stream, package contract

### Explanation (English)
Known size allows count without traversal when intermediate operations do not affect element count. Final true follows count=3, but peek side effects are not guaranteed. B/E overstate traversal guarantees. The runtime probe checks the boolean suffix, not a particular optimization.

### Пояснение (Русский)
Известный размер позволяет count без обхода, если промежуточные операции не меняют количество. Итог true следует из count=3, но побочные эффекты peek не гарантированы. B/E преувеличивают гарантии обхода. Runtime проверяет суффикс boolean, не конкретную оптимизацию.

**Verification expectation:** "true" as suffix (other output allowed).

---

## OCP25-J06-061

**Correct answer: B — [a,b]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
joining inserts the specified delimiter and wraps the result with prefix and suffix.


### Пояснение (Русский)
joining вставляет заданный разделитель и обрамляет результат префиксом и суффиксом.


**Verification expectation:** "[a,b]"; normal completion.

---

## OCP25-J06-062

**Correct answer: C — []**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
With no elements, prefix and suffix still form the result; no delimiter is emitted.


### Пояснение (Русский)
При отсутствии элементов префикс и суффикс образуют результат; разделителя нет.


**Verification expectation:** "[]"; normal completion.

---

## OCP25-J06-063

**Correct answer: C — 10 violates the identity requirement; do not assume a portable reduction result from this use.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
For addition the required identity is zero. 10 does not satisfy op(identity,t)=t, so the reduction violates its API precondition. The sequential JDK25 probe observes 16, but this is not a valid general reduction; in parallel the value may be incorporated per partition.

### Пояснение (Русский)
Для сложения identity должен быть нулём. 10 не удовлетворяет op(identity,t)=t, значит нарушена предпосылка API. Последовательный JDK25 probe наблюдает 16, но это не корректная общая редукция; в parallel значение может добавляться на каждую часть.

**Verification expectation:** implementation probe: 16; not a portable contract guarantee.

---

## OCP25-J06-064

**Correct answer: D — 0**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
The identity overload returns identity when no input is present.


### Пояснение (Русский)
Перегрузка с identity возвращает identity при пустом входе.


**Verification expectation:** "0"; normal completion.

---

## OCP25-J06-065

**Correct answer: A — true**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
The identity-free overload returns an empty Optional for an empty stream.


### Пояснение (Русский)
Перегрузка без identity возвращает пустой Optional для пустого потока.


**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-066

**Correct answer: B — 6**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Zero is neutral for addition; accumulator and combiner agree. Sequential result is 6.


### Пояснение (Русский)
Ноль нейтрален для сложения; accumulator и combiner согласованы. Результат 6.


**Verification expectation:** "6"; normal completion.

---

## OCP25-J06-067

**Correct answer: C — 3**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Three-argument reduce allows different accumulation type Integer; combiner sums partial lengths.


### Пояснение (Русский)
Трёхаргументный reduce допускает иной тип аккумуляции Integer; combiner складывает частичные длины.


**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-068

**Correct answer: C — 2**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
toSet removes equal duplicates; concrete set type/order is not guaranteed.


### Пояснение (Русский)
toSet устраняет равные дубликаты; конкретный тип и порядок set не гарантированы.


**Verification expectation:** "2"; normal completion.

---

## OCP25-J06-069

**Correct answer: D — [1, 2, 3]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
toCollection explicitly uses a mutable ArrayList factory; unlike Stream.toList, mutability is established.


### Пояснение (Русский)
toCollection явно использует фабрику изменяемого ArrayList; в отличие от Stream.toList изменяемость установлена.


**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J06-070

**Correct answer: A — NullPointerException**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
toUnmodifiableList rejects null elements by contract.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
toUnmodifiableList отклоняет null по контракту.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-071

**Correct answer: B — bb**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Length maps to key; identity supplies original string as value.


### Пояснение (Русский)
Длина становится ключом; identity даёт исходную строку как значение.


**Verification expectation:** "bb"; normal completion.

---

## OCP25-J06-072

**Correct answer: A, C, D — The code compiles.; The two keys collide.; IllegalStateException is thrown.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Both strings have length one. The two-argument toMap rejects duplicate keys; no merge function is supplied. B/E invent conflict resolution.

### Пояснение (Русский)
Обе строки имеют длину один. Двухаргументный toMap отклоняет дубликаты ключей; merge не передана. B/E придумывают разрешение конфликта.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J06-073

**Correct answer: C — ab**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Collision invokes merge function on accumulated and incoming values; concatenation yields ab in sequential order.


### Пояснение (Русский)
Коллизия вызывает merge для накопленного и входящего значений; последовательная конкатенация даёт ab.


**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-074

**Correct answer: D — [b, a]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Explicit LinkedHashMap supplier establishes insertion order in this sequential collection.


### Пояснение (Русский)
Явная фабрика LinkedHashMap устанавливает порядок вставки в этой последовательной сборке.


**Verification expectation:** "[b, a]"; normal completion.

---

## OCP25-J06-075

**Correct answer: A — [a, c]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
groupingBy classifies both one-character strings into the same encounter-ordered downstream list.


### Пояснение (Русский)
groupingBy классифицирует обе односимвольные строки в один список по порядку обхода.


**Verification expectation:** "[a, c]"; normal completion.

---

## OCP25-J06-076

**Correct answer: A — 2**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Downstream counting replaces the list with a Long count for each group.


### Пояснение (Русский)
Downstream counting заменяет список количеством Long для каждой группы.


**Verification expectation:** "2"; normal completion.

---

## OCP25-J06-077

**Correct answer: B — AC**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Mapping uppercases each member of the group; downstream joining uses no delimiter.


### Пояснение (Русский)
mapping переводит элементы группы в верхний регистр; joining без разделителя.


**Verification expectation:** "AC"; normal completion.

---

## OCP25-J06-078

**Correct answer: C — true:0**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
partitioningBy always contains both Boolean keys; the empty true partition is an empty list.


### Пояснение (Русский)
partitioningBy всегда содержит оба Boolean-ключа; пустая true-партиция — пустой список.


**Verification expectation:** "true:0"; normal completion.

---

## OCP25-J06-079

**Correct answer: D — false**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
groupingBy creates groups only for classifier results encountered; true is absent.


### Пояснение (Русский)
groupingBy создаёт группы только для встретившихся результатов классификатора; true отсутствует.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-080

**Correct answer: B, D, E — The downstream result is an empty list.; Grouping occurs before downstream filtering.; Moving the filter upstream would eliminate the group.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Input classification creates key 0; the downstream filter excludes both elements, leaving an empty group. An upstream filter would remove them before classification. A/C mistake an empty downstream for a missing key.

### Пояснение (Русский)
Классификация создаёт ключ 0; downstream filter исключает оба элемента, оставляя пустую группу. Upstream filter удалил бы их до классификации. A/C путают пустой downstream с отсутствующим ключом.

**Verification expectation:** "[]"; normal completion.

---

## OCP25-J06-081

**Correct answer: A — false**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Upstream filtering removes all elements before grouping, so no group is created.


### Пояснение (Русский)
Upstream filtering удаляет все элементы до группировки, поэтому группа не создаётся.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-082

**Correct answer: A — Compilation fails**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L5 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
collect is a generic poly expression. In a direct call to overloaded PrintStream.print, candidate parameter types feed incompatible inference constraints into the nested teeing/collect invocation; javac 25 reports ambiguity and incompatible bounds. A String assignment gives the collector result an explicit target, so the intended summing/counting merge is 6:3. The numeric alternatives assume the original source compiled.

### Пояснение (Русский)
collect — generic poly expression. При непосредственном вызове перегруженного PrintStream.print типы параметров-кандидатов задают несовместимые ограничения вывода типов вложенного teeing/collect; javac 25 сообщает неоднозначность и несовместимые границы. Присваивание String явно задаёт цель результата collector, поэтому суммирование и подсчёт дают 6:3. Числовые варианты предполагают компиляцию исходного кода.

**Verification expectation:** Compilation failure; typed-result variant prints 6:3.

---

## OCP25-J06-083

**Correct answer: B — Compilation fails**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L5 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
The generic collect result has target-dependent inference, and collectingAndThen introduces another generic result type. The overloaded print invocation fails to resolve the nested poly expression with javac 25. Binding it first to Integer establishes the target; List::size then gives 3. Neither the list output nor zero is the original result because compilation fails.

### Пояснение (Русский)
Результат generic collect зависит от целевого типа, а collectingAndThen добавляет ещё один generic-тип результата. Перегруженный print не разрешает вложенное poly expression в javac 25. Присваивание Integer сначала задаёт цель; List::size возвращает 3. Ни вывод списка, ни ноль не являются результатом исходника, который не компилируется.

**Verification expectation:** Compilation failure; typed-result variant prints 3.

---

## OCP25-J06-084

**Correct answer: A, C, D — The resulting list has size 2.; Parallel reduction can use separate accumulation containers.; The API does not promise that Collectors.toList returns ArrayList.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Ordinary parallel mutable reduction combines independent containers. CONCURRENT is not required; toList specifies neither a concrete list class nor thread safety. B/E confuse parallel execution and shared concurrent storage.

### Пояснение (Русский)
Обычная параллельная mutable reduction объединяет отдельные контейнеры. CONCURRENT не обязателен; toList не гарантирует конкретный класс или thread safety. B/E путают parallel и общее конкурентное хранилище.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J06-085

**Correct answer: D — ab**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java 25 API Collectors, Collector, Stream.reduce

### Explanation (English)
Three-argument collect uses supplier, accumulator and combiner; method-reference return values are discarded for BiConsumer.


### Пояснение (Русский)
Трёхаргументный collect использует supplier, accumulator, combiner; результаты method references отбрасываются для BiConsumer.


**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-086

**Correct answer: A — true**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
ofNullable maps null to empty Optional.


### Пояснение (Русский)
ofNullable преобразует null в пустой Optional.


**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-087

**Correct answer: B — NullPointerException**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
of requires a non-null reference; use ofNullable for nullable values.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
of требует ненулевую ссылку; для nullable используйте ofNullable.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-088

**Correct answer: B — NoSuchElementException**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
get requires a present value and throws NoSuchElementException when empty.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
get требует присутствующее значение и выбрасывает NoSuchElementException при пустоте.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then NoSuchElementException.

---

## OCP25-J06-089

**Correct answer: A, C, E — The output is FA.; The argument to orElse is evaluated eagerly.; Replacing orElse(fallback()) with orElseGet(Test::fallback) would print only A.**

**Topic:** Optional, Primitive Streams · **Difficulty:** L4 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
Method arguments evaluate before invocation, so fallback prints F even with present A. Optional stays present and returns A; a lazy supplier is not called. B/D confuse eager argument evaluation and Optional state.

### Пояснение (Русский)
Аргументы вычисляются до вызова, fallback печатает F даже при A. Optional остаётся present и возвращает A; ленивый supplier не вызывается. B/D путают вычисление аргумента и состояние Optional.

**Verification expectation:** "FA"; normal completion.

---

## OCP25-J06-090

**Correct answer: D — A**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
orElseGet calls its supplier only when empty; present A prevents fallback.


### Пояснение (Русский)
orElseGet вызывает supplier только при пустоте; присутствующее A предотвращает fallback.


**Verification expectation:** "A"; normal completion.

---

## OCP25-J06-091

**Correct answer: A — true**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
Optional.map treats a null mapping result as empty via nullable semantics.


### Пояснение (Русский)
Optional.map трактует null-результат как пустоту через nullable-семантику.


**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-092

**Correct answer: A — NullPointerException**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
Optional.flatMap expects a non-null Optional result, unlike map's nullable value handling.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
Optional.flatMap требует ненулевой Optional-результат, в отличие от nullable-обработки map.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-093

**Correct answer: B — 9**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
filter converts a present nonmatching value into empty; fallback returns 9.


### Пояснение (Русский)
filter превращает присутствующее неподходящее значение в пустое; fallback возвращает 9.


**Verification expectation:** "9"; normal completion.

---

## OCP25-J06-094

**Correct answer: C — [1, 2]**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
Optional.stream emits zero or one value; flatMap removes the empty wrappers.


### Пояснение (Русский)
Optional.stream выдаёт ноль или одно значение; flatMap убирает пустые обёртки.


**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-095

**Correct answer: D — 6:10**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
range excludes upper bound 4; rangeClosed includes it.


### Пояснение (Русский)
range исключает верхнюю границу 4; rangeClosed включает её.


**Verification expectation:** "6:10"; normal completion.

---

## OCP25-J06-096

**Correct answer: D — false**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
An empty primitive stream has no average; returns OptionalDouble.empty.


### Пояснение (Русский)
У пустого примитивного потока нет среднего; возвращается OptionalDouble.empty.


**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-097

**Correct answer: A — [1, 2, 3]**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
boxed converts primitive ints to Integer elements in an object Stream.


### Пояснение (Русский)
boxed преобразует примитивные int в Integer объектного Stream.


**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J06-098

**Correct answer: B — 3**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
mapToInt produces primitive lengths 2 and 1; sum adds them.


### Пояснение (Русский)
mapToInt создаёт примитивные длины 2 и 1; sum складывает.


**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-099

**Correct answer: C — -2147483648**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
IntStream.sum performs int addition and overflows normally; use asLongStream for a wider sum.


### Пояснение (Русский)
IntStream.sum выполняет int-сложение с обычным переполнением; для широкой суммы используйте asLongStream.


**Verification expectation:** "-2147483648"; normal completion.

---

## OCP25-J06-100

**Correct answer: C — 2147483648**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java 25 API Optional, IntStream, LongStream, DoubleStream

### Explanation (English)
Widening elements before summation performs the addition in long and preserves the mathematical sum.


### Пояснение (Русский)
Расширение элементов до суммирования выполняет сложение в long и сохраняет математическую сумму.


**Verification expectation:** "2147483648"; normal completion.

---

## OCP25-J06-101

**Correct answer: A, B, D — The output is [[1, 2], [3, 4], [5]].; The final partial window is retained.; Each emitted window is unmodifiable.**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
windowFixed emits disjoint groups and keeps a short final group; each group is unmodifiable. C describes windowSliding, E is false because Gatherers became standard in 24.

### Пояснение (Русский)
windowFixed выдаёт неперекрывающиеся группы, сохраняя короткую последнюю; каждая неизменяема. C описывает windowSliding, E неверно: Gatherers стабильны с 24.

**Verification expectation:** "[[1, 2], [3, 4], [5]]"; normal completion.

---

## OCP25-J06-102

**Correct answer: A — [[1, 2], [2, 3], [3, 4]]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
Sliding windows overlap, dropping oldest and adding next element; no trailing shrinking windows.


### Пояснение (Русский)
Скользящие окна перекрываются, удаляя старейший и добавляя следующий элемент; уменьшающихся хвостовых окон нет.


**Verification expectation:** "[[1, 2], [2, 3], [3, 4]]"; normal completion.

---

## OCP25-J06-103

**Correct answer: B — [[1, 2]]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
When the nonempty stream is shorter than window size, one window with all elements is emitted.


### Пояснение (Русский)
Если непустой поток короче окна, выдаётся одно окно со всеми элементами.


**Verification expectation:** "[[1, 2]]"; normal completion.

---

## OCP25-J06-104

**Correct answer: B — 0**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
Empty input yields no fixed windows, not one empty window.


### Пояснение (Русский)
Пустой вход не выдаёт фиксированных окон, а не одно пустое окно.


**Verification expectation:** "0"; normal completion.

---

## OCP25-J06-105

**Correct answer: C — IllegalArgumentException**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
Window size must be at least one; validation occurs when creating the gatherer.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
Размер окна должен быть минимум один; валидация при создании gatherer.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J06-106

**Correct answer: D — UnsupportedOperationException**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
Each window is an unmodifiable list, independent of the terminal collection's mutability.
The uncaught exception prevents normal completion; output-only and compile-error alternatives are incorrect.

### Пояснение (Русский)
Каждое окно — неизменяемый список независимо от изменяемости терминальной коллекции.
Неперехваченное исключение препятствует нормальному завершению; варианты только вывода и ошибки компиляции неверны.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J06-107

**Correct answer: A — [1, 3, 6]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
scan emits each accumulated prefix after consuming an input; initial zero is not emitted.


### Пояснение (Русский)
scan выдаёт каждый накопленный префикс после входа; начальный ноль не выдаётся.


**Verification expectation:** "[1, 3, 6]"; normal completion.

---

## OCP25-J06-108

**Correct answer: A — [6]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
fold emits a single final accumulated value as an intermediate stream element, unlike scan.


### Пояснение (Русский)
fold выдаёт одно итоговое накопленное значение как промежуточный элемент потока, в отличие от scan.


**Verification expectation:** "[6]"; normal completion.

---

## OCP25-J06-109

**Correct answer: B — [6, 2, 4]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
mapConcurrent performs work concurrently but preserves encounter order by contract.


### Пояснение (Русский)
mapConcurrent выполняет работу конкурентно, но по контракту сохраняет порядок обхода.


**Verification expectation:** "[6, 2, 4]"; normal completion.

---

## OCP25-J06-110

**Correct answer: C — 4**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java 25 API Gatherer/Gatherers; JEP 485

### Explanation (English)
The gatherer remains intermediate, producing two windows; downstream maps sizes 2,2 then sums. Standard Java 21 has no gather/Gatherers API.


### Пояснение (Русский)
Gatherer остаётся промежуточным, создаёт два окна; downstream получает размеры 2,2 и суммирует. В стандартной Java 21 gather/Gatherers отсутствует.


**Verification expectation:** "4"; normal completion.
