# J01 — Advanced answers and bilingual explanations

Source anchors: [JLS 25](https://docs.oracle.com/javase/specs/jls/se25/html/), [Conversions](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html), [Expressions](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html), [Java 25 API](https://docs.oracle.com/en/java/javase/25/docs/api/). Status: AUTHORED, JDK 25 execution and independent review pending.

## OCP25-J01-031

**Correct answer: D — A NullPointerException is thrown**

**Difficulty:** L4 · **Trap:** Hidden unboxing / numeric conditional · **Rule:** JLS 15.25.2, 5.1.8

**Reference:** JLS 15.25.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.25.2)

### Explanation (English)
The conditional is numeric: Integer and int produce an int expression. The selected branch is n; converting it to int unboxes null before assignment to Number. A assumes a reference conditional; B chooses the wrong branch; C ignores valid boxing/widening after evaluation; E confuses unboxing with a cast. Changing 0 to (Integer) 0 gives both branches type Integer, so the selected null can be assigned as a reference.

Changing the assignment target to Object does not change the numeric conditional's int type; the null branch still unboxes.

### Пояснение (Русский)
Условное выражение числовое: Integer и int дают тип int. Выбирается n, затем null распаковывается до присваивания Number. A ошибочно считает выражение ссылочным; B выбирает другую ветвь; C игнорирует допустимую упаковку и расширение после вычисления; E путает распаковку с приведением. Если заменить 0 на (Integer) 0, обе ветви имеют тип Integer и null можно присвоить как ссылку.

Замена target на Object не меняет int-тип числового conditional; null-ветка всё равно распаковывается.

---

## OCP25-J01-032

**Correct answer: B — 11:20:2**

**Difficulty:** L4 · **Trap:** Compound assignment / evaluation order · **Rule:** JLS 15.26.2, 15.14.2

**Reference:** JLS 15.26.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.26.2)

### Explanation (English)
The left array index is evaluated once: 0, then i becomes 1. The old component value 10 is saved. The right i++ yields 1, then i becomes 2. Store 11 at index 0. A changes the wrong element; C uses the updated RHS value; D omits addition; E assumes the index is evaluated again. A compound assignment is not a literal textual substitution.

For an array compound assignment the original reference, index and component value are fixed before the RHS. Track i at each occurrence, not only its final value.

### Пояснение (Русский)
Индекс массива слева вычисляется один раз: 0, затем i становится 1. Сохраняется старое значение элемента 10. Правый i++ возвращает 1, затем i становится 2. По индексу 0 записывается 11. A меняет другой элемент; C использует обновлённое значение справа; D пропускает сложение; E предполагает повторное вычисление индекса. Составное присваивание нельзя буквально заменять текстовой подстановкой.

Для array compound assignment исходные ссылка, индекс и значение элемента фиксируются до RHS. Отслеживайте i при каждом употреблении, не только итог.

---

## OCP25-J01-033

**Correct answer: B — 8:9**

**Difficulty:** L4 · **Trap:** Evaluation order / assignment / increment · **Rule:** JLS 15.7, 15.14.2, 15.15.1, 15.26

**Reference:** JLS 15.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.7)

### Explanation (English)
In the assignment, the left summand is 3 and i becomes 4. The right summand is 5. The assignment overwrites i with 8. In the print expression postfix increment returns 8 while i becomes 9, so the final text is 8:9. A/C miscompute the operands; D ignores the final increment; E is false because Java defines these side effects. In production avoid such expressions.

The two increments in the assignment do not determine the final value alone: the assignment overwrites i with their sum before the next print.

### Пояснение (Русский)
При присваивании левое слагаемое равно 3, i становится 4. Правое равно 5. Присваивание перезаписывает i значением 8. В выводе постфиксный инкремент возвращает 8, а i становится 9, поэтому получается 8:9. A/C неверно вычисляют слагаемые; D пропускает последний инкремент; E неверен: Java определяет такие побочные эффекты. В промышленном коде избегайте подобных выражений.

Два инкремента внутри присваивания сами не определяют итог: запись перезаписывает i их суммой до следующего print.

---

## OCP25-J01-034

**Correct answer: A, D — x == y; Double.isNaN(z)**

**Difficulty:** L4 · **Trap:** Floating point / equality / signed zero · **Rule:** JLS 15.17.2, 15.21.1; Double.equals API

**Reference:** JLS 15.21.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.21.1)

### Explanation (English)
Primitive equality treats positive and negative zero as equal. Floating zero divided by zero is NaN; isNaN detects it. B is false because Double.equals distinguishes signed zero. C and E are false because primitive equality involving NaN is always false. Do not transfer primitive comparison rules to wrapper equals.

Double.valueOf(z).equals(Double.NaN) is true, unlike z==Double.NaN. Primitive equality and wrapper equality deliberately differ for NaN and signed zero.

### Пояснение (Русский)
Примитивное сравнение считает положительный и отрицательный нули равными. Вещественное деление нуля на ноль даёт NaN; isNaN обнаруживает его. B неверен: Double.equals различает знак нуля. C и E неверны: примитивное сравнение с NaN через == всегда false. Не переносите правила сравнения примитивов на equals обёрток.

Double.valueOf(z).equals(Double.NaN) true, в отличие от z==Double.NaN. Primitive equality и wrapper equality различаются для NaN и signed zero.

---

## OCP25-J01-035

**Correct answer: A, D — c == d; c == e.intern()**

**Difficulty:** L4 · **Trap:** Constant expression / String interning · **Rule:** JLS 4.12.4, 15.18.1, 15.29; String.intern API

**Reference:** JLS 15.29 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.29)

### Explanation (English)
a is a constant variable; a + "b" is a constant expression and interned, so A is true. e.intern returns the canonical string, making D true. B/C/E compare runtime concatenation results with the interned literal. b is not a constant variable, even though it is effectively final. The runtime concatenation result is a new String.

Changing b to final String b="a" makes its concatenation a constant expression; B, C and E would then also become true.

### Пояснение (Русский)
a является константной переменной; a + "b" — константное выражение, оно интернируется, поэтому A истинно. e.intern возвращает каноническую строку, D истинно. B/C/E сравнивают результаты конкатенации во время выполнения с интернированным литералом. b не константная переменная, даже если effectively final. Результат runtime-конкатенации — новый String.

Замена b на final String b="a" делает конкатенацию константной; B, C и E тоже стали бы true.

---

## OCP25-J01-036

**Correct answer: A — LIV**

**Difficulty:** L4 · **Trap:** Overload resolution / widening vs boxing · **Rule:** JLS 15.12.2.2–15.12.2.4

**Reference:** JLS 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
For f(1), primitive widening to long is available in the strict invocation phase; boxing and variable arity are later phases. For Integer argument, identity conversion selects Integer before unboxing can apply. Only varargs accepts zero arguments. B prioritizes boxing; C prioritizes varargs; D prioritizes unboxing; E ignores the phased resolution. Here varargs is an int[] in fixed arity phases.

An explicit int[] argument selects the varargs declaration in fixed-arity mode, not phase 3. The declaration is not limited to variable-arity calls.

### Пояснение (Русский)
Для f(1) расширение примитива до long доступно на фазе строгого вызова; boxing и переменное число аргументов относятся к последующим фазам. Для Integer точное совпадение выбирает Integer до рассмотрения распаковки. Только varargs принимает ноль аргументов. B ошибочно ставит boxing первым; C — varargs; D — unboxing; E игнорирует фазовый выбор. На фазах фиксированной арности varargs рассматривается как int[].

Явный int[] выбирает varargs-объявление в fixed-arity mode, не фазу 3. Объявление не ограничено variable-arity calls.

---

## OCP25-J01-037

**Correct answer: D — f(1);**

**Difficulty:** L3 · **Trap:** Assignment vs invocation conversion / EXCEPT · **Rule:** JLS 5.2, 5.3, 5.1.3

**Reference:** JLS 5.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.3)

### Explanation (English)
D fails because invocation contexts do not allow implicit narrowing of an int literal to byte. A/C use legal narrowing in assignment, followed by exact invocation. B explicitly narrows. E explicitly narrows 128 to -128; it compiles. EXCEPT asks for the only failing replacement, not for a valid one.

The question asks for the exception to the rule, so the answer is the only invalid replacement. The cast in E changes the value, not the legality of invocation.

### Пояснение (Русский)
D не компилируется: в контексте вызова нет неявного сужения литерала int до byte. A/C используют допустимое сужение при присваивании, затем точный вызов. B явно сужает тип. E явно преобразует 128 в -128 и компилируется. EXCEPT требует выбрать единственный некомпилируемый вариант, а не корректный.

Вопрос EXCEPT требует единственную недопустимую замену. Cast в E меняет значение, не допустимость вызова.

---

## OCP25-J01-038

**Correct answer: C — SNN**

**Difficulty:** L5 · **Trap:** Compound assignment / abrupt completion · **Rule:** JLS 15.26.1, 15.26.2

**Reference:** JLS 15.26.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.26.1)

### Explanation (English)
Simple array assignment evaluates the RHS before checking the array reference for null, so side prints S, then the catch prints N. Compound array assignment must access/save the old element before evaluating the RHS; null check fails immediately and catch prints N. A skips the first RHS; B evaluates both RHS expressions; D reverses the first ordering; E is false. This is a specification-defined distinction.

A positive array with an invalid index has the analogous contrast: simple assignment evaluates RHS before the bounds failure; compound assignment checks before RHS.

### Пояснение (Русский)
При простом присваивании элементу массива правая часть вычисляется до проверки ссылки массива на null: side печатает S, затем catch печатает N. При составном присваивании требуется прочитать и сохранить старый элемент до вычисления правой части; проверка null сразу завершается исключением, catch печатает N. A пропускает первый RHS; B вычисляет оба; D меняет первый порядок; E неверен. Различие определено спецификацией.

У ненулевого массива с недопустимым индексом аналогичный контраст: simple assignment вычисляет RHS до bounds failure; compound проверяет до RHS.

---

## OCP25-J01-039

**Correct answer: A — Xb:Xb:abc**

**Difficulty:** L3 · **Trap:** StringBuilder aliasing / snapshots · **Rule:** StringBuilder.append, setCharAt, deleteCharAt, toString APIs; JLS 15.18.1

**Reference:** Java SE 25 StringBuilder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### Explanation (English)
append returns the same builder, so a and b alias. snapshot is an immutable String with contents abc at conversion time. Both mutations affect the shared builder, leaving Xb. B/D treat a and b as distinct; C assumes the String snapshot changes; E is false. Draw references and object states separately.

Assigning b=new StringBuilder(a) would instead create an independent builder. Here the fluent append return does not allocate a second builder.

### Пояснение (Русский)
append возвращает тот же builder, поэтому a и b ссылаются на один объект. snapshot — неизменяемая строка abc на момент преобразования. Обе мутации затрагивают общий builder, остаётся Xb. B/D считают a и b разными объектами; C предполагает изменение снимка String; E неверен. Отдельно отслеживайте ссылки и состояние объектов.

Присваивание b=new StringBuilder(a) создало бы независимый builder. Здесь fluent append не выделяет второй builder.

---

## OCP25-J01-040

**Correct answer: B — BI**

**Difficulty:** L4 · **Trap:** Numeric conditional / overload / type inference · **Rule:** JLS 15.25.2, 14.4.1, 15.12

**Reference:** JLS 15.25.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.25.2)

### Explanation (English)
x has type byte: the int constant 2 is representable in byte. y has type int: n is not a constant variable and binary numeric promotion applies. Both chosen values happen to be 1; overload selection still uses the static expression types. A treats n as constant; C reverses the types; D ignores the constant-expression rule; E is false. Making n final changes y to byte.

The overload results are a probe of inferred expression types, not of which branch ran. Both values are 1; only x has static byte type.

### Пояснение (Русский)
x имеет тип byte: константа int 2 представима в byte. y имеет тип int: n не константная переменная, применяется числовое продвижение. Оба фактических значения равны 1, но перегрузка выбирается по статическим типам. A считает n константой; C меняет типы местами; D игнорирует правило константного выражения; E неверен. Если объявить n final, y станет byte.

Результаты overload проверяют выведенные типы выражений, не выбранную ветку. Оба значения 1; только x имеет static byte.

---

## OCP25-J01-041

**Correct answer: C — false:false, followed by NullPointerException**

**Difficulty:** L4 · **Trap:** Unboxing / short circuit / reference equality · **Rule:** JLS 15.21.1, 15.21.3, 15.23, 5.1.8

**Reference:** JLS 15.21.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.21.1)

### Explanation (English)
First == compares two references: null and non-null, false. Second expression short-circuits after x != null is false, printing :false. Third comparison mixes Integer and int, requiring unboxing null; the print argument fails before that print call, including its colon. A/B ignore unboxing; D incorrectly unboxes the first comparison; E is false. Identify operand types for every equality operation.

Replacing the third comparison with x==Integer.valueOf(0) compares references without unboxing, so the third print would complete with :false.

### Пояснение (Русский)
Первое == сравнивает две ссылки: null и ненулевую, false. Второе выражение сокращённо завершается после false в x != null, печатает :false. Третье сравнение Integer с int требует распаковки null; аргумент print не вычисляется полностью, поэтому даже двоеточие третьего вызова не печатается. A/B игнорируют распаковку; D ошибочно распаковывает первое сравнение; E неверен. Определяйте типы операндов каждого сравнения.

Замена третьего сравнения на x==Integer.valueOf(0) сравнивает ссылки без unboxing, третий print завершился бы с :false.

---

## OCP25-J01-042

**Correct answer: A, C, D — (int) d == 0; m / -1 == m; (int) Double.POSITIVE_INFINITY == Integer.MAX_VALUE**

**Difficulty:** L5 · **Trap:** NaN / casts / overflow / multi-select · **Rule:** JLS 5.1.3, 15.17.2, 15.21.1; Math.abs API

**Reference:** JLS 5.1.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.3)

### Explanation (English)
A is true: NaN narrows to zero. C is true: MIN_VALUE divided by -1 overflows to MIN_VALUE without an exception. D is true: positive infinity narrows to int maximum. B is false because integer division does not saturate here; E is false because NaN is not equal to itself under primitive equality; F is false because Math.abs(MIN_VALUE) returns MIN_VALUE. Treat each expression independently.

Contrast Math.negateExact(m), which throws ArithmeticException for MIN_VALUE; ordinary division by -1 and Math.abs do not check that overflow.

### Пояснение (Русский)
A истинно: NaN сужается до нуля. C истинно: MIN_VALUE / -1 переполняется до MIN_VALUE без исключения. D истинно: положительная бесконечность сужается до максимального int. B неверен: целочисленное деление здесь не насыщается; E неверен: NaN не равен себе при примитивном сравнении; F неверен: Math.abs(MIN_VALUE) возвращает MIN_VALUE. Вычисляйте выражения независимо.

Сравните Math.negateExact(m): для MIN_VALUE выбрасывает ArithmeticException; обычное деление на -1 и Math.abs не проверяют это переполнение.
