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

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The body executes before automatic closing of the resource.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Тело выполняется до автоматического закрытия ресурса.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TA"; normal completion.

---

## OCP25-J07-037

**Correct answer: A — TBA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Resources close in reverse declaration order.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Ресурсы закрываются в обратном порядке объявления.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TBA"; normal completion.

---

## OCP25-J07-038

**Correct answer: B — TAA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The body succeeds; close prints A and its exception becomes the primary caught exception.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Тело успешно; close печатает A, его исключение становится основным.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TAA"; normal completion.

---

## OCP25-J07-039

**Correct answer: B, D, E — The output is AT:A.; T is the primary exception.; A is suppressed on the primary exception.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The body throws T. Closing prints A and throws a separate exception A. T remains primary, A is attached as suppressed, not as cause.

### Пояснение (Русский)
Тело выбрасывает T. Close печатает A и выбрасывает отдельное A. T остаётся основным, A прикрепляется как suppressed, не cause.

**Verification expectation:** "AT:A"; normal completion.

---

## OCP25-J07-040

**Correct answer: B, C, E — The resources close B then A.; The primary exception is T.; The suppressed list is ordered B then A.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Resources initialize left to right and close right to left. The body failure T is primary. B then A are suppressed in that order, so the output is BAT:BA.

### Пояснение (Русский)
Ресурсы создаются слева направо и закрываются справа налево. Сбой тела T основной. B, затем A добавляются в suppressed именно в этом порядке; вывод BAT:BA.

**Verification expectation:** "BAT:BA"; normal completion.

---

## OCP25-J07-041

**Correct answer: D — BAB:A**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
With no body failure, B is primary and A is suppressed.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Без сбоя тела B основное, A подавленное.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "BAB:A"; normal completion.

---

## OCP25-J07-042

**Correct answer: A — BAB:0**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
B fails first; A closes normally, adding no suppressed exception.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
B падает первым; A закрывается нормально, suppressed нет.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "BAB:0"; normal completion.

---

## OCP25-J07-043

**Correct answer: B — T**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A null resource is skipped on closing; the body still executes.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Null-ресурс пропускается при закрытии; тело выполняется.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-044

**Correct answer: B — TA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
An already declared effectively final resource may be used directly.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Ранее объявленный effectively final ресурс можно использовать напрямую.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TA"; normal completion.

---

## OCP25-J07-045

**Correct answer: C — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A reused resource variable must be final or effectively final; reassignment breaks the rule.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Повторно используемая переменная ресурса должна быть final/effectively final; переприсваивание нарушает правило.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-046

**Correct answer: D — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A resource declared in the resource specification is implicitly final.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Ресурс, объявленный в спецификации ресурсов, неявно final.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-047

**Correct answer: A — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The declared resource is scoped to the resource specification and try block, not afterward.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Объявленный ресурс видим в спецификации и try, не после него.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-048

**Correct answer: A — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The resource declaration is not visible in catch.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Объявленный ресурс не видим в catch.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-049

**Correct answer: B — AF**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Implicit close runs before the explicit finally.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Неявный close выполняется до явного finally.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AF"; normal completion.

---

## OCP25-J07-050

**Correct answer: C — ACF**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Close occurs first, then catch handles it, then finally runs.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Сначала close, затем catch, затем finally.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "ACF"; normal completion.

---

## OCP25-J07-051

**Correct answer: D — AX**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
If later initialization fails, previously initialized resources still close; the failed resource does not.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Если поздняя инициализация падает, ранее созданные ресурсы закрываются; несозданный ресурс нет.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AX"; normal completion.

---

## OCP25-J07-052

**Correct answer: B, D, E — A's close failure is suppressed.; The primary failure is X.; Previously initialized A is closed.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The second initializer throws X, so B never becomes an established resource and the body is skipped. A closes and its failure is suppressed on X; output AX:A.

### Пояснение (Русский)
Второй инициализатор выбрасывает X, B не создан, тело пропущено. A закрывается, его сбой подавлен на X; вывод AX:A.

**Verification expectation:** "AX:A"; normal completion.

---

## OCP25-J07-053

**Correct answer: A — X**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
First initialization fails, so B is never initialized and no close occurs.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Первая инициализация падает, B не создаётся, close отсутствует.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "X"; normal completion.

---

## OCP25-J07-054

**Correct answer: B — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The statically declared close method throws checked IOException; it must be caught or declared.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Статически объявленный close выбрасывает checked IOException; требуется catch или throws.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-055

**Correct answer: C — I**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A checked close exception is caught by the surrounding handler.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Проверяемое исключение close перехватывается окружающим catch.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-056

**Correct answer: B, E — The declared AutoCloseable.close may throw Exception.; The source fails compilation.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
AutoCloseable.close declares Exception. The method neither catches nor declares it, even though S.close has no throws. Checked exception analysis uses the declared resource type.

### Пояснение (Русский)
AutoCloseable.close объявляет Exception. Метод не ловит и не объявляет его, хотя S.close без throws. Анализ checked exception использует объявленный тип ресурса.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-057

**Correct answer: D — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The resource type must implement AutoCloseable; String does not.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Тип ресурса должен реализовывать AutoCloseable; String не реализует.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-058

**Correct answer: A — AA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Both resource entries designate the same object and each is closed; AutoCloseable does not require idempotent close.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Обе записи ресурса обозначают один объект; обе закрываются. AutoCloseable не требует идемпотентности.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AA"; normal completion.

---

## OCP25-J07-059

**Correct answer: B — A0**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Null B is skipped; A is the only failure, with no suppressed exceptions.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Null B пропускается; A единственный сбой без suppressed.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "A0"; normal completion.

---

## OCP25-J07-060

**Correct answer: B — A1**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Resource closing precedes transfer of the saved return value.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Закрытие ресурса предшествует передаче сохранённого результата return.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "A1"; normal completion.

---

## OCP25-J07-061

**Correct answer: C — A2**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Close failure interrupts the pending return; catch returns 2 instead.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Сбой close прерывает ожидающий return; catch возвращает 2.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "A2"; normal completion.

---

## OCP25-J07-062

**Correct answer: D — true**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Suppressed exceptions and cause are independent; adding suppressed does not set cause.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Suppressed и cause независимы; добавление suppressed не устанавливает cause.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J07-063

**Correct answer: A — IllegalArgumentException**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Self-suppression is prohibited by Throwable.addSuppressed.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Самоподавление запрещено Throwable.addSuppressed.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J07-064

**Correct answer: A — NullPointerException**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
A suppressed exception must be non-null.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Подавленное исключение должно быть ненулевым.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J07-065

**Correct answer: B — 0:I**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
A cause is not an automatically suppressed exception.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Cause не является автоматически suppressed-исключением.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "0:I"; normal completion.

---

## OCP25-J07-066

**Correct answer: C — 0**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Suppression disabled in the Throwable constructor makes valid addSuppressed calls no-ops.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Отключённое suppression в конструкторе Throwable превращает допустимые addSuppressed в no-op.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J07-067

**Correct answer: B, E — Precise rethrow permits the IOException declaration here.; The source compiles.**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
The catch parameter is effectively final and try can throw IOException. Precise rethrow narrows checked exception analysis to this type; explicit final is unnecessary.

### Пояснение (Русский)
Параметр catch effectively final, try может выбросить IOException. Precise rethrow сужает анализ checked exceptions до этого типа; явный final не нужен.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-068

**Correct answer: D — Compilation fails**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Reassigning the catch parameter prevents precise rethrow; thrown static type Exception exceeds declared IOException.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Переприсваивание catch-параметра исключает precise rethrow; статический Exception шире объявленного IOException.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-069

**Correct answer: A — T**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Error is not an Exception; Throwable catches both branches.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Error не Exception; Throwable перехватывает обе ветви.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-070

**Correct answer: B — AF:0**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
TWR first suppresses A on T, then explicit finally replaces T with F. F has no suppressed exceptions.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
TWR сначала подавляет A на T, затем явный finally заменяет T на F. У F нет suppressed.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AF:0"; normal completion.
