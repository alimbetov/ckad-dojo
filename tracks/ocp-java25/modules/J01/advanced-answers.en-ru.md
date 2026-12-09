# J01 — Advanced answers and bilingual explanations

Source anchors: [JLS 25](https://docs.oracle.com/javase/specs/jls/se25/html/), [Conversions](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html), [Expressions](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html), [Java 25 API](https://docs.oracle.com/en/java/javase/25/docs/api/). Status: AUTHORED, JDK 25 execution and independent review pending.

## OCP25-J01-031

**Correct answer: D — A NullPointerException is thrown**

**Difficulty:** L4 · **Trap:** Hidden unboxing / numeric conditional · **Rule:** JLS 15.25.2, 5.1.8

### Explanation (English)
The conditional is numeric: Integer and int produce an int expression. The selected branch is n; converting it to int unboxes null before assignment to Number. A assumes a reference conditional; B chooses the wrong branch; C ignores valid boxing/widening after evaluation; E confuses unboxing with a cast. Changing 0 to (Integer) 0 gives both branches type Integer, so the selected null can be assigned as a reference.

### Пояснение (Русский)
Условное выражение числовое: Integer и int дают тип int. Выбирается n, затем null распаковывается до присваивания Number. A ошибочно считает выражение ссылочным; B выбирает другую ветвь; C игнорирует допустимую упаковку и расширение после вычисления; E путает распаковку с приведением. Если заменить 0 на (Integer) 0, обе ветви имеют тип Integer и null можно присвоить как ссылку.

---

## OCP25-J01-032

**Correct answer: B — 11:20:2**

**Difficulty:** L4 · **Trap:** Compound assignment / evaluation order · **Rule:** JLS 15.26.2, 15.14.2

### Explanation (English)
The left array index is evaluated once: 0, then i becomes 1. The old component value 10 is saved. The right i++ yields 1, then i becomes 2. Store 11 at index 0. A changes the wrong element; C uses the updated RHS value; D omits addition; E assumes the index is evaluated again. A compound assignment is not a literal textual substitution.

### Пояснение (Русский)
Индекс массива слева вычисляется один раз: 0, затем i становится 1. Сохраняется старое значение элемента 10. Правый i++ возвращает 1, затем i становится 2. По индексу 0 записывается 11. A меняет другой элемент; C использует обновлённое значение справа; D пропускает сложение; E предполагает повторное вычисление индекса. Составное присваивание нельзя буквально заменять текстовой подстановкой.

---

## OCP25-J01-033

**Correct answer: B — 8:9**

**Difficulty:** L5 · **Trap:** Evaluation order / assignment / increment · **Rule:** JLS 15.7, 15.14.2, 15.15.1, 15.26

### Explanation (English)
In the assignment, the left summand is 3 and i becomes 4. The right summand is 5. The assignment overwrites i with 8. In the print expression postfix increment returns 8 while i becomes 9, so the final text is 8:9. A/C miscompute the operands; D ignores the final increment; E is false because Java defines these side effects. In production avoid such expressions.

### Пояснение (Русский)
При присваивании левое слагаемое равно 3, i становится 4. Правое равно 5. Присваивание перезаписывает i значением 8. В выводе постфиксный инкремент возвращает 8, а i становится 9, поэтому получается 8:9. A/C неверно вычисляют слагаемые; D пропускает последний инкремент; E неверен: Java определяет такие побочные эффекты. В промышленном коде избегайте подобных выражений.

---

## OCP25-J01-034

**Correct answer: A, D — x == y; Double.isNaN(z)**

**Difficulty:** L4 · **Trap:** Floating point / equality / signed zero · **Rule:** JLS 15.17.2, 15.21.1; Double.equals API

### Explanation (English)
Primitive equality treats positive and negative zero as equal. Floating zero divided by zero is NaN; isNaN detects it. B is false because Double.equals distinguishes signed zero. C and E are false because primitive equality involving NaN is always false. Do not transfer primitive comparison rules to wrapper equals.

### Пояснение (Русский)
Примитивное сравнение считает положительный и отрицательный нули равными. Вещественное деление нуля на ноль даёт NaN; isNaN обнаруживает его. B неверен: Double.equals различает знак нуля. C и E неверны: примитивное сравнение с NaN через == всегда false. Не переносите правила сравнения примитивов на equals обёрток.

---

## OCP25-J01-035

**Correct answer: A, D — c == d; c == e.intern()**

**Difficulty:** L4 · **Trap:** Constant expression / String interning · **Rule:** JLS 4.12.4, 15.18.1, 15.29; String.intern API

### Explanation (English)
a is a constant variable; a + "b" is a constant expression and interned, so A is true. e.intern returns the canonical string, making D true. B/C/E compare runtime concatenation results with the interned literal. b is not a constant variable, even though it is effectively final. The runtime concatenation result is a new String.

### Пояснение (Русский)
a является константной переменной; a + "b" — константное выражение, оно интернируется, поэтому A истинно. e.intern возвращает каноническую строку, D истинно. B/C/E сравнивают результаты конкатенации во время выполнения с интернированным литералом. b не константная переменная, даже если effectively final. Результат runtime-конкатенации — новый String.

---

## OCP25-J01-036

**Correct answer: A — LIV**

**Difficulty:** L4 · **Trap:** Overload resolution / widening vs boxing · **Rule:** JLS 15.12.2.2–15.12.2.4

### Explanation (English)
For f(1), primitive widening to long is available in the strict invocation phase; boxing and variable arity are later phases. For Integer argument, identity conversion selects Integer before unboxing can apply. Only varargs accepts zero arguments. B prioritizes boxing; C prioritizes varargs; D prioritizes unboxing; E ignores the phased resolution. Here varargs is an int[] in fixed arity phases.

### Пояснение (Русский)
Для f(1) расширение примитива до long доступно на фазе строгого вызова; boxing и переменное число аргументов относятся к последующим фазам. Для Integer точное совпадение выбирает Integer до рассмотрения распаковки. Только varargs принимает ноль аргументов. B ошибочно ставит boxing первым; C — varargs; D — unboxing; E игнорирует фазовый выбор. На фазах фиксированной арности varargs рассматривается как int[].

---

## OCP25-J01-037

**Correct answer: D — f(1);**

**Difficulty:** L4 · **Trap:** Assignment vs invocation conversion / EXCEPT · **Rule:** JLS 5.2, 5.3, 5.1.3

### Explanation (English)
D fails because invocation contexts do not allow implicit narrowing of an int literal to byte. A/C use legal narrowing in assignment, followed by exact invocation. B explicitly narrows. E explicitly narrows 128 to -128; it compiles. EXCEPT asks for the only failing replacement, not for a valid one.

### Пояснение (Русский)
D не компилируется: в контексте вызова нет неявного сужения литерала int до byte. A/C используют допустимое сужение при присваивании, затем точный вызов. B явно сужает тип. E явно преобразует 128 в -128 и компилируется. EXCEPT требует выбрать единственный некомпилируемый вариант, а не корректный.

---

## OCP25-J01-038

**Correct answer: C — SNN**

**Difficulty:** L5 · **Trap:** Compound assignment / abrupt completion · **Rule:** JLS 15.26.1, 15.26.2

### Explanation (English)
Simple array assignment evaluates the RHS before checking the array reference for null, so side prints S, then the catch prints N. Compound array assignment must access/save the old element before evaluating the RHS; null check fails immediately and catch prints N. A skips the first RHS; B evaluates both RHS expressions; D reverses the first ordering; E is false. This is a specification-defined distinction.

### Пояснение (Русский)
При простом присваивании элементу массива правая часть вычисляется до проверки ссылки массива на null: side печатает S, затем catch печатает N. При составном присваивании требуется прочитать и сохранить старый элемент до вычисления правой части; проверка null сразу завершается исключением, catch печатает N. A пропускает первый RHS; B вычисляет оба; D меняет первый порядок; E неверен. Различие определено спецификацией.

---

## OCP25-J01-039

**Correct answer: A — Xb:Xb:abc**

**Difficulty:** L4 · **Trap:** StringBuilder aliasing / snapshots · **Rule:** StringBuilder.append, setCharAt, deleteCharAt, toString APIs; JLS 15.18.1

### Explanation (English)
append returns the same builder, so a and b alias. snapshot is an immutable String with contents abc at conversion time. Both mutations affect the shared builder, leaving Xb. B/D treat a and b as distinct; C assumes the String snapshot changes; E is false. Draw references and object states separately.

### Пояснение (Русский)
append возвращает тот же builder, поэтому a и b ссылаются на один объект. snapshot — неизменяемая строка abc на момент преобразования. Обе мутации затрагивают общий builder, остаётся Xb. B/D считают a и b разными объектами; C предполагает изменение снимка String; E неверен. Отдельно отслеживайте ссылки и состояние объектов.

---

## OCP25-J01-040

**Correct answer: B — BI**

**Difficulty:** L4 · **Trap:** Numeric conditional / overload / type inference · **Rule:** JLS 15.25.2, 14.4.1, 15.12

### Explanation (English)
x has type byte: the int constant 2 is representable in byte. y has type int: n is not a constant variable and binary numeric promotion applies. Both chosen values happen to be 1; overload selection still uses the static expression types. A treats n as constant; C reverses the types; D ignores the constant-expression rule; E is false. Making n final changes y to byte.

### Пояснение (Русский)
x имеет тип byte: константа int 2 представима в byte. y имеет тип int: n не константная переменная, применяется числовое продвижение. Оба фактических значения равны 1, но перегрузка выбирается по статическим типам. A считает n константой; C меняет типы местами; D игнорирует правило константного выражения; E неверен. Если объявить n final, y станет byte.

---

## OCP25-J01-041

**Correct answer: C — false:false, followed by NullPointerException**

**Difficulty:** L5 · **Trap:** Unboxing / short circuit / reference equality · **Rule:** JLS 15.21.1, 15.21.3, 15.23, 5.1.8

### Explanation (English)
First == compares two references: null and non-null, false. Second expression short-circuits after x != null is false, printing :false. Third comparison mixes Integer and int, requiring unboxing null; the print argument fails before that print call, including its colon. A/B ignore unboxing; D incorrectly unboxes the first comparison; E is false. Identify operand types for every equality operation.

### Пояснение (Русский)
Первое == сравнивает две ссылки: null и ненулевую, false. Второе выражение сокращённо завершается после false в x != null, печатает :false. Третье сравнение Integer с int требует распаковки null; аргумент print не вычисляется полностью, поэтому даже двоеточие третьего вызова не печатается. A/B игнорируют распаковку; D ошибочно распаковывает первое сравнение; E неверен. Определяйте типы операндов каждого сравнения.

---

## OCP25-J01-042

**Correct answer: A, C, D — (int) d == 0; m / -1 == m; (int) Double.POSITIVE_INFINITY == Integer.MAX_VALUE**

**Difficulty:** L5 · **Trap:** NaN / casts / overflow / multi-select · **Rule:** JLS 5.1.3, 15.17.2, 15.21.1; Math.abs API

### Explanation (English)
A is true: NaN narrows to zero. C is true: MIN_VALUE divided by -1 overflows to MIN_VALUE without an exception. D is true: positive infinity narrows to int maximum. B is false because integer division does not saturate here; E is false because NaN is not equal to itself under primitive equality; F is false because Math.abs(MIN_VALUE) returns MIN_VALUE. Treat each expression independently.

### Пояснение (Русский)
A истинно: NaN сужается до нуля. C истинно: MIN_VALUE / -1 переполняется до MIN_VALUE без исключения. D истинно: положительная бесконечность сужается до максимального int. B неверен: целочисленное деление здесь не насыщается; E неверен: NaN не равен себе при примитивном сравнении; F неверен: Math.abs(MIN_VALUE) возвращает MIN_VALUE. Вычисляйте выражения независимо.
