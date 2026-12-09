# J04 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See module guide for sources.

## OCP25-J04-001

**Correct answer: A — 1:2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Fields are selected by compile-time reference type, not runtime class. Cast changes the selected field.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Поля выбираются по типу ссылки при компиляции, не по runtime-классу. Cast меняет выбранное поле.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J04-002

**Correct answer: B — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Instance overriding dispatches on the actual B object, even through an A reference.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Override экземпляра диспетчеризуется по фактическому B даже через ссылку A.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-003

**Correct answer: C — 1:2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Static methods are hidden, not overridden; the compile-time qualifier type chooses A.f or B.f.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Static-методы скрываются, а не переопределяются; тип квалификатора выбирает A.f или B.f.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J04-004

**Correct answer: C — 1**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
A private method is not inherited or overridden. A.g invokes A.f; B.f is unrelated.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Private-метод не наследуется и не переопределяется. A.g вызывает A.f; B.f независим.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J04-005

**Correct answer: D — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
super.f explicitly calls A's implementation, not virtual redispatch to B. Addition yields 2.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
super.f явно вызывает реализацию A, не повторную диспетчеризацию B. Сложение даёт 2.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-006

**Correct answer: A — Compilation fails**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Member lookup uses declared type A, which has no g. Runtime subtype cannot introduce compile-time members.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Поиск члена использует объявленный A, где нет g. Runtime-подтип не добавляет доступные при компиляции члены.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-007

**Correct answer: B — 3**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
The downcast is valid and succeeds because the runtime object is B; g is then accessible.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Нисходящий cast допустим и успешен: объект B; g становится доступен.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-008

**Correct answer: B — ClassCastException before any output**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
The reference cast is legal at compile time but an actual A object is not a B. It fails before print.
Normal completion alternatives are invalid; the uncaught exception interrupts execution.

### Пояснение (Русский)
Cast допустим при компиляции, но фактический A не B. Ошибка до вывода.
Варианты нормального завершения неверны; неперехваченное исключение прерывает исполнение.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J04-009

**Correct answer: C — true**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Casting a null reference to a compatible reference type succeeds and yields null.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Cast null-ссылки к совместимому ссылочному типу успешен и даёт null.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-010

**Correct answer: D — false**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
A reference of type A can denote C, making the test legal. The actual B is not C, so false.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Ссылка A может обозначать C, проверка допустима. Фактический B не C, поэтому false.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J04-011

**Correct answer: A — Compilation fails**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Sibling class types are not cast-convertible directly; the compiler rejects B-to-C cast.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Типы классов-соседей не приводимы напрямую; компилятор запрещает B-to-C.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-012

**Correct answer: A — ClassCastException before any output**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
The intermediate A cast makes the second cast statically legal, but the actual B remains incompatible with C.
Normal completion alternatives are invalid; the uncaught exception interrupts execution.

### Пояснение (Русский)
Промежуточный cast к A делает второй допустимым статически, но фактический B несовместим с C.
Варианты нормального завершения неверны; неперехваченное исключение прерывает исполнение.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J04-013

**Correct answer: B — AB**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Each invocation dispatches according to that element's actual class; array component type A does not suppress overriding.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Каждый вызов диспетчеризуется по классу элемента; компонентный тип A не отменяет override.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J04-014

**Correct answer: C — ArrayStoreException before any output**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Arrays are covariant and reified. The runtime B[] rejects storage of an A object.
Normal completion alternatives are invalid; the uncaught exception interrupts execution.

### Пояснение (Русский)
Массивы ковариантны и reified. Runtime B[] запрещает запись объекта A.
Варианты нормального завершения неверны; неперехваченное исключение прерывает исполнение.

**Verification expectation:** "" then ArrayStoreException.

---

## OCP25-J04-015

**Correct answer: D — true**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Null is a valid value in any reference array, including a B[] viewed as A[].
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Null допустим в любом ссылочном массиве, включая B[] через A[].
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-016

**Correct answer: D — 1:2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
A.f is inherited and its body refers to A.x. The cast selects B.x only at the separate field access.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
A.f наследуется, его тело обращается к A.x. Cast выбирает B.x лишь при отдельном чтении поля.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J04-017

**Correct answer: A — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Inherited g invokes a virtual f on this, so B.f executes, unlike field selection or private method invocation.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Унаследованный g вызывает виртуальный f на this, выполняется B.f, в отличие от выбора поля или private.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-018

**Correct answer: B — B**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
C inherits the closest implementation B.f. The declared A type controls availability, not virtual target.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
C наследует ближайшую реализацию B.f. Тип A определяет доступность, не виртуальную цель.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-019

**Correct answer: C — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
Upcasting changes the static reference type but not object identity or virtual dispatch.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Upcast меняет статический тип ссылки, не идентичность объекта и не виртуальную диспетчеризацию.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-020

**Correct answer: C — 1**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.2,8.4.8,15.11,15.12

### Explanation (English)
The second assignment changes which object the reference denotes; dispatch now targets A.f.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Второе присваивание меняет объект ссылки; диспетчеризация теперь выбирает A.f.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J04-021

**Correct answer: D — L**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Strict primitive widening wins before boxing or varargs phases.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Строгое расширение примитива предшествует boxing и varargs.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "L"; normal completion.

---

## OCP25-J04-022

**Correct answer: A — I**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Exact reference match Integer is most specific in strict invocation; unboxing is considered later.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Точное ссылочное совпадение Integer наиболее специфично на строгой фазе; распаковка позже.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J04-023

**Correct answer: B — O**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Reference widening to Object works in strict phase; unboxing to int is loose phase.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Расширение ссылки до Object доступно строго; распаковка до int относится к loose-фазе.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "O"; normal completion.

---

## OCP25-J04-024

**Correct answer: B — I**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Boxing in fixed-arity loose invocation precedes variable-arity applicability.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Упаковка в loose-вызове фиксированной арности предшествует varargs.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J04-025

**Correct answer: C — VIV**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Zero arguments use varargs; one int selects fixed arity int; an int[] selects the array form.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Ноль аргументов использует varargs; один int выбирает int; int[] выбирает массивную форму.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "VIV"; normal completion.

---

## OCP25-J04-026

**Correct answer: D — S**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
String is more specific than Object for null; passing null does not dereference it.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
String более специфичен, чем Object для null; передача null не разыменовывает его.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "S"; normal completion.

---

## OCP25-J04-027

**Correct answer: A — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Both methods accept null but neither parameter is more specific; ambiguity is compile-time.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Оба метода принимают null, но типы несравнимы; неоднозначность при компиляции.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-028

**Correct answer: A — S**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
The explicit String cast constrains applicable methods and selects f(String).
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Явный cast к String ограничивает применимые методы и выбирает f(String).
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "S"; normal completion.

---

## OCP25-J04-029

**Correct answer: B — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Invocation conversion does not implicitly narrow an int constant to short, unlike assignment context.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Преобразование вызова не сужает int-константу до short неявно, в отличие от присваивания.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-030

**Correct answer: C — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Each overload is more specific in one parameter only; neither dominates the other for two ints.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Каждая перегрузка более специфична только по одному параметру; ни одна не превосходит другую для двух int.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-031

**Correct answer: D — AO**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Overload lookup through A sees only f(Object). B.f(String) is an overload, not an override of that signature.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Поиск перегрузки через A видит лишь f(Object). B.f(String) — перегрузка, не override этой сигнатуры.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "AO"; normal completion.

---

## OCP25-J04-032

**Correct answer: D — BOBS**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
First overload chosen is A.f(Object), dispatched to B.f(Object); the B-typed cast enables f(String) for the second call.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Первая перегрузка A.f(Object) диспетчеризуется в B.f(Object); cast к B открывает f(String) во втором вызове.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "BOBS"; normal completion.

---

## OCP25-J04-033

**Correct answer: A — 2**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Covariant reference return Integer is allowed for overriding Number. Runtime dispatch returns 2.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Ковариантный ссылочный результат Integer допустим вместо Number. Runtime-диспетчеризация возвращает 2.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-034

**Correct answer: B — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Primitive returns must match for override; widening return int to long is not covariance.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Примитивные возвращаемые типы должны совпадать при override; расширение int до long не ковариантность.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-035

**Correct answer: C — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Overriding cannot reduce accessibility from public to protected.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Override не может уменьшить доступность с public до protected.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-036

**Correct answer: C — B**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
An override may widen accessibility; B.f executes.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Override может расширять доступность; выполняется B.f.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-037

**Correct answer: D — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
Final instance methods cannot be overridden; same signature is rejected.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Final instance-методы нельзя переопределять; одинаковая сигнатура запрещена.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-038

**Correct answer: A — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
An override cannot broaden checked exceptions beyond the overridden declaration; Exception is broader than IOException.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Override не может расширить проверяемые исключения; Exception шире IOException.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-039

**Correct answer: B — B**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
The override may remove a checked exception. With B static type the call requires no handling.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Override может убрать checked exception. При статическом типе B обработка не требуется.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-040

**Correct answer: B — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 8.4.8,8.4.9,15.12

### Explanation (English)
A subclass cannot replace an inherited static method with an instance method of the same signature.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Подкласс не может заменить унаследованный static-метод instance-методом той же сигнатуры.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-041

**Correct answer: C — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
An abstract class cannot be instantiated directly; new requires a concrete class or valid anonymous subclass.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Абстрактный класс нельзя создавать напрямую; new требует конкретный класс или допустимый анонимный подкласс.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-042

**Correct answer: D — AB**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
An abstract superclass can have a constructor; it runs while constructing a concrete subclass.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Абстрактный родитель может иметь конструктор; он выполняется при создании конкретного подкласса.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J04-043

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
A concrete subclass must implement inherited abstract methods unless another concrete implementation satisfies them.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Конкретный подкласс обязан реализовать абстрактные методы, если нет подходящей конкретной реализации.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-044

**Correct answer: A — 4**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
An abstract intermediate class may defer implementation; concrete C supplies it.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Абстрактный промежуточный класс может отложить реализацию; конкретный C предоставляет её.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J04-045

**Correct answer: B — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
abstract requires a future implementation; final forbids overriding. The modifiers are incompatible.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
abstract требует будущей реализации, final запрещает override. Модификаторы несовместимы.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-046

**Correct answer: C — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
An abstract method must be implementable by a subclass; private abstract is illegal.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Абстрактный метод должен допускать реализацию подклассом; private abstract запрещён.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-047

**Correct answer: D — 3**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Interface fields are implicitly public static final; initialized constant N can be read via I.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Поля интерфейса неявно public static final; константа N читается через I.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-048

**Correct answer: D — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Interface fields are final, so increment attempts illegal reassignment.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Поля интерфейса final, инкремент пытается незаконно переприсвоить.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-049

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Interface fields require initializers; a blank interface final field is not allowed.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Поля интерфейса требуют инициализаторы; пустое final-поле интерфейса запрещено.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-050

**Correct answer: B — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Interface abstract f is public; package-private implementation reduces access.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Абстрактный f интерфейса public; package-private реализация уменьшает доступ.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-051

**Correct answer: C — I**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
A concrete class inherits an applicable default implementation without overriding it.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Конкретный класс наследует применимую default-реализацию без override.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J04-052

**Correct answer: C — P**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
A concrete superclass method takes precedence over an interface default.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Конкретный метод родительского класса имеет приоритет над default интерфейса.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "P"; normal completion.

---

## OCP25-J04-053

**Correct answer: D — J**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
The more specific subinterface J default overrides I.f.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Более специфичный default подинтерфейса J переопределяет I.f.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "J"; normal completion.

---

## OCP25-J04-054

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Unrelated defaults of the same signature conflict; A must explicitly resolve them.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Несвязанные default одной сигнатуры конфликтуют; A обязан явно разрешить конфликт.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-055

**Correct answer: B — IJ**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
The override resolves the conflict and calls each direct superinterface's default explicitly.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Override разрешает конфликт и явно вызывает default каждого непосредственного суперинтерфейса.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "IJ"; normal completion.

---

## OCP25-J04-056

**Correct answer: B — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Interface static methods are not inherited by implementing classes; use I.f().
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Static-методы интерфейса не наследуются реализующим классом; используйте I.f().
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-057

**Correct answer: C — 2**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
A default method can call a private interface helper; A inherits f but not h.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Default-метод может вызвать private helper интерфейса; A наследует f, не h.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-058

**Correct answer: D — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Private interface methods are not inherited or accessible through an implementing class.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Private-методы интерфейса не наследуются и недоступны через реализующий класс.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-059

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
A default method cannot be override-equivalent to a non-private Object method such as toString.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Default-метод не может быть override-equivalent не-private методу Object, например public toString.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-060

**Correct answer: A — A**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
Interface reference enables the declared f, and runtime dispatch selects A's public implementation.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Ссылка интерфейса открывает f, runtime-диспетчеризация выбирает public-реализацию A.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J04-061

**Correct answer: B — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
B is explicitly permitted and final, satisfying sealed direct subclass rules.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
B явно разрешён и final, выполняя правила непосредственного подкласса sealed.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-062

**Correct answer: C — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
A permitted direct subclass must be final, sealed or non-sealed (unless implicitly final/sealed). Ordinary B lacks the modifier.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Разрешённый непосредственный подкласс должен быть final, sealed или non-sealed (кроме неявных случаев). У B модификатора нет.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-063

**Correct answer: D — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
Non-sealed B reopens inheritance. C is indirect and need not appear in A's permits list.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Non-sealed B снова открывает наследование. C косвенный и не должен входить в permits A.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-064

**Correct answer: D — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
C directly extends A but is not permitted. Being final does not override permits.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
C непосредственно наследует A, но не разрешён. Final не отменяет permits.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-065

**Correct answer: A — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
non-sealed is permitted only with a sealed direct superclass or superinterface.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
non-sealed допустим только при sealed непосредственном родителе или интерфейсе.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-066

**Correct answer: B — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
A final class cannot be extended even by an indirect descendant of a sealed hierarchy.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Final-класс нельзя наследовать даже косвенному потомку sealed-иерархии.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-067

**Correct answer: C — 2**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
Record R is implicitly final, satisfying the permitted implementation requirement.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Record R неявно final, удовлетворяет требованиям разрешённой реализации.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-068

**Correct answer: C — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
An enum without constant-specific class bodies is implicitly final and can implement a sealed interface when permitted.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Enum без собственных тел констант неявно final и может реализовать sealed-интерфейс, если разрешён.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-069

**Correct answer: D — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
Non-sealed J permits further implementing classes; A implements I transitively.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Non-sealed J разрешает дальнейшие реализации; A транзитивно реализует I.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-070

**Correct answer: A — 6**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
All permitted final implementations are covered; exhaustive switch needs no default. B yields 6.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Покрыты все разрешённые final-реализации; исчерпывающий switch не требует default. B даёт 6.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J04-071

**Correct answer: B — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
B is uncovered, so the switch expression is not exhaustive even for this actual A input.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
B не покрыт, поэтому switch expression неисчерпывающий даже для данного A.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-072

**Correct answer: B — 3**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
Both nested classes and Test share the enclosing top-level class; private access is allowed here through A. This is not inherited access through B.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Оба вложенных класса и Test имеют общий внешний top-level класс; private-доступ здесь разрешён через A. Это не наследуемый доступ через B.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-073

**Correct answer: C — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
Private field x is not inherited into B; member lookup on B cannot resolve the private member in this form. Cast to A permits access from the enclosing Test.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Private-поле x не наследуется в B; поиск по B не находит его в такой форме. Cast к A разрешает доступ из внешнего Test.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-074

**Correct answer: D — 3**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
A protected member is accessible from the same package; Test and its nested classes share a package.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Protected-член доступен из того же пакета; Test и вложенные классы в одном пакете.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-075

**Correct answer: A — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
When permits is omitted, permitted direct subclasses can be inferred from the same compilation unit. B is such a final subclass.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Если permits отсутствует, непосредственные подклассы выводятся из той же единицы компиляции. B — такой final-подкласс.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-076

**Correct answer: A — 0:1:2**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
During A construction, virtual B.f sees B.x default 0; later B initializer sets 2. Field selection uses A then B static types.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
При конструировании A виртуальный B.f видит B.x=0; затем инициализатор B задаёт 2. Поля выбираются по типам A и B.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "0:1:2"; normal completion.

---

## OCP25-J04-077

**Correct answer: B — 4:5**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Java 25 early own-field assignment lets superclass virtual call see 4; epilogue increments to 5. Java 21 standard rejects the prologue.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Раннее присваивание своего поля в Java 25 даёт виртуальному вызову родителя 4; эпилог увеличивает до 5. Java 21 стандартный режим отклоняет пролог.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "4:5"; normal completion.

---

## OCP25-J04-078

**Correct answer: C — BI**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
First lookup sees Object and boxes int, dispatching B.f(Object). B lookup includes more specific Integer overload during loose invocation.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Первый поиск видит Object и упаковывает int, вызывая B.f(Object). Поиск B включает более специфичный Integer на loose-фазе.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "BI"; normal completion.

---

## OCP25-J04-079

**Correct answer: D — S followed by NullPointerException**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Static f uses A and prints S without dereferencing null; instance g then throws before any G/H output.
Normal completion alternatives are invalid; the uncaught exception interrupts execution.

### Пояснение (Русский)
Static f выбирает A и печатает S без разыменования null; затем instance g вызывает NPE до G/H.
Варианты нормального завершения неверны; неперехваченное исключение прерывает исполнение.

**Verification expectation:** "S" then NullPointerException.

---

## OCP25-J04-080

**Correct answer: D — BA**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Interface call dispatches B.f; super.f calls A.f, not I's default. Concatenation yields BA.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Вызов интерфейса диспетчеризуется B.f; super.f вызывает A.f, не default I. Конкатенация BA.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "BA"; normal completion.

---

## OCP25-J04-081

**Correct answer: A — 3**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
A redeclares the inherited default abstract, so concrete B must implement it. Runtime dispatch selects B.f.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
A переобъявляет default абстрактным, B обязан реализовать. Runtime-диспетчеризация выбирает B.f.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-082

**Correct answer: B — Compilation fails**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Checked-exception analysis uses the compile-time selected declaration A.f. Its IOException must be handled even though B.f throws none.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Анализ checked exceptions использует объявление A.f при компиляции. IOException требует обработки, хотя B.f его не объявляет.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-083

**Correct answer: C — Compilation fails**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Declared A.f return is Number; runtime covariant B result does not change compile-time expression type. Assignment to Integer needs a cast.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Объявленный результат A.f — Number; ковариантный runtime B не меняет тип выражения. Для Integer нужен cast.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-084

**Correct answer: C — SB**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
First null overload selects String, inherited unchanged by B. Explicit Object cast selects f(Object), overridden by B.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Первая перегрузка null выбирает String, унаследованный без изменений. Cast к Object выбирает f(Object), переопределённый B.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "SB"; normal completion.

---

## OCP25-J04-085

**Correct answer: D — 1:4**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Static hiding selects A.f while virtual dispatch selects B.g. The two rules operate independently.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Static hiding выбирает A.f, виртуальная диспетчеризация B.g. Правила независимы.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "1:4"; normal completion.

---

## OCP25-J04-086

**Correct answer: A — 1**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Sealed hierarchy is covered by unguarded A/B patterns; nested unconditional String binds null and guard succeeds. Selector itself is non-null.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Sealed-иерархия покрыта шаблонами A/B без guard; вложенный безусловный String связывает null, guard успешен. Селектор ненулевой.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J04-087

**Correct answer: B — NullPointerException before any output**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Sealed coverage is exhaustive, but does not cover a null selector without case null.
Normal completion alternatives are invalid; the uncaught exception interrupts execution.

### Пояснение (Русский)
Sealed-покрытие исчерпывающее, но не обрабатывает null-селектор без case null.
Варианты нормального завершения неверны; неперехваченное исключение прерывает исполнение.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J04-088

**Correct answer: B — AB**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
A.g calls its private A.f, which is not overridden; separate B.f call prints B.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
A.g вызывает private A.f, который не переопределён; отдельный вызов B.f печатает B.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J04-089

**Correct answer: C — B**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Varargs and array parameters have the same signature. Invocation uses A's varargs declaration, then dispatches B's array-parameter override.
The other output alternatives do not follow the stated selection/dispatch rule; the source compiles.

### Пояснение (Русский)
Varargs и массив имеют одинаковую сигнатуру. Вызов использует varargs объявления A, затем диспетчеризуется в override B с массивом.
Остальные варианты вывода не следуют из указанного правила выбора/диспетчеризации; код компилируется.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-090

**Correct answer: D — Compilation fails**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
B's override is fixed arity (not varargs). Lookup through B does not allow two int arguments; via A reference the previous form works.
All runtime alternatives are invalid because compilation fails.

### Пояснение (Русский)
Override B фиксированной арности (не varargs). Поиск через B не допускает два int; через ссылку A предыдущая форма работает.
Все варианты исполнения неверны, поскольку компиляция не проходит.

**Verification expectation:** Compilation failure.
