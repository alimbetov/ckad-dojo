# J06 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See guide for references.

## OCP25-J06-001

**Correct answer: A — true**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L1 · **Reference:** Java SE 25 function/Predicate (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Predicate.html)

### Explanation (English)
The target Predicate<Integer> supplies Integer as the parameter type. test(3) unboxes 3 for comparison with 2, yielding true. B reverses the comparison; C ignores target typing; D assumes an incompatible argument.

### Пояснение (Русский)
Target Predicate<Integer> задаёт Integer как тип параметра. test(3) распаковывает 3 для сравнения с 2, результат true. B меняет сравнение; C игнорирует target typing; D предполагает несовместимый аргумент.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change `p.test(3)` to `p.test(2)`.

**EN — Reason:** false: the comparison is strict; Integer is unboxed. A null argument would fail during unboxing, not yield false.

**RU — Предскажи:** Замени `p.test(3)` на `p.test(2)`.

**RU — Разбор:** false: сравнение строгое; Integer распаковывается. null вызвал бы NPE при распаковке.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-002

**Correct answer: B — N2**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L1 · **Reference:** Java SE 25 function/Function (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Function.html)

### Explanation (English)
Function<Integer,String>.apply accepts boxed 2 and returns the concatenation N2. A invents a cast failure; C ignores the prefix; D rejects the compatible String result.

### Пояснение (Русский)
Function<Integer,String>.apply принимает упакованное 2 и возвращает конкатенацию N2. A придумывает сбой cast; C игнорирует префикс; D отвергает совместимый результат String.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the lambda to `x->String.valueOf(x+1)`.

**EN — Reason:** Result 3 as String. Function<T,R> accepts Integer and returns String; numeric addition occurs before conversion.

**RU — Предскажи:** Замени lambda на `x->String.valueOf(x+1)`.

**RU — Разбор:** Результат строка 3. Function принимает Integer и возвращает String; сложение происходит до преобразования.

**Verification expectation:** "N2"; normal completion.

---

## OCP25-J06-003

**Correct answer: A, C — The lambda is valid for Consumer<String>.; The length result is discarded.**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.3)

### Explanation (English)
A method invocation is a statement expression, so s->s.length() is void-compatible in this Consumer context even though length returns int. accept discards the result and only D is printed. A,C true; B incorrectly gives accept a result; D excludes legal statement expressions; E assumes discarded length is printed.

### Пояснение (Русский)
Вызов метода — statement expression, поэтому s->s.length() void-compatible для Consumer, хотя length возвращает int. accept отбрасывает результат, печатается только D. A,C верны; B ошибочно даёт accept результат; D исключает допустимые statement expressions; E считает отброшенную длину напечатанной.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `s->s.length()` with `s->s.length()+1`.

**EN — Reason:** Compilation fails: addition is not a statement expression, unlike a method invocation. A Consumer requires a void-compatible body.

**RU — Предскажи:** Замени `s->s.length()` на `s->s.length()+1`.

**RU — Разбор:** Ошибка компиляции: сложение не statement expression, в отличие от вызова метода. Consumer требует void-compatible тело.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-004

**Correct answer: C — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.3)

### Explanation (English)
x+1 is an arithmetic expression, not a statement expression permitted as the body of a void-target expression lambda. Consumer requires void compatibility; compilation fails. A confuses arithmetic with a statement expression; D predicts execution of invalid source; B invents a null argument. Contrast x->x++ or x->{int y=x+1;}.

### Пояснение (Русский)
x+1 — арифметическое выражение, не statement expression для expression lambda с void target. Consumer требует void compatibility; ошибка компиляции. A путает арифметику со statement expression; D предполагает выполнение недопустимого исходника; B придумывает null. Сравните x->x++ или x->{int y=x+1;}.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `x->x+1` with `x->{int y=x+1;}`.

**EN — Reason:** Compiles, no output. The block completes normally with no returned value; computing a local value does not alter the caller's Integer.

**RU — Предскажи:** Замени `x->x+1` на `x->{int y=x+1;}`.

**RU — Разбор:** Компилируется, вывода нет. Блок завершается без return значения; локальное вычисление не меняет Integer вызывающего кода.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-005

**Correct answer: D — 3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L1 · **Reference:** Java SE 25 function/Supplier (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Supplier.html)

### Explanation (English)
Supplier<Integer> has a no-argument get returning Integer. The block explicitly returns 3, which boxes. A assumes default zero; B rejects the valid value-compatible block; C invents null unboxing.

### Пояснение (Русский)
Supplier<Integer> имеет get без аргументов с результатом Integer. Блок явно возвращает 3 с boxing. A предполагает ноль по умолчанию; B отвергает value-compatible block; C придумывает unboxing null.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Remove `return` from the block, using `()->{int n=3;}`.

**EN — Reason:** Compilation fails: Supplier<Integer> needs a value-compatible body. `()->3` is a valid expression-bodied alternative.

**RU — Предскажи:** Убери `return`, используй `()->{int n=3;}`.

**RU — Разбор:** Ошибка: Supplier<Integer> требует value-compatible тело. Допустимый короткий вариант — `()->3`.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-006

**Correct answer: A — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
The block contains only x++ as a statement and can complete normally without a value. Function<Integer,Integer> requires a value-compatible block, so A is correct. B assumes an implicit return of the incremented value; C assumes implicit return of the old value; D overlooks the value-return requirement of a block lambda. A block needs return.

### Пояснение (Русский)
Блок содержит только statement x++ и может нормально завершиться без значения. Function<Integer,Integer> требует value-compatible block, поэтому A верно. B предполагает неявный возврат нового значения; C — старого; D игнорирует требование результата у блочной lambda. В блоке нужен return.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the body with `{return ++x;}`.

**EN — Reason:** Result 2 for argument 1. A block must return a compatible value on normal paths; incrementing the lambda parameter is legal.

**RU — Предскажи:** Замени тело на `{return ++x;}`.

**RU — Разбор:** Результат 2 при аргументе 1. Блок должен вернуть совместимое значение; изменять параметр lambda можно.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-007

**Correct answer: B — 5**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.1)

### Explanation (English)
Both lambda parameters use var, which is permitted consistently. The BiFunction target supplies Integer types; a+b unboxes, adds 2+3, and boxes 5 for the return. A invents a cast; C assumes String concatenation; D incorrectly bans var parameters.

### Пояснение (Русский)
Оба lambda-параметра используют var, что допустимо при единообразии. Target BiFunction задаёт Integer; a+b распаковывает, складывает 2+3 и упаковывает 5. A придумывает cast; C предполагает конкатенацию String; D запрещает var-параметры.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace both `var` parameters with implicit parameters `(a,b)`.

**EN — Reason:** Still 5. Target BiFunction determines both parameter types; var is optional but styles cannot be mixed.

**RU — Предскажи:** Замени оба `var` на `(a,b)`.

**RU — Разбор:** По-прежнему 5. BiFunction определяет типы параметров; var необязателен, но стили нельзя смешивать.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-008

**Correct answer: B — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.1)

### Explanation (English)
A lambda parameter list cannot mix var declarations and implicitly typed identifiers. (var a,b) is rejected regardless of the unused variable f. A,D predict runtime; C incorrectly assumes var applies to following parameters. Use (var a,var b) or (a,b).

### Пояснение (Русский)
Список lambda-параметров не может смешивать var и неявно типизированные идентификаторы. (var a,b) отклоняется, даже если f не используется. A,D предсказывают runtime; C ошибочно распространяет var на следующие параметры. Используйте (var a,var b) или (a,b).

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change `(var a,b)` to `(var a,var b)` and print `f.apply(2,3)`.

**EN — Reason:** Compiles and prints 5. All lambda parameters must consistently use var, explicit types, or implicit syntax.

**RU — Предскажи:** Замени `(var a,b)` на `(var a,var b)` и напечатай `f.apply(2,3)`.

**RU — Разбор:** Компилируется, вывод 5. Все параметры должны последовательно использовать var, явные типы или неявный синтаксис.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-009

**Correct answer: C — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.1)

### Explanation (English)
Lambda parameters cannot mix explicitly named types and var. (Integer a,var b) fails at compilation, even though both inferred types would be Integer. A,B predict runtime; D assumes the target fixes illegal syntax. Use (Integer a,Integer b) or (var a,var b).

### Пояснение (Русский)
Lambda-параметры не могут смешивать явные типы и var. (Integer a,var b) не компилируется, хотя оба выведенных типа были бы Integer. A,B предсказывают runtime; D считает target исправляющим синтаксис. Используйте (Integer a,Integer b) или (var a,var b).

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `var b` with `Integer b` and print `f.apply(2,3)`.

**EN — Reason:** Compiles and produces 5. Both explicit parameter types match the functional interface; mixing explicit types with var is forbidden.

**RU — Предскажи:** Замени `var b` на `Integer b` и напечатай `f.apply(2,3)`.

**RU — Разбор:** Компилируется, вывод 5. Оба явных типа соответствуют интерфейсу; смешивание с var запрещено.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-010

**Correct answer: D — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
A lambda is a poly expression needing a target functional interface. A var initializer provides no such target; the compiler cannot infer an independent function type. D correct; A invents a target functional interface from the body; B,C predict runtime. Supply IntUnaryOperator or cast the initializer to it.

### Пояснение (Русский)
Lambda — poly expression, требующее target functional interface. var-инициализатор не задаёт такой target; независимый функциональный тип не выводится. D верно; A придумывает target functional interface из тела; B,C предсказывают runtime. Укажите IntUnaryOperator или приведите инициализатор к нему.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `var f` with `IntUnaryOperator f` and print `f.applyAsInt(4)`.

**EN — Reason:** Output 5. A lambda is a poly expression needing a target functional interface; var cannot infer that interface from its shape alone.

**RU — Предскажи:** Замени `var f` на `IntUnaryOperator f`, напечатай `f.applyAsInt(4)`.

**RU — Разбор:** Вывод 5. Lambda — poly expression, ей нужен целевой функциональный интерфейс; var не выводит его из формы lambda.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-011

**Correct answer: A — 3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
n is initialized to 2 and never reassigned, so it is effectively final and can be captured. get computes n+1 and returns 3. B ignores addition; C wrongly requires an explicit final modifier; D overlooks legal local capture.

### Пояснение (Русский)
n инициализирована 2 и не переназначается, значит effectively final и может захватываться. get вычисляет n+1 и возвращает 3. B игнорирует сложение; C требует явный final; D игнорирует допустимый local capture.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change initial `n` to 5.

**EN — Reason:** Result 6. Capture reads an effectively final local; the variable need not be declared final, but must not be reassigned.

**RU — Предскажи:** Измени начальное `n` на 5.

**RU — Разбор:** Результат 6. Захватываемая локальная переменная effectively final: final необязателен, но повторное присваивание недопустимо.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-012

**Correct answer: B, C, E — The source fails compilation.; The later increment makes n non-effectively-final.; Removing n++ makes the code compile.**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
n++ is an assignment-like modification of the local n, even though it appears after lambda creation. n is not effectively final anywhere for this capture. B,C,E true; A predicts execution; D falsely assumes mutable local reference capture. Removing the increment leaves a legal capture and result 3.

### Пояснение (Русский)
n++ изменяет локальную n, хотя стоит после создания lambda. n не effectively final для захвата. B,C,E верны; A предсказывает выполнение; D ошибочно предполагает захват изменяемой локальной переменной по ссылке. Удаление инкремента делает захват допустимым, результат 3.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `n++` with `int m=n+1;` and retain the supplier call.

**EN — Reason:** Compiles and prints 3. Reading n to initialize another variable does not assign to n; effective finality is determined statically.

**RU — Предскажи:** Замени `n++` на `int m=n+1;`.

**RU — Разбор:** Компилируется, вывод 3. Чтение n при инициализации m не является присваиванием n; effective finality определяется статически.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-013

**Correct answer: B — 3:4**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
The captured variable n is an effectively final array reference; its element is mutable. First get increments 2 to 3, second increments 3 to 4. B correct; A confuses reference reassignment with element mutation; C assumes independent snapshots; D applies postfix increment.

### Пояснение (Русский)
Захватывается effectively final ссылка n на массив; элемент изменяем. Первый get увеличивает 2 до 3, второй 3 до 4. B верно; A путает переназначение ссылки с изменением элемента; C предполагает отдельные снимки; D применяет postfix increment.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `++n[0]` with `n[0]++`.

**EN — Reason:** Output 2:3. The captured reference stays effectively final; array elements can change. Post-increment returns the old value.

**RU — Предскажи:** Замени `++n[0]` на `n[0]++`.

**RU — Разбор:** Вывод 2:3. Захваченная ссылка effectively final, но элементы массива изменяемы. Постфиксный инкремент возвращает старое значение.

**Verification expectation:** "3:4"; normal completion.

---

## OCP25-J06-014

**Correct answer: C — 3:3**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.27.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.2)

### Explanation (English)
n is a static field, not a captured local variable. The lambda increments it from 2 to 3 and returns the new value; the subsequent field read is also 3. A uses postfix semantics; B wrongly extends effective-final restriction to fields; D assumes mutation is not retained.

### Пояснение (Русский)
n — static field, не захваченная локальная переменная. Lambda увеличивает его с 2 до 3 и возвращает новое значение; последующее чтение тоже 3. A использует postfix; B распространяет effective-final на поля; D предполагает несохранение изменения.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace static `n` with a local `int n=2` inside main.

**EN — Reason:** Compilation fails: incrementing captured local n violates effective finality. Static fields are not subject to that local-capture rule.

**RU — Предскажи:** Замени static `n` на локальное `int n=2` внутри main.

**RU — Разбор:** Ошибка компиляции: инкремент захваченной локальной n нарушает effective finality. Static поля не подчиняются этому ограничению.

**Verification expectation:** "3:3"; normal completion.

---

## OCP25-J06-015

**Correct answer: D — Compilation fails**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 6.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4)

### Explanation (English)
A lambda parameter may not redeclare a local variable with the same name in an enclosing local scope. The outer x is still in scope, so the parameter x is illegal. D correct; A assumes shadowing is allowed; B,C predict runtime. Rename the parameter.

### Пояснение (Русский)
Lambda-параметр не может повторно объявить имя локальной переменной во внешней локальной области. Внешняя x в scope, поэтому параметр x недопустим. D верно; A предполагает разрешённое shadowing; B,C предсказывают runtime. Переименуйте параметр.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Rename the lambda parameter to `y` and print `f.apply(2)`.

**EN — Reason:** Output 3. Lambda parameters cannot redeclare a local variable in the enclosing scope; renaming avoids the conflict.

**RU — Предскажи:** Переименуй параметр lambda в `y`, напечатай `f.apply(2)`.

**RU — Разбор:** Вывод 3. Lambda не может повторно объявить локальную переменную окружающей области; другое имя устраняет конфликт.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-016

**Correct answer: D — false**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 15.23 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.23)

### Explanation (English)
For null input, s!=null is false. && short-circuits, so s.length() is never invoked; test returns false. A ignores the condition; B assumes eager right-side evaluation; C rejects a valid Predicate.

### Пояснение (Русский)
При null условие s!=null ложно. && short-circuit, s.length() не вызывается; test=false. A игнорирует условие; B предполагает немедленное вычисление правой части; C отвергает допустимый Predicate.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Reverse the operands: `s.length()>0&&s!=null`.

**EN — Reason:** A null input throws NPE before the null check. && evaluates left to right and skips the right operand only if the left is false.

**RU — Предскажи:** Поменяй операнды: `s.length()>0&&s!=null`.

**RU — Разбор:** При null возникает NPE до проверки. && вычисляется слева направо и пропускает правый операнд только при false слева.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-017

**Correct answer: A — false**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** Java SE 25 function/Predicate (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Predicate.html)

### Explanation (English)
Predicate.and evaluates p first. With -2, p is false, so q is skipped and the combined result is false. B evaluates only evenness; C rejects the valid default method; D invents null. This is conditional AND, not an eager conjunction.

### Пояснение (Русский)
Predicate.and сначала вычисляет p. Для -2 p=false, q пропускается, общий результат false. B проверяет только чётность; C отвергает default method; D придумывает null. Это условное AND, не eager conjunction.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `p.and(q)` with `p.or(q)`.

**EN — Reason:** true for -2: p is false, q is true. or short-circuits on true, and on false; evaluation order matters when predicates throw.

**RU — Предскажи:** Замени `p.and(q)` на `p.or(q)`.

**RU — Разбор:** true для -2: p=false, q=true. or останавливается при true, and — при false; порядок важен при исключениях.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-018

**Correct answer: B — 8:7**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** Java SE 25 function/Function (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/function/Function.html)

### Explanation (English)
f.andThen(g) applies f then g: (3+1)*2=8. f.compose(g) applies g then f: 3*2+1=7. B correct; A uses compose twice; C swaps the two orders; D uses andThen twice.

### Пояснение (Русский)
f.andThen(g) применяет f, затем g: (3+1)*2=8. f.compose(g) применяет g, затем f: 3*2+1=7. B верно; A дважды использует compose; C меняет порядок; D дважды использует andThen.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the input from 3 to 4 in both applications.

**EN — Reason:** 10:9. andThen applies f then g; compose applies g then f. Order is observable for noncommuting functions.

**RU — Предскажи:** Замени вход 3 на 4 в обоих вызовах.

**RU — Разбор:** 10:9. andThen сначала f, затем g; compose — сначала g, затем f. Порядок важен для некоммутирующих функций.

**Verification expectation:** "8:7"; normal completion.

---

## OCP25-J06-019

**Correct answer: C — 6**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L2 · **Reference:** JLS 9.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.8)

### Explanation (English)
Only f is abstract; default g and static h do not count toward the functional descriptor. Lambda implements f=1; g=2; F.h=3, total 6. A incorrectly counts default and static methods as abstract; B assumes default implementation missing; D ignores g and h.

### Пояснение (Русский)
Абстрактный только f; default g и static h не учитываются в functional descriptor. Lambda реализует f=1; g=2; F.h=3, сумма 6. A ошибочно считает default и static абстрактными; B предполагает отсутствие default; D игнорирует g и h.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `default int g(){return 2;}` with `int g();`.

**EN — Reason:** Compilation fails: F now has two distinct abstract methods, so the annotation and lambda assignment are invalid.

**RU — Предскажи:** Замени `default int g(){return 2;}` на `int g();`.

**RU — Разбор:** Ошибка: F теперь имеет два различных абстрактных метода; аннотация и lambda недопустимы.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J06-020

**Correct answer: C — 5**

**Topic:** Lambdas and Functional Interfaces · **Difficulty:** L3 · **Reference:** JLS 9.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html#jls-9.8)

### Explanation (English)
An abstract declaration matching a public instance method of Object, such as equals(Object), is excluded from the functional-interface abstract method count. f remains the single functional method and returns 5. A invents default zero; B incorrectly demands a second functional implementation; D incorrectly counts equals as a second SAM.

### Пояснение (Русский)
Абстрактное объявление, совпадающее с public instance method Object, например equals(Object), исключается из подсчёта functional interface. f остаётся единственным функциональным методом и возвращает 5. A придумывает ноль; B ошибочно требует вторую функциональную реализацию; D ошибочно считает equals вторым SAM.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `boolean equals(Object o)` with `boolean same(Object o)`.

**EN — Reason:** Compilation fails: same is a new abstract method. A declaration matching a public Object method does not count toward the single abstract method requirement.

**RU — Предскажи:** Замени `boolean equals(Object o)` на `boolean same(Object o)`.

**RU — Разбор:** Ошибка: same — новый абстрактный метод. Объявление, совпадающее с public методом Object, не учитывается в требовании SAM.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-021

**Correct answer: A — Compilation fails**

**Topic:** Target typing and overload resolution · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27)

### Explanation (English)
The implicitly typed lambda is compatible with both unrelated functional interfaces; neither overload is more specific here. B/C presume return-type preference without explicit parameter typing; D moves overload resolution to runtime. An explicit cast to ToIntFunction<String> disambiguates.

### Пояснение (Русский)
Неявно типизированная lambda совместима с обоими несвязанными интерфейсами; здесь ни одна перегрузка не более специфична. B/C предполагают приоритет возвращаемого типа без явного типа параметра; D переносит разрешение перегрузки в runtime. Явный cast к ToIntFunction<String> устраняет неоднозначность.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Cast the argument to `(ToIntFunction<String>)(s->s.length())`.

**EN — Reason:** Compiles. The cast fixes the target interface before overload selection, and the primitive-returning overload is selected. No output because its body is empty.

**RU — Предскажи:** Приведи аргумент к `(ToIntFunction<String>)(s->s.length())`.

**RU — Разбор:** Компилируется: cast фиксирует целевой интерфейс, выбирается перегрузка с примитивным результатом. Вывода нет, тело пустое.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-022

**Correct answer: A — 3**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The receiver "abc" is already bound when the method reference is created. Supplier.get needs no argument and invokes that receiver's length, returning 3. B assumes no input means zero; C requires an unnecessary receiver parameter; D invents null.

### Пояснение (Русский)
Receiver "abc" связывается при создании method reference. Supplier.get не требует аргумента, вызывает length этого receiver и возвращает 3. B считает отсутствие аргументов нулём; C требует лишний receiver-параметр; D придумывает null.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the receiver with `"abcd"`.

**EN — Reason:** 4. A bound method reference captures the receiver when constructed; Supplier.get supplies no receiver argument.

**RU — Предскажи:** Замени receiver на `"abcd"`.

**RU — Разбор:** 4. Bound method reference захватывает receiver при создании; Supplier.get не получает receiver аргументом.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-023

**Correct answer: A, C, D — The source compiles.; The bound reference creation throws NullPointerException.; Replacing s::length with ()->s.length() defers dereference.**

**Topic:** Method References, Target Typing · **Difficulty:** L4 · **Reference:** JLS 15.13.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.3)

### Explanation (English)
A bound method reference evaluates its receiver at creation and throws NullPointerException if it is null. The code compiles but never reaches print. A,C,D true; B ignores creation-time failure; E incorrectly delays receiver evaluation. The lambda replacement captures s and dereferences it only if called.

### Пояснение (Русский)
Bound method reference вычисляет receiver при создании и выбрасывает NullPointerException, если он null. Код компилируется, но print не достигается. A,C,D верны; B игнорирует ошибку создания; E ошибочно откладывает receiver. Lambda захватывает s и разыменовывает только при вызове.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use `Supplier<Integer> f=()->s.length();` and call `f.get()` after printing D.

**EN — Reason:** D is printed, then NPE occurs. A bound method reference checks the receiver at creation; a lambda can defer dereference until invocation.

**RU — Предскажи:** Используй `Supplier<Integer> f=()->s.length();`, вызови `f.get()` после печати D.

**RU — Разбор:** Сначала D, затем NPE. Bound reference проверяет receiver при создании, lambda откладывает разыменование до вызова.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-024

**Correct answer: B — D**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.27.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.27.4)

### Explanation (English)
Creating the lambda does not execute its body. Capturing the effectively final null reference s is legal; f.get is never called. Only D prints. A rejects null capture; C applies eager bound-method-reference evaluation; D's numeric zero alternative invents a length result.

### Пояснение (Русский)
Создание lambda не выполняет тело. Захват effectively final null-ссылки s допустим; f.get не вызывается. Печатается только D. A запрещает null capture; C применяет eager evaluation bound reference; вариант D с числом 0 придумывает результат length.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Call `f.get()` before printing D.

**EN — Reason:** NPE occurs before D. Creating a lambda does not execute its body; invoking get does.

**RU — Предскажи:** Вызови `f.get()` перед печатью D.

**RU — Разбор:** NPE до D. Создание lambda не выполняет её тело; get запускает его.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-025

**Correct answer: B — I**

**Topic:** Target typing and primitive specialization · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
An explicitly typed lambda has a primitive result expression, so the more-specific functional interface rule prefers int over Integer. A misses primitive preference, C assumes the ambiguity of an implicitly typed lambda, D assumes both overloads run.

### Пояснение (Русский)
У явно типизированной lambda результат — primitive int, поэтому правило more specific выбирает int вместо Integer. A пропускает приоритет примитива, C переносит неоднозначность неявной lambda, D предполагает вызов обеих перегрузок.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Cast the argument to `Function<String,Integer>` while keeping explicit parameter syntax.

**EN — Reason:** The F overload is selected and prints F. The int result of length is boxed for Function; explicit target controls selection.

**RU — Предскажи:** Приведи аргумент к `Function<String,Integer>`, сохрани явный параметр.

**RU — Разбор:** Выбирается F, вывод F. int результата length упаковывается в Integer; явный target определяет перегрузку.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J06-026

**Correct answer: D — ab**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
In an unbound instance reference, the first BiFunction parameter supplies the String receiver and the second supplies concat's argument. Thus "a".concat("b") gives ab. A reverses them; B expects a static two-argument concat; C invents a null receiver.

### Пояснение (Русский)
В unbound instance reference первый параметр BiFunction — receiver String, второй — аргумент concat. "a".concat("b") даёт ab. A меняет порядок; B ожидает static concat с двумя аргументами; C придумывает null receiver.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Swap the arguments in `f.apply("a","b")`.

**EN — Reason:** ba. For an unbound instance method reference, the first functional argument is the receiver, the second is concat's argument.

**RU — Предскажи:** Поменяй местами аргументы `f.apply("a","b")`.

**RU — Разбор:** ba. Для unbound instance reference первый функциональный аргумент — receiver, второй — аргумент concat.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-027

**Correct answer: A — false**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
ArrayList::new adapts to a no-arg Supplier. Every get invokes a constructor and creates a separate ArrayList; == compares references, yielding false. B assumes a cached singleton or compares contents; C rejects target-directed constructor selection; D invents null.

### Пояснение (Русский)
ArrayList::new адаптируется к Supplier без аргументов. Каждый get вызывает конструктор и создаёт отдельный ArrayList; == сравнивает ссылки, false. B предполагает singleton или сравнивает содержимое; C отвергает выбор конструктора по target; D придумывает null.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Add an element only to a after obtaining both lists, then print `b.size()`.

**EN — Reason:** 0. Each constructor-reference invocation constructs a distinct list; no shared state is implied by using the same Supplier.

**RU — Предскажи:** Добавь элемент только в a после создания двух списков, напечатай `b.size()`.

**RU — Разбор:** 0. Каждый вызов ссылки на конструктор создаёт отдельный список; общий Supplier не означает общий объект.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-028

**Correct answer: A — 4**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
int[]::new adapts to IntFunction<int[]> by accepting an int length. apply(4) creates a zero-initialized array of length 4. A correct; B confuses default element value with length; C rejects array constructor references; D assumes a negative length.

### Пояснение (Русский)
int[]::new адаптируется к IntFunction<int[]> с int-длиной. apply(4) создаёт массив длины 4 с нулевыми элементами. A верно; B путает default элемента с длиной; C запрещает array constructor reference; D предполагает отрицательную длину.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Call `f.apply(-1)` instead of `f.apply(4)`.

**EN — Reason:** NegativeArraySizeException at invocation. The reference is legal; runtime validates the array dimension when the constructor is invoked.

**RU — Предскажи:** Вызови `f.apply(-1)` вместо `f.apply(4)`.

**RU — Разбор:** NegativeArraySizeException при вызове. Ссылка допустима; размер массива проверяется при создании.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J06-029

**Correct answer: B — 5**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.1)

### Explanation (English)
The target argument is Integer. String.valueOf(Object) is applicable by reference widening before unboxing-based primitive overloads are considered; it produces text 5 for the Integer. A invents a cast failure; C assumes overload ambiguity; D assumes a null argument. The result is String, not int.

### Пояснение (Русский)
Target-аргумент Integer. String.valueOf(Object) применим через reference widening до рассмотрения примитивных перегрузок с unboxing; для Integer получается текст 5. A придумывает cast; C предполагает неоднозначность; D придумывает null. Результат String, не int.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the target to `IntFunction<String>` and keep `f.apply(5)`.

**EN — Reason:** Still prints 5. The primitive functional parameter allows the int overload of valueOf, avoiding an Integer input parameter.

**RU — Предскажи:** Измени target на `IntFunction<String>`, оставь `f.apply(5)`.

**RU — Разбор:** По-прежнему 5. Примитивный параметр позволяет выбрать int-перегрузку valueOf без Integer-параметра интерфейса.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-030

**Correct answer: C — A**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
System.out is the bound PrintStream receiver. Consumer<String> adapts to print(String); accept("A") calls it once. A rejects the compatible overload; B assumes null receiver; D ignores the actual print invocation.

### Пояснение (Русский)
System.out — связанный receiver PrintStream. Consumer<String> адаптируется к print(String); accept("A") вызывает его один раз. A отвергает совместимую перегрузку; B предполагает null receiver; D игнорирует print.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Invoke `c.accept("B")` after the existing call.

**EN — Reason:** AB, without a newline. The bound reference adapts PrintStream.print(String) to Consumer<String>; accept returns void.

**RU — Предскажи:** Вызови `c.accept("B")` после исходного вызова.

**RU — Разбор:** AB без перевода строки. Bound reference адаптирует print(String) к Consumer<String>; accept возвращает void.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J06-031

**Correct answer: D — Compilation fails**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
Like a lambda, a method reference requires a target functional interface to determine arity and adaptation. var supplies none; D correct. A invents a target type without a target context; B,C predict runtime for rejected source. Function<String,Integer> provides a valid target.

### Пояснение (Русский)
Как lambda, method reference требует target functional interface для определения arity и adaptation. var его не даёт; D верно. A придумывает target type без target context; B,C предсказывают runtime для отклонённого исходника. Function<String,Integer> задаёт допустимый target.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace var with `ToIntFunction<String>` and print `f.applyAsInt("abc")`.

**EN — Reason:** 3. The method reference needs a target type; its receiver becomes the function's input.

**RU — Предскажи:** Замени var на `ToIntFunction<String>`, напечатай `f.applyAsInt("abc")`.

**RU — Разбор:** 3. Method reference требует target type; receiver становится входом функции.

**Verification expectation:** Compilation failure.

---

## OCP25-J06-032

**Correct answer: D — NullPointerException**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The unbound reference itself is created successfully. At apply(null), the first argument becomes the instance receiver; invoking length on null throws NullPointerException before print. A assumes empty-string semantics; B assumes a null result; C rejects a statically compatible argument.

### Пояснение (Русский)
Unbound reference создаётся успешно. При apply(null) первый аргумент становится receiver; вызов length на null выбрасывает NullPointerException до print. A предполагает пустую строку; B — null-результат; C отвергает статически допустимый аргумент.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace null with the empty string.

**EN — Reason:** 0. The unbound reference dereferences the supplied receiver at invocation; null and the empty string are distinct values.

**RU — Предскажи:** Замени null на пустую строку.

**RU — Разбор:** 0. Unbound reference разыменовывает переданный receiver при вызове; null и пустая строка различны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-033

**Correct answer: A — false**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The method parameter provides Predicate<String> as target; String::isEmpty becomes a test of the supplied receiver. "x" is nonempty, so false. B reverses the predicate; C ignores the target; D invents null.

### Пояснение (Русский)
Параметр метода задаёт target Predicate<String>; String::isEmpty проверяет переданный receiver. "x" непустая, false. B обращает предикат; C игнорирует target; D придумывает null.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change `f(String::isEmpty)` to `f(s->!s.isEmpty())`.

**EN — Reason:** true for x. Both expressions target Predicate<String>; the negation changes only the boolean condition.

**RU — Предскажи:** Замени `f(String::isEmpty)` на `f(s->!s.isEmpty())`.

**RU — Разбор:** true для x. Обе формы имеют target Predicate<String>; отрицание меняет только логическое условие.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-034

**Correct answer: B — 5**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.1)

### Explanation (English)
BiFunction supplies two Integer arguments. Math.max has primitive overloads; after unboxing, int,int is the most specific applicable overload. It returns int 5, boxed to Integer. A invents a cast; C chooses the smaller value; D assumes ambiguity despite most-specific selection.

### Пояснение (Русский)
BiFunction задаёт два Integer. Math.max имеет примитивные перегрузки; после unboxing int,int — наиболее специфичная применимая. Возвращается int 5 с boxing. A придумывает cast; C выбирает меньшее; D предполагает неоднозначность вопреки most-specific.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use `Math::min` instead of `Math::max`.

**EN — Reason:** 2. The BiFunction's target types guide overload selection; the int operation can unbox inputs and box the result.

**RU — Предскажи:** Используй `Math::min` вместо `Math::max`.

**RU — Разбор:** 2. Target BiFunction направляет выбор перегрузки; int-операция может распаковать аргументы и упаковать результат.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J06-035

**Correct answer: C — B**

**Topic:** Method References, Target Typing · **Difficulty:** L3 · **Reference:** JLS 15.13.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.3)

### Explanation (English)
The bound receiver is a nonnull B object held through A. Static resolution finds A.f; runtime virtual dispatch invokes B.f when get runs, printing B. A rejects valid reference; B invents null; D assumes the declared reference type fixes the implementation.

### Пояснение (Русский)
Связанный receiver — ненулевой B через A. Статическое разрешение находит A.f; dynamic dispatch при get вызывает B.f, печатается B. A отвергает reference; B придумывает null; D считает объявленный тип определяющим реализацию.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `A a=new B()` with `A a=new A()`.

**EN — Reason:** A. The bound receiver's runtime class determines virtual dispatch; declaring the reference as A alone does not disable overriding.

**RU — Предскажи:** Замени `A a=new B()` на `A a=new A()`.

**RU — Разбор:** A. Runtime-класс receiver определяет виртуальный вызов; тип ссылки A не отключает overriding.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J06-036

**Correct answer: C — D**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
map is an intermediate lazy operation. No terminal operation requests elements, so the mapper never prints or doubles them. Only the explicit D prints. A assumes mapped values are printed; D assumes eager mapper execution; B rejects valid stream creation.

### Пояснение (Русский)
map — ленивая промежуточная операция. Нет terminal operation, запрашивающей элементы, mapper ничего не печатает и не удваивает. Только явный D. A предполагает печать преобразованных значений; D — eager mapper; B отвергает создание stream.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Add `.toList()` after `map` before printing D. Predict the output.

**EN — Reason:** The terminal operation demands the mapped elements; in this sequential ordered example the mapper produces 2, 4, 6 and prints 123 before D on ordinary traversal. Do not use mapper side effects as an application contract; the result list is the reliable observation.

**RU — Предскажи:** Добавь `.toList()` после `map` перед печатью D. Что изменится?

**RU — Разбор:** Терминальная операция требует результат [2, 4, 6]. При обычном последовательном обходе mapper печатает 123 до D; не используй побочные эффекты mapper как контракт приложения.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J06-037

**Correct answer: D — [4, 6]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
filter removes 1, leaving 2,3; map doubles the survivors to 4,6. toList triggers traversal and preserves encounter order. A ignores filter; B ignores map; C rejects a valid pipeline.

### Пояснение (Русский)
filter удаляет 1, остаются 2,3; map удваивает их до 4,6. toList запускает обход и сохраняет encounter order. A игнорирует filter; B игнорирует map; C отвергает pipeline.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Swap the filter and map operations without changing their functions.

**EN — Reason:** [2,4,6]. Mapping first doubles every input, then all values pass x>1. Moving an intermediate stage can change semantics.

**RU — Предскажи:** Поменяй местами filter и map, не меняя функции.

**RU — Разбор:** [2,4,6]. Сначала удваиваются все элементы, затем каждый проходит x>1. Перестановка этапов меняет семантику.

**Verification expectation:** "[4, 6]"; normal completion.

---

## OCP25-J06-038

**Correct answer: A — [1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
map converts the strings to lengths [1,2,1]. distinct uses equality of those Integer values and preserves the first occurrences in this ordered stream, leaving [1,2]. B ignores deduplication; C assumes reordering; D rejects compatible boxing.

### Пояснение (Русский)
map преобразует строки в длины [1,2,1]. distinct использует равенство Integer и сохраняет первые вхождения в ordered stream, остаётся [1,2]. B игнорирует дедупликацию; C предполагает изменение порядка; D отвергает boxing.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Move distinct before map.

**EN — Reason:** [1,2,1]. The strings a, bb, c are distinct; equal lengths arise only after mapping. Deduplicate in the domain where equality matters.

**RU — Предскажи:** Перенеси distinct до map.

**RU — Разбор:** [1,2,1]. Строки a, bb, c различны; одинаковые длины появляются только после map. Удаляй дубликаты в нужном домене.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-039

**Correct answer: B — [1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
sorted orders all elements naturally as [1,2,3]; limit(2) retains the first two, [1,2]. C applies limit without sorting; D limits before sorting; A rejects legal intermediate operations.

### Пояснение (Русский)
sorted сортирует все элементы естественно [1,2,3]; limit(2) оставляет первые два [1,2]. C применяет limit без сортировки; D ограничивает до сортировки; A отвергает промежуточные операции.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use `sorted(Comparator.reverseOrder())` before limit.

**EN — Reason:** [3,2]. sorted is stateful; limit selects the first two elements in the resulting encounter order, not the original input order.

**RU — Предскажи:** Используй `sorted(Comparator.reverseOrder())` до limit.

**RU — Разбор:** [3,2]. sorted — stateful операция; limit берёт первые два элемента нового encounter order.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-040

**Correct answer: B — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
limit(2) first retains encounter-order values [3,1]; sorted orders only that truncated sequence to [1,3]. C sorts before limiting; D ignores sorting; A rejects valid chaining. Operation order matters.

### Пояснение (Русский)
limit(2) сначала оставляет [3,1] в encounter order; sorted сортирует только усечённую последовательность до [1,3]. C сортирует до limit; D игнорирует сортировку; A отвергает chaining. Порядок операций важен.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Move sorted before limit.

**EN — Reason:** [1,2]. Original limit first retains 3 and 1; changing stage order makes the selection global across the finite source.

**RU — Предскажи:** Перенеси sorted до limit.

**RU — Разбор:** [1,2]. Исходный limit оставлял 3 и 1; после перестановки выбор производится по всему конечному источнику.

**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-041

**Correct answer: C — [3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
skip(2) discards 1 and 2, leaving [3,4]. limit(1) retains only 3. A skips an extra element; B ignores limit; D skips one rather than two.

### Пояснение (Русский)
skip(2) отбрасывает 1 и 2, остаётся [3,4]. limit(1) оставляет 3. A пропускает лишний элемент; B игнорирует limit; D пропускает один вместо двух.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Swap skip(2) and limit(1).

**EN — Reason:** []. limit retains only the first element, then skip removes it. Both operations refer to the stream at their own stage.

**RU — Предскажи:** Поменяй местами skip(2) и limit(1).

**RU — Разбор:** []. limit оставляет один элемент, skip его удаляет. Каждая операция работает с потоком своего этапа.

**Verification expectation:** "[3]"; normal completion.

---

## OCP25-J06-042

**Correct answer: D — [1, -1, 2, -2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Each input is mapped to a two-element stream, and flatMap concatenates these streams in encounter order: [1,-1,2,-2]. A interleaves by sign instead; B drops negative values; C rejects a valid mapping to Stream<Integer>.

### Пояснение (Русский)
Каждый элемент преобразуется в поток из двух элементов, flatMap объединяет потоки в encounter order: [1,-1,2,-2]. A группирует по знаку; B теряет отрицательные; C отвергает допустимый mapping в Stream<Integer>.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace flatMap with `map(x->List.of(x,-x))`.

**EN — Reason:** [[1,-1],[2,-2]] conceptually (List.toString includes spaces). map emits one list per input; flatMap concatenates inner stream elements.

**RU — Предскажи:** Замени flatMap на `map(x->List.of(x,-x))`.

**RU — Разбор:** [[1, -1], [2, -2]]. map выдаёт один список на вход, flatMap объединяет элементы вложенных потоков.

**Verification expectation:** "[1, -1, 2, -2]"; normal completion.

---

## OCP25-J06-043

**Correct answer: A — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The flatMap contract treats a null mapped stream as empty. Input 2 contributes no element; 1 and 3 each contribute themselves. A correct; B assumes null mapper results are forbidden; C ignores the conditional; D incorrectly treats a null stream as a stream containing null.

### Пояснение (Русский)
Контракт flatMap трактует null вместо mapped stream как пустой поток. 2 ничего не добавляет; 1 и 3 добавляют себя. A верно; B предполагает запрет null-результата mapper; C игнорирует условие; D ошибочно считает null stream потоком с элементом null.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the null branch with `Stream.of((Integer)null)`.

**EN — Reason:** [1,null,3] (with spaces in Java output). A null mapped stream is treated as empty; a non-null stream containing null contributes that element.

**RU — Предскажи:** Замени null-ветвь на `Stream.of((Integer)null)`.

**RU — Разбор:** [1, null, 3]. null вместо вложенного stream означает пустой поток; настоящий stream с null выдаёт элемент null.

**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-044

**Correct answer: A — [1, 2, -2, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
mapMulti permits zero or more output elements per input via the supplied Consumer. Each input emits itself, and only even 2 emits -2 as well. A correct; B negates every input; C assumes odd inputs are filtered; D overlooks the valid explicit type argument and void-compatible block.

### Пояснение (Русский)
mapMulti позволяет выдавать ноль или больше элементов на вход через Consumer. Каждый вход выдаёт себя, только чётное 2 дополнительно выдаёт -2. A верно; B инвертирует все входы; C фильтрует нечётные; D игнорирует допустимый type argument и void-compatible block.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Remove `out.accept(x)` and retain the conditional emission.

**EN — Reason:** [-2]. mapMulti emits zero or more elements per input. Only input 2 reaches the remaining accept call.

**RU — Предскажи:** Убери `out.accept(x)`, оставь условную выдачу.

**RU — Разбор:** [-2]. mapMulti выдаёт ноль или больше элементов на вход; только 2 достигает оставшегося accept.

**Verification expectation:** "[1, 2, -2, 3]"; normal completion.

---

## OCP25-J06-045

**Correct answer: B — [1, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The three-argument iterate tests the current value before including it. Seed 1 passes, next 3 passes, next 5 fails. B correct; C includes the failing boundary; D omits the seed and includes the failure; A rejects a supported overload.

### Пояснение (Русский)
Трёхаргументный iterate проверяет текущее значение до включения. Seed 1 проходит, 3 проходит, 5 нет. B верно; C включает не прошедшую границу; D пропускает seed и включает границу; A отвергает поддерживаемую перегрузку.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the iterate predicate to `n->n<=5`.

**EN — Reason:** [1,3,5]. The three-argument iterate tests each candidate before emission, including the seed; it excludes the first failing candidate.

**RU — Предскажи:** Измени predicate iterate на `n->n<=5`.

**RU — Разбор:** [1, 3, 5]. Трёхаргументный iterate проверяет каждый кандидат до выдачи, включая seed; первый неподходящий исключается.

**Verification expectation:** "[1, 3]"; normal completion.

---

## OCP25-J06-046

**Correct answer: C — [2, 2, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
generate supplies an unbounded stream of 2 values, but limit(3) makes the requested result finite. toList collects three 2s. A ignores the short-circuiting limit; B rejects a valid Supplier; D assumes generate invokes the supplier once only.

### Пояснение (Русский)
generate создаёт неограниченный поток значений 2, но limit(3) делает результат конечным. toList собирает три двойки. A игнорирует short-circuiting limit; B отвергает Supplier; D предполагает единственный вызов supplier.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change limit(3) to limit(0).

**EN — Reason:** []. No elements are required from the potentially infinite source. A bounded terminal result does not require producing the entire source.

**RU — Предскажи:** Замени limit(3) на limit(0).

**RU — Разбор:** []. Из потенциально бесконечного источника не требуется элементов. Ограниченный результат не требует генерации всего источника.

**Verification expectation:** "[2, 2, 2]"; normal completion.

---

## OCP25-J06-047

**Correct answer: B, C, E — The output is [1, 2].; takeWhile uses the longest matching prefix for ordered input.; Replacing takeWhile with filter would retain the last 1.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
For ordered input takeWhile retains the longest matching prefix. 1 and 2 pass, 3 ends the prefix, so the final 1 is not examined as a candidate for inclusion. B,C,E true. A and D apply filter semantics instead; filter would retain [1,2,1].

### Пояснение (Русский)
Для ordered input takeWhile оставляет самый длинный подходящий префикс. 1 и 2 проходят, 3 завершает префикс, последний 1 не включается. B,C,E верны. A и D применяют filter вместо takeWhile; filter оставил бы [1,2,1].

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `takeWhile(x->x<3)` with `filter(x->x<3)`.

**EN — Reason:** The result is [1, 2, 1]. A filter tests each element; takeWhile on an ordered stream stops at the first nonmatching element. In an unordered stream the prefix argument no longer applies.

**RU — Предскажи:** Замени `takeWhile(x->x<3)` на `filter(x->x<3)`.

**RU — Разбор:** Результат [1, 2, 1]. filter проверяет каждый элемент, takeWhile — только подходящий префикс упорядоченного потока; для unordered потока такой префикс не гарантирован.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-048

**Correct answer: D — [3, 1]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
dropWhile discards only the longest matching prefix [1,2], then retains everything starting at the first failure 3. Output [3,1]. A treats it as filter(x>=3); B describes the dropped prefix; C rejects a supported method.

### Пояснение (Русский)
dropWhile отбрасывает только самый длинный подходящий префикс [1,2], затем сохраняет всё начиная с первого нарушения 3. Вывод [3,1]. A трактует как filter(x>=3); B описывает отброшенный префикс; C отвергает метод.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace dropWhile with `filter(x->x>=3)`.

**EN — Reason:** [3]. dropWhile removes only the initial matching prefix on ordered input, so the later 1 survives in the original.

**RU — Предскажи:** Замени dropWhile на `filter(x->x>=3)`.

**RU — Разбор:** [3]. dropWhile удаляет только начальный подходящий префикс ordered input; поэтому последний 1 сохранялся в оригинале.

**Verification expectation:** "[3, 1]"; normal completion.

---

## OCP25-J06-049

**Correct answer: A — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
allMatch on an empty stream returns true by vacuous truth, regardless of the predicate body; it never needs to evaluate that predicate. B assumes the predicate is called; C confuses matching with retrieving a missing value; D ignores that the empty input requires no evaluation.

### Пояснение (Русский)
allMatch пустого stream возвращает true по принципу vacuous truth независимо от тела predicate; вычислять predicate не требуется. B предполагает вызов predicate; C путает matching с извлечением отсутствующего значения; D игнорирует отсутствие необходимости вычисления для пустого входа.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the empty stream with `Stream.of(1)`.

**EN — Reason:** false. allMatch is universal: empty input is vacuously true, but one failing element suffices for false.

**RU — Предскажи:** Замени пустой поток на `Stream.of(1)`.

**RU — Разбор:** false. allMatch — универсальный квантор: пустой поток даёт true, но одного неподходящего элемента достаточно для false.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-050

**Correct answer: B — false**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
anyMatch asks whether at least one element satisfies the predicate. There is no element, so false; the predicate returning true cannot change that. A rejects valid code; C confuses predicate result with existential match; D assumes an exception for emptiness.

### Пояснение (Русский)
anyMatch проверяет существование хотя бы одного подходящего элемента. Элементов нет, значит false; predicate с true не меняет этого. A отвергает код; C путает результат predicate с existential match; D предполагает исключение при пустом потоке.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the empty stream with `Stream.of(1)`.

**EN — Reason:** true. anyMatch is existential; no witness exists in empty input, while 1 satisfies the always-true predicate.

**RU — Предскажи:** Замени пустой поток на `Stream.of(1)`.

**RU — Разбор:** true. anyMatch — квантор существования; в пустом потоке нет свидетеля, а 1 подходит всегда истинному предикату.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-051

**Correct answer: C — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
noneMatch asks whether no element satisfies the predicate. Empty input contains no match, so true, and predicate is not evaluated. A assumes retrieval from an empty Optional; B rejects valid code; D treats noneMatch as anyMatch.

### Пояснение (Русский)
noneMatch проверяет отсутствие подходящих элементов. Пустой вход не содержит совпадений, true, predicate не вычисляется. A предполагает извлечение из пустого Optional; B отвергает код; D трактует noneMatch как anyMatch.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the empty stream with `Stream.of(1)`.

**EN — Reason:** false. noneMatch means no element satisfies the predicate, equivalent to negating anyMatch for the same pure predicate.

**RU — Предскажи:** Замени пустой поток на `Stream.of(1)`.

**RU — Разбор:** false. noneMatch означает отсутствие подходящих элементов, эквивалентно отрицанию anyMatch для того же чистого предиката.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-052

**Correct answer: A — The final boolean is true; exact predicate side effects are not a portable guarantee.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The predicate is true for 2, so anyMatch returns true. It is a short-circuiting terminal operation; do not infer a portable exact side-effect trace from incidental traversal. A correct; B and D demand evaluation of all elements; C contradicts the existence of a match.

### Пояснение (Русский)
Predicate истинен для 2, anyMatch возвращает true. Это short-circuiting terminal operation; нельзя выводить переносимую точную трассу side effects из конкретного обхода. A верно; B и D требуют вычисления всех элементов; C противоречит существованию совпадения.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the predicate with `x -> x == 4` and remove its printing.

**EN — Reason:** Result false: none of 1, 2, 3 matches. The number or timing of calls is not the semantic answer; anyMatch is existential and short-circuiting.

**RU — Предскажи:** Замени предикат на `x -> x == 4`, убрав печать.

**RU — Разбор:** Ответ false: подходящего элемента нет. Количество и момент вызовов предиката не являются ответом по контракту; anyMatch проверяет существование.

**Verification expectation:** true as suffix (other output allowed).

---

## OCP25-J06-053

**Correct answer: B — A stream must not be reused; this implementation detects reuse and throws IllegalStateException.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The first count consumes the stream and prints 2. A stream pipeline is single-use; the stated implementation detects the second terminal operation and throws IllegalStateException. B correct; A and D assume reuse; C invents an exception to the single-use rule. Detection is not promised for every possible reuse pattern.

### Пояснение (Русский)
Первый count потребляет stream и печатает 2. Pipeline одноразовый; указанная реализация обнаруживает повторную терминальную операцию и выбрасывает IllegalStateException. B верно; A и D предполагают повторное использование; C придумывает исключение из правила одноразовости. Обнаружение не гарантировано для всех вариантов повторного использования.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the second `s.count()` with `Stream.of(1,2).count()`.

**EN — Reason:** A new stream is a new pipeline; both counts are 2. Reusing a consumed stream is invalid even if a particular implementation cannot detect a reuse.

**RU — Предскажи:** Замени второй `s.count()` на `Stream.of(1,2).count()`.

**RU — Разбор:** Новый stream — новый pipeline; оба count равны 2. Повторное использование исчерпанного stream запрещено, даже если конкретная реализация не обнаружила повтор.

**Verification expectation:** implementation probe: 2 followed by IllegalStateException.

---

## OCP25-J06-054

**Correct answer: A — 3**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Stream.of has encounter order [3,1,2]. parallel does not remove that order, and findFirst returns its first element 3. B and C describe possible findAny choices rather than findFirst; D assumes an empty Optional.

### Пояснение (Русский)
Stream.of имеет encounter order [3,1,2]. parallel его не отменяет, findFirst возвращает первый 3. B и C описывают возможные findAny вместо findFirst; D предполагает пустой Optional.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `findFirst()` with `findAny()`.

**EN — Reason:** A result of 1, 2 or 3 is allowed. Parallel execution does not imply arbitrary encounter order for findFirst; findAny deliberately relaxes selection. Never assert that it returns a different element on every run.

**RU — Предскажи:** Замени `findFirst()` на `findAny()`.

**RU — Разбор:** Допустим любой из 1, 2, 3. findFirst сохраняет семантику первого элемента, findAny разрешает произвольный выбор, но не обязуется выдавать новый элемент при каждом запуске.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-055

**Correct answer: B — [3, 1, 2]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
forEachOrdered preserves encounter order and specifies a happens-before relationship between successive element actions, even in a parallel pipeline. The add actions occur in order, giving [3,1,2]. A rejects a void-compatible method reference; C invents sorting; D assumes unordered forEach. This does not make arbitrary concurrent ArrayList access safe.

### Пояснение (Русский)
forEachOrdered сохраняет encounter order и задаёт happens-before между последовательными действиями над элементами даже при parallel. add выполняются в порядке, [3,1,2]. A отвергает void-compatible reference; C придумывает сортировку; D предполагает unordered forEach. Это не делает произвольный конкурентный доступ к ArrayList безопасным.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `forEachOrdered(a::add)` with `forEach(a::add)`.

**EN — Reason:** This introduces concurrent mutation of a non-thread-safe ArrayList; even size is not a reliable contract. Use `toList()` to obtain encounter-ordered results instead of sharing a mutable sink.

**RU — Предскажи:** Замени `forEachOrdered(a::add)` на `forEach(a::add)`.

**RU — Разбор:** Появляется конкурентная запись в непотокобезопасный ArrayList; даже размер ненадёжен. Для результата в encounter order используй `toList()` вместо общего изменяемого списка.

**Verification expectation:** "[3, 1, 2]"; normal completion.

---

## OCP25-J06-056

**Correct answer: B — UnsupportedOperationException**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Stream.toList returns an unmodifiable List. The add method is available statically, but invocation throws UnsupportedOperationException. A names a lifecycle exception rather than unsupported mutation; C assumes mutability; D confuses allocation with mutability.

### Пояснение (Русский)
Stream.toList возвращает unmodifiable List. Метод add статически доступен, но вызов выбрасывает UnsupportedOperationException. A называет lifecycle exception вместо запрета изменения; C предполагает изменяемость; D путает выделение объекта с изменяемостью.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `toList()` with `collect(Collectors.toCollection(ArrayList::new))`.

**EN — Reason:** The result is explicitly an ArrayList, and adding 3 succeeds. Collectors.toList alone does not promise mutability or implementation type.

**RU — Предскажи:** Замени `toList()` на `collect(Collectors.toCollection(ArrayList::new))`.

**RU — Разбор:** Теперь гарантирован ArrayList, добавление 3 успешно. Сам по себе Collectors.toList не гарантирует изменяемость или конкретный класс.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J06-057

**Correct answer: C — true**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Unlike List.of or Collectors.toUnmodifiableList, Stream.toList can retain null elements. Ordered input yields a then null; comparison at index 1 is true. A incorrectly transfers the null ban; B rejects compatible typing; D assumes null is dropped.

### Пояснение (Русский)
В отличие от List.of или Collectors.toUnmodifiableList, Stream.toList может сохранять null. Ordered input даёт a, затем null; сравнение индекса 1 истинно. A переносит запрет null; B отвергает типизацию; D предполагает удаление null.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use `filter(Objects::nonNull)` before toList and print size.

**EN — Reason:** 1. Stream.toList retains null elements; a filter deliberately removes them. This is distinct from Collectors.toUnmodifiableList, which rejects null.

**RU — Предскажи:** Добавь `filter(Objects::nonNull)` до toList, напечатай размер.

**RU — Разбор:** 1. Stream.toList сохраняет null; filter явно удаляет их. Collectors.toUnmodifiableList, напротив, запрещает null.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-058

**Correct answer: D — NullPointerException**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The cast selects the single-element Stream.of overload with a null String. findFirst cannot represent a selected null as a present Optional and specifies NullPointerException. A describes get on an empty Optional; B assumes null is treated as absence; C rejects a legal cast and invocation.

### Пояснение (Русский)
Cast выбирает одноэлементный Stream.of с null String. findFirst не может представить выбранный null как присутствующий Optional и выбрасывает NullPointerException. A описывает get пустого Optional; B считает null отсутствием; C отвергает допустимый cast и вызов.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Filter with Objects::nonNull before findFirst and print isEmpty().

**EN — Reason:** true. findFirst uses Optional and cannot represent a selected null; removing null yields an empty stream and Optional.empty().

**RU — Предскажи:** Добавь filter(Objects::nonNull) до findFirst, напечатай isEmpty().

**RU — Разбор:** true. findFirst использует Optional, который не представляет выбранный null; после фильтрации получается Optional.empty().

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-059

**Correct answer: A — [1, 2, 3]**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
concat emits every element of the first stream followed by every element of the second. Ordered sources produce [1,2,3]. B reverses sources; C interleaves them; D rejects compatible element types.

### Пояснение (Русский)
concat выдаёт все элементы первого потока, затем второго. Ordered sources дают [1,2,3]. B меняет источники местами; C перемешивает их; D отвергает совместимые типы.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Reverse the order of the two arguments to concat.

**EN — Reason:** [3,1,2]. Ordered concatenation emits all elements of the first stream before the second; it does not merge by sorting.

**RU — Предскажи:** Поменяй местами аргументы concat.

**RU — Разбор:** [3, 1, 2]. Ordered concat выдаёт все элементы первого потока до второго, а не сортирует их.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J06-060

**Correct answer: A, C, D — The final boolean is true.; peek invocation may be elided for a size-preserving pipeline followed by count.; The exact preceding peek output is not guaranteed.**

**Topic:** Stream Pipelines, Laziness, Short-Circuiting · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The source has known size 3 and peek cannot change cardinality. count may obtain size without traversal, eliding peek; boolean comparison is still true. A,C,D true; B and E incorrectly require traversal and exact side effects. A particular JDK output is not the portable contract.

### Пояснение (Русский)
Источник имеет известный размер 3, peek не меняет кардинальность. count может получить размер без обхода, пропустив peek; сравнение всё равно true. A,C,D верны; B и E ошибочно требуют обход и точные side effects. Вывод конкретного JDK не равен переносимому контракту.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `peek(...)` with `filter(x->x>1)` and compare `count()==3`.

**EN — Reason:** The result is false because the filtered cardinality is 2. A size-preserving peek may be skipped; a filter changes the logical result, but do not use the exact number of callback invocations as proof.

**RU — Предскажи:** Замени `peek(...)` на `filter(x->x>1)` и оставь `count()==3`.

**RU — Разбор:** Результат false: после фильтра остаются два элемента. peek может быть исключён из вычисления размера; filter влияет на логический результат. Число вызовов callback не является доказательством.

**Verification expectation:** "true" as suffix (other output allowed).

---

## OCP25-J06-061

**Correct answer: C — false: then UnsupportedOperationException**

**Topic:** Collector identity finisher · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
collectingAndThen adds a finisher, removing IDENTITY_FINISH. List.copyOf produces an unmodifiable list. A keeps the identity flag, B assumes mutability, D rejects valid inference.

### Пояснение (Русский)
collectingAndThen добавляет finisher, удаляя IDENTITY_FINISH. List.copyOf создаёт неизменяемый список. A сохраняет флаг identity, B предполагает изменяемость, D отвергает корректный вывод типа.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the collector with `Collectors.<Integer>toCollection(ArrayList::new)`.

**EN — Reason:** IDENTITY_FINISH is present for this standard identity-finishing collector; add succeeds. IDENTITY_FINISH means A can be used as R, not that the result is immutable or concurrent.

**RU — Предскажи:** Замени collector на `Collectors.<Integer>toCollection(ArrayList::new)`.

**RU — Разбор:** У этого стандартного collector с тождественным finisher есть IDENTITY_FINISH; add успешен. Характеристика говорит о возможности использовать A как R, а не о неизменяемости или потокобезопасности.

**Verification expectation:** "false:" then UnsupportedOperationException.

---

## OCP25-J06-062

**Correct answer: C — []**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
No elements means no delimiter, but the prefix [ and suffix ] remain. C [] correct; A adds a delimiter without elements; B assumes empty input is invalid; D ignores the configured framing.

### Пояснение (Русский)
Нет элементов — нет delimiter, но prefix [ и suffix ] остаются. C [] верно; A добавляет delimiter без элементов; B считает пустой вход недопустимым; D игнорирует обрамление.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the empty stream with `Stream.of("a","b")`.

**EN — Reason:** The result is [a,b]. Prefix and suffix belong to the finished result, even for empty input. Do not confuse joining with List.toString, which inserts spaces.

**RU — Предскажи:** Замени пустой поток на `Stream.of("a","b")`.

**RU — Разбор:** Результат [a,b]. Префикс и суффикс относятся к финальному результату даже без элементов. List.toString отличается наличием пробелов.

**Verification expectation:** "[]"; normal completion.

---

## OCP25-J06-063

**Correct answer: C — 10 violates the identity requirement; do not assume a portable reduction result from this use.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The two-argument reduce requires an identity e such that accumulator(e,t)=t for all t. Addition has identity 0, not 10. C correct; A misidentifies the neutral element; B confuses a semantic precondition with a type error; D claims a guaranteed result across evaluation strategies despite the violated contract. A sequential JDK may print 16, but that probe does not validate the reduction law.

### Пояснение (Русский)
Двухаргументный reduce требует identity e: accumulator(e,t)=t для всех t. Для сложения identity 0, не 10. C верно; A ошибается в нейтральном элементе; B путает семантическое условие с типизацией; D гарантирует результат разных стратегий вопреки нарушенному контракту. Sequential JDK может вывести 16, но такой probe не подтверждает закон редукции.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Compute the sum with `reduce(0,Integer::sum) + 10`, then add `.parallel()` before reduce.

**EN — Reason:** Both correct pipelines produce 16. The offset is applied exactly once after reduction. A non-neutral identity instead injects the offset into partial reductions; partition count is not a portable assumption.

**RU — Предскажи:** Вычисли `reduce(0,Integer::sum) + 10`, затем добавь `.parallel()` до reduce.

**RU — Разбор:** Оба корректных варианта дают 16. Смещение прибавляется ровно один раз после редукции. Ненейтральный identity добавлял бы смещение в частичные вычисления; число частей не гарантировано.

**Verification expectation:** implementation probe: 16; not a portable contract guarantee.

---

## OCP25-J06-064

**Correct answer: D — true:true:false**

**Topic:** Collector concurrency and ordering · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
groupingByConcurrent is concurrent and unordered; groupingBy is not concurrent. A confuses ordering and concurrency, B denies the concurrent flag, C assigns concurrency to ordinary groupingBy. No claim about the thread safety of returned lists is implied.

### Пояснение (Русский)
groupingByConcurrent — concurrent и unordered; groupingBy не concurrent. A путает порядок и concurrency, B отрицает concurrent, C приписывает concurrency обычному groupingBy. Потокобезопасность возвращаемых списков из этого не следует.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use `groupingByConcurrent` on an ordered parallel stream and ask whether the list of elements in each group preserves encounter order.

**EN — Reason:** No such ordering guarantee follows: the collector is concurrent and unordered. The map is concurrent, but that does not make downstream lists safe for arbitrary concurrent mutation after collection.

**RU — Предскажи:** Используй `groupingByConcurrent` на ordered parallel stream. Гарантирован ли порядок элементов внутри групп?

**RU — Разбор:** Нет: collector объявлен concurrent и unordered. Конкурентность результирующей map не означает безопасность произвольных конкурентных изменений её списков после collect.

**Verification expectation:** "true:true:false"; normal completion.

---

## OCP25-J06-065

**Correct answer: A — 3:7:-3**

**Topic:** Reduction associativity and identity · **Difficulty:** L3 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html#reduce(T,java.util.function.BinaryOperator))

### Explanation (English)
Subtraction is nonassociative: (8-3)-2=3, 8-(3-2)=7. Also 0 is not a left identity, since 0-3=-3. This direct witness disproves the parallel-reduction contract without assuming a partition. B/C assume associativity; D rejects valid lambda syntax.

Try replacing subtraction with addition. Both parenthesizations give 13; the identity test gives 3. Output: 13:13:3. Integer addition is associative and zero is its identity.

### Пояснение (Русский)
Вычитание неассоциативно: (8-3)-2=3, 8-(3-2)=7. Ноль также не левый identity: 0-3=-3. Прямой контрпример опровергает контракт parallel reduction без предположений о разбиении. B/C предполагают ассоциативность; D отвергает lambda.

Замени вычитание сложением. (8+3)+2=13 и 8+(3+2)=13; 0+3=3. Вывод: 13:13:3. Сложение int ассоциативно, ноль — нейтральный элемент.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Keep subtraction, but replace 8,3,2 with 10,4,1.

**EN — Reason:** (10-4)-1=5; 10-(4-1)=7; 0-4=-4. A single counterexample suffices to disprove a universal law. Commutativity is a separate property, not a general requirement for ordered reduction.

**RU — Предскажи:** Оставь вычитание, замени 8,3,2 на 10,4,1.

**RU — Разбор:** (10-4)-1=5; 10-(4-1)=7; 0-4=-4. Одного контрпримера достаточно. Коммутативность — отдельное свойство, не универсальное требование ordered reduction.

**Verification expectation:** "3:7:-3"; normal completion.

---

## OCP25-J06-066

**Correct answer: B — 6**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The identity 0 is neutral for sum, and accumulator and combiner are both addition, satisfying compatibility. Values reduce to 6. A rejects a legal three-argument overload; C ignores all inputs; D counts elements rather than adding.

Try changing `Stream.of(1,2,3)` to `Stream.<Integer>empty()`. Predict the result first.

This overload takes an identity of 0. With no input elements the accumulator performs no additions, and reduce returns the identity itself. That is why the result can be printed directly as an Integer.

### Пояснение (Русский)
Начни с 0 и по очереди прибавь элементы потока: после 1 сумма равна 1, после 2 — 3, после 3 — 6. Ответ B. У этой перегрузки три аргумента (A): начальное значение, функция добавления элемента и функция объединения частичных сумм. Ноль (C) был лишь началом вычисления, а три (D) — количеством элементов.

Замени `Stream.of(1,2,3)` на `Stream.<Integer>empty()` и предскажи результат.

В этой перегрузке первый аргумент 0 задаёт начальное значение. В пустом потоке прибавлять нечего. reduce возвращает сам ноль, а результат имеет тип Integer.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Partition [1,2,3] into [1] and [2,3] by hand, and combine their partial sums.

**EN — Reason:** The partials are 1 and 5, combined to 6, the same as the sequential left fold. The neutral element adds nothing to either partition.

**RU — Предскажи:** Раздели [1,2,3] вручную на [1] и [2,3], затем объедини частичные суммы.

**RU — Разбор:** Части дают 1 и 5, объединение — 6, как последовательная свёртка. Нейтральный элемент не добавляет смещения ни в одну часть.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J06-067

**Correct answer: C — 3**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The three-argument reduce permits an accumulated type different from the element type. U is Integer, accumulator adds each String length (1+2), combiner sums partial counts. C correct; A assumes string concatenation; B assumes U must be String; D counts elements rather than lengths.

### Пояснение (Русский)
Трёхаргументный reduce допускает тип накопителя, отличный от элемента. U — Integer, accumulator добавляет длины String (1+2), combiner суммирует частичные значения. C верно; A предполагает конкатенацию; B требует U=String; D считает элементы, не длины.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the accumulator to `(n,s)->n+2*s.length()` but keep `Integer::sum` as combiner.

**EN — Reason:** Result 6. Compatibility holds: combining u with the contribution of s from identity equals accumulating s directly into u. Here input T is String, reduction U is Integer.

**RU — Предскажи:** Измени accumulator на `(n,s)->n+2*s.length()`, сохрани `Integer::sum`.

**RU — Разбор:** Результат 6. Совместимость сохраняется: прибавить вклад s из identity — то же, что обработать s непосредственно в u. T — String, U — Integer.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-068

**Correct answer: B — 8:6**

**Topic:** Three-argument reduce compatibility · **Difficulty:** L5 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Compatibility requires comb(u,acc(identity,t)) equal acc(u,t). Here 4*2=8 differs from 4+2=6; zero also is not multiplication identity. A assumes compatibility, C omits length, D rejects legal function types. No deterministic result is asserted for invalid parallel reduce.

### Пояснение (Русский)
Совместимость требует comb(u,acc(identity,t)) = acc(u,t). Здесь 4*2=8 отличается от 4+2=6; ноль не identity умножения. A предполагает совместимость, C игнорирует длину, D отвергает допустимые типы. Результат некорректного parallel reduce не утверждается.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change combiner from multiplication to addition in the direct witness.

**EN — Reason:** Both expressions produce 6. The compatibility law is combiner(u, accumulator(identity,t)) == accumulator(u,t); multiplication fails it even though multiplication itself is associative.

**RU — Предскажи:** Замени combiner с умножения на сложение в прямом контрпримере.

**RU — Разбор:** Оба выражения дают 6. Закон совместимости: combiner(u, accumulator(identity,t)) == accumulator(u,t). Умножение нарушает его, хотя само ассоциативно.

**Verification expectation:** "8:6"; normal completion.

---

## OCP25-J06-069

**Correct answer: C — 100:1:100**

**Topic:** Parallel mutable reduction · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Nonconcurrent mutable reduction isolates partial containers and merges them in encounter order. A rejects valid method references; B confuses parallel execution with unordered reduction; D assumes concurrent writes to one ArrayList. This is not a claim that arbitrary shared ArrayLists are thread safe.

### Пояснение (Русский)
Неконкурентная mutable reduction изолирует частичные контейнеры и объединяет их в encounter order. A отвергает method references, B путает parallel с unordered, D предполагает общую ArrayList. Это не гарантия потокобезопасности произвольной общей ArrayList.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the combiner `ArrayList::addAll` with `(left,right)->{}`.

**EN — Reason:** The operation is now contract-invalid for parallel collection: right-hand partials can be discarded. Do not predict a particular lost-element count. The original supplier creates independent containers and addAll merges them in order.

**RU — Предскажи:** Замени combiner `ArrayList::addAll` на `(left,right)->{}`.

**RU — Разбор:** Контракт parallel collect нарушен: правые части могут потеряться. Конкретное число потерянных элементов не гарантировано. Исходный supplier создаёт независимые контейнеры, addAll объединяет их.

**Verification expectation:** "100:1:100"; normal completion.

---

## OCP25-J06-070

**Correct answer: A — NullPointerException**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
toUnmodifiableList explicitly disallows null elements. The input includes null, so collection throws NullPointerException. A correct; B incorrectly uses Stream.toList null behavior; C names a different exception; D rejects valid typing.

### Пояснение (Русский)
toUnmodifiableList явно запрещает null. Вход содержит null, сбор выбрасывает NullPointerException. A верно; B переносит поведение Stream.toList с null; C называет другое исключение; D отвергает допустимую типизацию.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Filter null elements before collecting and print the resulting list.

**EN — Reason:** [a]. The unmodifiable collector rejects null input elements; filtering makes the collection valid, but does not make the result mutable.

**RU — Предскажи:** Удали null фильтром до collect и напечатай список.

**RU — Разбор:** [a]. Unmodifiable collector запрещает null; фильтрация делает сбор допустимым, но не делает список изменяемым.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-071

**Correct answer: D — 0:1**

**Topic:** Downstream filtering and grouping · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
groupingBy creates a group for length 1 before the downstream filter rejects its value; counting returns zero for that group. A models upstream filter instead, B ignores filtering, C rejects valid collector composition.

### Пояснение (Русский)
groupingBy создаёт группу длины 1 до downstream filter, который отбрасывает её значение; counting даёт ноль. A моделирует upstream filter, B игнорирует фильтрацию, C отвергает композицию.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Move the length predicate into `.filter(s->s.length()>1)` before grouping.

**EN — Reason:** The key 1 is absent, so get(1) returns null, while get(2) returns 1. Downstream filtering retains a group created by the classifier even if its downstream accumulator receives nothing.

**RU — Предскажи:** Перенеси условие длины в `.filter(s->s.length()>1)` до grouping.

**RU — Разбор:** Ключ 1 отсутствует, get(1) даёт null, get(2) — 1. Downstream filtering сохраняет уже созданную классификатором группу, даже если accumulator не получил элементов.

**Verification expectation:** "0:1"; normal completion.

---

## OCP25-J06-072

**Correct answer: A, C, D — The code compiles.; The two keys collide.; IllegalStateException is thrown.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Both strings have length 1 and therefore generate the same Integer key. The two-argument toMap has no supplied merge function and throws IllegalStateException on duplicate mapped keys. A,C,D true; B and E invent silent first-wins or last-wins policies.

### Пояснение (Русский)
Обе строки длины 1, поэтому создают одинаковый Integer key. Двухаргументный toMap не имеет заданной merge function и выбрасывает IllegalStateException при дубле ключа. A,C,D верны; B и E придумывают молчаливые first-wins или last-wins.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Add merge function `(left,right)->left` to toMap.

**EN — Reason:** The map contains 1 -> a for this ordered sequential example. Key collisions require an explicit policy; a merge function that returns null removes the mapping under Map.merge semantics.

**RU — Предскажи:** Добавь merge function `(left,right)->left` в toMap.

**RU — Разбор:** Для данного ordered sequential примера map содержит 1 -> a. Коллизии требуют явной политики; возврат null в merge-функции удаляет отображение по семантике Map.merge.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J06-073

**Correct answer: C — ab**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Both keys equal 1, but this overload supplies a merge function. In the shown sequential ordered collection the existing a and incoming b combine into ab. C correct; A and D assume first/last wins; B ignores the merge overload.

### Пояснение (Русский)
Оба ключа равны 1, но эта перегрузка задаёт merge function. В показанном последовательном ordered сборе существующее a и входное b объединяются в ab. C верно; A и D предполагают first/last wins; B игнорирует merge overload.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `(a,b)->a+b` with `(a,b)->b`.

**EN — Reason:** b. The merge policy decides how colliding values are combined. Last-value selection is associative but not commutative; order matters.

**RU — Предскажи:** Замени `(a,b)->a+b` на `(a,b)->b`.

**RU — Разбор:** b. Merge определяет обработку коллизий. Выбор последнего значения ассоциативен, но не коммутативен; порядок важен.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-074

**Correct answer: D — [b, a]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Keys are the original strings b and a; values are lengths 1. The four-argument toMap uses LinkedHashMap, preserving insertion order in this sequential collection. D [b,a] correct; A assumes sorting; B lists values rather than keys; C rejects the supplied map factory.

### Пояснение (Русский)
Ключи — исходные b и a, значения — длины 1. Четырёхаргументный toMap использует LinkedHashMap, сохраняющий порядок вставки при данном последовательном сборе. D [b,a] верно; A предполагает сортировку; B перечисляет значения вместо ключей; C отвергает фабрику map.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace LinkedHashMap::new with TreeMap::new.

**EN — Reason:** [a,b] (Java prints [a, b]). The map supplier controls iteration order: natural key ordering in TreeMap replaces insertion order.

**RU — Предскажи:** Замени LinkedHashMap::new на TreeMap::new.

**RU — Разбор:** [a, b]. Supplier определяет порядок обхода map: естественная сортировка ключей TreeMap заменяет порядок вставки.

**Verification expectation:** "[b, a]"; normal completion.

---

## OCP25-J06-075

**Correct answer: A — [a, c]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
groupingBy classifies by String.length. Key 1 groups a and c in their encounter order; bb belongs to key 2. A correct; B reverses the group; C ignores classification; D rejects a valid classifier.

### Пояснение (Русский)
groupingBy классифицирует по String.length. Ключ 1 объединяет a и c в encounter order; bb относится к ключу 2. A верно; B обращает группу; C игнорирует классификацию; D отвергает classifier.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `m.get(1)` with `m.get(3)`.

**EN — Reason:** null. No length-3 element was observed, so groupingBy has no such key. Use getOrDefault for an explicit empty fallback.

**RU — Предскажи:** Замени `m.get(1)` на `m.get(3)`.

**RU — Разбор:** null. Элементов длины 3 не было, поэтому ключ отсутствует. Для явного пустого результата используй getOrDefault.

**Verification expectation:** "[a, c]"; normal completion.

---

## OCP25-J06-076

**Correct answer: A — 2**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
groupingBy classifies a,c under length 1 and bb under length 2. counting produces Long 2 for key 1, not a list. B counts only one member; C ignores the downstream collector; D rejects compatible inference.

### Пояснение (Русский)
groupingBy относит a,c к длине 1, bb к длине 2. counting даёт Long 2 для ключа 1, не список. B считает один элемент; C игнорирует downstream collector; D отвергает вывод типов.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace counting() with summingInt(String::length) and print m.get(2).

**EN — Reason:** 2. Downstream counting counts elements (Long); summingInt sums mapped values (Integer). The group of length 2 contains bb.

**RU — Предскажи:** Замени counting() на summingInt(String::length), напечатай m.get(2).

**RU — Разбор:** 2. Counting считает элементы (Long), summingInt суммирует значения (Integer). Группа длины 2 содержит bb.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J06-077

**Correct answer: B — AC**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
For key 1, mapping converts a,c to A,C before joining concatenates them without a delimiter. B AC correct; C omits mapping; D invents a comma; A rejects the nested collector.

### Пояснение (Русский)
Для ключа 1 mapping превращает a,c в A,C, joining соединяет без delimiter. B AC верно; C пропускает mapping; D придумывает запятую; A отвергает вложенный collector.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace joining() with joining("-").

**EN — Reason:** A-C. mapping transforms each group member before the downstream collector; the classifier still receives original strings.

**RU — Предскажи:** Замени joining() на joining("-").

**RU — Разбор:** A-C. mapping преобразует каждый элемент группы до downstream collector; классификатор по-прежнему получает исходные строки.

**Verification expectation:** "AC"; normal completion.

---

## OCP25-J06-078

**Correct answer: C — true:0**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
partitioningBy always includes both Boolean keys, even if one partition has no elements. Both inputs are odd, so true maps to an empty list. C true:0 correct; A counts odd inputs as even; B,D assume the true key is missing.

### Пояснение (Русский)
partitioningBy всегда включает оба Boolean-ключа, даже при пустой партиции. Оба входа нечётные, true соответствует пустому списку. C true:0 верно; A считает нечётные чётными; B,D предполагают отсутствие true.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace input with `Stream.<Integer>empty()` and retain partitioningBy.

**EN — Reason:** Both Boolean keys exist and the true list has size 0. Partitioning represents the two logical categories, unlike groupingBy, which creates observed groups.

**RU — Предскажи:** Замени источник на `Stream.<Integer>empty()`, сохрани partitioningBy.

**RU — Разбор:** Оба Boolean-ключа существуют, true-список имеет размер 0. Partitioning представляет две логические категории, groupingBy создаёт наблюдавшиеся группы.

**Verification expectation:** "true:0"; normal completion.

---

## OCP25-J06-079

**Correct answer: D — false**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
groupingBy creates groups for encountered classifier results only. All inputs classify as false; no true key exists. D false correct; A transfers partitioningBy behavior; B wrongly transfers the two-key partitioning contract; C rejects Boolean classifier keys.

### Пояснение (Русский)
groupingBy создаёт группы только для встреченных результатов classifier. Все входы дают false, ключа true нет. D false верно; A переносит partitioningBy; B ошибочно переносит двухключевой контракт partitioning; C запрещает Boolean-ключи.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace groupingBy with partitioningBy.

**EN — Reason:** true. partitioningBy always has both Boolean keys, even when one partition is empty; groupingBy only has observed keys.

**RU — Предскажи:** Замени groupingBy на partitioningBy.

**RU — Разбор:** true. partitioningBy всегда содержит оба Boolean-ключа, даже при пустой части; groupingBy содержит только наблюдавшиеся ключи.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-080

**Correct answer: B, D, E — The downstream result is an empty list.; Grouping occurs before downstream filtering.; Moving the filter upstream would eliminate the group.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Classification creates group 0 for both input elements. The downstream filtering predicate rejects both, so the group's collected list is empty, but its key remains. B,D,E true; A,C treat downstream filtering as an upstream filter that prevents group creation.

### Пояснение (Русский)
Классификация создаёт группу 0 для обоих входов. Downstream filtering отклоняет оба, список группы пуст, ключ остаётся. B,D,E верны; A,C считают downstream filtering upstream-фильтром, не позволяющим создать группу.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace downstream `toList()` with `counting()`.

**EN — Reason:** The key 0 remains present and maps to 0L. The empty group is meaningful, e.g. customers with no qualifying transactions in an existing group.

**RU — Предскажи:** Замени downstream `toList()` на `counting()`.

**RU — Разбор:** Ключ 0 остаётся и содержит 0L. Пустая группа может быть значима, например при подсчёте подходящих транзакций существующей группы клиентов.

**Verification expectation:** "[]"; normal completion.

---

## OCP25-J06-081

**Correct answer: A — false**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Here filter is upstream and removes all elements before classification. groupingBy encounters no key and creates no group; containsKey(0) is false. B applies downstream filtering semantics; C invents null dereference; D rejects compatible inference.

### Пояснение (Русский)
Здесь filter находится upstream и удаляет всё до классификации. groupingBy не встречает ключей, группа не создаётся, containsKey(0)=false. B применяет downstream filtering; C придумывает null dereference; D отвергает вывод типов.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Remove the upstream filter and use downstream filtering with the same predicate and toList().

**EN — Reason:** containsKey(0) becomes true, with an empty list value. Group existence follows the classifier, not downstream acceptance.

**RU — Предскажи:** Убери upstream filter, используй downstream filtering с тем же предикатом и toList().

**RU — Разбор:** containsKey(0) становится true, значение — пустой список. Существование группы определяется классификатором, не downstream фильтром.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-082

**Correct answer: A — Compilation fails**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L5 · **Reference:** JLS15.12 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12)

### Explanation (English)
collect returns a generic R and the nested invocation is a poly expression in the overloaded print call. Applicability/inference cannot uniquely choose a valid print overload; javac reports ambiguity involving print(char[]) and print(String), with incompatible bounds. A correct; B is the intended collector result but not an executable result of this source; C swaps count and sum; D miscomputes count. Assign the collect result to String before printing (or supply an explicit String target) to obtain 6:3.

### Пояснение (Русский)
collect возвращает generic R, вложенный вызов — poly expression внутри перегруженного print. Applicability/inference не выбирает однозначную допустимую перегрузку; javac сообщает неоднозначность print(char[]) и print(String) и несовместимые bounds. A верно; B — ожидаемый результат collector, но не результат выполнения этого исходника; C меняет сумму и count; D неверно считает count. Присвойте результат collect переменной String перед печатью (или явно задайте String target), получите 6:3.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Assign to `String r = Stream.of(1,2,3).collect(Collectors.teeing(Collectors.summingInt(x->x),Collectors.counting(),(sum,n)->sum+":"+n));` and print r.

**EN — Reason:** The typed assignment supplies a String target; the collector feeds each value into two downstream reductions, sum 6 and count 3L. The merger yields 6:3. This is a type-inference repair, not an algorithm change.

**RU — Предскажи:** Присвой результат переменной `String r`, затем напечатай `r`.

**RU — Разбор:** Целевой тип String снимает проблему overload resolution. Каждый элемент поступает в две редукции: сумма 6, count 3L. Merger даёт 6:3; изменена типизация, не алгоритм.

**Verification expectation:** Compilation failure; typed-result variant prints 6:3.

---

## OCP25-J06-083

**Correct answer: B — Compilation fails**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L5 · **Reference:** JLS15.12 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12)

### Explanation (English)
collectingAndThen would collect a list then apply List::size, producing Integer 3 with an appropriate target. However, the generic collect invocation is embedded directly in overloaded print, causing ambiguous overload resolution/incompatible inferred bounds. B correct; C is the result after fixing target typing; A ignores all elements; D ignores the finisher. Assign to Integer first, then print.

### Пояснение (Русский)
collectingAndThen собрал бы список, затем применил List::size, получив Integer 3 при подходящем target. Но generic collect вложен прямо в перегруженный print, вызывая неоднозначность перегрузок/несовместимые inferred bounds. B верно; C — результат после исправления target typing; A игнорирует элементы; D игнорирует finisher. Сначала присвойте Integer, затем печатайте.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Assign to `Integer r = Stream.of(1,2,3).collect(Collectors.collectingAndThen(Collectors.toList(),List::size));` and print r.

**EN — Reason:** Result 3. A finisher maps the accumulated list into its size; IDENTITY_FINISH cannot describe this transformed result. The original error belongs to the enclosing overloaded print invocation.

**RU — Предскажи:** Присвой результат `Integer r`, затем напечатай `r`.

**RU — Разбор:** Результат 3. Finisher преобразует накопленный список в его размер; IDENTITY_FINISH не описывает такое преобразование. Исходная ошибка относится к перегруженному print.

**Verification expectation:** Compilation failure; typed-result variant prints 3.

---

## OCP25-J06-084

**Correct answer: A, C, D — The resulting list has size 2.; Parallel reduction can use separate accumulation containers.; The API does not promise that Collectors.toList returns ArrayList.**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L4 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
var c infers a collector with Object input, which can accept Integer elements. Non-concurrent collectors can work in parallel by accumulating isolated containers and combining them. A,C,D true; B wrongly requires CONCURRENT; E invents thread safety of the result. The collector contract does not promise a specific list implementation.

### Пояснение (Русский)
var c выводит collector с Object input, принимающий Integer. Non-concurrent collectors могут работать parallel, используя отдельные контейнеры и объединяя их. A,C,D верны; B ошибочно требует CONCURRENT; E придумывает thread safety результата. Контракт не обещает конкретную реализацию списка.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use `Collectors.toCollection(ArrayList::new)` with parallel stream.

**EN — Reason:** The resulting container is an ArrayList, and the encounter-order result is [1,2]. Parallel safety here relies on separate containers and merging, not on ArrayList being thread-safe.

**RU — Предскажи:** Используй `Collectors.toCollection(ArrayList::new)` в parallel stream.

**RU — Разбор:** Результат — ArrayList [1,2] в encounter order. Безопасность обеспечивается отдельными контейнерами и слиянием, а не потокобезопасностью ArrayList.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J06-085

**Correct answer: D — ab**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L3 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The supplier creates a StringBuilder; accumulator append adds a then b. The combiner appends one builder's contents into another if needed; the void-target method references may discard append's return. D ab correct; A reverses encounter order; B rejects valid adaptation; C invents a cast.

### Пояснение (Русский)
Supplier создаёт StringBuilder; accumulator append добавляет a, затем b. Combiner при необходимости добавляет содержимое builder в другой; void-target references могут отбросить результат append. D ab верно; A обращает encounter order; B отвергает adaptation; C придумывает cast.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the accumulator to `(b,s)->b.append(s.toUpperCase())`.

**EN — Reason:** AB. The mutable reduction creates a fresh builder, appends each mapped contribution, and combines partial builders by concatenation.

**RU — Предскажи:** Замени accumulator на `(b,s)->b.append(s.toUpperCase())`.

**RU — Разбор:** AB. Mutable reduction создаёт новый builder, добавляет преобразованный вклад и объединяет частичные builder конкатенацией.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J06-086

**Correct answer: A — true**

**Topic:** Optional, Primitive Streams · **Difficulty:** L1 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
ofNullable(null) creates an empty Optional, so isEmpty is true. B assumes null can be present; C applies Optional.of's null restriction; D rejects generic inference.

### Пояснение (Русский)
ofNullable(null) создаёт пустой Optional, isEmpty=true. B предполагает присутствующий null; C применяет запрет null из Optional.of; D отвергает generic inference.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace null with the empty string.

**EN — Reason:** false. Optional.ofNullable("") is present; empty content is not the same as absent reference.

**RU — Предскажи:** Замени null на пустую строку.

**RU — Разбор:** false. Optional.ofNullable("") содержит значение; пустое содержимое не равно отсутствующей ссылке.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-087

**Correct answer: B — NullPointerException**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
Optional.of requires a nonnull value and throws NullPointerException for null during factory invocation. A mistakes validation for compilation; C applies ofNullable semantics; D invents a present-null Optional.

### Пояснение (Русский)
Optional.of требует ненулевое значение и выбрасывает NullPointerException при вызове фабрики с null. A путает проверку с компиляцией; C применяет ofNullable; D придумывает Optional с присутствующим null.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use Optional.ofNullable(null) and print isPresent().

**EN — Reason:** false. of rejects null, while ofNullable maps null to absence. Neither creates a present Optional containing null.

**RU — Предскажи:** Используй Optional.ofNullable(null), напечатай isPresent().

**RU — Разбор:** false. of запрещает null, ofNullable превращает null в отсутствие. Ни один не создаёт present Optional с null.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-088

**Correct answer: B — NoSuchElementException**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
get on an empty Optional throws NoSuchElementException; there is no present value to return. A rejects a valid call; C assumes a null sentinel; D confuses empty Optional with a null reference.

### Пояснение (Русский)
get пустого Optional выбрасывает NoSuchElementException; присутствующего значения нет. A отвергает вызов; C предполагает null-маркер; D путает пустой Optional с null-ссылкой.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace get() with orElse("fallback") and print the value.

**EN — Reason:** fallback. get requires presence and throws on absence; orElse supplies an already evaluated fallback value.

**RU — Предскажи:** Замени get() на orElse("fallback"), напечатай значение.

**RU — Разбор:** fallback. get требует присутствия значения и бросает исключение при отсутствии; orElse предоставляет уже вычисленную замену.

**Verification expectation:** "" then NoSuchElementException.

---

## OCP25-J06-089

**Correct answer: A, C, E — The output is FA.; The argument to orElse is evaluated eagerly.; Replacing orElse(fallback()) with orElseGet(Test::fallback) would print only A.**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
Ordinary method arguments are evaluated before invocation. fallback prints F and returns B, but orElse returns present A; then print emits A. A,C,E true; B assumes lazy argument evaluation; D invents mutation of Optional. orElseGet would not call the supplier for a present value.

### Пояснение (Русский)
Обычные аргументы метода вычисляются до вызова. fallback печатает F и возвращает B, но orElse возвращает присутствующее A, затем print печатает A. A,C,E верны; B предполагает ленивое вычисление аргумента; D придумывает мутацию Optional. orElseGet не вызывает supplier при присутствующем значении.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace Optional.of("A") with Optional.<String>empty().

**EN — Reason:** FB. fallback executes eagerly and returns B, which becomes the selected result because the Optional is empty.

**RU — Предскажи:** Замени Optional.of("A") на Optional.<String>empty().

**RU — Разбор:** FB. fallback вычисляется сразу, возвращает B; поскольку Optional пуст, выбирается B.

**Verification expectation:** "FA"; normal completion.

---

## OCP25-J06-090

**Correct answer: D — A**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
orElseGet accepts a supplier; the supplier body runs only if the Optional is empty. A is present, so fallback is not invoked and only A prints. A applies eager orElse; B discards the present value; C rejects a valid method reference.

### Пояснение (Русский)
orElseGet принимает supplier, тело вызывается только для пустого Optional. A присутствует, fallback не вызывается, печатается A. Вариант A применяет eager orElse; B теряет присутствующее значение; C отвергает method reference.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace Optional.of("A") with Optional.<String>empty().

**EN — Reason:** FB. orElseGet invokes the supplier only when absent; here the fallback's printing becomes observable.

**RU — Предскажи:** Замени Optional.of("A") на Optional.<String>empty().

**RU — Разбор:** FB. orElseGet вызывает supplier только при отсутствии значения; теперь печать fallback наблюдаема.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J06-091

**Correct answer: A — true**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
map invokes the mapper for present a, then treats a null mapped value as empty (ofNullable semantics). isEmpty returns true. B assumes a present null; C applies flatMap's null-result restriction; D rejects the valid mapper.

### Пояснение (Русский)
map вызывает mapper для присутствующего a, затем трактует null-результат как пустой (ofNullable). isEmpty=true. B предполагает присутствующий null; C применяет запрет null-результата flatMap; D отвергает mapper.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace the mapper with `String::toUpperCase`.

**EN — Reason:** isEmpty() is false; the mapped value is A. Optional.map wraps a non-null result and turns a null result into empty.

**RU — Предскажи:** Замени mapper на `String::toUpperCase`.

**RU — Разбор:** isEmpty() — false, значение A. Optional.map оборачивает ненулевой результат, null превращает в empty.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J06-092

**Correct answer: A — NullPointerException**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
Optional.flatMap expects the mapper to return a nonnull Optional, unlike map which accepts a null mapped value. Returning null throws NullPointerException. B applies map semantics; C assumes extraction; D falsely applies the null-wrapping rule of map.

### Пояснение (Русский)
Optional.flatMap требует от mapper ненулевой Optional, в отличие от map с допустимым null-результатом. Возврат null выбрасывает NullPointerException. B применяет map; C предполагает извлечение; D ошибочно переносит null-wrapping из map.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace `s->null` with `s->Optional.<String>empty()` and print isEmpty().

**EN — Reason:** true. flatMap requires a non-null Optional result, but an empty Optional is valid and is not nested inside another Optional.

**RU — Предскажи:** Замени `s->null` на `s->Optional.<String>empty()`, напечатай isEmpty().

**RU — Разбор:** true. flatMap требует ненулевой Optional, но empty допустим и не вкладывается в другой Optional.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J06-093

**Correct answer: B — 9**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
3 does not satisfy x>4, so filter returns empty. orElse supplies 9. B correct; A assumes extraction with get; C ignores the filter; D invents a default numeric value.

### Пояснение (Русский)
3 не удовлетворяет x>4, filter возвращает empty. orElse предоставляет 9. B верно; A предполагает извлечение через get; C игнорирует filter; D придумывает числовой default.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the filter predicate to `x->x>=3`.

**EN — Reason:** 3. A matching present value is retained; orElse chooses the fallback only if the resulting Optional is empty.

**RU — Предскажи:** Замени filter на `x->x>=3`.

**RU — Разбор:** 3. Подходящее значение сохраняется; orElse выбирает замену только при пустом результате.

**Verification expectation:** "9"; normal completion.

---

## OCP25-J06-094

**Correct answer: C — [1, 2]**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java SE 25 Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
Optional.stream returns one element for present values and zero for empty. flatMap concatenates [1],[],[2] into [1,2]. A replaces emptiness with null; B rejects the method reference; D leaves Optional wrappers rather than flattening.

### Пояснение (Русский)
Optional.stream даёт один элемент при наличии и ноль для empty. flatMap объединяет [1],[],[2] в [1,2]. A заменяет empty на null; B отвергает reference; D сохраняет оболочки Optional вместо flattening.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace flatMap(Optional::stream) with map(Optional::isPresent).

**EN — Reason:** [true,false,true]. map preserves one result per input; flatMap with Optional.stream emits zero or one value per Optional.

**RU — Предскажи:** Замени flatMap(Optional::stream) на map(Optional::isPresent).

**RU — Разбор:** [true, false, true]. map сохраняет один результат на вход; flatMap с Optional.stream выдаёт ноль или одно значение.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J06-095

**Correct answer: D — 6:10**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 IntStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html)

### Explanation (English)
range(1,4) excludes its upper endpoint: 1+2+3=6. rangeClosed includes it: 1+2+3+4=10. D correct; A treats both ranges as closed; B treats both as half-open; C rejects valid calls.

### Пояснение (Русский)
range(1,4) исключает верхнюю границу: 1+2+3=6. rangeClosed включает её: 1+2+3+4=10. D верно; A считает оба закрытыми; B — полуоткрытыми; C отвергает вызовы.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change both upper bounds from 4 to 1.

**EN — Reason:** 0:1. range excludes its upper endpoint and becomes empty; rangeClosed includes both endpoints. Sum of an empty IntStream is zero.

**RU — Предскажи:** Измени обе верхние границы с 4 на 1.

**RU — Разбор:** 0:1. range исключает верхнюю границу и пуст; rangeClosed включает обе. Сумма пустого IntStream равна нулю.

**Verification expectation:** "6:10"; normal completion.

---

## OCP25-J06-096

**Correct answer: D — false**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 IntStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html)

### Explanation (English)
average returns OptionalDouble because an empty stream has no average. isPresent is false, not an arithmetic divide-by-zero. A assumes zero average is present; B invents division; C rejects the supported method.

### Пояснение (Русский)
average возвращает OptionalDouble, поскольку у пустого stream нет среднего. isPresent=false, не арифметическое деление на ноль. A предполагает присутствующее нулевое среднее; B придумывает деление; C отвергает метод.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use IntStream.of(2,4).average().orElse(-1).

**EN — Reason:** 3.0. average returns OptionalDouble rather than zero for empty input; the caller chooses the absence policy.

**RU — Предскажи:** Используй IntStream.of(2,4).average().orElse(-1).

**RU — Разбор:** 3.0. average возвращает OptionalDouble, а не ноль при пустом вводе; вызывающий код задаёт политику отсутствия.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J06-097

**Correct answer: A — [1, 2, 3]**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 IntStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html)

### Explanation (English)
boxed converts each primitive int to Integer in a Stream<Integer>. toList yields [1,2,3]. B uses Double rather than Integer; C assumes primitive streams cannot be boxed; D invents an incompatible cast.

### Пояснение (Русский)
boxed превращает каждый int в Integer в Stream<Integer>. toList даёт [1,2,3]. B использует Double вместо Integer; C запрещает boxing primitive stream; D придумывает cast.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace boxed().toList() with toArray() and print Arrays.toString of the result.

**EN — Reason:** [1,2,3] with spaces. toArray returns int[], whereas boxed converts each primitive to Integer and toList creates a reference list.

**RU — Предскажи:** Замени boxed().toList() на toArray(), напечатай Arrays.toString результата.

**RU — Разбор:** [1, 2, 3]. toArray возвращает int[], boxed преобразует примитивы в Integer, toList создаёт список ссылок.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J06-098

**Correct answer: B — 3**

**Topic:** Optional, Primitive Streams · **Difficulty:** L2 · **Reference:** Java SE 25 IntStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html)

### Explanation (English)
mapToInt applies String.length to ab and c, giving primitive ints 2 and 1. sum returns 3. A rejects compatible reference adaptation; C counts elements; D assumes string concatenation.

### Пояснение (Русский)
mapToInt применяет String.length к ab и c, получаются int 2 и 1. sum возвращает 3. A отвергает adaptation reference; C считает элементы; D предполагает конкатенацию строк.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace mapToInt(String::length).sum() with map(String::length).reduce(0,Integer::sum).

**EN — Reason:** 3. Both compute the sum; the second operates on boxed Integer values. The primitive stream avoids that reference representation.

**RU — Предскажи:** Замени mapToInt(String::length).sum() на map(String::length).reduce(0,Integer::sum).

**RU — Разбор:** 3. Оба вычисляют сумму; второй работает с Integer. Примитивный поток избегает ссылочного представления.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J06-099

**Correct answer: C — -2147483648**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java SE 25 IntStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html)

### Explanation (English)
IntStream.sum returns int and is equivalent to addition reduction with zero identity. MAX_VALUE+1 wraps to MIN_VALUE under Java int arithmetic. C correct; A applies Math.addExact behavior; B assumes static overflow checking; D requires a wider result type.

### Пояснение (Русский)
IntStream.sum возвращает int и эквивалентен редукции сложением с identity 0. MAX_VALUE+1 переполняется до MIN_VALUE по int-арифметике Java. C верно; A применяет Math.addExact; B предполагает статическую проверку переполнения; D требует более широкий тип.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace sum() with asLongStream().sum().

**EN — Reason:** 2147483648. Widen before adding to avoid int overflow. Casting the already overflowed int sum to long does not restore the lost mathematical value.

**RU — Предскажи:** Замени sum() на asLongStream().sum().

**RU — Разбор:** 2147483648. Расширяй тип до сложения, чтобы избежать int overflow. Cast уже переполненной суммы к long не восстановит значение.

**Verification expectation:** "-2147483648"; normal completion.

---

## OCP25-J06-100

**Correct answer: C — 2147483648**

**Topic:** Optional, Primitive Streams · **Difficulty:** L3 · **Reference:** Java SE 25 IntStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html)

### Explanation (English)
asLongStream widens each int to long before addition. 2147483647L+1L=2147483648L, which fits long. C correct; D performs int overflow before widening; A assumes checked arithmetic; B rejects a supported conversion.

### Пояснение (Русский)
asLongStream расширяет каждый int до long до сложения. 2147483647L+1L=2147483648L, помещается в long. C верно; D сначала переполняет int; A предполагает checked arithmetic; B отвергает преобразование.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Move the widening after the sum, using `(long) IntStream.of(Integer.MAX_VALUE,1).sum()`.

**EN — Reason:** -2147483648 as long. The int addition overflows first, and widening preserves that negative value. Representation must be widened before reduction.

**RU — Предскажи:** Перенеси расширение после суммы: `(long) IntStream.of(Integer.MAX_VALUE,1).sum()`.

**RU — Разбор:** -2147483648 типа long. Сначала происходит int overflow, затем расширяется уже отрицательное значение. Тип нужно расширять до reduce.

**Verification expectation:** "2147483648"; normal completion.

---

## OCP25-J06-101

**Correct answer: A, B, D — The output is [[1, 2], [3, 4], [5]].; The final partial window is retained.; Each emitted window is unmodifiable.**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
windowFixed(2) forms disjoint encounter-order windows [1,2], [3,4], then emits partial [5]. Emitted lists are unmodifiable. A,B,D true; C confuses sliding windows; E incorrectly attributes this final-since-Java-24 API to standard Java 21.

### Пояснение (Русский)
windowFixed(2) формирует непересекающиеся окна [1,2], [3,4], затем частичное [5]. Выданные списки unmodifiable. A,B,D верны; C путает sliding windows; E ошибочно относит API, стабильный с Java 24, к стандартному Java 21.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change window size to 3, then predict empty input separately.

**EN — Reason:** The windows are [[1,2,3],[4,5]]. An empty source produces no windows, not [[]]. The emitted lists reject mutation.

**RU — Предскажи:** Замени размер окна на 3, затем отдельно рассмотри пустой источник.

**RU — Разбор:** Окна [[1,2,3],[4,5]]. Пустой источник выдаёт ноль окон, а не [[]]. Выданные списки запрещают изменение.

**Verification expectation:** "[[1, 2], [3, 4], [5]]"; normal completion.

---

## OCP25-J06-102

**Correct answer: A — [2, 6]**

**Topic:** Gatherers scan and short circuit · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
scan emits each updated accumulator, not its initial state. limit takes the first two outputs: 2 and 6. B includes initial state, C skips first output, D confuses scan with fold.

### Пояснение (Русский)
scan выдаёт каждое обновлённое состояние, не начальное. limit берёт первые два: 2 и 6. B включает начальное состояние, C пропускает первый результат, D путает scan с fold.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Remove `.limit(2)` and keep the scan initial value 1.

**EN — Reason:** The prefix products are [2,6,24]. The initial value is state, not an extra output element; limit truncates the emitted prefix rather than changing the multiplication rule.

**RU — Предскажи:** Убери `.limit(2)`, сохрани начальное состояние 1.

**RU — Разбор:** Префиксные произведения [2,6,24]. Начальное значение — состояние, не отдельный выходной элемент; limit ограничивает число результатов, а не изменяет умножение.

**Verification expectation:** "[2, 6]"; normal completion.

---

## OCP25-J06-103

**Correct answer: B — [[1, 2]]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L3 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
When nonempty input is shorter than the sliding window size, the gatherer emits one partial window with all available elements. B [[1,2]] correct; A treats the positive size as invalid; C assumes only full windows may ever be emitted; D splits into singletons.

### Пояснение (Русский)
Если непустой вход короче sliding window, gatherer выдаёт одно частичное окно со всеми доступными элементами. B [[1,2]] верно; A считает положительный размер недопустимым; C предполагает только полные окна; D разбивает на одиночные.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Use input [1,2,3,4] and keep sliding size 3.

**EN — Reason:** The result is [[1,2,3],[2,3,4]], not additional shrinking suffixes. The short-source case emits one partial window only when the whole source is shorter than the requested size.

**RU — Предскажи:** Используй [1,2,3,4], сохрани sliding size 3.

**RU — Разбор:** Результат [[1,2,3],[2,3,4]], без дополнительных уменьшающихся хвостов. Единственное неполное окно возникает, когда весь источник короче заданного размера.

**Verification expectation:** "[[1, 2]]"; normal completion.

---

## OCP25-J06-104

**Correct answer: B — [2, 4, 5]**

**Topic:** Gatherers composition and windows · **Difficulty:** L4 · **Reference:** Java SE 25 (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
Fixed windows are [1,2], [3,4], [5]; mapping sizes yields 2,2,1 and scan yields 2,4,5. A discards final partial window, C emits initial state, D confuses scan and fold.

### Пояснение (Русский)
Окна [1,2], [3,4], [5]; размеры 2,2,1, scan даёт 2,4,5. A теряет неполное окно, C добавляет начальное состояние, D путает scan и fold.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change `windowFixed(2)` to `windowSliding(2)`.

**EN — Reason:** Four windows each have size 2, so the scan emits [2,4,6,8]. Trace the types: Integer -> List<Integer> -> Integer -> Integer; both gather operations are intermediate.

**RU — Предскажи:** Замени `windowFixed(2)` на `windowSliding(2)`.

**RU — Разбор:** Четыре окна размера 2 дают scan [2,4,6,8]. Типы: Integer -> List<Integer> -> Integer -> Integer; обе gather операции промежуточные.

**Verification expectation:** "[2, 4, 5]"; normal completion.

---

## OCP25-J06-105

**Correct answer: C — IllegalArgumentException**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L2 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
windowFixed requires a strictly positive window size. Zero is rejected with IllegalArgumentException at factory call. A assumes division by zero; B mistakes validation for compilation; D assumes creation is deferred until gather.

### Пояснение (Русский)
windowFixed требует строго положительный размер. Ноль отклоняется IllegalArgumentException при вызове фабрики. A предполагает деление на ноль; B путает проверку с компиляцией; D предполагает отложенное создание до gather.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace 0 with 1, first on a two-element stream, then on an empty stream.

**EN — Reason:** Window size 1 is legal; [1,2] becomes [[1],[2]], empty input emits no window. Invalid size is rejected when constructing the gatherer, before terminal execution.

**RU — Предскажи:** Замени 0 на 1: сначала поток из двух элементов, затем пустой.

**RU — Разбор:** Размер 1 допустим: [1,2] становится [[1],[2]], пустой источник не выдаёт окон. Недопустимый размер отклоняется при создании gatherer, ещё до терминальной операции.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J06-106

**Correct answer: D — UnsupportedOperationException**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L3 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
The gatherer emits the unmodifiable window [1,2]; findFirst retrieves it. add(3) type-checks but throws UnsupportedOperationException. A assumes mutability; B mistakes unsupported operation for missing method; C names the wrong exception.

### Пояснение (Русский)
Gatherer выдаёт unmodifiable window [1,2]; findFirst извлекает его. add(3) проходит типизацию, но выбрасывает UnsupportedOperationException. A предполагает изменяемость; B путает unsupported с отсутствием метода; C называет другое исключение.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Copy the first window using `new ArrayList<>(w)` and add 3 to the copy.

**EN — Reason:** The new list becomes [1,2,3] while the original remains [1,2]. Unmodifiable is a property of the emitted list, not of every future copy of it.

**RU — Предскажи:** Создай копию `new ArrayList<>(w)` и добавь 3 в копию.

**RU — Разбор:** Копия станет [1,2,3], исходное окно останется [1,2]. Unmodifiable — свойство выданного списка, не всех его будущих копий.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J06-107

**Correct answer: A — [1, 3, 6]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L3 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
scan starts with accumulator 0, then emits each updated state: 0+1=1, 1+2=3, 3+3=6. A correct; B incorrectly emits the initial state; C applies fold semantics; D rejects compatible accumulator types.

### Пояснение (Русский)
scan начинает с accumulator 0, затем выдаёт каждое обновлённое состояние: 0+1=1, 1+2=3, 3+3=6. A верно; B выдаёт начальное состояние; C применяет fold; D отвергает типы accumulator.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change the scan initializer to `()->10`.

**EN — Reason:** Prefix sums become [11,13,16]. The seed contributes to each running state, but is not emitted on its own. Empty input emits no scan element.

**RU — Предскажи:** Измени инициализатор scan на `()->10`.

**RU — Разбор:** Префиксные суммы [11,13,16]. Seed участвует в каждом состоянии, но не выдаётся отдельно. Пустой input не выдаёт элементов scan.

**Verification expectation:** "[1, 3, 6]"; normal completion.

---

## OCP25-J06-108

**Correct answer: A — [6]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L3 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
fold accumulates all inputs into one final state 6 and emits that single element. toList therefore returns [6]. B describes scan; C ignores the list terminal result; D rejects a stable API.

### Пояснение (Русский)
fold накапливает все входы в одно итоговое состояние 6 и выдаёт один элемент. toList возвращает [6]. B описывает scan; C игнорирует список как terminal result; D отвергает стабильный API.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Replace fold with scan and keep all other parameters.

**EN — Reason:** The result changes from [6] to [1,3,6]. Fold emits a final accumulated value; scan emits successive states. Fold may be used for ordered operations without a lawful parallel combiner.

**RU — Предскажи:** Замени fold на scan, сохрани параметры.

**RU — Разбор:** Результат меняется с [6] на [1,3,6]. Fold выдаёт итоговое состояние, scan — последовательные состояния. Fold подходит для ordered операций без корректного parallel combiner.

**Verification expectation:** "[6]"; normal completion.

---

## OCP25-J06-109

**Correct answer: B — [6, 2, 4]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L4 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
mapConcurrent applies the mapper concurrently up to the requested limit using virtual threads, but emits mapped results in encounter order. 3,1,2 become 6,2,4. B correct; C sorts the results; D assumes completion-order emission; A rejects the Java 25 API.

### Пояснение (Русский)
mapConcurrent применяет mapper конкурентно до заданного лимита с virtual threads, но выдаёт результаты в encounter order. 3,1,2 превращаются в 6,2,4. B верно; C сортирует результаты; D предполагает порядок завершения; A отвергает Java 25 API.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change maxConcurrency to 1; then consider 0.

**EN — Reason:** With 1 the ordered result remains [6,2,4]; at most one mapper is active at a time. Zero is invalid and throws IllegalArgumentException when constructing the gatherer. Completion order is not encounter order.

**RU — Предскажи:** Измени maxConcurrency на 1, затем рассмотри 0.

**RU — Разбор:** При 1 результат [6,2,4] сохраняется, одновременно работает не более одного mapper. Ноль недопустим: IllegalArgumentException при создании gatherer. Порядок завершения не равен encounter order.

**Verification expectation:** "[6, 2, 4]"; normal completion.

---

## OCP25-J06-110

**Correct answer: C — 4**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L2 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
windowFixed(2) emits [1,2] and [3,4]. mapToInt(List::size) yields 2 and 2; sum is 4. A multiplies by the original input size; D counts windows instead of their lengths; B rejects valid composition.

### Пояснение (Русский)
windowFixed(2) выдаёт [1,2] и [3,4]. mapToInt(List::size) даёт 2 и 2, sum=4. A умножает на исходный размер; D считает окна вместо их длин; B отвергает композицию.

### Expert+ transfer / Перенос навыка (R7.23)

**EN — Predict:** Change fixed window size to 3 and retain mapToInt(List::size).sum().

**EN — Reason:** The sizes are 3 and 1, sum 4. For fixed windows each element belongs to exactly one window; sliding windows overlap and generally do not preserve the sum of window sizes.

**RU — Предскажи:** Замени размер fixed window на 3, сохрани mapToInt(List::size).sum().

**RU — Разбор:** Размеры 3 и 1, сумма 4. Fixed окна разбивают элементы без повторов, sliding окна пересекаются и обычно не сохраняют сумму размеров.

**Verification expectation:** "4"; normal completion.
