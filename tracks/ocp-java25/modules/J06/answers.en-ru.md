# J06 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See guide for references.

## OCP25-J06-001

**Correct answer: A — true**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L1 · **Reference:** Java SE 25 function/Predicate (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Predicate.html)

### Explanation (English)
The target Predicate<Integer> supplies Integer as the parameter type. test(3) unboxes 3 for comparison with 2, yielding true. B reverses the comparison; C ignores target typing; D assumes an incompatible argument.

### Пояснение (Русский)
Target Predicate<Integer> задаёт Integer как тип параметра. test(3) распаковывает 3 для сравнения с 2, результат true. B меняет сравнение; C игнорирует target typing; D предполагает несовместимый аргумент.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-002

**Correct answer: B — N2**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L1 · **Reference:** Java SE 25 function/Function (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Function.html)

### Explanation (English)
Function<Integer,String>.apply accepts boxed 2 and returns the concatenation N2. A invents a cast failure; C ignores the prefix; D rejects the compatible String result.

### Пояснение (Русский)
Function<Integer,String>.apply принимает упакованное 2 и возвращает конкатенацию N2. A придумывает сбой cast; C игнорирует префикс; D отвергает совместимый результат String.

**Verification expectation:** "N2"; normal completion.

---

## OCP25-J06-003

**Correct answer: A, C — The lambda is valid for Consumer<String>.; The length result is discarded.**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.3)

### Explanation (English)
A method invocation is a statement expression, so s->s.length() is void-compatible in this Consumer context even though length returns int. accept discards the result and only D is printed. A,C true; B incorrectly gives accept a result; D excludes legal statement expressions; E assumes discarded length is printed.

### Пояснение (Русский)
Вызов метода — statement expression, поэтому s->s.length() void-compatible для Consumer, хотя length возвращает int. accept отбрасывает результат, печатается только D. A,C верны; B ошибочно даёт accept результат; D исключает допустимые statement expressions; E считает отброшенную длину напечатанной.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-004

**Correct answer: C — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.3)

### Explanation (English)
x+1 is an arithmetic expression, not a statement expression permitted as the body of a void-target expression lambda. Consumer requires void compatibility; compilation fails. A,D predict execution of invalid source; B invents a null argument. Contrast x->x++ or x->{int y=x+1;}.

### Пояснение (Русский)
x+1 — арифметическое выражение, не statement expression для expression lambda с void target. Consumer требует void compatibility; ошибка компиляции. A,D предполагают выполнение недопустимого исходника; B придумывает null. Сравните x->x++ или x->{int y=x+1;}.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-005

**Correct answer: D — 3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L1 · **Reference:** Java SE 25 function/Supplier (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Supplier.html)

### Explanation (English)
Supplier<Integer> has a no-argument get returning Integer. The block explicitly returns 3, which boxes. A assumes default zero; B rejects the valid value-compatible block; C invents null unboxing.

### Пояснение (Русский)
Supplier<Integer> имеет get без аргументов с результатом Integer. Блок явно возвращает 3 с boxing. A предполагает ноль по умолчанию; B отвергает value-compatible block; C придумывает unboxing null.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-006

**Correct answer: A — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
The block contains only x++ as a statement and can complete normally without a value. Function<Integer,Integer> requires a value-compatible block, so A is correct. B assumes an implicit return of the incremented value; C assumes implicit return of the old value; D assumes the call runs without producing a value. A block needs return.

### Пояснение (Русский)
Блок содержит только statement x++ и может нормально завершиться без значения. Function<Integer,Integer> требует value-compatible block, поэтому A верно. B предполагает неявный возврат нового значения; C — старого; D предполагает выполнение без результата. В блоке нужен return.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-007

**Correct answer: B — 5**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.1)

### Explanation (English)
Both lambda parameters use var, which is permitted consistently. The BiFunction target supplies Integer types; a+b unboxes, adds 2+3, and boxes 5 for the return. A invents a cast; C assumes String concatenation; D incorrectly bans var parameters.

### Пояснение (Русский)
Оба lambda-параметра используют var, что допустимо при единообразии. Target BiFunction задаёт Integer; a+b распаковывает, складывает 2+3 и упаковывает 5. A придумывает cast; C предполагает конкатенацию String; D запрещает var-параметры.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-008

**Correct answer: B — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.1)

### Explanation (English)
A lambda parameter list cannot mix var declarations and implicitly typed identifiers. (var a,b) is rejected regardless of the unused variable f. A,D predict runtime; C assumes the mixed syntax is legal. Use (var a,var b) or (a,b).

### Пояснение (Русский)
Список lambda-параметров не может смешивать var и неявно типизированные идентификаторы. (var a,b) отклоняется, даже если f не используется. A,D предсказывают runtime; C считает смешанный синтаксис допустимым. Используйте (var a,var b) или (a,b).

**Verification expectation:** Compilation failure.

---

## OCP25-J06-009

**Correct answer: C — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.1)

### Explanation (English)
Lambda parameters cannot mix explicitly named types and var. (Integer a,var b) fails at compilation, even though both inferred types would be Integer. A,B predict runtime; D assumes the target fixes illegal syntax. Use (Integer a,Integer b) or (var a,var b).

### Пояснение (Русский)
Lambda-параметры не могут смешивать явные типы и var. (Integer a,var b) не компилируется, хотя оба выведенных типа были бы Integer. A,B предсказывают runtime; D считает target исправляющим синтаксис. Используйте (Integer a,Integer b) или (var a,var b).

**Verification expectation:** Compilation failure.

---

## OCP25-J06-010

**Correct answer: D — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
A lambda is a poly expression needing a target functional interface. A var initializer provides no such target; the compiler cannot infer an independent function type. D correct; A assumes inference succeeds; B,C predict runtime. Supply IntUnaryOperator or cast the initializer to it.

### Пояснение (Русский)
Lambda — poly expression, требующее target functional interface. var-инициализатор не задаёт такой target; независимый функциональный тип не выводится. D верно; A предполагает успех; B,C предсказывают runtime. Укажите IntUnaryOperator или приведите инициализатор к нему.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-011

**Correct answer: A — 3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
n is initialized to 2 and never reassigned, so it is effectively final and can be captured. get computes n+1 and returns 3. B ignores addition; C wrongly requires an explicit final modifier; D invents a null value.

### Пояснение (Русский)
n инициализирована 2 и не переназначается, значит effectively final и может захватываться. get вычисляет n+1 и возвращает 3. B игнорирует сложение; C требует явный final; D придумывает null.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-012

**Correct answer: B, C, E — The source fails compilation.; The later increment makes n non-effectively-final.; Removing n++ makes the code compile.**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
n++ is an assignment-like modification of the local n, even though it appears after lambda creation. n is not effectively final anywhere for this capture. B,C,E true; A predicts execution; D falsely assumes mutable local reference capture. Removing the increment leaves a legal capture and result 3.

### Пояснение (Русский)
n++ изменяет локальную n, хотя стоит после создания lambda. n не effectively final для захвата. B,C,E верны; A предсказывает выполнение; D ошибочно предполагает захват изменяемой локальной переменной по ссылке. Удаление инкремента делает захват допустимым, результат 3.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-013

**Correct answer: B — 3:4**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
The captured variable n is an effectively final array reference; its element is mutable. First get increments 2 to 3, second increments 3 to 4. B correct; A confuses reference reassignment with element mutation; C assumes independent snapshots; D applies postfix increment.

### Пояснение (Русский)
Захватывается effectively final ссылка n на массив; элемент изменяем. Первый get увеличивает 2 до 3, второй 3 до 4. B верно; A путает переназначение ссылки с изменением элемента; C предполагает отдельные снимки; D применяет postfix increment.

**Verification expectation:** "3:4"; normal completion.

---

## OCP25-J06-014

**Correct answer: C — 3:3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
n is a static field, not a captured local variable. The lambda increments it from 2 to 3 and returns the new value; the subsequent field read is also 3. A uses postfix semantics; B wrongly extends effective-final restriction to fields; D assumes mutation is not retained.

### Пояснение (Русский)
n — static field, не захваченная локальная переменная. Lambda увеличивает его с 2 до 3 и возвращает новое значение; последующее чтение тоже 3. A использует postfix; B распространяет effective-final на поля; D предполагает несохранение изменения.

**Verification expectation:** "3:3"; normal completion.

---

## OCP25-J06-015

**Correct answer: D — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 6.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4)

### Explanation (English)
A lambda parameter may not redeclare a local variable with the same name in an enclosing local scope. The outer x is still in scope, so the parameter x is illegal. D correct; A assumes shadowing is allowed; B,C predict runtime. Rename the parameter.

### Пояснение (Русский)
Lambda-параметр не может повторно объявить имя локальной переменной во внешней локальной области. Внешняя x в scope, поэтому параметр x недопустим. D верно; A предполагает разрешённое shadowing; B,C предсказывают runtime. Переименуйте параметр.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-016

**Correct answer: D — false**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.23 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.23)

### Explanation (English)
For null input, s!=null is false. && short-circuits, so s.length() is never invoked; test returns false. A ignores the condition; B assumes eager right-side evaluation; C rejects a valid Predicate.

### Пояснение (Русский)
При null условие s!=null ложно. && short-circuit, s.length() не вызывается; test=false. A игнорирует условие; B предполагает немедленное вычисление правой части; C отвергает допустимый Predicate.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-017

**Correct answer: A — false**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** Java SE 25 function/Predicate (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Predicate.html)

### Explanation (English)
Predicate.and evaluates p first. With -2, p is false, so q is skipped and the combined result is false. B evaluates only evenness; C rejects the valid default method; D invents null. This is conditional AND, not an eager conjunction.

### Пояснение (Русский)
Predicate.and сначала вычисляет p. Для -2 p=false, q пропускается, общий результат false. B проверяет только чётность; C отвергает default method; D придумывает null. Это условное AND, не eager conjunction.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-018

**Correct answer: B — 8:7**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** Java SE 25 function/Function (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Function.html)

### Explanation (English)
f.andThen(g) applies f then g: (3+1)*2=8. f.compose(g) applies g then f: 3*2+1=7. B correct; A uses compose twice; C swaps the two orders; D uses andThen twice.

### Пояснение (Русский)
f.andThen(g) применяет f, затем g: (3+1)*2=8. f.compose(g) применяет g, затем f: 3*2+1=7. B верно; A дважды использует compose; C меняет порядок; D дважды использует andThen.

**Verification expectation:** "8:7"; normal completion.

---

## OCP25-J06-019

**Correct answer: C — 6**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 9.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.8)

### Explanation (English)
Only f is abstract; default g and static h do not count toward the functional descriptor. Lambda implements f=1; g=2; F.h=3, total 6. A miscounts abstract methods; B assumes default implementation missing; D ignores g and h.

### Пояснение (Русский)
Абстрактный только f; default g и static h не учитываются в functional descriptor. Lambda реализует f=1; g=2; F.h=3, сумма 6. A неверно считает abstract methods; B предполагает отсутствие default; D игнорирует g и h.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J06-020

**Correct answer: C — 5**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.8)

### Explanation (English)
An abstract declaration matching a public instance method of Object, such as equals(Object), is excluded from the functional-interface abstract method count. f remains the single functional method and returns 5. A invents default zero; B assumes equals prevents implementation; D incorrectly counts equals as a second SAM.

### Пояснение (Русский)
Абстрактное объявление, совпадающее с public instance method Object, например equals(Object), исключается из подсчёта functional interface. f остаётся единственным функциональным методом и возвращает 5. A придумывает ноль; B считает equals препятствием; D ошибочно считает equals вторым SAM.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-021

**Correct answer: D — 3**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
String::length is an unbound instance-method reference. The Function argument supplies the receiver; apply("abc") invokes its length and boxes 3. A assumes no receiver value; B rejects the valid unbound form; C invents null.

### Пояснение (Русский)
String::length — unbound instance-method reference. Аргумент Function становится receiver; apply("abc") вызывает length и упаковывает 3. A предполагает отсутствие значения receiver; B отклоняет unbound form; C придумывает null.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-022

**Correct answer: A — 3**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The receiver "abc" is already bound when the method reference is created. Supplier.get needs no argument and invokes that receiver's length, returning 3. B assumes no input means zero; C requires an unnecessary receiver parameter; D invents null.

### Пояснение (Русский)
Receiver "abc" связывается при создании method reference. Supplier.get не требует аргумента, вызывает length этого receiver и возвращает 3. B считает отсутствие аргументов нулём; C требует лишний receiver-параметр; D придумывает null.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-023

**Correct answer: A, C, D — The source compiles.; The bound reference creation throws NullPointerException.; Replacing s::length with ()->s.length() defers dereference.**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.3)

### Explanation (English)
A bound method reference evaluates its receiver at creation and throws NullPointerException if it is null. The code compiles but never reaches print. A,C,D true; B ignores creation-time failure; E incorrectly delays receiver evaluation. The lambda replacement captures s and dereferences it only if called.

### Пояснение (Русский)
Bound method reference вычисляет receiver при создании и выбрасывает NullPointerException, если он null. Код компилируется, но print не достигается. A,C,D верны; B игнорирует ошибку создания; E ошибочно откладывает receiver. Lambda захватывает s и разыменовывает только при вызове.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-024

**Correct answer: B — D**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.27.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.4)

### Explanation (English)
Creating the lambda does not execute its body. Capturing the effectively final null reference s is legal; f.get is never called. Only D prints. A rejects null capture; C applies eager bound-method-reference evaluation; D's numeric zero alternative invents a length result.

### Пояснение (Русский)
Создание lambda не выполняет тело. Захват effectively final null-ссылки s допустим; f.get не вызывается. Печатается только D. A запрещает null capture; C применяет eager evaluation bound reference; вариант D с числом 0 придумывает результат length.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-025

**Correct answer: C — 13**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The Function target selects parseInt(String), which returns primitive int 12; adaptation boxes it to Integer. +1 unboxes and performs numeric addition to 13. A rejects compatible adaptation; B assumes valid digits fail; D uses String concatenation.

### Пояснение (Русский)
Target Function выбирает parseInt(String), результат int 12 упаковывается в Integer. +1 распаковывает и численно складывает до 13. A отвергает adaptation; B считает допустимые цифры ошибкой; D использует конкатенацию String.

**Verification expectation:** "13"; normal completion.

---

## OCP25-J06-026

**Correct answer: D — ab**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
In an unbound instance reference, the first BiFunction parameter supplies the String receiver and the second supplies concat's argument. Thus "a".concat("b") gives ab. A reverses them; B expects a static two-argument concat; C invents a null receiver.

### Пояснение (Русский)
В unbound instance reference первый параметр BiFunction — receiver String, второй — аргумент concat. "a".concat("b") даёт ab. A меняет порядок; B ожидает static concat с двумя аргументами; C придумывает null receiver.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-027

**Correct answer: A — false**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
ArrayList::new adapts to a no-arg Supplier. Every get invokes a constructor and creates a separate ArrayList; == compares references, yielding false. B assumes a cached singleton or compares contents; C rejects target-directed constructor selection; D invents null.

### Пояснение (Русский)
ArrayList::new адаптируется к Supplier без аргументов. Каждый get вызывает конструктор и создаёт отдельный ArrayList; == сравнивает ссылки, false. B предполагает singleton или сравнивает содержимое; C отвергает выбор конструктора по target; D придумывает null.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-028

**Correct answer: A — 4**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
int[]::new adapts to IntFunction<int[]> by accepting an int length. apply(4) creates a zero-initialized array of length 4. A correct; B confuses default element value with length; C rejects array constructor references; D assumes a negative length.

### Пояснение (Русский)
int[]::new адаптируется к IntFunction<int[]> с int-длиной. apply(4) создаёт массив длины 4 с нулевыми элементами. A верно; B путает default элемента с длиной; C запрещает array constructor reference; D предполагает отрицательную длину.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J06-029

**Correct answer: B — 5**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.1)

### Explanation (English)
The target argument is Integer. String.valueOf(Object) is applicable by reference widening before unboxing-based primitive overloads are considered; it produces text 5 for the Integer. A invents a cast failure; C assumes overload ambiguity; D assumes a null argument. The result is String, not int.

### Пояснение (Русский)
Target-аргумент Integer. String.valueOf(Object) применим через reference widening до рассмотрения примитивных перегрузок с unboxing; для Integer получается текст 5. A придумывает cast; C предполагает неоднозначность; D придумывает null. Результат String, не int.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-030

**Correct answer: C — A**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
System.out is the bound PrintStream receiver. Consumer<String> adapts to print(String); accept("A") calls it once. A rejects the compatible overload; B assumes null receiver; D ignores the actual print invocation.

### Пояснение (Русский)
System.out — связанный receiver PrintStream. Consumer<String> адаптируется к print(String); accept("A") вызывает его один раз. A отвергает совместимую перегрузку; B предполагает null receiver; D игнорирует print.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J06-031

**Correct answer: D — Compilation fails**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
Like a lambda, a method reference requires a target functional interface to determine arity and adaptation. var supplies none; D correct. A assumes a standalone function type; B,C predict runtime for rejected source. Function<String,Integer> provides a valid target.

### Пояснение (Русский)
Как lambda, method reference требует target functional interface для определения arity и adaptation. var его не даёт; D верно. A предполагает самостоятельный функциональный тип; B,C предсказывают runtime для отклонённого исходника. Function<String,Integer> задаёт допустимый target.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-032

**Correct answer: D — NullPointerException**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The unbound reference itself is created successfully. At apply(null), the first argument becomes the instance receiver; invoking length on null throws NullPointerException before print. A assumes empty-string semantics; B assumes a null result; C rejects a statically compatible argument.

### Пояснение (Русский)
Unbound reference создаётся успешно. При apply(null) первый аргумент становится receiver; вызов length на null выбрасывает NullPointerException до print. A предполагает пустую строку; B — null-результат; C отвергает статически допустимый аргумент.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-033

**Correct answer: A — false**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The method parameter provides Predicate<String> as target; String::isEmpty becomes a test of the supplied receiver. "x" is nonempty, so false. B reverses the predicate; C ignores the target; D invents null.

### Пояснение (Русский)
Параметр метода задаёт target Predicate<String>; String::isEmpty проверяет переданный receiver. "x" непустая, false. B обращает предикат; C игнорирует target; D придумывает null.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-034

**Correct answer: B — 5**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.1)

### Explanation (English)
BiFunction supplies two Integer arguments. Math.max has primitive overloads; after unboxing, int,int is the most specific applicable overload. It returns int 5, boxed to Integer. A invents a cast; C chooses the smaller value; D assumes ambiguity despite most-specific selection.

### Пояснение (Русский)
BiFunction задаёт два Integer. Math.max имеет примитивные перегрузки; после unboxing int,int — наиболее специфичная применимая. Возвращается int 5 с boxing. A придумывает cast; C выбирает меньшее; D предполагает неоднозначность вопреки most-specific.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-035

**Correct answer: C — B**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.3)

### Explanation (English)
The bound receiver is a nonnull B object held through A. Static resolution finds A.f; runtime virtual dispatch invokes B.f when get runs, printing B. A rejects valid reference; B invents null; D assumes the declared reference type fixes the implementation.

### Пояснение (Русский)
Связанный receiver — ненулевой B через A. Статическое разрешение находит A.f; dynamic dispatch при get вызывает B.f, печатается B. A отвергает reference; B придумывает null; D считает объявленный тип определяющим реализацию.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J06-036

**Correct answer: C — D**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
map is an intermediate lazy operation. No terminal operation requests elements, so the mapper never prints or doubles them. Only the explicit D prints. A assumes mapped values are printed; D assumes eager mapper execution; B rejects valid stream creation.

### Пояснение (Русский)
map — ленивая промежуточная операция. Нет terminal operation, запрашивающей элементы, mapper ничего не печатает и не удваивает. Только явный D. A предполагает печать преобразованных значений; D — eager mapper; B отвергает создание stream.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-037

**Correct answer: D — [4, 6]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
filter removes 1, leaving 2,3; map doubles the survivors to 4,6. toList triggers traversal and preserves encounter order. A ignores filter; B ignores map; C rejects a valid pipeline.

### Пояснение (Русский)
filter удаляет 1, остаются 2,3; map удваивает их до 4,6. toList запускает обход и сохраняет encounter order. A игнорирует filter; B игнорирует map; C отвергает pipeline.

**Verification expectation:** "[4, 6]"; normal completion.

---

## OCP25-J06-038

**Correct answer: A — [1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
map converts the strings to lengths [1,2,1]. distinct uses equality of those Integer values and preserves the first occurrences in this ordered stream, leaving [1,2]. B ignores deduplication; C assumes reordering; D rejects compatible boxing.

### Пояснение (Русский)
map преобразует строки в длины [1,2,1]. distinct использует равенство Integer и сохраняет первые вхождения в ordered stream, остаётся [1,2]. B игнорирует дедупликацию; C предполагает изменение порядка; D отвергает boxing.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-039

**Correct answer: B — [1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
sorted orders all elements naturally as [1,2,3]; limit(2) retains the first two, [1,2]. C applies limit without sorting; D limits before sorting; A rejects legal intermediate operations.

### Пояснение (Русский)
sorted сортирует все элементы естественно [1,2,3]; limit(2) оставляет первые два [1,2]. C применяет limit без сортировки; D ограничивает до сортировки; A отвергает промежуточные операции.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-040

**Correct answer: B — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
limit(2) first retains encounter-order values [3,1]; sorted orders only that truncated sequence to [1,3]. C sorts before limiting; D ignores sorting; A rejects valid chaining. Operation order matters.

### Пояснение (Русский)
limit(2) сначала оставляет [3,1] в encounter order; sorted сортирует только усечённую последовательность до [1,3]. C сортирует до limit; D игнорирует сортировку; A отвергает chaining. Порядок операций важен.

**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-041

**Correct answer: C — [3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
skip(2) discards 1 and 2, leaving [3,4]. limit(1) retains only 3. A skips an extra element; B ignores limit; D skips one rather than two.

### Пояснение (Русский)
skip(2) отбрасывает 1 и 2, остаётся [3,4]. limit(1) оставляет 3. A пропускает лишний элемент; B игнорирует limit; D пропускает один вместо двух.

**Verification expectation:** "[3]"; normal completion.

---

## OCP25-J06-042

**Correct answer: D — [1, -1, 2, -2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Each input is mapped to a two-element stream, and flatMap concatenates these streams in encounter order: [1,-1,2,-2]. A interleaves by sign instead; B drops negative values; C rejects a valid mapping to Stream<Integer>.

### Пояснение (Русский)
Каждый элемент преобразуется в поток из двух элементов, flatMap объединяет потоки в encounter order: [1,-1,2,-2]. A группирует по знаку; B теряет отрицательные; C отвергает допустимый mapping в Stream<Integer>.

**Verification expectation:** "[1, -1, 2, -2]"; normal completion.

---

## OCP25-J06-043

**Correct answer: A — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The flatMap contract treats a null mapped stream as empty. Input 2 contributes no element; 1 and 3 each contribute themselves. A correct; B assumes null mapper results are forbidden; C ignores the conditional; D rejects the valid lambda.

### Пояснение (Русский)
Контракт flatMap трактует null вместо mapped stream как пустой поток. 2 ничего не добавляет; 1 и 3 добавляют себя. A верно; B предполагает запрет null-результата mapper; C игнорирует условие; D отвергает допустимую lambda.

**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-044

**Correct answer: A — [1, 2, -2, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
mapMulti permits zero or more output elements per input via the supplied Consumer. Each input emits itself, and only even 2 emits -2 as well. A correct; B negates every input; C assumes odd inputs are filtered; D overlooks the valid explicit type argument and void-compatible block.

### Пояснение (Русский)
mapMulti позволяет выдавать ноль или больше элементов на вход через Consumer. Каждый вход выдаёт себя, только чётное 2 дополнительно выдаёт -2. A верно; B инвертирует все входы; C фильтрует нечётные; D игнорирует допустимый type argument и void-compatible block.

**Verification expectation:** "[1, 2, -2, 3]"; normal completion.

---

## OCP25-J06-045

**Correct answer: B — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The three-argument iterate tests the current value before including it. Seed 1 passes, next 3 passes, next 5 fails. B correct; C includes the failing boundary; D omits the seed and includes the failure; A rejects a supported overload.

### Пояснение (Русский)
Трёхаргументный iterate проверяет текущее значение до включения. Seed 1 проходит, 3 проходит, 5 нет. B верно; C включает не прошедшую границу; D пропускает seed и включает границу; A отвергает поддерживаемую перегрузку.

**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-046

**Correct answer: C — [2, 2, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
generate supplies an unbounded stream of 2 values, but limit(3) makes the requested result finite. toList collects three 2s. A ignores the short-circuiting limit; B rejects a valid Supplier; D assumes generate invokes the supplier once only.

### Пояснение (Русский)
generate создаёт неограниченный поток значений 2, но limit(3) делает результат конечным. toList собирает три двойки. A игнорирует short-circuiting limit; B отвергает Supplier; D предполагает единственный вызов supplier.

**Verification expectation:** "[2, 2, 2]"; normal completion.

---

## OCP25-J06-047

**Correct answer: B, C, E — The output is [1, 2].; takeWhile uses the longest matching prefix for ordered input.; Replacing takeWhile with filter would retain the last 1.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
For ordered input takeWhile retains the longest matching prefix. 1 and 2 pass, 3 ends the prefix, so the final 1 is not examined as a candidate for inclusion. B,C,E true. A and D apply filter semantics instead; filter would retain [1,2,1].

### Пояснение (Русский)
Для ordered input takeWhile оставляет самый длинный подходящий префикс. 1 и 2 проходят, 3 завершает префикс, последний 1 не включается. B,C,E верны. A и D применяют filter вместо takeWhile; filter оставил бы [1,2,1].

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-048

**Correct answer: D — [3, 1]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
dropWhile discards only the longest matching prefix [1,2], then retains everything starting at the first failure 3. Output [3,1]. A treats it as filter(x>=3); B describes the dropped prefix; C rejects a supported method.

### Пояснение (Русский)
dropWhile отбрасывает только самый длинный подходящий префикс [1,2], затем сохраняет всё начиная с первого нарушения 3. Вывод [3,1]. A трактует как filter(x>=3); B описывает отброшенный префикс; C отвергает метод.

**Verification expectation:** "[3, 1]"; normal completion.

---

## OCP25-J06-049

**Correct answer: A — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
allMatch on an empty stream returns true by vacuous truth, regardless of the predicate body; it never needs to evaluate that predicate. B assumes the predicate is called; C confuses matching with retrieving a missing value; D rejects a valid generic invocation.

### Пояснение (Русский)
allMatch пустого stream возвращает true по принципу vacuous truth независимо от тела predicate; вычислять predicate не требуется. B предполагает вызов predicate; C путает matching с извлечением отсутствующего значения; D отвергает generic-вызов.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-050

**Correct answer: B — false**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
anyMatch asks whether at least one element satisfies the predicate. There is no element, so false; the predicate returning true cannot change that. A rejects valid code; C confuses predicate result with existential match; D assumes an exception for emptiness.

### Пояснение (Русский)
anyMatch проверяет существование хотя бы одного подходящего элемента. Элементов нет, значит false; predicate с true не меняет этого. A отвергает код; C путает результат predicate с existential match; D предполагает исключение при пустом потоке.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-051

**Correct answer: C — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
noneMatch asks whether no element satisfies the predicate. Empty input contains no match, so true, and predicate is not evaluated. A assumes retrieval from an empty Optional; B rejects valid code; D treats noneMatch as anyMatch.

### Пояснение (Русский)
noneMatch проверяет отсутствие подходящих элементов. Пустой вход не содержит совпадений, true, predicate не вычисляется. A предполагает извлечение из пустого Optional; B отвергает код; D трактует noneMatch как anyMatch.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-052

**Correct answer: A — The final boolean is true; exact predicate side effects are not a portable guarantee.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The predicate is true for 2, so anyMatch returns true. It is a short-circuiting terminal operation; do not infer a portable exact side-effect trace from incidental traversal. A correct; B and D demand evaluation of all elements; C contradicts the existence of a match.

### Пояснение (Русский)
Predicate истинен для 2, anyMatch возвращает true. Это short-circuiting terminal operation; нельзя выводить переносимую точную трассу side effects из конкретного обхода. A верно; B и D требуют вычисления всех элементов; C противоречит существованию совпадения.

**Verification expectation:** true as suffix (other output allowed).

---

## OCP25-J06-053

**Correct answer: B — A stream must not be reused; this implementation detects reuse and throws IllegalStateException.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The first count consumes the stream and prints 2. A stream pipeline is single-use; the stated implementation detects the second terminal operation and throws IllegalStateException. B correct; A and D assume reuse; C mistakes a runtime lifecycle rule for static typing. Detection is not promised for every possible reuse pattern.

### Пояснение (Русский)
Первый count потребляет stream и печатает 2. Pipeline одноразовый; указанная реализация обнаруживает повторную терминальную операцию и выбрасывает IllegalStateException. B верно; A и D предполагают повторное использование; C путает runtime lifecycle с типизацией. Обнаружение не гарантировано для всех вариантов повторного использования.

**Verification expectation:** implementation probe: 2 followed by IllegalStateException.

---

## OCP25-J06-054

**Correct answer: A — 3**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Stream.of has encounter order [3,1,2]. parallel does not remove that order, and findFirst returns its first element 3. B and C describe possible findAny choices rather than findFirst; D assumes an empty Optional.

### Пояснение (Русский)
Stream.of имеет encounter order [3,1,2]. parallel его не отменяет, findFirst возвращает первый 3. B и C описывают возможные findAny вместо findFirst; D предполагает пустой Optional.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-055

**Correct answer: B — [3, 1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
forEachOrdered preserves encounter order and specifies a happens-before relationship between successive element actions, even in a parallel pipeline. The add actions occur in order, giving [3,1,2]. A rejects a void-compatible method reference; C invents sorting; D assumes unordered forEach. This does not make arbitrary concurrent ArrayList access safe.

### Пояснение (Русский)
forEachOrdered сохраняет encounter order и задаёт happens-before между последовательными действиями над элементами даже при parallel. add выполняются в порядке, [3,1,2]. A отвергает void-compatible reference; C придумывает сортировку; D предполагает unordered forEach. Это не делает произвольный конкурентный доступ к ArrayList безопасным.

**Verification expectation:** "[3, 1, 2]"; normal completion.

---

## OCP25-J06-056

**Correct answer: B — UnsupportedOperationException**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Stream.toList returns an unmodifiable List. The add method is available statically, but invocation throws UnsupportedOperationException. A names a lifecycle exception rather than unsupported mutation; C assumes mutability; D confuses an existing method with a supported operation.

### Пояснение (Русский)
Stream.toList возвращает unmodifiable List. Метод add статически доступен, но вызов выбрасывает UnsupportedOperationException. A называет lifecycle exception вместо запрета изменения; C предполагает изменяемость; D путает наличие метода с поддержкой операции.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J06-057

**Correct answer: C — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Unlike List.of or Collectors.toUnmodifiableList, Stream.toList can retain null elements. Ordered input yields a then null; comparison at index 1 is true. A incorrectly transfers the null ban; B rejects compatible typing; D assumes null is dropped.

### Пояснение (Русский)
В отличие от List.of или Collectors.toUnmodifiableList, Stream.toList может сохранять null. Ordered input даёт a, затем null; сравнение индекса 1 истинно. A переносит запрет null; B отвергает типизацию; D предполагает удаление null.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-058

**Correct answer: D — NullPointerException**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The cast selects the single-element Stream.of overload with a null String. findFirst cannot represent a selected null as a present Optional and specifies NullPointerException. A describes get on an empty Optional; B assumes null is treated as absence; C rejects a legal cast and invocation.

### Пояснение (Русский)
Cast выбирает одноэлементный Stream.of с null String. findFirst не может представить выбранный null как присутствующий Optional и выбрасывает NullPointerException. A описывает get пустого Optional; B считает null отсутствием; C отвергает допустимый cast и вызов.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-059

**Correct answer: A — [1, 2, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
concat emits every element of the first stream followed by every element of the second. Ordered sources produce [1,2,3]. B reverses sources; C interleaves them; D rejects compatible element types.

### Пояснение (Русский)
concat выдаёт все элементы первого потока, затем второго. Ordered sources дают [1,2,3]. B меняет источники местами; C перемешивает их; D отвергает совместимые типы.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J06-060

**Correct answer: A, C, D — The final boolean is true.; peek invocation may be elided for a size-preserving pipeline followed by count.; The exact preceding peek output is not guaranteed.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The source has known size 3 and peek cannot change cardinality. count may obtain size without traversal, eliding peek; boolean comparison is still true. A,C,D true; B and E incorrectly require traversal and exact side effects. A particular JDK output is not the portable contract.

### Пояснение (Русский)
Источник имеет известный размер 3, peek не меняет кардинальность. count может получить размер без обхода, пропустив peek; сравнение всё равно true. A,C,D верны; B и E ошибочно требуют обход и точные side effects. Вывод конкретного JDK не равен переносимому контракту.

**Verification expectation:** "true" as suffix (other output allowed).

---

## OCP25-J06-061

**Correct answer: B — [a,b]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
joining inserts the delimiter only between elements and surrounds the whole result with the given prefix and suffix. Thus [a,b], without an added space. A rejects the valid overload; C invents a space; D omits prefix and suffix.

### Пояснение (Русский)
joining вставляет delimiter только между элементами и окружает результат заданными prefix и suffix. Получаем [a,b] без добавленного пробела. A отвергает перегрузку; C придумывает пробел; D пропускает prefix/suffix.

**Verification expectation:** "[a,b]"; normal completion.

---

## OCP25-J06-062

**Correct answer: C — []**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
No elements means no delimiter, but the prefix [ and suffix ] remain. C [] correct; A adds a delimiter without elements; B assumes empty input is invalid; D ignores the configured framing.

### Пояснение (Русский)
Нет элементов — нет delimiter, но prefix [ и suffix ] остаются. C [] верно; A добавляет delimiter без элементов; B считает пустой вход недопустимым; D игнорирует обрамление.

**Verification expectation:** "[]"; normal completion.

---

## OCP25-J06-063

**Correct answer: C — 10 violates the identity requirement; do not assume a portable reduction result from this use.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The two-argument reduce requires an identity e such that accumulator(e,t)=t for all t. Addition has identity 0, not 10. C correct; A misidentifies the neutral element; B confuses a semantic precondition with a type error; D claims a guaranteed result across evaluation strategies despite the violated contract. A sequential JDK may print 16, but that probe does not validate the reduction law.

### Пояснение (Русский)
Двухаргументный reduce требует identity e: accumulator(e,t)=t для всех t. Для сложения identity 0, не 10. C верно; A ошибается в нейтральном элементе; B путает семантическое условие с типизацией; D гарантирует результат разных стратегий вопреки нарушенному контракту. Sequential JDK может вывести 16, но такой probe не подтверждает закон редукции.

**Verification expectation:** implementation probe: 16; not a portable contract guarantee.

---

## OCP25-J06-064

**Correct answer: D — 0**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
With identity-based reduce, an empty stream yields the identity itself, 0. A assumes null; B applies Optional retrieval semantics; C rejects a legal accumulator.

### Пояснение (Русский)
Reduce с identity на пустом stream возвращает сам identity, 0. A предполагает null; B применяет семантику извлечения Optional; C отвергает accumulator.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J06-065

**Correct answer: A — true**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The no-identity overload returns Optional<Integer>. Empty input has no reduced value, so the Optional is empty and isEmpty returns true. B assumes an implicit numeric identity; C confuses isEmpty with get; D rejects the overload.

### Пояснение (Русский)
Перегрузка без identity возвращает Optional<Integer>. У пустого входа нет результата редукции, Optional пуст и isEmpty=true. B предполагает неявный числовой identity; C путает isEmpty с get; D отвергает перегрузку.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-066

**Correct answer: B — 6**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The identity 0 is neutral for sum, and accumulator and combiner are both addition, satisfying compatibility. Values reduce to 6. A rejects a legal three-argument overload; C ignores all inputs; D counts elements rather than adding.

### Пояснение (Русский)
Identity 0 нейтрален для суммы, accumulator и combiner — сложение, совместимость соблюдена. Значения дают 6. A отвергает трёхаргументную перегрузку; C игнорирует вход; D считает элементы вместо сложения.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J06-067

**Correct answer: C — 3**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The three-argument reduce permits an accumulated type different from the element type. U is Integer, accumulator adds each String length (1+2), combiner sums partial counts. C correct; A assumes string concatenation; B assumes U must be String; D counts elements rather than lengths.

### Пояснение (Русский)
Трёхаргументный reduce допускает тип накопителя, отличный от элемента. U — Integer, accumulator добавляет длины String (1+2), combiner суммирует частичные значения. C верно; A предполагает конкатенацию; B требует U=String; D считает элементы, не длины.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-068

**Correct answer: C — 2**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
toSet accumulates distinct elements by equality: a and b, size 2. C correct; A merges unequal strings; D counts repeated a; B rejects a valid collector. Encounter order and concrete set implementation are not guaranteed.

### Пояснение (Русский)
toSet накапливает различные по равенству элементы a и b, size=2. C верно; A объединяет разные строки; D считает повтор a; B отвергает collector. Encounter order и конкретная реализация Set не гарантируются.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J06-069

**Correct answer: D — [1, 2, 3]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
toCollection(ArrayList::new) explicitly supplies mutable ArrayList instances. After collecting 1 and 2, add(3) succeeds; D [1,2,3]. A applies Stream.toList immutability; B ignores add; C rejects constructor inference.

### Пояснение (Русский)
toCollection(ArrayList::new) явно предоставляет изменяемые ArrayList. После сбора 1 и 2 add(3) успешен; D [1,2,3]. A переносит неизменяемость Stream.toList; B игнорирует add; C отвергает вывод конструктора.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J06-070

**Correct answer: A — NullPointerException**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
toUnmodifiableList explicitly disallows null elements. The input includes null, so collection throws NullPointerException. A correct; B incorrectly uses Stream.toList null behavior; C names a different exception; D rejects valid typing.

### Пояснение (Русский)
toUnmodifiableList явно запрещает null. Вход содержит null, сбор выбрасывает NullPointerException. A верно; B переносит поведение Stream.toList с null; C называет другое исключение; D отвергает допустимую типизацию.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-071

**Correct answer: B — bb**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Key mapper computes lengths 1 and 2; value mapper identity retains strings a and bb. Lookup key 2 returns bb. A rejects valid mapper inference; C reads key 1; D confuses key with value.

### Пояснение (Русский)
Key mapper вычисляет длины 1 и 2; value mapper identity сохраняет a и bb. По ключу 2 возвращается bb. A отвергает вывод mapper; C читает ключ 1; D путает ключ со значением.

**Verification expectation:** "bb"; normal completion.

---

## OCP25-J06-072

**Correct answer: A, C, D — The code compiles.; The two keys collide.; IllegalStateException is thrown.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Both strings have length 1 and therefore generate the same Integer key. The two-argument toMap has no supplied merge function and throws IllegalStateException on duplicate mapped keys. A,C,D true; B and E invent silent first-wins or last-wins policies.

### Пояснение (Русский)
Обе строки длины 1, поэтому создают одинаковый Integer key. Двухаргументный toMap не имеет заданной merge function и выбрасывает IllegalStateException при дубле ключа. A,C,D верны; B и E придумывают молчаливые first-wins или last-wins.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J06-073

**Correct answer: C — ab**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Both keys equal 1, but this overload supplies a merge function. In the shown sequential ordered collection the existing a and incoming b combine into ab. C correct; A and D assume first/last wins; B ignores the merge overload.

### Пояснение (Русский)
Оба ключа равны 1, но эта перегрузка задаёт merge function. В показанном последовательном ordered сборе существующее a и входное b объединяются в ab. C верно; A и D предполагают first/last wins; B игнорирует merge overload.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-074

**Correct answer: D — [b, a]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Keys are the original strings b and a; values are lengths 1. The four-argument toMap uses LinkedHashMap, preserving insertion order in this sequential collection. D [b,a] correct; A assumes sorting; B lists values rather than keys; C rejects the supplied map factory.

### Пояснение (Русский)
Ключи — исходные b и a, значения — длины 1. Четырёхаргументный toMap использует LinkedHashMap, сохраняющий порядок вставки при данном последовательном сборе. D [b,a] верно; A предполагает сортировку; B перечисляет значения вместо ключей; C отвергает фабрику map.

**Verification expectation:** "[b, a]"; normal completion.

---

## OCP25-J06-075

**Correct answer: A — [a, c]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
groupingBy classifies by String.length. Key 1 groups a and c in their encounter order; bb belongs to key 2. A correct; B reverses the group; C ignores classification; D rejects a valid classifier.

### Пояснение (Русский)
groupingBy классифицирует по String.length. Ключ 1 объединяет a и c в encounter order; bb относится к ключу 2. A верно; B обращает группу; C игнорирует классификацию; D отвергает classifier.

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
