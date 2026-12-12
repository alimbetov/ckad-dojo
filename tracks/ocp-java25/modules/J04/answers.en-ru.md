# J04 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See module guide for sources.

## OCP25-J04-001

**Correct answer: A, B, E — The output is 1:2.; The first field read resolves through A.; Field hiding is not virtual overriding.**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 15.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.11.1)

### Explanation (English)
A a selects A.x=1; ((B)a) selects B.x=2 without changing the object. A,B,E true; C uses virtual dispatch for fields; D confuses casting with changing runtime class.

Try changing `A a=new B()` to `B a=new B()`. Predict the result first.

Both field accesses now have B as the compile-time type. Each reads B.x, initialized to 2. Only the type written on the variable changed. The allocated object was a B in both versions.

### Пояснение (Русский)
В объекте B есть два отдельных поля с именем x. Для a.x компилятор видит тип A и выбирает A.x, равное 1. После приведения ((B)a) компилятор видит тип B и выбирает B.x, равное 2. Поэтому верны A, B и E. Вариант C переносит правило вызова переопределённых методов на поля. Вариант D приписывает приведению создание или изменение объекта.

Замени `A a=new B()` на `B a=new B()` и предскажи результат.

У обоих выражений слева от .x теперь тип B. Оба обращения читают поле B.x со значением 2. Объект и прежде создавался через new B(). Изменился тип переменной, через которую читают первое поле.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J04-002

**Correct answer: B — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
A declares f, so lookup succeeds. The actual B object overrides f and returns 2. A rejects legal override; C uses static binding; D invents a default return.

Try changing `a.f()` to `((A)a).f()`. Predict the result first.

The cast leaves the receiver pointing to the same B. The call is to an overridable instance method, so B.f runs and returns 2. Compare this with the field reads in the previous question.

### Пояснение (Русский)
Разбери вызов в два шага. Компилятор видит переменную типа A и находит в A метод f(), так что вызов допустим (исключаем A). При выполнении ссылка ведёт к объекту B, чей метод возвращает 2. Верный вариант B. Значение 1 (C) вернуло бы тело A.f, а 0 (D) не возвращает ни один метод.

Замени `a.f()` на `((A)a).f()` и предскажи результат.

После приведения ссылка указывает на тот же объект B. Метод f переопределён, и при вызове выполняется тело B.f. Поэтому результат равен 2. Сравни с выбором поля в предыдущем задании.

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

**Correct answer: C — BO:BS:BI**

**Topic:** Overload selection versus virtual dispatch · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Overload resolution uses static receiver and argument types; overriding then dispatches to B. The cast exposes B's Integer overload.

Distractors in order (A = `AO:AS:BI`; B = `BS:BS:BI`; D = `BO:BS:BO`): Uses superclass bodies; uses runtime argument type for overload; ignores cast.

### Пояснение (Русский)
Сначала компилятор выбирает перегрузку по статическим типам: Object, String и Integer после cast. Затем виртуальный вызов выбирает реализацию B.

Правильный ответ — C. Неверные варианты по порядку (A = `AO:AS:BI`; B = `BS:BS:BI`; D = `BO:BS:BO`): Вызывает тела A; выбирает перегрузку по runtime-типу аргумента; игнорирует cast.

**Verification expectation:** "BO:BS:BI"; normal completion.

---

## OCP25-J04-006

**Correct answer: D — L:I:V**

**Topic:** Widening, boxing, varargs precedence · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Primitive widening is available in strict invocation before boxing or varargs. Integer is exact for the second call; the int array fits the varargs parameter in fixed-arity mode.

Distractors in order (A = `I:I:V`; B = `V:I:V`; C = `L:L:V`): Prefers boxing; prefers variable arity; unboxes despite exact reference match.

### Пояснение (Русский)
Расширение int→long применимо на первой фазе, до boxing и varargs. Integer точно подходит второму вызову; int[] подходит параметру varargs как обычный массив.

Правильный ответ — D. Неверные варианты по порядку (A = `I:I:V`; B = `V:I:V`; C = `L:L:V`): Предпочитает boxing; предпочитает varargs; распаковывает при точном совпадении.

**Verification expectation:** "L:I:V"; normal completion.

---

## OCP25-J04-007

**Correct answer: A — 1:2:true**

**Topic:** Covariant return and field hiding · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The static result type of A.f is A despite virtual dispatch to B.f. Field selection is static. A cast exposes B.f's covariant result; both return this.

Distractors in order (B = `2:2:true`; C = `1:1:true`; D = `1:2:false`): Dispatches fields dynamically; ignores covariant return; invents new object.

### Пояснение (Русский)
Статический тип результата A.f — A, хотя исполняется B.f. Поля выбираются статически. После cast доступен ковариантный результат B; оба метода возвращают this.

Правильный ответ — A. Неверные варианты по порядку (B = `2:2:true`; C = `1:1:true`; D = `1:2:false`): Выбирает поля динамически; игнорирует ковариантность; придумывает новый объект.

**Verification expectation:** "1:2:true"; normal completion.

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

**Correct answer: B — O:S:C**

**Topic:** Null, overload specificity and cast · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The variable o has static type Object; bare null selects the most specific String; cast null has static type CharSequence.

Distractors in order (A = `S:S:S`; C = `O:C:C`; D = `O:S:O`): Treats all nulls as untyped; ignores String specificity; ignores explicit cast.

### Пояснение (Русский)
У o статический тип Object. Литерал null подходит всем, выбирается наиболее специфичный String. Cast задаёт тип CharSequence.

Правильный ответ — B. Неверные варианты по порядку (A = `S:S:S`; C = `O:C:C`; D = `O:S:O`): Считает все null нетипизированными; игнорирует специфичность String; игнорирует cast.

**Verification expectation:** "O:S:C"; normal completion.

---

## OCP25-J04-010

**Correct answer: C — X:true:true**

**Topic:** Array covariance and caught store failure · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Covariance permits the assignment to A[] but runtime array component type B rejects C. The failed store leaves index 1 null.

Distractors in order (A = `true:false`; B = `X:true:false`; D = `ClassCastException`): Skips runtime check; assumes failed write mutates array; confuses cast and store.

### Пояснение (Русский)
Ковариантность позволяет ссылку A[] на B[]. Фактический тип элементов B проверяется при записи C. ArrayStoreException перехвачено; второй элемент остаётся null.

Правильный ответ — C. Неверные варианты по порядку (A = `true:false`; B = `X:true:false`; D = `ClassCastException`): Пропускает runtime-проверку; считает запись выполненной; путает cast и запись.

**Verification expectation:** "X:true:true"; normal completion.

---

## OCP25-J04-011

**Correct answer: A — Compilation fails**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L3 · **JLS:** 5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.5)

### Explanation (English)
Sibling classes B and C are disjoint in this single-inheritance hierarchy; direct cast is rejected. B mistakes a common superclass for a valid sibling-class cast; C,D predict runtime errors. A cast through A would change compile-time legality, not the actual object.

### Пояснение (Русский)
Соседние классы B и C несовместимы в иерархии одиночного наследования; прямой cast отклоняется. B путает общий суперкласс с допустимым cast между соседними классами; C,D предсказывают runtime. Cast через A изменил бы допустимость при компиляции, не объект.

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

**Correct answer: D — A:B:A**

**Topic:** Private methods versus overriding · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
A's private f is not inherited or overridden. Both g calls execute A.g and its private f; direct B.f is separate.

Distractors in order (A = `B:B:B`; B = `A:A:A`; C = `A:B:B`): Treats private as virtual override; hides B.f; assumes receiver changes private binding.

### Пояснение (Русский)
private f класса A не наследуется и не переопределяется. Оба g выполняют A.g и вызывают A.f; B.f — отдельный метод.

Правильный ответ — D. Неверные варианты по порядку (A = `B:B:B`; B = `A:A:A`; C = `A:B:B`): Считает private виртуальным override; скрывает B.f; считает привязку private зависимой от receiver.

**Verification expectation:** "A:B:A"; normal completion.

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

**Correct answer: A — Ab:Bb**

**Topic:** Static hiding and virtual override · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Static method hiding is resolved by reference type, but instance f dispatches to B in both calls.

Distractors in order (B = `Bb:Bb`; C = `Aa:Bb`; D = `Ab:Ba`): Dispatches static dynamically; dispatches instance statically; changes runtime object on cast.

### Пояснение (Русский)
static s скрывается и выбирается по статическому типу ссылки. f — виртуальный метод, в обоих случаях исполняется B.f.

Правильный ответ — A. Неверные варианты по порядку (B = `Bb:Bb`; C = `Aa:Bb`; D = `Ab:Ba`): Динамически выбирает static; статически выбирает f; считает, что cast меняет объект.

**Verification expectation:** "Ab:Bb"; normal completion.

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

**Correct answer: B — BC:BC**

**Topic:** Interface default specificity and super call · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
C overrides f and explicitly calls the direct superinterface B default. Static interface references do not change virtual dispatch.

Distractors in order (A = `AC:BC`; C = `B:B`; D = `A:B`): Chooses default by reference type; skips override epilogue; skips concrete implementation.

### Пояснение (Русский)
C переопределяет f и явно вызывает default непосредственного интерфейса B через B.super. Тип ссылки A или B не меняет виртуальный вызов C.f.

Правильный ответ — B. Неверные варианты по порядку (A = `AC:BC`; C = `B:B`; D = `A:B`): Выбирает default по типу ссылки; пропускает эпилог override; игнорирует реализацию C.

**Verification expectation:** "BC:BC"; normal completion.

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

**Correct answer: C — A:A**

**Topic:** Class method wins over interface default · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
An inherited public concrete class method takes precedence over a matching default. Both calls resolve to A.f.

Distractors in order (A = `I:A`; B = `I:I`; D = `Compilation fails`): Chooses by interface reference; gives defaults priority; invents a conflict.

### Пояснение (Русский)
Унаследованный публичный конкретный метод класса имеет приоритет над default с совпадающей сигнатурой. Оба вызова выполняют A.f.

Правильный ответ — C. Неверные варианты по порядку (A = `I:A`; B = `I:I`; D = `Compilation fails`): Выбирает по типу интерфейса; отдаёт приоритет default; придумывает конфликт.

**Verification expectation:** "A:A"; normal completion.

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

**Correct answer: D — N:G:I**

**Topic:** Generic overload and erasure-sensitive selection · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Number is most specific for n. Only generic f accepts Object. For int, boxing admits Integer and it is most specific.

Distractors in order (A = `I:I:I`; B = `N:N:I`; C = `G:G:G`): Uses runtime types; narrows Object implicitly; assumes generic always wins.

### Пояснение (Русский)
Для n наиболее специфичен Number. Для Object подходит только generic f. Для int применяется boxing; Integer наиболее специфичен среди подходящих.

Правильный ответ — D. Неверные варианты по порядку (A = `I:I:I`; B = `N:N:I`; C = `G:G:G`): Использует runtime-типы; неявно сужает Object; всегда выбирает generic.

**Verification expectation:** "N:G:I"; normal completion.

---

## OCP25-J04-027

**Correct answer: A — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
String and Integer are unrelated reference parameter types, both accept null, neither is more specific. Compile-time ambiguity. B incorrectly uses declaration order to break ambiguity; C,D predict runtime. Cast null to one type to resolve.

### Пояснение (Русский)
String и Integer — несвязанные ссылочные параметры, оба принимают null, ни один не специфичнее. Неоднозначность компиляции. B ошибочно разрешает неоднозначность порядком объявлений; C,D предсказывают runtime. Cast null к одному типу решает проблему.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-028

**Correct answer: A — N:O:O**

**Topic:** Varargs fixed-arity null and explicit casts · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The first call passes a null String[] in fixed-arity mode. Object null matches Object. For a String argument, Object is applicable before variable-arity invocation.

Distractors in order (B = `V1:O:V1`; C = `N:O:V1`; D = `N:N:O`): Treats null array as one element; prefers varargs phase over fixed arity; ignores cast to Object.

### Пояснение (Русский)
Первый вызов передаёт null как String[] в fixed-arity. Второй имеет тип Object. Для String метод f(Object) применим раньше varargs-фазы.

Правильный ответ — A. Неверные варианты по порядку (B = `V1:O:V1`; C = `N:O:V1`; D = `N:N:O`): Считает null-массив одним элементом; предпочитает varargs; игнорирует cast к Object.

**Verification expectation:** "N:O:O"; normal completion.

---

## OCP25-J04-029

**Correct answer: B — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 5.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.3)

### Explanation (English)
Invocation conversion does not include implicit narrowing of an int constant to short, unlike certain assignment contexts. f(1) fails. A predicts runtime arithmetic; C assumes assignment conversion; D applies constant assignment narrowing to invocation. f((short)1) works.

### Пояснение (Русский)
Invocation conversion не включает неявное сужение int-константы до short, в отличие от некоторых assignment contexts. f(1) не компилируется. A предсказывает runtime arithmetic; C переносит assignment conversion; D переносит constant assignment narrowing на вызов. f((short)1) работает.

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
Primitive return types must match for overriding; long is not return-type-substitutable for int. B correct; A,D assume execution; C confuses primitive widening with return-type substitutability. Primitive widening is not return covariance.

### Пояснение (Русский)
Примитивные return types при override должны совпадать; long не return-type-substitutable для int. B верно; A,D предполагают выполнение; C путает primitive widening с return-type substitutability. Primitive widening не является return covariance.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-035

**Correct answer: C — Compilation fails**

**Topic:** Overloading & Overriding · **Difficulty:** L3 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
The override cannot reduce public access to protected, even if no call occurs. C correct; A,B postpone the source error to runtime; D confuses subclass accessibility with the no-reduced-access override rule.

### Пояснение (Русский)
Override не может сузить public до protected, даже без вызова. C верно; A,B переносят ошибку на runtime; D путает доступ подкласса с запретом сужения доступа при override.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-036

**Correct answer: B — 2:2**

**Topic:** Covariant override and narrowed checked exceptions · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
B may narrow return type and remove the checked exception. The call through A still requires handling IOException, and both dispatch to B.

Distractors in order (A = `1:2`; C = `2:X`; D = `Compilation fails`): Uses A body; invents an exception; rejects valid covariance.

### Пояснение (Русский)
B вправе сузить возвращаемый тип и убрать checked exception. Вызов через A всё равно требует обработки IOException на этапе компиляции. Оба вызова исполняют B.f.

Правильный ответ — B. Неверные варианты по порядку (A = `1:2`; C = `2:X`; D = `Compilation fails`): Вызывает A; придумывает исключение; отвергает допустимую ковариантность.

**Verification expectation:** "2:2"; normal completion.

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
B's throws Exception is broader than A's IOException, violating checked-exception substitutability. A correct; B wrongly bases override legality on actual thrown values instead of the declaration; C,D predict exceptions despite invalid source. Narrower or absent checked exceptions are allowed.

### Пояснение (Русский)
B throws Exception шире A IOException, нарушение checked-exception substitutability. A верно; B ошибочно определяет допустимость override по фактическим исключениям вместо объявления; C,D предсказывают исключения при недопустимом исходнике. Более узкие или отсутствующие checked exceptions допустимы.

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
An instance method cannot override a static method with the same signature. B correct; A,D predict runtime; C wrongly treats static as part of the overload signature. Static-to-static hiding would be legal subject to other constraints.

### Пояснение (Русский)
Instance method не может переопределить static method с той же сигнатурой. B верно; A,D предсказывают runtime; C ошибочно считает static частью сигнатуры перегрузки. Static-to-static hiding допустим при соблюдении других ограничений.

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
Concrete B inherits abstract f and does not implement it. B must be abstract or supply an implementation. A compile failure; B assumes an uncalled abstract method is allowed in a concrete class; C,D predict runtime.

### Пояснение (Русский)
Конкретный B наследует abstract f без реализации. B должен быть abstract или реализовать f. A ошибка компиляции; B допускает невызываемый abstract method в конкретном классе; C,D предсказывают runtime.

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

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 8.4.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.3.1)

### Explanation (English)
Private methods cannot be overridden, whereas an abstract method requires an implementation by a subclass. private abstract is prohibited. C correct; A,D assume the unused declaration is accepted; B postpones the source error to linkage.

### Пояснение (Русский)
Private methods не переопределяются, а abstract method требует реализации подклассом. private abstract запрещено. C верно; A,D предполагают допустимость неиспользуемого объявления; B переносит ошибку исходника на linkage.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-047

**Correct answer: D — 3**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L1 · **JLS:** 9.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.3)

### Explanation (English)
Every interface field is implicitly public static final. N=3 is a constant variable; print reads 3. A assumes a default; B incorrectly requires explicit modifiers; C invents a receiver dereference.

### Пояснение (Русский)
Каждое поле интерфейса неявно public static final. N=3 — constant variable; print читает 3. A предполагает default; B ошибочно требует явные модификаторы; C придумывает разыменование receiver.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-048

**Correct answer: D — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 9.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.3)

### Explanation (English)
N is implicitly final. N++ reads N and attempts a second assignment, forbidden at compile time. D correct; A,B assume execution; C predicts linkage instead of source rejection.

### Пояснение (Русский)
N неявно final. N++ читает N и пытается присвоить новое значение, что запрещено при компиляции. D верно; A,B предполагают выполнение; C предсказывает linkage вместо отказа исходника.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-049

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 9.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.3.1)

### Explanation (English)
Every interface field declarator requires an initializer. N has none, so the interface itself fails compilation. A correct; B assumes ordinary instance defaults; C,D predict runtime for invalid source.

### Пояснение (Русский)
Каждое объявление поля интерфейса требует initializer. У N его нет, поэтому интерфейс не компилируется. A верно; B предполагает обычные defaults экземпляра; C,D предсказывают runtime для недопустимого исходника.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-050

**Correct answer: B — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L3 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
I.f is implicitly public abstract. A.f has package access, which is more restrictive and cannot implement that contract. B correct; A,D defer to runtime; C wrongly substitutes same-package accessibility for the public implementation contract. Declare public void f().

### Пояснение (Русский)
I.f неявно public abstract. A.f имеет package access, более узкий, и не может реализовать контракт. B верно; A,D переносят ошибку на runtime; C ошибочно заменяет public implementation contract доступом в одном пакете. Объявите public void f().

**Verification expectation:** Compilation failure.

---

## OCP25-J04-051

**Correct answer: C — I**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 9.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4.1)

### Explanation (English)
I provides a default implementation; A inherits it with no conflicting method. new A().f prints I. A wrongly requires an explicit implementation; B treats default as abstract; D ignores the method body.

### Пояснение (Русский)
I предоставляет default implementation; A наследует её без конфликта. new A().f печатает I. A требует явную реализацию; B считает default абстрактным; D игнорирует тело.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J04-052

**Correct answer: C — P**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L3 · **JLS:** 8.4.8.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.1)

### Explanation (English)
The inherited public concrete method P.f takes precedence over the interface default I.f. A inherits P.f and prints P. A assumes a conflict; B ignores execution; D incorrectly gives the interface priority.

### Пояснение (Русский)
Унаследованный public concrete P.f имеет приоритет над default I.f. A наследует P.f и печатает P. A предполагает конфликт; B игнорирует выполнение; D ошибочно отдаёт приоритет интерфейсу.

**Verification expectation:** "P"; normal completion.

---

## OCP25-J04-053

**Correct answer: D — J**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L3 · **JLS:** 9.4.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4.1.1)

### Explanation (English)
J extends I and overrides I.f with a more specific default. A inherits J.f, printing J. A chooses the less specific interface; B assumes both defaults execute; C mistakes a hierarchy for unrelated defaults.

### Пояснение (Русский)
J наследует I и переопределяет I.f более специфичным default. A наследует J.f, печатает J. A выбирает менее специфичный интерфейс; B предполагает выполнение обоих default; C путает иерархию с несвязанными default.

**Verification expectation:** "J"; normal completion.

---

## OCP25-J04-054

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L3 · **JLS:** 8.4.8.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.4)

### Explanation (English)
I and J contribute unrelated override-equivalent defaults; neither overrides the other. A must resolve the conflict explicitly, so compilation fails even without invoking f. B invents an implements-order priority rule; C,D predict runtime.

### Пояснение (Русский)
I и J предоставляют несвязанные override-equivalent default; ни один не переопределяет другой. A обязан явно разрешить конфликт, ошибка компиляции даже без вызова f. B придумывает приоритет порядка implements; C,D предсказывают runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-055

**Correct answer: A, B, C — The code compiles.; The output is IJ.; A.f resolves the unrelated default conflict.**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L4 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
A declares its own public override, resolving the unrelated defaults. Qualified I.super.f and J.super.f directly invoke those implementations in order, producing IJ. A,B,C true; D invents a one-default limit; E incorrectly redispatches qualified super calls.

### Пояснение (Русский)
A объявляет собственный public override, разрешая конфликт. I.super.f и J.super.f непосредственно вызывают реализации по порядку, вывод IJ. A,B,C верны; D придумывает ограничение на один default; E ошибочно применяет redispatch к qualified super.

**Verification expectation:** "IJ"; normal completion.

---

## OCP25-J04-056

**Correct answer: B — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 9.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4.1)

### Explanation (English)
Static interface methods are not inherited by implementing classes. A.f cannot resolve I.f, so compilation fails. A predicts linkage; D falsely treats static interface methods as inherited instance methods; C treats the method as inherited. I.f() would print I.

### Пояснение (Русский)
Static methods интерфейса не наследуются implementing class. A.f не разрешается в I.f, ошибка компиляции. A предсказывает linkage; D ошибочно считает static interface methods унаследованными instance methods; C считает метод унаследованным. I.f() напечатал бы I.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-057

**Correct answer: C — 2**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 9.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4)

### Explanation (English)
A private interface method may support the interface's default method. f invokes h within I, where h is accessible, and returns 2. A bans valid private methods; B ignores same-interface access; D invents default zero.

### Пояснение (Русский)
Private method интерфейса может обслуживать default method. f вызывает h внутри I, где он доступен, возвращает 2. A запрещает допустимые private methods; B игнорирует доступ внутри I; D придумывает default 0.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-058

**Correct answer: D — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L2 · **JLS:** 9.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4.1)

### Explanation (English)
Private h is not inherited by A, so lookup on new A() cannot find it. D correct; A assumes inheritance; B,C predict runtime. Accessibility within the enclosing nest does not create inherited members.

### Пояснение (Русский)
Private h не наследуется A, поэтому поиск на new A() не находит его. D верно; A предполагает наследование; B,C предсказывают runtime. Доступ внутри enclosing nest не создаёт унаследованных членов.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-059

**Correct answer: A — Compilation fails**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L3 · **JLS:** 9.4.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.4.1.2)

### Explanation (English)
A default interface method cannot be override-equivalent to a non-private Object method. toString() violates that rule; A correct. B,D assume unused declarations are ignored; C assumes the default replaces Object.toString.

### Пояснение (Русский)
Default interface method не может иметь override-equivalent signature с non-private методом Object. toString() нарушает правило; A верно. B,D считают неиспользуемые объявления игнорируемыми; C предполагает замену Object.toString.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-060

**Correct answer: A — A**

**Topic:** Abstract Classes & Interfaces · **Difficulty:** L1 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
I.f is declared by the interface and implemented publicly by A. The actual A instance receives the call and prints A. B ignores the body; C rejects valid implementation; D assumes the abstract declaration is executed.

### Пояснение (Русский)
I.f объявлен интерфейсом и публично реализован A. Вызов получает фактический A и печатает A. B игнорирует тело; C отвергает реализацию; D предполагает выполнение abstract declaration.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J04-061

**Correct answer: C — 5:2**

**Topic:** Sealed hierarchy and exhaustive switch · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
A record pattern covers A. B type pattern covers B and all its subclasses, including C. Exhaustiveness follows the permitted direct subtypes.

Distractors in order (A = `5:0`; B = `Compilation fails`; D = `MatchException`): Misses subclass match; demands default despite exhaustiveness; assumes C unmatched.

### Пояснение (Русский)
Record pattern покрывает A. Type pattern B покрывает B и его потомков, включая C. Полнота switch определяется разрешёнными непосредственными подтипами.

Правильный ответ — C. Неверные варианты по порядку (A = `5:0`; B = `Compilation fails`; D = `MatchException`): Не учитывает совпадение потомка; требует default; считает C непокрытым.

**Verification expectation:** "5:2"; normal completion.

---

## OCP25-J04-062

**Correct answer: C — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L3 · **JLS:** 8.1.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.1.2)

### Explanation (English)
A direct subclass of a sealed class must declare final, sealed or non-sealed (or meet the applicable implicit modifier rule). Ordinary B has none. C correct; A,B predict runtime; D ignores the required subclass modifier.

### Пояснение (Русский)
Прямой подкласс sealed class должен быть final, sealed или non-sealed (либо иметь соответствующий неявный модификатор). У обычного B их нет. C верно; A,B предсказывают runtime; D игнорирует обязательный модификатор подкласса.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-063

**Correct answer: D — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L3 · **JLS:** 8.1.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.6)

### Explanation (English)
A permits direct B, which is non-sealed and can have unrestricted ordinary subclasses. C extends B indirectly from A, so instanceof A is true. A denies transitive subtyping; B requires C in A's permits; C treats instanceof as a cast.

### Пояснение (Русский)
A разрешает прямой B, который non-sealed и допускает обычные подклассы. C наследует B и косвенно A, instanceof A=true. A отрицает транзитивное наследование; B требует C в permits A; C трактует instanceof как cast.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-064

**Correct answer: D — P:R-1:T**

**Topic:** Record pattern guard and fallback · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The guarded pattern handles positive values, the unguarded R pattern covers remaining R, and T covers the other permitted type.

Distractors in order (A = `P:P:T`; B = `R2:R-1:T`; C = `Compilation fails`): Ignores guard; ignores first matching guarded case; treats guarded and unguarded as invalid duplicate.

### Пояснение (Русский)
Guard проверяется после совпадения record pattern. Положительное n даёт P; отрицательное попадает в следующий R. T покрывает второй разрешённый тип.

Правильный ответ — D. Неверные варианты по порядку (A = `P:P:T`; B = `R2:R-1:T`; C = `Compilation fails`): Игнорирует guard; пропускает первый подходящий case; считает допустимые case дубликатами.

**Verification expectation:** "P:R-1:T"; normal completion.

---

## OCP25-J04-065

**Correct answer: A — A:I:C**

**Topic:** Sealed interface with nonsealed extension and inherited default · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
B's pattern covers C, but f dispatches dynamically. A and C override; B inherits the default.

Distractors in order (B = `A:I:I`; C = `A:B:C`; D = `Compilation fails`): Dispatches by pattern variable type; invents a B override; rejects legal hierarchy.

### Пояснение (Русский)
Pattern B покрывает C, но f вызывается виртуально. A и C переопределяют f, B наследует default I.

Правильный ответ — A. Неверные варианты по порядку (B = `A:I:I`; C = `A:B:C`; D = `Compilation fails`): Выбирает метод по типу pattern-переменной; придумывает override B; отвергает допустимую иерархию.

**Verification expectation:** "A:I:C"; normal completion.

---

## OCP25-J04-066

**Correct answer: B — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L2 · **JLS:** 8.1.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.1.2)

### Explanation (English)
B is final, so C cannot extend it, regardless of A's permits list. B correct; A,D predict runtime; C assumes indirect subclassing bypasses final.

### Пояснение (Русский)
B final, поэтому C не может его наследовать независимо от permits A. B верно; A,D предсказывают runtime; C считает косвенное наследование обходом final.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-067

**Correct answer: C — 2**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L3 · **JLS:** 8.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10)

### Explanation (English)
A record is implicitly final and may implement an interface. R is explicitly permitted by I, so the sealed relationship is legal. R(2).x()=2. A ignores implicit final; B invents cast; D assumes default.

### Пояснение (Русский)
Record неявно final и может реализовать интерфейс. R явно разрешён I, sealed relationship допустима. R(2).x()=2. A игнорирует implicit final; B придумывает cast; D предполагает default.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J04-068

**Correct answer: C — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L3 · **JLS:** 8.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.9)

### Explanation (English)
This enum has no constant-specific class bodies and is implicitly final. E implements I and is permitted by I, so E.A instanceof I is true. A requires unnecessary explicit final; B invents cast; D denies interface implementation.

### Пояснение (Русский)
Этот enum без constant-specific class bodies неявно final. E реализует I и разрешён I, поэтому E.A instanceof I=true. A требует лишний explicit final; B придумывает cast; D отрицает реализацию интерфейса.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-069

**Correct answer: D — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L3 · **JLS:** 9.1.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.1.1.4)

### Explanation (English)
Permitted J is non-sealed and extends I. A implements J and thus indirectly implements I; no direct permit from I is required. D true; A denies transitive implementation; B incorrectly requires direct permit; C invents cast.

### Пояснение (Русский)
Разрешённый J non-sealed и наследует I. A реализует J и косвенно I; прямое разрешение I не требуется. D true; A отрицает транзитивную реализацию; B требует direct permit; C придумывает cast.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-070

**Correct answer: A, B, C — The output is 6.; The switch is exhaustive.; Removing the B case breaks exhaustiveness.**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 14.11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.1)

### Explanation (English)
The selector's static type I has exactly the permitted final record implementations A and B. Both unguarded type cases cover the sealed type; B(3) selects b.x()*2=6. A,B,C true; D demands redundant default; E bases exhaustiveness on the initializer instead of the selector type.

### Пояснение (Русский)
Статический тип selector I имеет разрешённые final records A и B. Оба unguarded type cases покрывают sealed type; B(3) выбирает b.x()*2=6. A,B,C верны; D требует лишний default; E определяет exhaustiveness по инициализатору вместо типа selector.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J04-071

**Correct answer: B — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L3 · **JLS:** 14.11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.1)

### Explanation (English)
Exhaustiveness is checked using the static selector type I, not the fact that this variable was initialized to A. B is uncovered, so the switch expression is rejected. A predicts runtime; C,D assume execution. Add a B case or an appropriate total alternative.

### Пояснение (Русский)
Exhaustiveness проверяется по статическому типу selector I, не по инициализации A. B не покрыт, switch expression отклоняется. A предсказывает runtime; C,D предполагают выполнение. Добавьте B case или подходящую total alternative.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-072

**Correct answer: B — 3**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 6.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.1)

### Explanation (English)
A.x is private, but the access is inside the same enclosing top-level Test declaration, so it is permitted. Casting to A also makes lookup find A.x, which contains 3. A,D wrongly deny nest access; C assumes a separate uninitialized field.

### Пояснение (Русский)
A.x private, но доступ происходит внутри того же enclosing top-level Test, поэтому разрешён. Cast к A позволяет поиску найти A.x=3. A,D ошибочно отрицают nest access; C предполагает отдельное неинициализированное поле.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-073

**Correct answer: C — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L4 · **JLS:** 8.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.2)

### Explanation (English)
Although Test may access A's private members, A.x is not inherited by B. Lookup on an expression of type B cannot select the private field through inheritance. C correct; A,D assume lookup succeeds; B predicts linkage. ((A)new B()).x is legal here.

### Пояснение (Русский)
Хотя Test имеет доступ к private members A, A.x не наследуется B. Поиск на выражении типа B не выбирает private field через наследование. C верно; A,D предполагают успешный поиск; B предсказывает linkage. ((A)new B()).x здесь допустимо.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-074

**Correct answer: D — 3**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L2 · **JLS:** 6.6.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.2)

### Explanation (English)
A.x is protected and inherited by B. This access occurs in the same package as A, so x is accessible and 3 prints. A assumes default; B,C incorrectly reject same-package access. This example does not test the different-package subclass receiver restriction.

### Пояснение (Русский)
A.x protected и наследуется B. Доступ в том же пакете, что A, поэтому x доступно и печатается 3. A предполагает default; B,C запрещают same-package access. Пример не проверяет ограничение receiver для подкласса в другом пакете.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-075

**Correct answer: A — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L3 · **JLS:** 8.1.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.6)

### Explanation (English)
When permits is omitted, permitted direct subclasses are inferred from the same compilation unit. B is such a final subclass, so the source compiles and instanceof A is true. B denies subtype; C demands explicit permits; D invents cast.

### Пояснение (Русский)
Без permits разрешённые прямые подклассы выводятся из той же compilation unit. B — такой final subclass, код компилируется, instanceof A=true. B отрицает подтип; C требует явный permits; D придумывает cast.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J04-076

**Correct answer: A — 0:1:2**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
Allocation defaults both fields to 0. A.x becomes 1 before A's constructor calls virtual f, which dispatches to B.f and reads B.x=0 before B initialization. B.x then becomes 2. Later static field lookup reads A.x=1 and B.x=2. A correct; B initializes B too early; C chooses A.f; D uses dynamic lookup for fields.

### Пояснение (Русский)
При выделении оба поля 0. A.x становится 1 до вызова виртуального f в конструкторе A; dispatch B.f читает B.x=0 до инициализации B. Затем B.x=2. Позднее статический поиск читает A.x=1 и B.x=2. A верно; B слишком рано инициализирует B; C выбирает A.f; D применяет dynamic lookup к полям.

**Verification expectation:** "0:1:2"; normal completion.

---

## OCP25-J04-077

**Correct answer: B — 4:5**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Java 25 permits the prologue's simple assignment to own x with no declaration initializer. A's constructor dispatches f to B.f, printing 4. No initializer overwrites x, and the epilogue increments it to 5. B correct; A applies Java 21's restriction; C ignores early write; D ignores x++.

### Пояснение (Русский)
Java 25 разрешает простую запись собственного x без declaration initializer в prologue. Конструктор A вызывает B.f, печатает 4. Initializer не перезаписывает x, epilogue увеличивает до 5. B верно; A применяет ограничение Java 21; C игнорирует раннюю запись; D игнорирует x++.

**Verification expectation:** "4:5"; normal completion.

---

## OCP25-J04-078

**Correct answer: C — BI**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
First receiver type A exposes f(Object); int boxes to Integer then widens, and runtime dispatch prints B. The cast exposes B's f(Integer) as the most specific applicable overload for the second call, printing I. C BI; A uses B's overload too early; B ignores more specific overload; D ignores overriding.

### Пояснение (Русский)
Первый receiver A открывает f(Object); int упаковывается в Integer и расширяется, dispatch печатает B. Cast открывает f(Integer) как наиболее специфичную применимую перегрузку второго вызова, печатает I. C BI; A преждевременно использует overload B; B игнорирует более специфичный; D игнорирует override.

**Verification expectation:** "BI"; normal completion.

---

## OCP25-J04-079

**Correct answer: D — S followed by NullPointerException**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 15.12.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.1)

### Explanation (English)
a.f is a static call resolved to A.f; the evaluated null qualifier is discarded, printing S. a.g is an instance call and dereferences null before executing any body. D correct; A chooses B.f despite declared A; B assumes g can run on null; C forbids valid static qualification.

### Пояснение (Русский)
a.f — static-вызов A.f; вычисленный null qualifier отбрасывается, вывод S. a.g — instance call, разыменовывает null до тела. D верно; A выбирает B.f вопреки объявленному A; B считает g выполняемым на null; C запрещает допустимую static qualification.

**Verification expectation:** "S" then NullPointerException.

---

## OCP25-J04-080

**Correct answer: D — BA**

**Topic:** Expert Combined Traps · **Difficulty:** L3 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
Interface invocation dispatches to B.f, which prefixes B to super.f(). That super call invokes A.f returning A, not I's default. D BA; A bypasses A; B ignores B's override; C rejects a valid class super call.

### Пояснение (Русский)
Вызов интерфейса диспетчеризуется в B.f, добавляющий B к super.f(). Super вызывает A.f с результатом A, не default I. D BA; A обходит A; B игнорирует override B; C отвергает super-вызов класса.

**Verification expectation:** "BA"; normal completion.

---

## OCP25-J04-081

**Correct answer: A — 3**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 8.4.8.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.1)

### Explanation (English)
A explicitly overrides I's default with an abstract declaration, legally requiring concrete subclasses to implement f. B supplies the implementation returning 3. A correct; B assumes the default overrides the class declaration; C forbids abstract override; D ignores B.f.

### Пояснение (Русский)
A явно переопределяет default I абстрактным объявлением, требуя реализации у concrete subclasses. B реализует f с результатом 3. A верно; B считает default приоритетнее объявления класса; C запрещает abstract override; D игнорирует B.f.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J04-082

**Correct answer: A, B, C — The source fails compilation.; B.f declares no IOException.; The declared A type controls checked-exception analysis.**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 11.2.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.1)

### Explanation (English)
Compile-time lookup selects A.f, whose checked IOException must be caught or declared. B.f's narrower throws clause does not change that call-site obligation. A,B,C true; D uses runtime allocation for static exception checking; E assumes invalid source executes. Declaring B b or handling IOException fixes the call.

### Пояснение (Русский)
Compile-time lookup выбирает A.f, checked IOException которого нужно обработать или объявить. Более узкий throws B.f не меняет обязанность call site. A,B,C верны; D использует runtime allocation для static exception checking; E предполагает выполнение недопустимого исходника. Объявление B b или обработка IOException исправляет вызов.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-083

**Correct answer: C — Compilation fails**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 15.12.2.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.6)

### Explanation (English)
The selected declaration A.f returns Number; dynamic dispatch to B.f does not narrow the compile-time invocation type to Integer. Assigning Number directly to Integer fails. C correct; A,D assume execution; B invents an implicit checked downcast. Cast explicitly or use B's static type.

### Пояснение (Русский)
Выбранное A.f возвращает Number; dispatch B.f не сужает compile-time тип вызова до Integer. Прямое присваивание Number в Integer не компилируется. C верно; A,D предполагают выполнение; B придумывает неявный checked downcast. Нужен явный cast или статический B.

**Verification expectation:** Compilation failure.

---

## OCP25-J04-084

**Correct answer: C — SB**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
First null selects more specific A.f(String), not overridden, printing S. The explicit Object cast makes only f(Object) applicable; B overrides it and prints B. C SB; A ignores String specificity; B chooses Object for first call; D ignores the cast.

### Пояснение (Русский)
Первый null выбирает более специфичный A.f(String), не переопределённый, печатает S. Cast Object делает применимым только f(Object); override B печатает B. C SB; A игнорирует String specificity; B выбирает Object первым; D игнорирует cast.

**Verification expectation:** "SB"; normal completion.

---

## OCP25-J04-085

**Correct answer: D — 1:4**

**Topic:** Expert Combined Traps · **Difficulty:** L3 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
Static f resolves via A and returns 1; virtual g dispatches via actual B and returns 4. D 1:4; A dispatches both dynamically; B binds both statically; C reverses the rules.

### Пояснение (Русский)
Static f разрешается через A, возвращает 1; virtual g диспетчеризуется по B, возвращает 4. D 1:4; A динамически выбирает оба; B статически связывает оба; C обращает правила.

**Verification expectation:** "1:4"; normal completion.

---

## OCP25-J04-086

**Correct answer: A — 1**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
The selector is a nonnull A record. Its String component is null; the nested type pattern is unconditional for the declared String component type and can match null there. The guard s==null succeeds, yielding 1. A correct; B incorrectly treats nested null as nonmatching; C selects wrong record type; D confuses null component with null selector.

### Пояснение (Русский)
Selector — ненулевой record A. Его компонент String равен null; вложенный type pattern unconditional для объявленного типа String компонента и здесь допускает null. Guard s==null истинен, результат 1. A верно; B ошибочно считает nested null несовпадением; C выбирает другой record; D путает null-компонент с null-selector.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J04-087

**Correct answer: B — NullPointerException before any output**

**Topic:** Expert Combined Traps · **Difficulty:** L3 · **JLS:** 14.11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.3)

### Explanation (English)
Coverage of all permitted nonnull types establishes exhaustiveness, but does not match a null selector. With no case null, evaluation throws NullPointerException before print. B correct; A confuses null handling and exhaustiveness; C,D assume null is a record instance.

### Пояснение (Русский)
Покрытие всех разрешённых ненулевых типов обеспечивает exhaustiveness, но не сопоставляет null-selector. Без case null возникает NullPointerException до print. B верно; A путает обработку null и exhaustiveness; C,D считают null экземпляром record.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J04-088

**Correct answer: B — AB**

**Topic:** Expert Combined Traps · **Difficulty:** L3 · **JLS:** 8.4.8.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.1)

### Explanation (English)
A.g calls A's private f, printing A; B.f is independent and publicly accessible, printing B. B AB; A rejects legal declarations; C treats private f as virtual override; D ignores B's distinct method.

### Пояснение (Русский)
A.g вызывает private f класса A, печатает A; B.f независим и public, печатает B. B AB; A отвергает объявления; C считает private f виртуальным override; D игнорирует отдельный B.f.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J04-089

**Correct answer: C — B**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
int... and int[] share the signature f(int[]). A's declaration allows a variable-arity call, creating an array of two ints; runtime dispatch invokes B's overriding fixed-arity implementation. C B; A mistakenly uses B's declaration for applicability; B ignores print; D ignores dispatch.

### Пояснение (Русский)
int... и int[] имеют общую сигнатуру f(int[]). Объявление A допускает variable-arity call, создаёт массив двух int; runtime dispatch вызывает fixed-arity override B. C B; A ошибочно использует объявление B для applicability; B игнорирует print; D игнорирует dispatch.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J04-090

**Correct answer: A, B, C — The source fails compilation.; Changing the declared B type to A makes the call legal.; B.f is fixed arity with an int[] parameter.**

**Topic:** Expert Combined Traps · **Difficulty:** L4 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
Lookup on B selects B.f(int[]), a fixed-arity declaration that cannot accept two separate ints. The overridden A varargs declaration is not an independent overload. A,B,C true; D denies override-equivalent signatures; E confuses overriding with inheritance of varargs invocation syntax. Using A as the receiver type or supplying an int[] fixes the call.

### Пояснение (Русский)
Поиск на B выбирает B.f(int[]), fixed-arity declaration, не принимающий два отдельных int. Переопределённое varargs-объявление A не является отдельной перегрузкой. A,B,C верны; D отрицает override-equivalent signatures; E путает override с наследованием синтаксиса varargs-вызова. Статический receiver A или передача int[] исправляет вызов.

**Verification expectation:** Compilation failure.
