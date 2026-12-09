# J04 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See module guide for sources.

## OCP25-J04-001

**Correct answer: A, B, E — The output is 1:2.; The first field read resolves through A.; Field hiding is not virtual overriding.**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 15.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.11.1)

### Explanation (English)
A a selects A.x=1; ((B)a) selects B.x=2 without changing the object. A,B,E true; C uses virtual dispatch for fields; D confuses casting with changing runtime class.

### Пояснение (Русский)
A a выбирает A.x=1; ((B)a) выбирает B.x=2 без изменения объекта. A,B,E верны; C переносит virtual dispatch на поля; D путает cast со сменой класса.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J04-002

**Correct answer: B — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
A declares f, so lookup succeeds. The actual B object overrides f and returns 2. A rejects legal override; C uses static binding; D invents a default return.

### Пояснение (Русский)
A объявляет f, поиск успешен. Фактический B переопределяет f и возвращает 2. A отвергает override; C использует статическое связывание; D придумывает default.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-003

**Correct answer: C — 1:2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.4.8.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.2)

### Explanation (English)
Static methods hide rather than override: a.f resolves A.f=1, ((B)a).f resolves B.f=2. A ignores the cast; B rejects legal hiding; D uses runtime dispatch.

### Пояснение (Русский)
Static methods скрываются, не переопределяются: a.f — A.f=1, ((B)a).f — B.f=2. A игнорирует cast; B запрещает hiding; D использует runtime dispatch.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J04-004

**Correct answer: C — 1**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 8.4.8.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.1)

### Explanation (English)
Private A.f is not inherited or overridden. A.g invokes its own f, returning 1. B.f is independent. A invents default; B rejects legal declarations; D wrongly dispatches private f.

### Пояснение (Русский)
Private A.f не наследуется и не переопределяется. A.g вызывает свой f, возвращая 1. B.f независим. A придумывает default; B запрещает объявления; D неверно диспетчеризует private f.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J04-005

**Correct answer: D — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
super.f invokes A.f directly and returns 1; B adds 1. A omits addition; B assumes recursion; C rejects a legal super call.

### Пояснение (Русский)
super.f непосредственно вызывает A.f и возвращает 1; B добавляет 1. A пропускает сложение; B предполагает рекурсию; C отвергает super.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-006

**Correct answer: A — Compilation fails**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.1)

### Explanation (English)
Lookup starts at static A, which has no g. B's runtime class cannot expand the compile-time method set. B assumes runtime lookup; C confuses f and g; D invents a cast.

### Пояснение (Русский)
Поиск начинается со статического A, где нет g. Runtime-класс B не расширяет набор методов на этапе компиляции. B предполагает runtime lookup; C путает f и g; D придумывает cast.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-007

**Correct answer: B — 3**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.5)

### Explanation (English)
The A-to-B cast is legal and succeeds for the actual B object. The resulting static type exposes g=3. A rejects the cast; C invents default; D assumes the runtime object is not B.

### Пояснение (Русский)
Cast A→B допустим и успешен для фактического B. Новый статический тип открывает g=3. A отвергает cast; C придумывает default; D считает объект не B.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-008

**Correct answer: B — ClassCastException before any output**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 5.1.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.6)

### Explanation (English)
Narrowing A to B is statically possible, but new A() is not a B. ClassCastException occurs before print. A confuses possible conversion with guaranteed success; C ignores the check; D assumes null.

### Пояснение (Русский)
Narrowing A→B статически возможен, но new A() не B. ClassCastException до print. A путает допустимость с гарантией успеха; C игнорирует проверку; D предполагает null.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J04-009

**Correct answer: C — true**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 5.1.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.6)

### Explanation (English)
A reference cast preserves null; no incompatible object exists. b==null is true. A treats null as a wrong type; B invents dereference; D assumes a cast creates an instance.

### Пояснение (Русский)
Cast ссылочного типа сохраняет null; несовместимого объекта нет. b==null true. A считает null неверным типом; B придумывает разыменование; D считает cast созданием экземпляра.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-010

**Correct answer: D — false**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
Static A may denote C, making instanceof legal. Actual B is not C, so false. A confuses common superclass with membership; B treats instanceof as a throwing cast; C uses initializer rather than static type.

### Пояснение (Русский)
Статический A может обозначать C, поэтому instanceof допустим. Фактический B не C, false. A путает общий суперкласс с принадлежностью; B считает instanceof выбрасывающим cast; C опирается на инициализатор вместо статического типа.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J04-011

**Correct answer: A — Compilation fails**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.5)

### Explanation (English)
Sibling classes B and C are disjoint in this single-inheritance hierarchy; direct cast is rejected. B assumes acceptance; C,D predict runtime errors. A cast through A would change compile-time legality, not the actual object.

### Пояснение (Русский)
Соседние классы B и C несовместимы в иерархии одиночного наследования; прямой cast отклоняется. B предполагает успех; C,D предсказывают runtime. Cast через A изменил бы допустимость при компиляции, не объект.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-012

**Correct answer: A — ClassCastException before any output**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.5)

### Explanation (English)
The inner B-to-A cast widens; the outer A-to-C cast is a legal narrowing conversion. At runtime the object remains B and fails C's check. B assumes success; C ignores intermediate static type; D assumes null.

### Пояснение (Русский)
Внутренний B→A расширяет тип; внешний A→C допустим как narrowing. Runtime-объект остаётся B и не проходит проверку C. B предполагает успех; C игнорирует промежуточный тип; D предполагает null.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J04-013

**Correct answer: B — AB**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
A[] holds an A and a B in order. Each f dispatches by actual object, printing A then B. A rejects valid subtype elements; C uses static binding; D assumes all elements are B.

### Пояснение (Русский)
A[] содержит A и B по порядку. Каждый f диспетчеризуется по объекту, вывод AB. A запрещает subtype elements; C использует static binding; D считает все элементы B.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J04-014

**Correct answer: A, B, D — The assignment compiles.; The runtime array type is B[].; ArrayStoreException is thrown.**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L4 · **JLS:** 10.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10.5)

### Explanation (English)
A[] may reference B[] by covariance. Writing new A() passes static checking but fails reified runtime component checking. A,B,D true; C ignores exception before print; E assumes reference assignment changes array class.

### Пояснение (Русский)
A[] может ссылаться на B[] по ковариантности. Запись new A() проходит типизацию, но не runtime-проверку компонента. A,B,D верны; C игнорирует исключение до print; E считает присваивание сменой класса массива.

**Verification expectation:** "" then ArrayStoreException.

---

## OCP25-J04-015

**Correct answer: D — true**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 10.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10.5)

### Explanation (English)
Null is compatible with any reference array component, including B. The store succeeds and comparison is true. A denies the stored null; B applies a mismatch check to null; C rejects valid covariance.

### Пояснение (Русский)
Null совместим с любым ссылочным компонентом, включая B. Запись успешна, сравнение true. A отрицает null; B применяет проверку несовместимости к null; C отвергает ковариантность.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-016

**Correct answer: D — 1:2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 15.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.11.1)

### Explanation (English)
Inherited A.f reads A.x because its body was compiled in A. B hides that field with a separate x=2, selected by the cast. D 1:2; A uses virtual fields; B ignores cast; C rejects hiding.

### Пояснение (Русский)
Унаследованный A.f читает A.x, тело скомпилировано в A. B скрывает поле отдельным x=2, выбираемым cast. D 1:2; A применяет виртуальные поля; B игнорирует cast; C запрещает hiding.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J04-017

**Correct answer: A — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
g is inherited from A, but its internal virtual f call dispatches to B.f on this B object. A 2 correct; B treats the lexical class as the runtime receiver; C invents default; D rejects valid inheritance.

### Пояснение (Русский)
g наследуется из A, но внутренний виртуальный f вызывает B.f на этом B. A 2 верно; B считает лексический класс runtime receiver; C придумывает default; D отвергает наследование.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-018

**Correct answer: B — B**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
C inherits B.f, the most specific implementation in its class hierarchy. Printing B does not require C to redeclare f. A rejects inheritance; C selects A.f; D invents a C implementation.

### Пояснение (Русский)
C наследует B.f, наиболее специфичную реализацию в иерархии. Для вывода B не требуется повторное объявление. A отвергает наследование; C выбирает A.f; D придумывает C.f.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-019

**Correct answer: C — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
Upcasting B to A changes the static type, not runtime dispatch. f remains overridden by B, returning 2. A invents a failed widening cast; B rejects valid syntax; D assumes cast bypasses override. Only a suitable super call bypasses it.

### Пояснение (Русский)
Upcast B→A меняет статический тип, не dynamic dispatch. f остаётся переопределён B, возвращает 2. A придумывает сбой widening cast; B отвергает синтаксис; D считает cast обходом override. Для обхода нужен подходящий super-вызов.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-020

**Correct answer: C — 1**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
a is reassigned to a new A object before the invocation. Runtime dispatch uses that object, so 1. D uses the old B reference; A invents default; B rejects assignment.

### Пояснение (Русский)
a переназначается на новый A до вызова. Dispatch использует этот объект, результат 1. D использует старую B-ссылку; A придумывает default; B отвергает присваивание.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J04-021

**Correct answer: D — L**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
int→long is applicable in phase 1 (strict invocation). Boxing to Integer needs phase 2, packing int... phase 3. Phase 1 wins, printing L. A,B choose later phases; C assumes ambiguity.

### Пояснение (Русский)
int→long применим на фазе 1 (strict invocation). Boxing Integer — фаза 2, упаковка int... — фаза 3. Побеждает фаза 1, L. A,B выбирают поздние фазы; C предполагает неоднозначность.

**Verification expectation:** "L"; normal completion.

---

## OCP25-J04-022

**Correct answer: A — I**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
Integer argument makes f(Integer) and f(Object) applicable in phase 1; Integer is more specific. f(int) needs unboxing in phase 2. A I correct; B chooses less specific; C chooses later phase; D assumes ambiguity.

### Пояснение (Русский)
Аргумент Integer делает f(Integer) и f(Object) применимыми на фазе 1; Integer специфичнее. f(int) требует unboxing на фазе 2. A I верно; B выбирает менее специфичный; C — позднюю фазу; D предполагает неоднозначность.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J04-023

**Correct answer: A, C — The output is O.; Reference widening is applicable in strict invocation.**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
Integer→Object widening is strict; unboxing to int is loose. A,C true: f(Object) wins before unboxing is considered. B,D prioritize later phase; E wrongly uses runtime numeric value.

### Пояснение (Русский)
Integer→Object widening — strict; unboxing в int — loose. A,C верны: f(Object) побеждает до unboxing. B,D приоритизируют позднюю фазу; E ошибочно использует runtime-значение.

**Verification expectation:** "O"; normal completion.

---

## OCP25-J04-024

**Correct answer: B — I**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
No phase-1 overload accepts a single int. Phase 2 boxes to Integer; phase 3 could pack long..., but is not reached. B I correct; A ignores call; C prioritizes varargs; D assumes no applicable method.

### Пояснение (Русский)
Нет phase-1 перегрузки для одного int. Фаза 2 упаковывает Integer; фаза 3 могла бы собрать long..., но не достигается. B I верно; A игнорирует вызов; C приоритизирует varargs; D считает методы неприменимыми.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J04-025

**Correct answer: C — VIV**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
f() requires variable arity V; f(1) matches fixed int I in phase 1; f(new int[]{1}) matches the int[] parameter in fixed-arity mode V. C VIV; A assumes all int; B rejects legal calls; D ignores phase priority.

### Пояснение (Русский)
f() требует variable arity V; f(1) совпадает с fixed int I на фазе 1; f(new int[]{1}) подходит int[] в fixed-arity mode V. C VIV; A предполагает везде int; B отвергает вызовы; D игнорирует приоритет фаз.

**Verification expectation:** "VIV"; normal completion.

---

## OCP25-J04-026

**Correct answer: D — S**

**Topic:** Overloading & Overriding · **Difficulty:** L2 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
Null is compatible with both reference types, and String is more specific than Object. f(String) prints S without dereferencing it. A selects less specific; B invents dereference; C assumes ambiguity.

### Пояснение (Русский)
Null совместим с обоими ссылочными типами, String специфичнее Object. f(String) печатает S без разыменования. A выбирает менее специфичный; B придумывает dereference; C предполагает неоднозначность.

**Verification expectation:** "S"; normal completion.

---

## OCP25-J04-027

**Correct answer: A — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
String and Integer are unrelated reference parameter types, both accept null, neither is more specific. Compile-time ambiguity. B assumes arbitrary selection; C,D predict runtime. Cast null to one type to resolve.

### Пояснение (Русский)
String и Integer — несвязанные ссылочные параметры, оба принимают null, ни один не специфичнее. Неоднозначность компиляции. B предполагает произвольный выбор; C,D предсказывают runtime. Cast null к одному типу решает проблему.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-028

**Correct answer: A — S**

**Topic:** Overloading & Overriding · **Difficulty:** L2 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
(String)null has static type String; only f(String) is applicable. The body prints S and does not dereference null. B selects incompatible Integer; C ignores cast; D invents dereference.

### Пояснение (Русский)
(String)null имеет статический String; применим только f(String). Тело печатает S без разыменования. B выбирает несовместимый Integer; C игнорирует cast; D придумывает dereference.

**Verification expectation:** "S"; normal completion.

---

## OCP25-J04-029

**Correct answer: B — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 5.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.3)

### Explanation (English)
Invocation conversion does not include implicit narrowing of an int constant to short, unlike certain assignment contexts. f(1) fails. A predicts runtime arithmetic; C assumes assignment conversion; D assumes execution. f((short)1) works.

### Пояснение (Русский)
Invocation conversion не включает неявное сужение int-константы до short, в отличие от некоторых assignment contexts. f(1) не компилируется. A предсказывает runtime arithmetic; C переносит assignment conversion; D предполагает выполнение. f((short)1) работает.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-030

**Correct answer: C — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
Both overloads apply by strict conversion: one widens the second int, the other the first. Neither is more specific in both parameter positions. C compile-time ambiguity; A,B predict runtime; D assumes tie-breaking by parameter order.

### Пояснение (Русский)
Обе перегрузки применимы strict: одна расширяет второй int, другая первый. Ни одна не специфичнее по обоим параметрам. C неоднозначность компиляции; A,B предсказывают runtime; D предполагает выбор по порядку параметров.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-031

**Correct answer: D — AO**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 15.12.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.1)

### Explanation (English)
A exposes only f(Object). B's f(String) is an overload, not an override of f(Object). The selected A.f(Object) has no B override; AO. A uses runtime overload selection; B rejects legal widening; C ignores print.

### Пояснение (Русский)
A открывает только f(Object). B.f(String) — overload, не override f(Object). Выбранный A.f(Object) не переопределён B; AO. A использует runtime-выбор перегрузки; B отвергает widening; C игнорирует print.

**Verification expectation:** "AO"; normal completion.

---

## OCP25-J04-032

**Correct answer: A, B, C — The output is BOBS.; The first signature is A.f(Object).; The first call dispatches to B.f(Object).**

**Topic:** Overloading & Overriding · **Difficulty:** L4 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
First call resolves A.f(Object), then dispatches B.f(Object) printing BO. Cast exposes B.f(String) for the second call, printing BS. A,B,C true; D falsely requires a cast for override; E confuses overload selection with dispatch.

### Пояснение (Русский)
Первый вызов разрешает A.f(Object), затем dispatch B.f(Object), вывод BO. Cast открывает B.f(String) во втором вызове, вывод BS. A,B,C верны; D ошибочно требует cast для override; E путает выбор перегрузки с dispatch.

**Verification expectation:** "BOBS"; normal completion.

---

## OCP25-J04-033

**Correct answer: A — 2**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 8.4.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.5)

### Explanation (English)
Integer is a subtype of Number, so the override has a covariant return type. a.f dispatches B.f and returns boxed 2. B uses static binding; C rejects valid covariance; D invents cast failure.

### Пояснение (Русский)
Integer — подтип Number, override имеет covariant return. a.f вызывает B.f и возвращает 2. B использует static binding; C отвергает covariance; D придумывает cast.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-034

**Correct answer: B — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
Primitive return types must match for overriding; long is not return-type-substitutable for int. B correct; A,C,D assume the invalid declaration compiles. Primitive widening is not return covariance.

### Пояснение (Русский)
Примитивные return types при override должны совпадать; long не return-type-substitutable для int. B верно; A,C,D предполагают компиляцию. Primitive widening не является return covariance.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-035

**Correct answer: C — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
The override cannot reduce public access to protected, even if no call occurs. C correct; A,B postpone the source error to runtime; D assumes unused method is exempt.

### Пояснение (Русский)
Override не может сузить public до protected, даже без вызова. C верно; A,B переносят ошибку на runtime; D считает неиспользуемый метод исключением.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-036

**Correct answer: C — B**

**Topic:** Overloading & Overriding · **Difficulty:** L2 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
Changing protected to public widens access, which is legal. B.f prints B. A wrongly forbids visibility changes; B ignores output; D uses the superclass implementation.

### Пояснение (Русский)
Protected→public расширяет доступ, допустимо. B.f печатает B. A запрещает смену видимости; B игнорирует вывод; D использует реализацию суперкласса.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-037

**Correct answer: D — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L2 · **JLS:** 8.4.3.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.3.3)

### Explanation (English)
A final instance method cannot be overridden. B declares an override-equivalent signature, causing compile-time error. A assumes unused method is allowed; B,C invent runtime failures.

### Пояснение (Русский)
Final instance method нельзя переопределять. B объявляет override-equivalent signature, ошибка компиляции. A считает неиспользуемый метод допустимым; B,C придумывают runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-038

**Correct answer: A — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
B's throws Exception is broader than A's IOException, violating checked-exception substitutability. A correct; B assumes unused declaration is allowed; C,D predict exceptions despite invalid source. Narrower or absent checked exceptions are allowed.

### Пояснение (Русский)
B throws Exception шире A IOException, нарушение checked-exception substitutability. A верно; B считает неиспользуемое объявление допустимым; C,D предсказывают исключения при недопустимом исходнике. Более узкие или отсутствующие checked exceptions допустимы.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-039

**Correct answer: B — B**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
An override may omit checked exceptions. The call has declared receiver B, whose f declares none; no catch is needed. B prints B. A assumes inherited throws; C uses superclass body; D wrongly requires catch.

### Пояснение (Русский)
Override может убрать checked exceptions. Receiver B, его f ничего не объявляет; catch не нужен. B печатает B. A предполагает унаследованный throws; C использует тело A; D ошибочно требует catch.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-040

**Correct answer: B — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 8.4.8.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.1)

### Explanation (English)
An instance method cannot override a static method with the same signature. B correct; A,D predict runtime; C assumes they coexist as overloads. Static-to-static hiding would be legal subject to other constraints.

### Пояснение (Русский)
Instance method не может переопределить static method с той же сигнатурой. B верно; A,D предсказывают runtime; C считает их перегрузками. Static-to-static hiding допустим при соблюдении других ограничений.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-041

**Correct answer: C — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 8.1.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.1.1)

### Explanation (English)
Abstract classes cannot be instantiated directly, even with no abstract methods. C correct; A,B predict runtime; D assumes an empty class permits construction.

### Пояснение (Русский)
Abstract class нельзя создать напрямую даже без abstract methods. C верно; A,B предсказывают runtime; D считает пустой класс допустимым для создания.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-042

**Correct answer: D — AB**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
Abstract A can have constructors used during concrete B construction. Implicit super prints A, B body prints B. D AB; A omits superclass; B reverses order; C confuses direct instantiation with superclass construction.

### Пояснение (Русский)
Abstract A может иметь конструкторы для создания конкретного B. Implicit super печатает A, тело B — B. D AB; A пропускает superclass; B меняет порядок; C путает прямое создание с конструктором суперкласса.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J04-043

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 8.1.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.1.1)

### Explanation (English)
Concrete B inherits abstract f and does not implement it. B must be abstract or supply an implementation. A compile failure; B assumes inherited abstract method can remain; C,D predict runtime.

### Пояснение (Русский)
Конкретный B наследует abstract f без реализации. B должен быть abstract или реализовать f. A ошибка компиляции; B допускает abstract method в конкретном классе; C,D предсказывают runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-044

**Correct answer: A — 4**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 8.1.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.1.1)

### Explanation (English)
Abstract B may defer implementation; concrete C supplies int f()=4. A correct; B invents default; C demands implementation in intermediate abstract class; D ignores C.f.

### Пояснение (Русский)
Abstract B может отложить реализацию; concrete C предоставляет int f()=4. A верно; B придумывает default; C требует реализацию в промежуточном abstract class; D игнорирует C.f.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J04-045

**Correct answer: B — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 8.4.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.3.1)

### Explanation (English)
abstract requires a future implementation, final forbids overriding; combining them on f is forbidden. B correct; A predicts runtime; C,D assume the illegal declaration is ignored because unused.

### Пояснение (Русский)
abstract требует будущей реализации, final запрещает override; сочетание для f запрещено. B верно; A предсказывает runtime; C,D считают неиспользуемое объявление игнорируемым.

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

**Correct answer: A, B, C — The code compiles.; The output is IJ.; A.f resolves the unrelated default conflict.**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 8.1.1.1,8.4.3,9.3,9.4

### Explanation (English)
A.f resolves the conflict and explicitly invokes both defaults. D invents a limit; E would wrongly imply recursion.

### Пояснение (Русский)
A.f разрешает конфликт и явно вызывает оба default. D придумывает ограничение; E ошибочно предполагает рекурсию.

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

**Correct answer: A, B, C — The output is 6.; The switch is exhaustive.; Removing the B case breaks exhaustiveness.**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.1.1.2,8.1.6,9.1.4,6.6

### Explanation (English)
Both permitted implementations are covered; B yields 6. Removing B leaves a coverage gap. D/E confuse type analysis with default or current value.

### Пояснение (Русский)
Обе разрешённые реализации покрыты; B даёт 6. Удаление B оставляет пробел. D/E путают анализ типов с default или текущим значением.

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

**Correct answer: A, B, C — The source fails compilation.; B.f declares no IOException.; The declared A type controls checked-exception analysis.**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
The compiler checks the selected A.f declaration and its IOException. B may remove it, but the A-typed call still needs handling. D/E bypass compilation.

### Пояснение (Русский)
Компилятор проверяет выбранное A.f и IOException. B может убрать исключение, но вызов через A требует обработки. D/E обходят компиляцию.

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

**Correct answer: A, B, C — The source fails compilation.; Changing the declared B type to A makes the call legal.; B.f is fixed arity with an int[] parameter.**

**Topic:** Expert Combined Traps · **Difficulty:** L5 · **JLS:** 8.4.8,8.8.7,12.5,15.12

### Explanation (English)
Array and varargs signatures override each other, but applicability uses the selected declaration. B's fixed arity rejects two ints; A's varargs accepts them. D/E confuse signatures and invocation behavior.

### Пояснение (Русский)
Массив и varargs переопределяют одинаковую сигнатуру, но применимость определяется объявлением. Fixed arity B не принимает два int; varargs A принимает. D/E путают сигнатуры и вызов.

**Verification expectation:** Compilation failure.
