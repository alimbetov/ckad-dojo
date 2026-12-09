# J07 — Bilingual answer key

Authored; verification pending.

## OCP25-J07-001

**Correct answer: B — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 11.2.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.3)

### Explanation (English)
Creating IOException is legal; the throw statement can complete abruptly with a checked exception. main has neither a catch nor a compatible throws clause, so javac rejects the method before execution.

Why the other options are wrong:
- A — Assumes checked exceptions may escape undeclared.
- C — No conversion to an unchecked exception occurs.
- D — Entry points obey ordinary exception checking.

### Пояснение (Русский)
Создание IOException допустимо; именно throw приводит к аварийному завершению с checked exception. У main нет ни catch, ни подходящего throws, поэтому javac отклоняет метод до запуска.

Почему остальные варианты неверны:
- A — Предполагает, что checked exception может выйти без объявления.
- C — Преобразования в unchecked exception нет.
- D — Точка входа подчиняется обычной проверке исключений.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-002

**Correct answer: C — IllegalArgumentException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.1.1)

### Explanation (English)
IllegalArgumentException extends RuntimeException, so no throws clause is necessary. Construction succeeds and throw transfers control out of main with that actual exception.

Why the other options are wrong:
- A — Checked-exception rules do not apply to RuntimeException subtypes.
- B — A superclass does not replace the actual exception object.
- D — throw interrupts execution.

### Пояснение (Русский)
IllegalArgumentException наследует RuntimeException, поэтому throws не нужен. Объект создаётся, throw выводит управление из main с этим фактическим исключением.

Почему остальные варианты неверны:
- A — Правила checked не применяются к подтипам RuntimeException.
- B — Надтип не заменяет фактический объект исключения.
- D — throw прерывает выполнение.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J07-003

**Correct answer: D — AssertionError**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.1.1)

### Explanation (English)
AssertionError extends Error, another unchecked branch of Throwable. Explicit throw executes regardless of whether assertion checking is enabled; it is not an assert statement.

Why the other options are wrong:
- A — Error subtypes need no checked declaration.
- B — The code explicitly constructs and throws the object.
- C — Error is not a RuntimeException.

### Пояснение (Русский)
AssertionError наследует Error, другую unchecked ветвь Throwable. Явный throw выполняется независимо от включения assertions: это не оператор assert.

Почему остальные варианты неверны:
- A — Подтипы Error не требуют объявления.
- B — Код явно создаёт и выбрасывает объект.
- C — Error не является RuntimeException.

**Verification expectation:** "" then AssertionError.

---

## OCP25-J07-004

**Correct answer: D — true**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L1 · **Reference:** JLS 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
The expression constructs an IOException but never throws it. instanceof checks whether that object is an Exception, which is true because IOException extends Exception.

Why the other options are wrong:
- A — IOException is an Exception even though it is checked.
- B — Construction alone does not require handling this exception.
- C — No throw statement exists.

### Пояснение (Русский)
Выражение создаёт IOException, но не выбрасывает его. instanceof проверяет принадлежность объекта к Exception: результат true, поскольку IOException наследует Exception.

Почему остальные варианты неверны:
- A — IOException является Exception, хотя оно checked.
- B — Само создание не требует обработки этого исключения.
- C — Оператора throw нет.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J07-005

**Correct answer: A — true**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L1 · **Reference:** JLS 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
ArithmeticException directly extends RuntimeException. instanceof evaluates to true; creating an exception object does not itself trigger exception handling.

Why the other options are wrong:
- B — ArithmeticException is in the unchecked RuntimeException branch.
- C — The object is created, not thrown.
- D — The tested types are compatible.

### Пояснение (Русский)
ArithmeticException непосредственно наследует RuntimeException. instanceof возвращает true; создание объекта исключения само по себе не запускает обработку.

Почему остальные варианты неверны:
- B — ArithmeticException находится в unchecked ветви RuntimeException.
- C — Объект создан, не выброшен.
- D — Проверяемые типы совместимы.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J07-006

**Correct answer: B — false**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
The variable type Throwable permits the instanceof test, but its runtime object is Error. Error and Exception are sibling branches, so the test returns false.

Why the other options are wrong:
- A — Not every Throwable is an Exception.
- C — The operand static type is Throwable, not Error.
- D — instanceof tests compatibility without a failing cast.

### Пояснение (Русский)
Тип переменной Throwable допускает instanceof, но фактический объект — Error. Error и Exception находятся в разных ветвях, поэтому результат false.

Почему остальные варианты неверны:
- A — Не каждый Throwable является Exception.
- C — Статический тип операнда Throwable, не Error.
- D — instanceof проверяет совместимость без ошибочного cast.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J07-007

**Correct answer: C — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 11.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.2)

### Explanation (English)
The reference e is declared as Exception and holds IOException. The ordinary throw of e is checked against its static type; this is not a precise-rethrow catch parameter. main neither catches nor declares Exception.

Why the other options are wrong:
- A — The runtime object would matter only after compilation succeeds.
- B — The declaration does not change the runtime class, and compilation already fails.
- D — throw transfers control; references do not bypass exception checking.

### Пояснение (Русский)
Ссылка e объявлена как Exception и хранит IOException. Обычный throw e проверяется по статическому типу; это не catch-параметр precise rethrow. main не ловит и не объявляет Exception.

Почему остальные варианты неверны:
- A — Фактический объект имел бы значение только после компиляции.
- B — Объявление не меняет класс объекта, а компиляция уже не проходит.
- D — throw передаёт управление; ссылка не отменяет проверку.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-008

**Correct answer: C — IllegalStateException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.3)

### Explanation (English)
The declared type RuntimeException is unchecked. The object was constructed as IllegalStateException; throw propagates that exact object, not a new instance of the declared superclass.

Why the other options are wrong:
- A — No checked exception is declared by the thrown expression.
- B — Static reference type does not change actual class.
- D — No handler absorbs the exception.

### Пояснение (Русский)
Объявленный тип RuntimeException непроверяемый. Объект создан как IllegalStateException; throw распространяет именно его, а не новый экземпляр надтипа.

Почему остальные варианты неверны:
- A — Выражение throw не требует checked-обработки.
- B — Тип ссылки не меняет фактический класс.
- D — Обработчика исключения нет.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J07-009

**Correct answer: D — NullPointerException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 14.18 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.18)

### Explanation (English)
null is permitted as the throw expression. At runtime there is no Throwable instance to propagate, so Java produces a NullPointerException. The code does not throw a null object.

Why the other options are wrong:
- A — The null type is allowed in this throw expression.
- B — No Throwable instance is supplied by the expression.
- C — throw null is not a no-op.

### Пояснение (Русский)
null допустим в выражении throw. При выполнении отсутствует экземпляр Throwable для распространения, поэтому Java создаёт NullPointerException. Null-объект не выбрасывается.

Почему остальные варианты неверны:
- A — Null type допустим в данном throw.
- B — Выражение не предоставляет экземпляр Throwable.
- C — throw null не является no-op.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J07-010

**Correct answer: A — ArithmeticException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 15.17.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17.2)

### Explanation (English)
Both operands are int. The divisor is zero, so integer division fails before print receives an argument. ArithmeticException is unchecked and therefore does not require a throws clause.

Why the other options are wrong:
- B — Infinity is a floating-point result, not integer division.
- C — Integer division by zero has no numeric result.
- D — The division is legal source; n is evaluated at runtime.

### Пояснение (Русский)
Оба операнда int. Делитель нулевой, поэтому деление падает до передачи аргумента в print. ArithmeticException непроверяемое и не требует throws.

Почему остальные варианты неверны:
- B — Infinity относится к вещественному, не целочисленному делению.
- C — Целочисленное деление на ноль не даёт числа.
- D — Выражение синтаксически допустимо; n вычисляется при запуске.

**Verification expectation:** "" then ArithmeticException.

---

## OCP25-J07-011

**Correct answer: B — Infinity**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 15.17.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17.2)

### Explanation (English)
The literals are double, so IEEE 754 floating-point division applies. Positive nonzero divided by positive zero yields positive infinity. print(double) renders Infinity; no exception is thrown.

Why the other options are wrong:
- A — Integer division by zero is the relevant contrasting rule.
- C — NaN would result from zero divided by zero, not positive nonzero over zero.
- D — Both operands have positive signs.

### Пояснение (Русский)
Литералы имеют тип double, поэтому действует вещественное деление IEEE 754. Положительное ненулевое число, делённое на положительный ноль, даёт +∞. print(double) выводит Infinity без исключения.

Почему остальные варианты неверны:
- A — Это правило целочисленного деления на ноль.
- C — NaN получился бы при нуле, делённом на ноль, а не ненулевом числе.
- D — Оба операнда положительного знака.

**Verification expectation:** "Infinity"; normal completion.

---

## OCP25-J07-012

**Correct answer: B — NullPointerException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 15.12.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4)

### Explanation (English)
The compiler resolves String.length successfully. At runtime s is null, and the instance method invocation fails before its int result can be passed to print.

Why the other options are wrong:
- A — null is not an empty String.
- C — The static type String has an accessible length method.
- D — The argument is s.length(), not s itself.

### Пояснение (Русский)
Компилятор успешно разрешает String.length. При выполнении s равно null; вызов instance method падает до передачи int-результата в print.

Почему остальные варианты неверны:
- A — null не является пустой строкой.
- C — Статический тип String имеет доступный length.
- D — Аргумент — s.length(), а не s.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J07-013

**Correct answer: C — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.2.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.1)

### Explanation (English)
The method declaration advertises checked IOException. Call-site analysis uses that signature, not a proof that the current empty body cannot throw. main must catch or declare it.

Why the other options are wrong:
- A — An empty method body does not remove the declared checked obligation.
- B — A throws clause does not itself throw an exception.
- D — Static methods obey the same exception checking rules.

### Пояснение (Русский)
Объявление метода содержит checked IOException. Анализ места вызова использует сигнатуру, а не доказательство безопасности пустого тела. main обязан перехватить или объявить исключение.

Почему остальные варианты неверны:
- A — Пустое тело не устраняет объявленное checked-требование.
- B — Throws сам по себе ничего не выбрасывает.
- D — Статические методы подчиняются тем же правилам.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-014

**Correct answer: D — D**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 11.2.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.3)

### Explanation (English)
The throws clause names an unchecked type; callers are not required to catch it. f has an empty body and returns normally, so print executes once with D.

Why the other options are wrong:
- A — Unchecked declarations impose no handling obligation.
- B — A throws clause is a declaration, not a throw statement.
- C — After f returns, print runs.

### Пояснение (Русский)
Throws именует unchecked-тип; вызывающий не обязан его перехватывать. Пустое тело f нормально завершается, поэтому print один раз выводит D.

Почему остальные варианты неверны:
- A — Unchecked-объявление не требует обработки.
- B — Throws — объявление, не оператор throw.
- C — После возврата f выполняется print.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J07-015

**Correct answer: A — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L2 · **Reference:** JLS 8.4.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.6)

### Explanation (English)
A throws clause may name exception types derived from Throwable (or appropriately bounded type variables). String is not such a type; the declaration is invalid regardless of the empty body or whether f is called.

Why the other options are wrong:
- B — An empty body cannot repair an invalid declaration.
- C — String cannot be thrown as a Throwable.
- D — Declarations are checked even if unused.

### Пояснение (Русский)
Throws допускает типы исключений, наследующие Throwable (или подходяще ограниченные type variables). String не такой тип; объявление некорректно независимо от пустого тела и вызова f.

Почему остальные варианты неверны:
- B — Пустое тело не исправляет неправильное объявление.
- C — String нельзя выбросить как Throwable.
- D — Объявления проверяются даже без использования.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-016

**Correct answer: A — R**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L2 · **Reference:** JLS 14.20.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.1)

### Explanation (English)
The unchecked exception is thrown from try. RuntimeException is a superclass of IllegalArgumentException and its catch matches; R prints, the handler completes normally, and no exception escapes.

Why the other options are wrong:
- B — The superclass catch matches the actual subtype.
- C — Catching a superclass is legal.
- D — The handler explicitly prints R.

### Пояснение (Русский)
Из try выбрасывается unchecked exception. RuntimeException — надтип IllegalArgumentException, catch подходит; печатается R, обработчик нормально завершается, исключение наружу не выходит.

Почему остальные варианты неверны:
- B — Catch надтипа подходит фактическому подтипу.
- C — Перехват надтипа допустим.
- D — Обработчик явно печатает R.

**Verification expectation:** "R"; normal completion.

---

## OCP25-J07-017

**Correct answer: A, D — The first catch covers RuntimeException.; The source fails compilation.**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 11.2.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.3)

### Explanation (English)
A is true: Exception is a supertype of RuntimeException. D is true: the second catch is already covered and is rejected. B and E wrongly assume catch fall-through or reverse selection; C wrongly predicts a runtime outcome for invalid source.

### Пояснение (Русский)
A верно: Exception — надтип RuntimeException. D верно: второй catch уже покрыт и отклоняется. B и E ошибочно предполагают переход между catch или обратный порядок; C предсказывает runtime-результат для некомпилируемого исходника.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-018

**Correct answer: C — I**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.1)

### Explanation (English)
IOException is checked, but the first catch handles it. Catching Exception afterward is legal because it can cover other exceptions; only the first matching handler executes, printing I.

Why the other options are wrong:
- A — Catch handlers do not fall through like colon switch labels.
- B — The more specific first catch already matches.
- D — Subtype-before-supertype ordering is legal.

### Пояснение (Русский)
IOException checked, но первый catch его обрабатывает. Следующий catch Exception допустим: он может обрабатывать другие исключения. Выполняется только первый подходящий обработчик, печатается I.

Почему остальные варианты неверны:
- A — Catch не проваливается в следующий обработчик как colon switch.
- B — Первый более конкретный catch уже подходит.
- D — Порядок подтип перед надтипом допустим.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-019

**Correct answer: D — Compilation fails**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 11.2.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.3)

### Explanation (English)
PrintStream.print does not declare IOException. The try body has no operation that can throw that specific checked exception for compile-time analysis, so its IOException catch is rejected. The same reasoning does not prohibit a RuntimeException or Exception catch.

Why the other options are wrong:
- A — This would occur if the invalid checked catch were removed.
- B — No handler runs merely because try completes.
- C — PrintStream does not expose checked IOException through this signature.

### Пояснение (Русский)
PrintStream.print не объявляет IOException. В try нет операции, которая для статического анализа может выбросить именно это checked exception, поэтому catch IOException отклоняется. Это правило не запрещает catch RuntimeException или Exception.

Почему остальные варианты неверны:
- A — Так было бы после удаления недопустимого checked catch.
- B — Обработчик не запускается при обычном завершении try.
- C — PrintStream не объявляет checked IOException в этой сигнатуре.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-020

**Correct answer: D — T**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L2 · **Reference:** JLS 11.2.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.3)

### Explanation (English)
The unchecked catch is allowed even if the try has no explicit throw. print completes normally, so catch is skipped; T is the entire output.

Why the other options are wrong:
- A — Catch does not run after normal completion.
- B — No RuntimeException is thrown here.
- C — The unreachable-checked-exception restriction does not apply to this catch.

### Пояснение (Русский)
Unchecked catch разрешён даже без явного throw в try. Print нормально завершается, catch пропускается; весь вывод — T.

Почему остальные варианты неверны:
- A — Catch не выполняется после нормального завершения.
- B — Здесь RuntimeException не выбрасывается.
- C — Ограничение на checked catch здесь не применяется.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-021

**Correct answer: A — T**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 11.2.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.3)

### Explanation (English)
A catch for Exception (or its superclass Throwable) is permitted even when the try does not declare a checked exception. Here print succeeds and catch is skipped.

Why the other options are wrong:
- B — The specification makes this broad catch permissible.
- C — Normal completion does not execute catch.
- D — The try prints T and does not throw.

### Пояснение (Русский)
Catch Exception (или надтипа Throwable) разрешён даже без объявленного checked exception в try. Здесь print успешен и catch пропущен.

Почему остальные варианты неверны:
- B — Спецификация допускает такой широкий catch.
- C — Нормальное завершение не вызывает catch.
- D — Try печатает T и не выбрасывает исключение.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-022

**Correct answer: B — M**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20)

### Explanation (English)
IOException and RuntimeException are unrelated by subtyping, so the union catch is legal. The thrown IOException matches the first alternative; the shared handler prints M once.

Why the other options are wrong:
- A — Checked and unchecked unrelated alternatives may coexist.
- C — One matching handler runs once, not once per alternative.
- D — IOException is explicitly covered.

### Пояснение (Русский)
IOException и RuntimeException не являются подтипами друг друга, union catch допустим. IOException совпадает с первой альтернативой; общий обработчик печатает M один раз.

Почему остальные варианты неверны:
- A — Несвязанные checked и unchecked альтернативы могут сосуществовать.
- C — Один подходящий обработчик выполняется один раз, не для каждой альтернативы.
- D — IOException явно покрыто.

**Verification expectation:** "M"; normal completion.

---

## OCP25-J07-023

**Correct answer: A, C — IOException is a subtype of Exception.; The source fails compilation.**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20)

### Explanation (English)
A is true because IOException extends Exception; C follows because a union catch cannot contain related alternatives. B and D assume a runtime resolution that cannot occur. E is false: unrelated checked and unchecked types can share a catch.

### Пояснение (Русский)
A верно: IOException наследует Exception; C следует из запрета связанных альтернатив union catch. B и D предполагают runtime-разрешение, которого не будет. E неверно: несвязанные checked и unchecked типы могут иметь общий catch.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-024

**Correct answer: C — Compilation fails**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20)

### Explanation (English)
The alternatives themselves are legal, but the multi-catch parameter e is implicitly final. Assigning a new IOException to it is rejected even though that type belongs to the union.

Why the other options are wrong:
- A — This assumes the illegal assignment is allowed.
- B — The catch would match, but the program cannot compile.
- D — Type compatibility does not override finality.

### Пояснение (Русский)
Альтернативы допустимы, но параметр multi-catch e неявно final. Присваивание нового IOException запрещено, даже если тип входит в union.

Почему остальные варианты неверны:
- A — Предполагается допустимость запрещённого присваивания.
- B — Catch подошёл бы, но программа не компилируется.
- D — Совместимость типа не отменяет finality.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-025

**Correct answer: D — B**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20)

### Explanation (English)
A single-catch parameter is an ordinary local parameter unless explicitly final. It initially refers to the caught IOException, then is reassigned to a new IOException with message B. getMessage reads the new object.

Why the other options are wrong:
- A — Implicit finality applies to multi-catch, not ordinary single-catch.
- B — The original exception has no message, but e was reassigned.
- C — Constructing a replacement does not throw it.

### Пояснение (Русский)
Параметр одиночного catch — обычный локальный параметр, если явно не final. Сначала он ссылается на пойманное IOException, затем получает новый объект с сообщением B. getMessage читает новый объект.

Почему остальные варианты неверны:
- A — Неявный final действует для multi-catch, не обычного catch.
- B — Исходное исключение без сообщения, но e переназначен.
- C — Создание замены не выбрасывает её.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J07-026

**Correct answer: A — TF**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L2 · **Reference:** JLS 14.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.2)

### Explanation (English)
try prints T and completes normally. finally then prints F. Since finally also completes normally, the entire statement finishes normally with TF.

Why the other options are wrong:
- B — finally executes even on normal try completion.
- C — finally runs after try, not before.
- D — try-finally without catch is valid.

### Пояснение (Русский)
Try печатает T и нормально завершается. Затем finally печатает F. Поскольку finally тоже завершается нормально, весь оператор заканчивается с выводом TF.

Почему остальные варианты неверны:
- B — Finally выполняется и при нормальном завершении try.
- C — Finally выполняется после try, не до него.
- D — Try-finally без catch допустим.

**Verification expectation:** "TF"; normal completion.

---

## OCP25-J07-027

**Correct answer: B — F followed by IllegalStateException**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.2)

### Explanation (English)
The try throws IllegalStateException and has no catch. Before propagation exits the statement, finally prints F. Because finally completes normally, the original pending exception continues outward.

Why the other options are wrong:
- A — The pending exception does not skip finally.
- C — Normal finally does not swallow an earlier exception.
- D — try-finally is valid and the exception is unchecked.

### Пояснение (Русский)
Try выбрасывает IllegalStateException без catch. До выхода из оператора finally печатает F. Поскольку finally завершается нормально, исходное ожидающее исключение продолжает распространяться.

Почему остальные варианты неверны:
- A — Ожидающее исключение не пропускает finally.
- C — Нормальный finally не поглощает предыдущее исключение.
- D — Try-finally допустим, исключение unchecked.

**Verification expectation:** "F" then IllegalStateException.

---

## OCP25-J07-028

**Correct answer: B — CF**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.2)

### Explanation (English)
The try throws IllegalStateException, which matches RuntimeException. The handler prints C and completes normally. Finally prints F afterward, yielding CF and no uncaught exception.

Why the other options are wrong:
- A — The selected catch runs before finally.
- C — The exception is handled by the catch.
- D — Finally is not skipped after a successful catch.

### Пояснение (Русский)
Try выбрасывает IllegalStateException, подходящее catch RuntimeException. Обработчик печатает C и нормально завершается. Затем finally печатает F; результат CF без необработанного исключения.

Почему остальные варианты неверны:
- A — Подходящий catch выполняется перед finally.
- C — Исключение обработано catch.
- D — Finally не пропускается после успешного catch.

**Verification expectation:** "CF"; normal completion.

---

## OCP25-J07-029

**Correct answer: C, D — The method returns 2.; Abrupt completion of finally replaces the earlier return.**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.2)

### Explanation (English)
C and D are true: the try computes 1, then finally returns 2, replacing the pending return. A is false because a call returns one value; B ignores the override; E mistakes a discouraged construct for illegal syntax.

### Пояснение (Русский)
C и D верны: try вычисляет 1, затем finally возвращает 2, заменяя ожидающий return. A неверно: вызов возвращает одно значение; B игнорирует замену; E путает нежелательную конструкцию с запрещённой.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J07-030

**Correct answer: D — 1**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.17 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.17)

### Explanation (English)
return n evaluates the primitive value 1 before transferring control. finally changes local n to 2 and completes normally; it does not re-evaluate the saved return value. f returns 1.

Why the other options are wrong:
- A — This assumes the return expression is evaluated after finally.
- B — The method is invoked once and print receives one int.
- C — Assigning a local in finally is legal.

### Пояснение (Русский)
Return n вычисляет примитивное значение 1 до передачи управления. Finally меняет локальную n на 2 и нормально завершается; сохранённое значение return заново не вычисляется. f возвращает 1.

Почему остальные варианты неверны:
- A — Предполагается вычисление return после finally.
- B — Метод вызван один раз, print получает один int.
- C — Присваивание локальной переменной в finally допустимо.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J07-031

**Correct answer: A — AB**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.17 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.17)

### Explanation (English)
The return expression saves the reference to the StringBuilder containing A. Finally appends B to that same object; it does not replace the saved reference. print observes its current contents AB.

Why the other options are wrong:
- B — The saved reference is not a snapshot of mutable contents.
- C — append adds to A, it does not replace A.
- D — Mutating the object through a local reference is allowed.

### Пояснение (Русский)
Return сохраняет ссылку на StringBuilder с A. Finally дописывает B к тому же объекту, не заменяя сохранённую ссылку. Print наблюдает текущее содержимое AB.

Почему остальные варианты неверны:
- B — Сохранённая ссылка не является снимком изменяемого содержимого.
- C — Append добавляет к A, не заменяет A.
- D — Изменение объекта через локальную ссылку допустимо.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J07-032

**Correct answer: A — IllegalArgumentException**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.2)

### Explanation (English)
The pending IllegalStateException T is replaced when finally throws IllegalArgumentException F. Ordinary finally does not automatically attach T as a cause or suppressed exception. Only F propagates.

Why the other options are wrong:
- B — The abrupt finally replaces the pending throw.
- C — Suppression is not automatic in ordinary finally.
- D — An abruptly completing finally is legal.

### Пояснение (Русский)
Ожидающее IllegalStateException T заменяется, когда finally выбрасывает IllegalArgumentException F. Обычный finally не прикрепляет T автоматически как cause или suppressed. Распространяется только F.

Почему остальные варианты неверны:
- B — Аварийный finally заменяет ожидающий throw.
- C — В обычном finally suppression не автоматический.
- D — Аварийно завершающийся finally допустим.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J07-033

**Correct answer: B — 3**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.2)

### Explanation (English)
The try throws RuntimeException, but finally completes abruptly by returning 3. That return replaces the pending exception. The caller receives 3 and print executes; this legal pattern can hide failures in real code.

Why the other options are wrong:
- A — The later abrupt finally overrides the earlier throw.
- C — A return in finally is legal despite being poor practice.
- D — The caller prints the returned value.

### Пояснение (Русский)
Try выбрасывает RuntimeException, но finally аварийно завершается через return 3. Return заменяет ожидающее исключение. Вызывающий получает 3 и print выполняется; такой допустимый код способен скрывать сбои.

Почему остальные варианты неверны:
- A — Поздний аварийный finally переопределяет предыдущий throw.
- C — Return в finally допустим, хотя это плохая практика.
- D — Вызывающий печатает возвращённое значение.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J07-034

**Correct answer: C — 01**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L3 · **Reference:** JLS 14.16 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.16)

### Explanation (English)
For i=0, continue first transfers control through finally, which prints 0, then the loop update increments i. The same happens for i=1. At i=2 the condition is false. Output is 01.

Why the other options are wrong:
- A — continue does not bypass finally.
- B — The update runs after finally, not before printing.
- D — continue is inside the enclosing loop and is legal here.

### Пояснение (Русский)
При i=0 continue сначала проходит через finally, который печатает 0, затем update увеличивает i. То же для i=1. При i=2 условие ложно. Вывод 01.

Почему остальные варианты неверны:
- A — Continue не обходит finally.
- B — Update выполняется после finally, не перед печатью.
- D — Continue находится внутри цикла и допустим.

**Verification expectation:** "01"; normal completion.

---

## OCP25-J07-035

**Correct answer: D — Compilation fails**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L2 · **Reference:** JLS 6.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3)

### Explanation (English)
The local x is declared inside the try block. Its scope ends at that block's closing brace, so the catch cannot resolve x. Whether the catch actually runs is irrelevant to compilation.

Why the other options are wrong:
- A — The invalid reference is checked even on an unexecuted path.
- B — Try-local scope does not extend into catch.
- C — Local variables do not get a default value in catch.

### Пояснение (Русский)
Локальная x объявлена в блоке try. Её область видимости заканчивается на закрывающей скобке; catch не может разрешить x. Фактическое выполнение catch для компиляции неважно.

Почему остальные варианты неверны:
- A — Недопустимая ссылка проверяется даже на невыполняемом пути.
- B — Область try-local не продолжается в catch.
- C — Локальная переменная не получает значение по умолчанию в catch.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-036

**Correct answer: D — TA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L2 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
The initializer creates A without printing. The body prints T. On normal exit, close prints A and succeeds. The resource is closed before the statement completes: TA.

Why the other options are wrong:
- A — Closing is after the body, not before.
- B — Automatic closing is not skipped on normal completion.
- C — The declared R.close has no checked throws.

### Пояснение (Русский)
Инициализатор создаёт A без печати. Тело печатает T. При нормальном выходе close печатает A и завершается успешно. Ресурс закрывается до завершения оператора: TA.

Почему остальные варианты неверны:
- A — Закрытие после тела, не до него.
- B — Автоматическое закрытие не пропускается при нормальном завершении.
- C — Объявленный R.close не содержит checked throws.

**Verification expectation:** "TA"; normal completion.

---

## OCP25-J07-037

**Correct answer: A — TBA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
A is initialized before B. The body prints T. Close runs in reverse resource order: B then A. Neither close throws, so output is TBA.

Why the other options are wrong:
- B — Uses initialization order instead of close order.
- C — Places the body after closing.
- D — Closing B does not prevent A from closing.

### Пояснение (Русский)
A создаётся перед B. Тело печатает T. Close выполняется в обратном порядке ресурсов: B, затем A. Ни один close не падает, вывод TBA.

Почему остальные варианты неверны:
- B — Использует порядок создания вместо закрытия.
- C — Помещает тело после закрытия.
- D — Закрытие B не мешает закрытию A.

**Verification expectation:** "TBA"; normal completion.

---

## OCP25-J07-038

**Correct answer: B — TAA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
The body prints T and succeeds. close prints A and throws IllegalStateException with message A. With no earlier failure, that exception is primary. The outer catch prints its message A, giving TAA.

Why the other options are wrong:
- A — Omits the catch's message output.
- C — The catch covers the runtime exception.
- D — The implicit close still executes after the body.

### Пояснение (Русский)
Тело печатает T и успешно завершается. Close печатает A и выбрасывает IllegalStateException с сообщением A. Предыдущего сбоя нет, поэтому исключение основное. Внешний catch печатает сообщение A, получается TAA.

Почему остальные варианты неверны:
- A — Пропущен вывод сообщения в catch.
- C — Catch покрывает runtime exception.
- D — Неявный close всё равно выполняется после тела.

**Verification expectation:** "TAA"; normal completion.

---

## OCP25-J07-039

**Correct answer: B, D, E — The output is AT:A.; T is the primary exception.; A is suppressed on the primary exception.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
The body creates T as the primary failure. Close prints A and creates a distinct exception with message A, added to T's suppressed array. The catch reads T then A, so output is AT:A. B, D and E are correct. A is false because T survives; C is false because a later close failure is suppressed rather than replacing T.

### Пояснение (Русский)
Тело создаёт T как основной сбой. Close печатает A и создаёт отдельное исключение с сообщением A, добавленное в suppressed-массив T. Catch читает T, затем A; вывод AT:A. B, D и E верны. A неверно: T сохраняется; C неверно: поздний сбой close подавляется, не заменяя T.

**Verification expectation:** "AT:A"; normal completion.

---

## OCP25-J07-040

**Correct answer: B, C, E — The resources close B then A.; The primary exception is T.; The suppressed list is ordered B then A.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
A and B initialize left to right. The body throws T; B closes first and adds failure B to T, then A closes and adds A. Output BAT:BA. B, C and E describe the reverse close order, primary T and suppressed order B,A. A and D incorrectly use declaration order.

### Пояснение (Русский)
A и B создаются слева направо. Тело выбрасывает T; B закрывается первым и добавляет B к T, затем A закрывается и добавляет A. Вывод BAT:BA. B, C и E описывают обратный порядок закрытия, основной T и suppressed B,A. A и D ошибочно используют порядок объявления.

**Verification expectation:** "BAT:BA"; normal completion.

---

## OCP25-J07-041

**Correct answer: D — BAB:A**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
The empty body succeeds. B closes first, prints B and throws with message B. A still closes, prints A and throws with message A. B remains primary; A is suppressed. The catch prints B:A, giving BAB:A.

Why the other options are wrong:
- A — Uses forward closing order and reverses primary/suppressed roles.
- B — Incorrectly promotes the later close failure A to primary.
- C — A must still close and the outer catch handles the primary failure.

### Пояснение (Русский)
Пустое тело успешно. B закрывается первым, печатает B и выбрасывает исключение с сообщением B. A всё равно закрывается, печатает A и выбрасывает A. B остаётся основным, A подавлено. Catch печатает B:A, итог BAB:A.

Почему остальные варианты неверны:
- A — Использует прямой порядок закрытия и меняет роли primary/suppressed.
- B — Ошибочно делает поздний сбой A основным.
- C — A всё равно закрывается, внешний catch обрабатывает основной сбой.

**Verification expectation:** "BAB:A"; normal completion.

---

## OCP25-J07-042

**Correct answer: A — BAB:0**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
B prints B and fails on close; A then prints A and succeeds. The exception from B is primary and has zero suppressed exceptions because A did not fail. The handler prints B:0, yielding BAB:0.

Why the other options are wrong:
- B — A successful close does not create a suppressed exception.
- C — Skips closing A after B fails.
- D — Closes in declaration order instead of reverse order.

### Пояснение (Русский)
B печатает B и падает на close; затем A печатает A и успешно закрывается. Исключение B основное, suppressed нет, поскольку A не упало. Обработчик печатает B:0, итог BAB:0.

Почему остальные варианты неверны:
- B — Успешный close не создаёт suppressed exception.
- C — Пропускает закрытие A после сбоя B.
- D — Закрывает в порядке объявления, не обратном.

**Verification expectation:** "BAB:0"; normal completion.

---

## OCP25-J07-043

**Correct answer: B — T**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L2 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
The resource reference is null, but the resource variable may legally hold null. The body prints T. The automatic closing logic checks for null and skips the close invocation.

Why the other options are wrong:
- A — Implicit close is conditional on a nonnull resource.
- C — A null initializer is compatible with R.
- D — A null resource does not skip the try body.

### Пояснение (Русский)
Ссылка ресурса null, но переменная ресурса может законно содержать null. Тело печатает T. Автоматическое закрытие проверяет null и пропускает вызов close.

Почему остальные варианты неверны:
- A — Неявный close вызывается только для nonnull ресурса.
- C — Инициализатор null совместим с R.
- D — Null-ресурс не пропускает тело try.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-044

**Correct answer: B — TA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
The variable a is initialized once before try and never reassigned, so it is effectively final. It can be used as a resource reference. The body prints T, then the referenced object closes and prints A.

Why the other options are wrong:
- A — An effectively final variable is also permitted.
- C — Close follows the body.
- D — An existing resource reference is automatically closed too.

### Пояснение (Русский)
Переменная a инициализирована один раз до try и не переназначается, поэтому effectively final. Её можно использовать как ссылку ресурса. Тело печатает T, затем объект закрывается и печатает A.

Почему остальные варианты неверны:
- A — Effectively final также допустима.
- C — Close следует после тела.
- D — Ранее объявленная ссылка также автоматически закрывается.

**Verification expectation:** "TA"; normal completion.

---

## OCP25-J07-045

**Correct answer: C — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
a is assigned a new reference after its declaration. It is therefore neither final nor effectively final. Using it directly in the resource list is rejected before either resource can be closed.

Why the other options are wrong:
- A — Assumes reassignment is permitted for a reused resource variable.
- B — The resource list contains only one reference, not both objects.
- D — The resource-variable requirement is checked at compile time.

### Пояснение (Русский)
После объявления a получает новую ссылку. Поэтому она не final и не effectively final. Прямое использование в списке ресурсов отклоняется до любого закрытия.

Почему остальные варианты неверны:
- A — Предполагает допустимость переназначения reused resource variable.
- B — Список содержит одну ссылку, не оба объекта.
- D — Требование к переменной проверяется при компиляции.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-046

**Correct answer: D — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
A resource variable declared in the try header is implicitly final. The assignment inside the body is illegal; the fact that the replacement also implements AutoCloseable does not matter.

Why the other options are wrong:
- A — Assumes the illegal reassignment can execute.
- B — Assumes the automatic close uses the reassigned object.
- C — There is no legal program that creates and closes both resources as written.

### Пояснение (Русский)
Переменная ресурса, объявленная в заголовке try, неявно final. Присваивание в теле запрещено; реализация AutoCloseable у замены ничего не меняет.

Почему остальные варианты неверны:
- A — Предполагает выполнение запрещённого присваивания.
- B — Предполагает закрытие переназначенного объекта.
- C — В данном виде нет корректной программы, создающей и закрывающей оба ресурса.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-047

**Correct answer: A — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L2 · **Reference:** JLS 6.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3)

### Explanation (English)
The header declaration introduces a resource variable scoped to the remainder of the resource specification and the try block. After the statement, a is not visible, so the print reference is a compile-time error.

Why the other options are wrong:
- B — The later reference cannot resolve a.
- C — Compilation checks the invalid print even if its output is ignored.
- D — The variable is out of scope, not set to null on close.

### Пояснение (Русский)
Объявление в заголовке вводит переменную ресурса, видимую в оставшейся спецификации ресурсов и блоке try. После оператора a вне области видимости; ссылка в print вызывает ошибку компиляции.

Почему остальные варианты неверны:
- B — Поздняя ссылка не может разрешить a.
- C — Компиляция проверяет недопустимый print даже при игнорировании вывода.
- D — Переменная вне scope, а не обнулена при close.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-048

**Correct answer: A — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 6.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3)

### Explanation (English)
A resource declared in the header is visible in the try body, not in its associated catch or finally. The reference to a in catch is invalid even though close is nonthrowing in this example.

Why the other options are wrong:
- B — Would be the output if the invalid catch reference were removed.
- C — The catch cannot access a and need not run on successful close.
- D — Lexical scope is checked regardless of execution.

### Пояснение (Русский)
Ресурс из заголовка виден в теле try, не в связанных catch или finally. Ссылка на a в catch недопустима, даже если close в примере не выбрасывает исключение.

Почему остальные варианты неверны:
- B — Таков был бы вывод без недопустимой ссылки в catch.
- C — Catch не видит a и не запускается при успешном close.
- D — Лексический scope проверяется независимо от выполнения.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-049

**Correct answer: B — AF**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.2)

### Explanation (English)
Extended try-with-resources closes A before transferring to the explicit finally. A prints on close; the outer finally then prints F. The output is AF.

Why the other options are wrong:
- A — Reverses the implicit close and explicit finally.
- C — The explicit finally still runs.
- D — Automatic close is not replaced by the explicit finally.

### Пояснение (Русский)
Расширенный try-with-resources закрывает A до перехода в явный finally. При close печатается A, затем внешний finally печатает F. Вывод AF.

Почему остальные варианты неверны:
- A — Меняет местами неявный close и явный finally.
- C — Явный finally всё равно выполняется.
- D — Автоматический close не заменяется явным finally.

**Verification expectation:** "AF"; normal completion.

---

## OCP25-J07-050

**Correct answer: C — ACF**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.2)

### Explanation (English)
The empty body succeeds. A closes, prints A and throws. The outer catch matches that exception and prints C. Finally executes after the catch and prints F. Output ACF.

Why the other options are wrong:
- A — The close failure must occur before the handler executes.
- B — Finally executes after the selected catch, not before it.
- D — The outer catch covers the close failure.

### Пояснение (Русский)
Пустое тело успешно. A закрывается, печатает A и выбрасывает исключение. Внешний catch подходит и печатает C. После catch finally печатает F. Вывод ACF.

Почему остальные варианты неверны:
- A — Сбой close происходит до выполнения обработчика.
- B — Finally выполняется после выбранного catch, не до него.
- D — Внешний catch покрывает сбой close.

**Verification expectation:** "ACF"; normal completion.

---

## OCP25-J07-051

**Correct answer: D — AX**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
A initializes successfully. The initializer of B calls fail and throws X, so B is never established as a resource and the body is skipped. A closes, printing A. The handler prints X from the primary exception. Output AX.

Why the other options are wrong:
- A — Omits cleanup of already initialized A.
- B — The catch executes after cleanup, not before.
- C — B was never successfully initialized and is not closed.

### Пояснение (Русский)
A успешно создаётся. Инициализатор B вызывает fail и выбрасывает X; B не становится ресурсом, тело пропущено. A закрывается, печатая A. Обработчик печатает X из основного исключения. Вывод AX.

Почему остальные варианты неверны:
- A — Пропускает очистку уже созданного A.
- B — Catch выполняется после очистки, не перед ней.
- C — B не был успешно инициализирован и не закрывается.

**Verification expectation:** "AX"; normal completion.

---

## OCP25-J07-052

**Correct answer: B, D, E — A's close failure is suppressed.; The primary failure is X.; Previously initialized A is closed.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
A initializes, then fail throws X while initializing B. The body is never entered and B is not established. A closes, prints A and fails; X retains A as suppressed. Output AX:A. B, D and E are true. A assumes a failed initializer created a resource; C assumes execution continues into the body.

### Пояснение (Русский)
A создаётся, затем fail выбрасывает X при создании B. Тело не выполняется, B не установлен. A закрывается, печатает A и падает; X сохраняет A как suppressed. Вывод AX:A. B, D и E верны. A предполагает, что неуспешный инициализатор создал ресурс; C предполагает переход в тело.

**Verification expectation:** "AX:A"; normal completion.

---

## OCP25-J07-053

**Correct answer: A — X**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
The first initializer calls fail and throws X immediately. Neither A nor B is established as a resource, the body is skipped, and the handler prints X without any close output.

Why the other options are wrong:
- B — A never becomes an initialized resource.
- C — B's initializer is not evaluated after A's failure.
- D — Neither resource is successfully initialized.

### Пояснение (Русский)
Первый инициализатор вызывает fail и сразу выбрасывает X. Ни A, ни B не становятся ресурсами, тело пропущено, обработчик печатает X без вывода close.

Почему остальные варианты неверны:
- B — A не становится инициализированным ресурсом.
- C — Инициализатор B не вычисляется после сбоя A.
- D — Ни один ресурс не создан успешно.

**Verification expectation:** "X"; normal completion.

---

## OCP25-J07-054

**Correct answer: B — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 11.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.2)

### Explanation (English)
The declared resource type S has a close method declaring IOException. Exception analysis includes the implicit close invocation even with an empty try body and empty close body. main must handle or declare IOException.

Why the other options are wrong:
- A — Ignores the checked exception in the close signature.
- C — A throws declaration does not cause an actual throw, and the source fails first.
- D — Narrowing Exception to IOException still leaves a checked exception.

### Пояснение (Русский)
Объявленный тип ресурса S имеет close с throws IOException. Анализ исключений включает неявный вызов close даже при пустых телах try и close. main должен обработать или объявить IOException.

Почему остальные варианты неверны:
- A — Игнорирует checked exception в сигнатуре close.
- C — Throws не вызывает фактический throw; сначала исходник отклоняется.
- D — Сужение Exception до IOException всё равно оставляет checked exception.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-055

**Correct answer: C — I**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.2)

### Explanation (English)
The empty body succeeds, then S.close throws an IOException with message I. The surrounding catch covers the checked exception from the implicit close call and prints I.

Why the other options are wrong:
- A — The checked close exception is handled.
- B — The close method explicitly throws and catch prints its message.
- D — The handler covers the actual thrown type.

Try changing `try(S s=new S()){}` to `try(S s=new S()){System.out.print("T");}`. Predict the result first.

First the body prints T. Leaving the try closes s. Its close method throws IOException with message I, and the catch prints that message. Follow the body, close, and handler in that order.

### Пояснение (Русский)
Даже из пустого тела try нужно выйти и закрыть ресурс. Метод S.close() выбрасывает IOException с сообщением I. Обработчик catch(IOException e) перехватывает исключение и печатает сообщение, поэтому ответ C. Проверяемое исключение обработано, код компилируется (A). Вывод есть (B), и исключение не выходит за пределы обработчика (D).

Замени `try(S s=new S()){}` на `try(S s=new S()){System.out.print("T");}` и предскажи результат.

Сначала тело try печатает T. При выходе вызывается close(), который выбрасывает IOException с сообщением I. Это сообщение печатает catch. Получаются два символа подряд, TI.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-056

**Correct answer: B, E — The declared AutoCloseable.close may throw Exception.; The source fails compilation.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 11.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.2)

### Explanation (English)
Exception checking uses the declared resource type AutoCloseable, whose close signature declares Exception. B and E are correct: main neither catches nor declares that checked type. A incorrectly uses the implementation's narrowed signature; C predicts runtime execution despite compilation failure; D confuses the explicit declared type with runtime type inference. Declaring S s instead would remove the checked close obligation here.

Try changing `AutoCloseable s=new S()` to `var s=new S()`. Predict the result first.

var infers S from new S(). The signature S.close() declares no checked exception and the method body is empty. Compilation succeeds, the resource closes, and nothing is printed.

### Пояснение (Русский)
Посмотри на тип переменной s в заголовке try. Это AutoCloseable, а его метод close() объявляет throws Exception. Компилятор проверяет неявный вызов close() по этой сигнатуре. В main нет ни подходящего catch, ни throws, поэтому верны B и E. Пустое тело S.close() не снимает эту обязанность (A). Вариант C предсказывает ошибку при запуске, хотя компиляция уже прервётся. В D пропущен явно указанный тип переменной.

Замени `AutoCloseable s=new S()` на `var s=new S()` и предскажи результат.

По выражению new S() компилятор выводит для s тип S. В объявлении S.close() нет проверяемого исключения, а тело метода пустое. Код компилируется, ресурс закрывается, вывода нет.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-057

**Correct answer: D — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L2 · **Reference:** JLS 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
A resource declaration needs a type that is a subtype of AutoCloseable. String is not such a type, so the resource declaration fails even though the body does nothing.

Why the other options are wrong:
- A — An empty body does not relax the resource-type requirement.
- B — The compiler rejects the declared type; no automatic cast is inserted.
- C — Immutability is unrelated to AutoCloseable eligibility.

### Пояснение (Русский)
Объявлению ресурса нужен тип, наследующий AutoCloseable. String не такой тип, поэтому объявление отклоняется, хотя тело пустое.

Почему остальные варианты неверны:
- A — Пустое тело не ослабляет требование к типу ресурса.
- B — Компилятор отклоняет тип; автоматический cast не вставляется.
- C — Неизменяемость не связана с допустимостью AutoCloseable.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-058

**Correct answer: A — AA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
Both resource entries are legal references to the same effectively final variable. The translated closing logic treats each entry independently, so the same object receives two close calls and prints AA. AutoCloseable alone does not guarantee idempotence.

Why the other options are wrong:
- B — Assumes duplicate references are deduplicated automatically.
- C — An existing effectively final resource may appear twice.
- D — The shown R.close with fail=false has no such guard.

### Пояснение (Русский)
Обе записи ресурсов — допустимые ссылки на одну effectively final переменную. Логика закрытия обрабатывает каждую запись отдельно, поэтому один объект получает два вызова close и печатает AA. AutoCloseable сам по себе не гарантирует идемпотентность.

Почему остальные варианты неверны:
- B — Предполагает автоматическое устранение повторных ссылок.
- C — Существующий effectively final ресурс может быть указан дважды.
- D — Показанный R.close с fail=false не содержит такой проверки.

**Verification expectation:** "AA"; normal completion.

---

## OCP25-J07-059

**Correct answer: B — A0**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
B is null, so its close is skipped. A closes, prints A and fails. With no body failure, A is primary; there is no second close failure to suppress. The catch prints 0, yielding A0.

Why the other options are wrong:
- A — Null resources are skipped rather than producing suppressed NPEs.
- C — No close invocation occurs on B.
- D — The catch cannot run before the close failure occurs.

### Пояснение (Русский)
B равен null, его close пропускается. A закрывается, печатает A и падает. Сбоя тела нет, A основное; второго сбоя для suppression нет. Catch печатает 0, итог A0.

Почему остальные варианты неверны:
- A — Null-ресурсы пропускаются, а не создают suppressed NPE.
- C — Вызова close для B нет.
- D — Catch не может выполняться до сбоя close.

**Verification expectation:** "A0"; normal completion.

---

## OCP25-J07-060

**Correct answer: B — A1**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L3 · **Reference:** JLS 14.20.3.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.1)

### Explanation (English)
f computes the pending return value 1, but the resource must close before control returns to the caller. A prints on close and succeeds; then the caller's print receives 1. Output A1.

Why the other options are wrong:
- A — The caller cannot print the return value before f completes cleanup.
- C — Returning from the body does not bypass closing.
- D — Successful close preserves the pending return.

### Пояснение (Русский)
f вычисляет ожидающее значение return 1, но ресурс закрывается до возврата управления вызывающему. A печатается при успешном close; затем print вызывающего получает 1. Вывод A1.

Почему остальные варианты неверны:
- A — Вызывающий не может печатать return до завершения очистки f.
- C — Return из тела не обходит закрытие.
- D — Успешный close сохраняет ожидающий return.

**Verification expectation:** "A1"; normal completion.

---

## OCP25-J07-061

**Correct answer: C — A2**

**Topic:** Combined traps · **Difficulty:** L4 · **Reference:** JLS 14.20.3.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.2)

### Explanation (English)
The body prepares return 1. A closes, prints A and throws IllegalStateException, replacing the pending return. The outer RuntimeException catch handles it and returns 2. The caller prints 2: A2.

Why the other options are wrong:
- A — A close failure cancels the pending normal return.
- B — The caller receives 2 only after cleanup and catch.
- D — The surrounding catch handles that exception.

### Пояснение (Русский)
Тело готовит return 1. A закрывается, печатает A и выбрасывает IllegalStateException, заменяя ожидающий return. Внешний catch RuntimeException обрабатывает сбой и возвращает 2. Вызывающий печатает 2: A2.

Почему остальные варианты неверны:
- A — Сбой close отменяет ожидающий нормальный return.
- B — Вызывающий получает 2 только после очистки и catch.
- D — Окружающий catch обрабатывает это исключение.

**Verification expectation:** "A2"; normal completion.

---

## OCP25-J07-062

**Correct answer: D — true**

**Topic:** Combined traps · **Difficulty:** L3 · **Reference:** Java SE 25 Throwable API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html)

### Explanation (English)
The Exception constructor used here leaves the cause unset. addSuppressed records a separate IOException in the suppressed array, not in the cause chain. getCause still returns null.

Why the other options are wrong:
- A — Confuses a suppressed exception with the cause.
- B — Comparing the returned null with null is safe.
- C — addSuppressed accepts Throwable, including IOException.

### Пояснение (Русский)
Использованный конструктор Exception оставляет cause неустановленным. AddSuppressed записывает отдельное IOException в массив suppressed, не в цепочку cause. GetCause по-прежнему возвращает null.

Почему остальные варианты неверны:
- A — Путает suppressed exception с cause.
- B — Сравнение возвращённого null с null безопасно.
- C — AddSuppressed принимает Throwable, включая IOException.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J07-063

**Correct answer: A — IllegalArgumentException**

**Topic:** Combined traps · **Difficulty:** L3 · **Reference:** Java SE 25 Throwable API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html)

### Explanation (English)
addSuppressed rejects self-suppression. The supplied argument is the very same object e, so it throws IllegalArgumentException before adding any entry.

Why the other options are wrong:
- B — Self-suppression is explicitly rejected.
- C — The supplied argument is not null.
- D — The contract identifies invalid self-suppression as IllegalArgumentException.

### Пояснение (Русский)
AddSuppressed запрещает самоподавление. Переданный аргумент — тот же объект e, поэтому возникает IllegalArgumentException до добавления записи.

Почему остальные варианты неверны:
- B — Самоподавление явно запрещено.
- C — Переданный аргумент не null.
- D — Контракт определяет самоподавление как IllegalArgumentException.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J07-064

**Correct answer: A — NullPointerException**

**Topic:** Combined traps · **Difficulty:** L3 · **Reference:** Java SE 25 Throwable API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html)

### Explanation (English)
addSuppressed requires a nonnull argument. Passing null triggers NullPointerException; no suppressed entry is created.

Why the other options are wrong:
- B — Null is not silently ignored.
- C — That exception is specified for self-suppression, not null.
- D — null is assignment-compatible with Throwable.

### Пояснение (Русский)
AddSuppressed требует ненулевой аргумент. Передача null вызывает NullPointerException; запись suppressed не создаётся.

Почему остальные варианты неверны:
- B — Null не игнорируется молча.
- C — Это исключение предусмотрено для самоподавления, не null.
- D — Null совместим с Throwable по присваиванию.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J07-065

**Correct answer: B — 0:I**

**Topic:** Combined traps · **Difficulty:** L3 · **Reference:** Java SE 25 Throwable API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html)

### Explanation (English)
The constructor sets IOException I as the cause. It does not add that cause to the suppressed array. Thus the array length is 0 and getCause().getMessage() returns I: output 0:I.

Why the other options are wrong:
- A — Assumes cause is also automatically suppressed.
- C — The constructor receives an actual cause with message I.
- D — The cause is explicitly initialized, not null.

### Пояснение (Русский)
Конструктор устанавливает IOException I как cause. Он не добавляет cause в массив suppressed. Поэтому длина массива 0, getCause().getMessage() возвращает I: вывод 0:I.

Почему остальные варианты неверны:
- A — Предполагает, что cause автоматически становится suppressed.
- C — Конструктор получает фактический cause с сообщением I.
- D — Cause явно инициализирован, не null.

**Verification expectation:** "0:I"; normal completion.

---

## OCP25-J07-066

**Correct answer: C — 0**

**Topic:** Combined traps · **Difficulty:** L4 · **Reference:** Java SE 25 Throwable API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html)

### Explanation (English)
The four-argument superclass constructor receives enableSuppression=false and writableStackTrace=true. A valid nonnull distinct IOException passed to addSuppressed is ignored; getSuppressed returns an empty array. Output 0.

Why the other options are wrong:
- A — Ignores the enableSuppression=false argument.
- B — Disabled suppression makes valid additions no-ops.
- D — getSuppressed returns an empty array, not null.

### Пояснение (Русский)
Четырёхаргументный конструктор надтипа получает enableSuppression=false и writableStackTrace=true. Допустимое ненулевое отдельное IOException в addSuppressed игнорируется; getSuppressed возвращает пустой массив. Вывод 0.

Почему остальные варианты неверны:
- A — Игнорирует аргумент enableSuppression=false.
- B — Отключённое suppression превращает допустимые добавления в no-op.
- D — GetSuppressed возвращает пустой массив, не null.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J07-067

**Correct answer: B, E — Precise rethrow permits the IOException declaration here.; The source compiles.**

**Topic:** Combined traps · **Difficulty:** L4 · **Reference:** JLS 11.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.2)

### Explanation (English)
The catch parameter e is effectively final, and the only checked exception that the try can throw is IOException. Precise rethrow therefore permits f to declare IOException rather than Exception. B and E are true; the outer catch prints I. A incorrectly demands explicit final; C and D ignore precise rethrow. Reassigning e would invalidate this narrower declaration.

### Пояснение (Русский)
Параметр catch e effectively final; единственное checked exception, возможное из try, — IOException. Precise rethrow разрешает f объявить IOException вместо Exception. B и E верны; внешний catch печатает I. A ошибочно требует явный final; C и D игнорируют precise rethrow. Переназначение e сделало бы узкое объявление недопустимым.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-068

**Correct answer: D — Compilation fails**

**Topic:** Combined traps · **Difficulty:** L4 · **Reference:** JLS 11.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.2.2)

### Explanation (English)
The catch parameter e is reassigned, so it is no longer effectively final. Precise rethrow is unavailable; throw e is checked as Exception. The method declares only IOException, which does not cover general Exception, so f is rejected.

Why the other options are wrong:
- A — The invalid throws declaration is detected before runtime.
- B — The caller's IOException catch cannot repair f's declaration.
- C — Reassignment defeats precise rethrow analysis.

### Пояснение (Русский)
Параметр catch e переназначается, поэтому перестаёт быть effectively final. Precise rethrow недоступен; throw e проверяется как Exception. Метод объявляет только IOException, не покрывающее общий Exception; f отклоняется.

Почему остальные варианты неверны:
- A — Недопустимый throws обнаруживается до выполнения.
- B — Catch IOException вызывающего не исправляет объявление f.
- C — Переназначение отключает анализ precise rethrow.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-069

**Correct answer: A — T**

**Topic:** Combined traps · **Difficulty:** L2 · **Reference:** JLS 11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html#jls-11.3)

### Explanation (English)
AssertionError belongs to the Error branch of Throwable, not Exception. The first handler does not match; the second catches Throwable and prints T. No exception escapes.

Why the other options are wrong:
- B — Exception does not cover Error.
- C — Only one matching catch executes.
- D — The Throwable catch covers Error as well.

### Пояснение (Русский)
AssertionError относится к ветви Error класса Throwable, не Exception. Первый обработчик не подходит; второй перехватывает Throwable и печатает T. Исключение наружу не выходит.

Почему остальные варианты неверны:
- B — Exception не покрывает Error.
- C — Выполняется только один подходящий catch.
- D — Catch Throwable покрывает и Error.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-070

**Correct answer: B — AF:0**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 14.20.3.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3.2)

### Explanation (English)
The body throws T. The implicit close prints A and throws A; that close failure is suppressed on T. Before T can escape f, the explicit finally throws a different IllegalArgumentException F. Ordinary finally replaces T without transferring T's suppressed array to F. The outer catch prints F:0 after the earlier A: AF:0.

Why the other options are wrong:
- A — Assumes the original body exception survives the abrupt explicit finally.
- C — Incorrectly transfers suppressed A from T to F.
- D — Omits the close output A before explicit finally.

### Пояснение (Русский)
Тело выбрасывает T. Неявный close печатает A и выбрасывает A; сбой close подавляется на T. До выхода T из f явный finally выбрасывает другое IllegalArgumentException F. Обычный finally заменяет T, не перенося suppressed-массив T в F. Внешний catch печатает F:0 после A: AF:0.

Почему остальные варианты неверны:
- A — Предполагает сохранение исходного исключения после аварийного явного finally.
- C — Ошибочно переносит suppressed A с T на F.
- D — Пропускает вывод close A перед явным finally.

**Verification expectation:** "AF:0"; normal completion.
