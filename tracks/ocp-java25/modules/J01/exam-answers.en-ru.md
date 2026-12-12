# J01 — Exam-style answers and bilingual explanations

Sources: [JLS 25](https://docs.oracle.com/javase/specs/jls/se25/html/), [JLS §5](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html), [JLS §15](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html), [JLS §16](https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html), [Java 25 API](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/package-summary.html). Status AUTHORED; actual CI evidence pending.

## OCP25-J01-043

**Correct answer: D — -1:3**

**Difficulty:** L3 · **Rule:** JLS 3.10.1, 15.19

**Reference:** JLS 15.19 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.19)

### Explanation (English)
Hex int literal has all 32 bits set, hence -1. Unsigned shift by 30 retains two one bits, giving 3. The decimal unsigned magnitude is not the int value; signed shift would retain -1; the literal is legal.

A uses the unsigned magnitude of the bit pattern instead of the signed int x; B applies >>; C rejects a legal hexadecimal int literal. D combines signed display with unsigned shift.

### Пояснение (Русский)
Шестнадцатеричный int содержит 32 единичных бита, то есть -1. Беззнаковый сдвиг на 30 оставляет две единицы, получается 3. Беззнаковый десятичный модуль не является значением int; знаковый сдвиг дал бы -1; литерал допустим.

A использует unsigned-модуль битового шаблона вместо signed int x; B применяет >>; C запрещает допустимый hex int. D сочетает signed display с unsigned shift.

**Verification expectation:** "-1:3"; normal completion.

---

## OCP25-J01-044

**Correct answer: A — Compilation fails**

**Difficulty:** L2 · **Rule:** JLS 3.10.1

**Reference:** JLS 3.10.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.10.1)

### Explanation (English)
The special decimal int literal 2147483648 is allowed only as the operand of unary minus. Assignment does not wrap an illegal literal; a long literal needs L, and no runtime exception occurs.

B would be the value of the legal expression -2147483648; C exceeds int range; D invents runtime checked arithmetic. A long literal alone would still require a narrowing cast to assign to int.

### Пояснение (Русский)
Особый десятичный int-литерал 2147483648 допустим только как операнд унарного минуса. Присваивание не исправляет недопустимый литерал; для long нужен L; до выполнения дело не доходит.

B — значение допустимого -2147483648; C превышает диапазон int; D придумывает runtime checked arithmetic. Один long-литерал всё равно потребовал бы narrowing cast для int.

**Verification expectation:** Compile failure.

---

## OCP25-J01-045

**Correct answer: B — 65535:-1**

**Difficulty:** L3 · **Rule:** JLS 5.1.3, 15.16

**Reference:** JLS 5.1.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.3)

### Explanation (English)
Narrowing to char keeps the low 16 bits, interpreted unsigned. Widening char to int yields 65535; narrowing to short interprets those bits as -1. Neither conversion is forbidden.

A rejects explicit narrowing; C incorrectly treats char as signed; D incorrectly treats short as unsigned. The same bits have different interpretation depending on type.

### Пояснение (Русский)
Сужение до char сохраняет младшие 16 бит без знака. Расширение до int даёт 65535; сужение до short интерпретирует эти биты как -1. Оба преобразования разрешены.

A запрещает explicit narrowing; C считает char знаковым; D считает short беззнаковым. Одни биты интерпретируются по-разному в зависимости от типа.

**Verification expectation:** "65535:-1"; normal completion.

---

## OCP25-J01-046

**Correct answer: C — true:false**

**Difficulty:** L4 · **Rule:** JLS 5.1.2, 15.21.1

**Reference:** JLS 5.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.2)

### Explanation (English)
float cannot represent 16777217 exactly and rounds to 16777216. The first comparison promotes n to float, making them equal. The explicit cast back to int reveals lost precision. The three distractors miss either promotion or rounding.

A assumes the narrowing round trip recovers the original integer; B reverses both comparisons; D ignores promotion of n to float in the first comparison. C detects precision loss only after casting back.

### Пояснение (Русский)
float не представляет 16777217 точно и округляет до 16777216. Первое сравнение продвигает n до float, поэтому значения равны. Явное преобразование обратно в int обнаруживает потерю точности. Остальные варианты игнорируют продвижение или округление.

A предполагает восстановление исходного int после round trip; B обращает оба сравнения; D игнорирует продвижение n к float в первом. C обнаруживает потерю точности после обратного cast.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J01-047

**Correct answer: D — 1:-2147483648**

**Difficulty:** L3 · **Rule:** JLS 15.19

**Reference:** JLS 15.19 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.19)

### Explanation (English)
A long shift masks distance to six bits, so 64 becomes 0. An int shift masks to five bits, so -1 becomes 31. The sign bit alone is MIN_VALUE; negative distances are legal.

A assumes out-of-range distances discard all bits; B masks the second distance incorrectly; C assumes negative distances are illegal. D follows the independent six-bit and five-bit masks.

### Пояснение (Русский)
Для long учитываются шесть младших бит расстояния: 64 превращается в 0. Для int пять бит: -1 превращается в 31. Один знаковый бит означает MIN_VALUE; отрицательный сдвиг допустим.

A предполагает потерю всех бит при выходе расстояния; B неверно маскирует второе; C запрещает отрицательное расстояние. D следует независимым маскам шести и пяти бит.

**Verification expectation:** "1:-2147483648"; normal completion.

---

## OCP25-J01-048

**Correct answer: A — 1:3**

**Difficulty:** L3 · **Rule:** JLS 15.22, 15.7

**Reference:** JLS 15.22.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.22.1)

### Explanation (English)
Postfix returns 1 and updates n to 2; prefix updates to 3 and returns 3. Bitwise 1 & 3 is 1, and n is 3. 0/3 confuse the bitwise result; 1:2 misses the prefix side effect.

B miscomputes 001 & 011 as 000; C treats the result like OR or the final n; D misses the prefix increment. A is 1:3.

### Пояснение (Русский)
Постфикс возвращает 1 и меняет n на 2; префикс меняет n на 3 и возвращает 3. Побитовое 1 & 3 равно 1, n равно 3. 0/3 неверно вычисляют побитовый результат; 1:2 пропускает префиксный эффект.

B неверно вычисляет 001 & 011 как 000; C трактует результат как OR или итог n; D пропускает prefix increment. A — 1:3.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J01-049

**Correct answer: B — true:0**

**Difficulty:** L3 · **Rule:** JLS 15.23, 15.24, 15.22.2

**Reference:** JLS 15.24 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.24)

### Explanation (English)
& binds more tightly than ||, so the entire right operand is skipped by true ||. true:1 ignores short-circuit at the outer operator; false:1 contradicts OR with true; the boolean expression is legal.

Parenthesize the expression as true || (false & (++n>0)). A rejects valid boolean operands; C evaluates the skipped subtree; D ignores true on the left.

### Пояснение (Русский)
& имеет более высокий приоритет, чем ||, поэтому true || пропускает весь правый операнд. true:1 игнорирует сокращение внешнего оператора; false:1 противоречит ИЛИ с true; выражение корректно.

Расставьте скобки true || (false & (++n>0)). A отвергает boolean operands; C вычисляет пропущенное поддерево; D игнорирует true слева.

**Verification expectation:** "true:0"; normal completion.

---

## OCP25-J01-050

**Correct answer: C — 3**

**Difficulty:** L3 · **Rule:** JLS 15.26.2, 5.6

**Reference:** JLS 15.26.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.26.2)

### Explanation (English)
Compound assignment multiplies in double then narrows to int, truncating 3.5 to 3. 3.5 ignores int storage; 4 assumes rounding; plain n = n * 0.5 would fail but *= includes a cast.

A assumes rounding; B applies simple assignment rules instead; D ignores the int destination. The implicit narrowing in *= is the decisive rule.

### Пояснение (Русский)
Составное присваивание умножает в double и затем сужает до int, усекая 3.5 до 3. 3.5 игнорирует int; 4 предполагает округление; обычное n = n * 0.5 не компилируется, но *= включает преобразование.

A предполагает округление; B переносит simple assignment; D игнорирует int назначения. Ключевое правило — неявное сужение в *=.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J01-051

**Correct answer: D — 127**

**Difficulty:** L3 · **Rule:** JLS 5.2, 5.1.7

**Reference:** JLS 5.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.2)

### Explanation (English)
Assignment permits narrowing a representable int constant followed by boxing to Byte. It is not arbitrary int-to-Byte conversion. -1 uses a different bit pattern; no cast exception occurs.

A ignores constant narrowing followed by boxing; B misinterprets 127's bits; C invents a cast. Byte b=128 would fail because the constant is not representable.

### Пояснение (Русский)
При присваивании разрешено сузить представимую int-константу и упаковать в Byte. Это не произвольное преобразование int в Byte. -1 имеет иной битовый шаблон; исключения приведения нет.

A игнорирует constant narrowing с boxing; B неверно интерпретирует биты 127; C придумывает cast. Byte b=128 не компилируется: константа непредставима.

**Verification expectation:** "127"; normal completion.

---

## OCP25-J01-052

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Rule:** JLS 5.2

**Reference:** JLS 5.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.2)

### Explanation (English)
Assignment does not combine int-to-long widening followed by boxing to Long. Use 1L. Neither output variant nor runtime exception can occur.

B would result from Long n=1L; C also incorrectly expects the literal suffix in printed text; D postpones the error to runtime. Widening then boxing is not a permitted assignment chain.

### Пояснение (Русский)
Присваивание не сочетает расширение int до long с последующей упаковкой в Long. Нужно 1L. Ни вывод, ни runtime-исключение невозможны.

B получилось бы при Long n=1L; C также ошибочно ждёт суффикс литерала в выводе; D переносит ошибку на runtime. Widening затем boxing — недопустимая цепочка assignment.

**Verification expectation:** Compile failure.

---

## OCP25-J01-053

**Correct answer: B — Integer**

**Difficulty:** L2 · **Rule:** JLS 5.2, 5.1.7

**Reference:** JLS 5.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.2)

### Explanation (English)
Boxing int to Integer followed by widening reference to Number is legal. getClass reports the actual class, not declared Number. No conversion to Long occurs.

A rejects boxing plus reference widening; C confuses static type with actual class; D assumes primitive widening before boxing. B Integer follows the allowed conversion chain.

### Пояснение (Русский)
Упаковка int в Integer с последующим расширением ссылки до Number допустима. getClass сообщает фактический класс, а не объявленный Number. Преобразования в Long нет.

A отвергает boxing с reference widening; C путает static type и actual class; D предполагает primitive widening до boxing. B Integer следует допустимой цепочке.

**Verification expectation:** "Integer"; normal completion.

---

## OCP25-J01-054

**Correct answer: C — ClassCastException**

**Difficulty:** L3 · **Rule:** JLS 5.5, 5.1.6.3

**Reference:** JLS 5.1.6.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.6.3)

### Explanation (English)
The reference cast is legal because Number can denote Long, but the actual object is Integer. Cast fails at runtime; it does not numerically convert wrapper values. The reference is non-null.

A treats a possible Number-to-Long narrowing conversion as impossible; B assumes null; D treats a reference cast as a numeric conversion. n.longValue() would instead produce primitive long 5.

### Пояснение (Русский)
Приведение ссылки допустимо, поскольку Number может обозначать Long, но фактический объект Integer. Возникает исключение при выполнении; числового преобразования обёрток нет. Ссылка ненулевая.

A считает возможное narrowing Number→Long невозможным; B предполагает null; D трактует reference cast как числовое преобразование. n.longValue() дал бы primitive long 5.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J01-055

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Rule:** JLS 15.21.3

**Reference:** JLS 15.21.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.21.3)

### Explanation (English)
Both operands are references of unrelated final wrapper classes; neither is cast-convertible to the other. Numeric promotion is not applied to two numeric wrapper references for ==. equals would compile and return false.

A/B assume an executable comparison; C expects a runtime cast that does not exist. Explicitly unboxing both references would permit numeric equality and yield true.

### Пояснение (Русский)
Оба операнда — ссылки на несвязанные финальные классы-обёртки; ни один не приводится к другому. Для == двух числовых ссылок числовое продвижение не применяется. equals скомпилировался бы и вернул false.

A/B предполагают выполняемое сравнение; C ожидает отсутствующий runtime cast. Явная распаковка обеих ссылок разрешила бы числовое сравнение и дала true.

**Verification expectation:** Compile failure.

---

## OCP25-J01-056

**Correct answer: A — true:false**

**Difficulty:** L3 · **Rule:** JLS 15.21.1, 5.1.8

**Reference:** JLS 15.21.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.21.1)

### Explanation (English)
The first comparison unboxes Long and promotes int to long. equals receives an Integer from boxing the argument, and Long.equals requires Long. The expression is legal; the two comparisons use different rules.

B misses numeric promotion in the first comparison; C applies it inside equals; D rejects legal boxing/unboxing. Replacing n.equals(1) with n.equals(1L) makes both true.

### Пояснение (Русский)
Первое сравнение распаковывает Long и продвигает int до long. equals получает Integer после упаковки аргумента, а Long.equals требует Long. Выражение допустимо; правила сравнений различаются.

B пропускает numeric promotion в первом сравнении; C применяет его внутри equals; D отвергает boxing/unboxing. Замена n.equals(1) на n.equals(1L) делает оба true.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J01-057

**Correct answer: B — Double:2.0**

**Difficulty:** L4 · **Rule:** JLS 15.25.2

**Reference:** JLS 15.25.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.25.2)

### Explanation (English)
Numeric conditional unboxes and promotes to double, then boxes into Double for Number assignment. False selects the second branch; Double.toString renders 2.0. The target Number does not make this a reference conditional.

A denies the legal assignment of boxed double to Number; C chooses the wrong wrapper/branch; D misstates Double's text. Even selecting Integer branch would produce Double:1.0 after numeric promotion.

### Пояснение (Русский)
Числовое условное выражение распаковывает и продвигает до double, затем упаковывает в Double при присваивании Number. false выбирает вторую ветку; Double.toString выводит 2.0. Целевой Number не делает выражение ссылочным.

A отвергает присваивание boxed double в Number; C выбирает неверную обёртку/ветку; D неверно отображает Double. Даже выбор Integer-ветки дал бы Double:1.0 после продвижения.

**Verification expectation:** "Double:2.0"; normal completion.

---

## OCP25-J01-058

**Correct answer: C — DO**

**Difficulty:** L4 · **Rule:** JLS 15.25.2, 15.12

**Reference:** JLS 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
The mixed numeric conditional has primitive double type, selecting f(double) by identity. f(a) selects Object by strict reference widening before loose unboxing-to-double. OD reverses both; DD misses strict invocation priority; OO ignores conditional promotion.

The overload phase is chosen anew for each call; it is not a property of the runtime Integer value. In the first call the conditional is already double, in the second the argument type is Integer.

### Пояснение (Русский)
Смешанное числовое условие имеет примитивный тип double, выбирается f(double). Для f(a) строгая фаза расширения ссылки до Object предшествует распаковке с расширением до double. OD меняет порядок; DD игнорирует фазы; OO пропускает продвижение условного выражения.

Фаза overload выбирается заново для каждого вызова, не зависит от runtime Integer. В первом conditional уже double, во втором аргумент Integer.

**Verification expectation:** "DO"; normal completion.

---

## OCP25-J01-059

**Correct answer: D — Compilation fails**

**Difficulty:** L2 · **Rule:** JLS 14.4.1

**Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
An array initializer without an explicit array creation expression cannot initialize var. Use var a = new int[]{1,2,3}; or int[] a = {1,2,3};. No array or exception is produced by the invalid source.

A/B assume the invalid declaration allocates an array; C predicts a nonexistent dereference. The missing target array type is a compile-time issue.

### Пояснение (Русский)
Инициализатор массива без явного создания массива не может инициализировать var. Используйте var a = new int[]{1,2,3}; или int[] a = {1,2,3};. Некорректный код не создаёт массив и не выбрасывает runtime-исключение.

A/B предполагают выделение массива недопустимым объявлением; C предсказывает отсутствующее разыменование. Отсутствие target array type — compile-time проблема.

**Verification expectation:** Compile failure.

---

## OCP25-J01-060

**Correct answer: A — true**

**Difficulty:** L2 · **Rule:** JLS 14.4.1, 15.16

**Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
The cast expression has type String, so var can infer String even though the value is null. Reference comparison with null is safe and true. var s = null alone would fail.

B assumes the cast creates a String; C confuses typed null with a bare null initializer; D assumes reference comparison dereferences s. None is required for == null.

### Пояснение (Русский)
Выражение приведения имеет тип String, поэтому var выводит String даже при значении null. Сравнение ссылки с null безопасно и истинно. Только var s = null не скомпилировалось бы.

B считает cast созданием String; C путает typed null с одним null; D считает reference comparison разыменованием s. Для == null оно не требуется.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J01-061

**Correct answer: B — 55**

**Difficulty:** L4 · **Rule:** JLS 16, 15.23

**Reference:** JLS 16.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.1.2)

### Explanation (English)
The left operand is constant true, so the assignment executes. Definite assignment rules for conditional AND establish n assigned after the expression on both possible outcomes here. The if body prints 5 and the subsequent print prints 5.

A invents a reference failure; C omits one print; D ignores the constant-true left operand. If the left side were a nonconstant boolean, a path could skip assignment and the final print would fail definite assignment.

### Пояснение (Русский)
Левый операнд — константа true, присваивание выполняется. Правила definite assignment для && устанавливают, что n присвоено после выражения при обоих возможных исходах здесь. Тело if и последующий print выводят по 5.

A придумывает сбой ссылки; C пропускает print; D игнорирует constant true слева. Если слева неконстантный boolean, путь может пропустить присваивание и последний print нарушит definite assignment.

**Verification expectation:** "55"; normal completion.

---

## OCP25-J01-062

**Correct answer: C — Compilation fails**

**Difficulty:** L3 · **Rule:** JLS 16, 15.24

**Reference:** JLS 16.1.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.1.3)

### Explanation (English)
If b is true, || skips the assignment but enters the body. The compiler cannot establish n is definitely assigned. Local int has no default value; the program never reaches runtime.

A assumes the RHS always executes; B invents a null reference; D transfers field defaults to locals. Even if a runtime input usually makes b false, static definite assignment still rejects the true path.

### Пояснение (Русский)
При b=true оператор || пропускает присваивание, но входит в тело if. Компилятор не может доказать присваивание n. У локального int нет значения по умолчанию; выполнения не будет.

A считает RHS всегда выполненным; B придумывает null; D переносит field defaults на locals. Даже если runtime обычно даёт b=false, static definite assignment отвергает путь true.

**Verification expectation:** Compile failure.

---

## OCP25-J01-063

**Correct answer: D — 66:A1**

**Difficulty:** L2 · **Rule:** JLS 15.18.1, 5.1.11

**Reference:** JLS 15.18.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.18.1)

### Explanation (English)
Before encountering String, char plus int promotes to int and adds 65+1. After the colon string, c and 1 concatenate. Other results confuse char arithmetic and String concatenation.

A concatenates before the first String; B/C assume char arithmetic automatically converts the result back to char. The numeric first part has type int.

### Пояснение (Русский)
До появления String char и int продвигаются до int и складываются: 65+1. После строкового двоеточия c и 1 конкатенируются. Остальные варианты смешивают арифметику char и конкатенацию.

A начинает конкатенацию до первого String; B/C предполагают автоматическое обратное преобразование арифметики char. Первая числовая часть имеет тип int.

**Verification expectation:** "66:A1"; normal completion.

---

## OCP25-J01-064

**Correct answer: A — null1, followed by NullPointerException**

**Difficulty:** L3 · **Rule:** JLS 15.18.1, 5.1.11

**Reference:** JLS 15.18.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.18.1)

### Explanation (English)
String conversion of a null reference yields the text null, so first line prints null1. Calling an instance method on null then throws. No default length exists, and concatenation itself is legal.

B invents default length zero; C assumes concatenation calls length or dereferences s; D rejects legal string conversion. The newline from the first println is printed before the exception.

### Пояснение (Русский)
Строковое преобразование null даёт текст null, поэтому сначала выводится null1. Вызов метода экземпляра на null затем выбрасывает исключение. Длины по умолчанию нет; конкатенация допустима.

B придумывает длину 0 по умолчанию; C считает конкатенацию разыменованием s; D отвергает string conversion. Newline первого println выводится до исключения.

**Verification expectation:** "null1" then NullPointerException.

---

## OCP25-J01-065

**Correct answer: B — NullPointerException**

**Difficulty:** L4 · **Rule:** String.valueOf API; JLS 15.12.2.5

**Reference:** JLS 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
The most specific applicable overload is valueOf(char[]), because char[] is a subtype of Object. The char[] overload rejects null. Casting null to Object would choose valueOf(Object) and return "null". No ambiguity exists.

A assumes a null char array is empty; C would result from valueOf((Object)null); D overlooks char[] being more specific than Object. A null reference is not an empty array.

### Пояснение (Русский)
Наиболее специфичная применимая перегрузка — valueOf(char[]), поскольку char[] является подтипом Object. Эта перегрузка не принимает null. Приведение null к Object выбрало бы valueOf(Object), возвращающий "null". Неоднозначности нет.

A считает null char array пустым; C получилось бы от valueOf((Object)null); D игнорирует специфичность char[] относительно Object. Null-ссылка не пустой массив.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J01-066

**Correct answer: C — Compilation fails due to ambiguity**

**Difficulty:** L3 · **Rule:** PrintStream.print API; JLS 15.12.2.5

**Reference:** JLS 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
print(String) and print(char[]) are both applicable, but neither parameter type is more specific than the other. print(Object) is less specific. An explicit cast resolves the ambiguity; no output occurs.

A/B/D predict different executions but no overload can be uniquely selected. print((String)null) would print the text null, whereas print((char[])null) would throw.

### Пояснение (Русский)
print(String) и print(char[]) обе применимы, но ни один тип параметра не специфичнее другого. print(Object) менее специфичен. Явное приведение устраняет неоднозначность; вывода нет.

A/B/D предсказывают разные выполнения, но перегрузка не выбирается однозначно. print((String)null) печатает null, print((char[])null) выбрасывает исключение.

**Verification expectation:** Compile failure.

---

## OCP25-J01-067

**Correct answer: D — 2:0**

**Difficulty:** L3 · **Rule:** String.indexOf, lastIndexOf APIs

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
Forward search begins at index 1 and finds aba at 2. Backward search considers start positions at most 1 and finds aba at 0. Overlap is allowed; other options reverse directions or omit a match.

A reverses directions; B ignores the backward start-position bound; C overlooks the match starting at 2. The fromIndex for lastIndexOf bounds the match start, not its end.

### Пояснение (Русский)
Прямой поиск начинается с индекса 1 и находит aba на 2. Обратный поиск рассматривает начальные позиции не больше 1 и находит aba на 0. Перекрытие допустимо; остальные варианты меняют направления или пропускают совпадение.

A меняет направления; B игнорирует ограничение начальной позиции обратного поиска; C не замечает совпадение с 2. fromIndex lastIndexOf ограничивает начало совпадения, не конец.

**Verification expectation:** "2:0"; normal completion.

---

## OCP25-J01-068

**Correct answer: A — 0, followed by IndexOutOfBoundsException**

**Difficulty:** L3 · **Rule:** String.substring API

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
substring(length) returns empty String, so 0 prints. The second call has start greater than end and throws an IndexOutOfBoundsException (a subclass is allowed). The first call is valid; indices are checked at runtime.

B treats reversed bounds as a valid one-character range; C rejects substring(length); D confuses runtime range checking with compilation. A preserves the partial output 0.

### Пояснение (Русский)
substring(length) возвращает пустую строку, поэтому печатается 0. Во втором вызове начало больше конца, возникает IndexOutOfBoundsException (возможен подкласс). Первый вызов корректен; индексы проверяются при выполнении.

B считает обратные границы допустимым диапазоном одного символа; C запрещает substring(length); D путает runtime range check с компиляцией. A сохраняет частичный вывод 0.

**Verification expectation:** "0" then IndexOutOfBoundsException.

---

## OCP25-J01-069

**Correct answer: B — aXbX:XXXX**

**Difficulty:** L3 · **Rule:** String.replace, replaceAll APIs

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
replace(CharSequence, CharSequence) treats dot literally. replaceAll interprets dot as a regex matching each non-line-terminator character here. Other options reverse or conflate literal and regex semantics.

A applies regex semantics to both; C swaps the APIs; D treats both dots literally. To use a literal dot with replaceAll, escape it in the regex (Java string "\\.").

### Пояснение (Русский)
replace(CharSequence, CharSequence) трактует точку буквально. replaceAll трактует точку как регулярное выражение, здесь совпадающее с каждым символом. Остальные варианты меняют местами или смешивают семантику.

A применяет regex к обоим; C меняет API местами; D считает обе точки литеральными. Для literal dot в replaceAll экранируйте regex (Java string "\\.").

**Verification expectation:** "aXbX:XXXX"; normal completion.

---

## OCP25-J01-070

**Correct answer: C — 3:1**

**Difficulty:** L3 · **Rule:** String.trim, strip APIs

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
EM SPACE U+2003 is Unicode whitespace according to Character.isWhitespace but exceeds U+0020. trim only removes code units at most U+0020 from ends; strip uses whitespace classification. Other options treat them as equivalent or reverse them.

A assumes strip also preserves EM SPACE; B reverses trim and strip; D assumes trim recognizes all Unicode whitespace. Only strip removes U+2003 at the boundaries.

### Пояснение (Русский)
EM SPACE U+2003 считается пробельным по Character.isWhitespace, но больше U+0020. trim удаляет по краям только кодовые единицы не больше U+0020; strip использует классификацию пробелов. Остальные варианты приравнивают или меняют методы местами.

A считает, что strip сохраняет EM SPACE; B меняет trim и strip; D предполагает, что trim распознаёт все Unicode-пробелы. Только strip удаляет U+2003 по краям.

**Verification expectation:** "3:1"; normal completion.

---

## OCP25-J01-071

**Correct answer: D — false:true**

**Difficulty:** L2 · **Rule:** String.isBlank, isEmpty API

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
The string contains three characters, so it is not empty, but each is whitespace, so it is blank. Other choices confuse zero length with whitespace-only content.

A/C incorrectly call a nonzero-length string empty; B incorrectly demands an actual empty string for isBlank. The empty string itself is both empty and blank.

### Пояснение (Русский)
Строка содержит три символа, поэтому не пуста, но каждый символ пробельный, значит isBlank истинно. Остальные варианты смешивают нулевую длину и пробельное содержимое.

A/C ошибочно считают строку ненулевой длины пустой; B требует реально пустую строку для isBlank. Сама пустая строка и empty, и blank.

**Verification expectation:** "false:true"; normal completion.

---

## OCP25-J01-072

**Correct answer: A — 3:4**

**Difficulty:** L3 · **Rule:** String.split API

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
With zero/default limit, trailing empty strings are discarded but interior empty strings remain. Negative limit preserves all fields including the final empty string. Other options either discard interior empty fields or mishandle the trailing one.

B retains the trailing field even with default limit; C drops the interior empty field; D drops the trailing field even with negative limit. Explicit zero behaves like default split.

### Пояснение (Русский)
При нулевом/стандартном limit конечные пустые строки отбрасываются, внутренние сохраняются. Отрицательный limit сохраняет все поля, включая последнее пустое. Остальные варианты теряют внутреннее поле или неверно учитывают последнее.

B сохраняет конечное поле при default limit; C теряет внутреннее пустое; D теряет конечное и при negative limit. Явный 0 работает как default split.

**Verification expectation:** "3:4"; normal completion.

---

## OCP25-J01-073

**Correct answer: B — aZ**

**Difficulty:** L3 · **Rule:** StringBuilder.delete, insert APIs

**Reference:** Java SE 25 StringBuilder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### Explanation (English)
delete clamps an end index beyond length to the current length. It removes b and c; insert at the new end appends Z. The oversized end alone does not cause failure; start would be checked.

A rejects valid signatures; C retains c despite the clamped end; D assumes the oversized end necessarily throws. A negative start would be invalid.

### Пояснение (Русский)
delete ограничивает конечный индекс текущей длиной, если он больше длины. Удаляются b и c; вставка в новый конец добавляет Z. Завышенный конечный индекс сам по себе не вызывает исключения; начальный проверяется.

A отвергает сигнатуры; C сохраняет c вопреки ограничению end; D считает завышенный end обязательной ошибкой. Отрицательный start недопустим.

**Verification expectation:** "aZ"; normal completion.

---

## OCP25-J01-074

**Correct answer: C — 4:0**

**Difficulty:** L3 · **Rule:** StringBuilder.setLength, charAt APIs

**Reference:** Java SE 25 StringBuilder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### Explanation (English)
Growing setLength pads with null characters U+0000, not spaces or null references. Index 3 is now valid, and casting the char to int yields 0. Capacity is distinct from length.

A assumes length is unchanged; B uses the old length for bounds; D assumes padding with spaces. U+0000 is a real char value, not a null reference.

### Пояснение (Русский)
При увеличении setLength добавляет символы U+0000, а не пробелы или ссылки null. Индекс 3 теперь допустим, преобразование char в int даёт 0. Ёмкость отличается от длины.

A считает length неизменной; B использует старую длину для границ; D предполагает дополнение пробелами. U+0000 — значение char, не null-ссылка.

**Verification expectation:** "4:0"; normal completion.

---

## OCP25-J01-075

**Correct answer: D — bc:dcba**

**Difficulty:** L3 · **Rule:** StringBuilder.substring API

**Reference:** Java SE 25 StringBuilder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### Explanation (English)
substring returns a String snapshot bc and does not mutate builder. reverse mutates builder to dcba but cannot change the String. Other options assume a live view, immutability of builder or invalid return type.

A assumes a mutable view reverses with the builder; B ignores reverse; C rejects a String-returning method. The substring operation itself is not a builder mutation.

### Пояснение (Русский)
substring возвращает строковый снимок bc и не изменяет builder. reverse меняет builder на dcba, но не может изменить String. Остальные варианты предполагают живое представление, неизменяемость builder или неверный тип результата.

A предполагает mutable view, обращаемый вместе с builder; B игнорирует reverse; C отвергает метод с результатом String. Сам substring не изменяет builder.

**Verification expectation:** "bc:dcba"; normal completion.

---

## OCP25-J01-076

**Correct answer: A — AB#**

**Difficulty:** L3 · **Rule:** JLS 3.10.6, 3.10.7

**Reference:** JLS 3.10.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.10.6)

### Explanation (English)
Text block incidental indentation is removed first. The line continuation escape removes the first newline, while the final newline before the closing delimiter remains. No space is added. Replacing newline produces AB#.

B treats the escaped newline as ordinary; C removes the unescaped final newline; D invents a space at the join. Text block processing strips incidental indentation before translating escapes.

### Пояснение (Русский)
Сначала удаляются служебные отступы текстового блока. Escape продолжения строки удаляет первый перевод строки, а последний перед закрывающим разделителем сохраняется. Пробел не добавляется. После замены получается AB#.

B считает экранированный newline обычным; C удаляет неэкранированный конечный newline; D придумывает пробел в стыке. Text block сначала удаляет incidental indentation, затем обрабатывает escapes.

**Verification expectation:** "AB#"; normal completion.

---

## OCP25-J01-077

**Correct answer: B — 3:32**

**Difficulty:** L3 · **Rule:** JLS 3.10.6, 3.10.7

**Reference:** JLS 3.10.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.10.6)

### Explanation (English)
The explicit \s escape produces one space after indentation stripping. Content is X, space, newline. Other options omit the space/newline or mistake space for NUL.

A mistakes the space for NUL; C removes the explicit space; D removes the final newline. The escape is processed after incidental whitespace stripping, so the intended trailing space survives.

### Пояснение (Русский)
Явный escape \s создаёт пробел после удаления служебных отступов. Содержимое — X, пробел, перевод строки. Остальные варианты пропускают пробел/перевод строки или путают пробел с NUL.

A путает пробел с NUL; C удаляет явный пробел; D удаляет последний newline. Escape обрабатывается после incidental whitespace stripping, поэтому нужный конечный пробел сохраняется.

**Verification expectation:** "3:32"; normal completion.

---

## OCP25-J01-078

**Correct answer: C — -2:-3:2**

**Difficulty:** L3 · **Rule:** Math.floorDiv, floorMod API; JLS 15.17

**Reference:** Java SE 25 Math (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

### Explanation (English)
Ordinary division truncates toward zero (-2). floorDiv rounds toward negative infinity (-3). floorMod is -7 - (-3*3) = 2. The other choices confuse floor arithmetic with truncating division/remainder.

A applies floor to ordinary division; B uses truncating remainder instead of floorMod; D uses truncating division/remainder for all three. floorDiv and floorMod satisfy the paired quotient-remainder identity.

### Пояснение (Русский)
Обычное деление усекает к нулю (-2). floorDiv округляет к минус бесконечности (-3). floorMod равно -7 - (-3*3) = 2. Остальные варианты путают floor-арифметику с усечением и обычным остатком.

A применяет floor к обычному делению; B использует обычный остаток вместо floorMod; D применяет усечение ко всем. floorDiv и floorMod удовлетворяют парному тождеству частного и остатка.

**Verification expectation:** "-2:-3:2"; normal completion.

---

## OCP25-J01-079

**Correct answer: D — -2:3:0**

**Difficulty:** L4 · **Rule:** Math.round API; JLS 15.17.2

**Reference:** Java SE 25 Math (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

### Explanation (English)
Math.round chooses nearest integer, ties toward positive infinity: -2 and 3. Floating zero/zero is NaN, and narrowing NaN to int yields zero. Distractors use ties away from zero, ties-to-even, or integer division rules.

A rounds negative ties away from zero; B assumes ties-to-even; C transfers integral zero-division failure to floating division. Math.rint has different tie semantics from Math.round.

### Пояснение (Русский)
Math.round выбирает ближайшее целое, при равенстве — к плюс бесконечности: -2 и 3. Вещественное 0/0 даёт NaN, сужение NaN до int даёт ноль. Остальные варианты применяют округление от нуля, к чётному или правила целочисленного деления.

A округляет отрицательную половину от нуля; B предполагает ties-to-even; C переносит integral zero-division failure на floating division. Math.rint имеет другую tie semantics, чем Math.round.

**Verification expectation:** "-2:3:0"; normal completion.

---

## OCP25-J01-080

**Correct answer: D — N:7**

**Difficulty:** L5 · **Rule:** JLS 15.7.4, 15.26.2, 5.1.8

**Reference:** JLS 15.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.7.4)

### Explanation (English)
Arguments evaluate left to right; converting x to int throws before g or f runs. Catch prints N. Compound assignment saves old i=2 before RHS sets i=5, then stores 2+5=7. GN evaluates an argument after abrupt completion; N:10 uses updated i twice; FN calls f despite failure.

C wrongly rejects legal unboxing at the call site; only execution fails and the catch handles it. Separate abrupt argument evaluation from the later compound assignment, which saves the original left value.

### Пояснение (Русский)
Аргументы вычисляются слева направо; распаковка x вызывает исключение до g и f. catch печатает N. Составное присваивание сохраняет старое i=2 до того, как RHS присвоит i=5, затем записывает 2+5=7. GN вычисляет аргумент после исключения; N:10 дважды использует новое i; FN вызывает f вопреки сбою.

C ошибочно запрещает допустимый unboxing на call site; сбой только при выполнении, catch обрабатывает его. Отделяйте abrupt argument evaluation от последующего compound assignment, сохраняющего исходное значение слева.

**Verification expectation:** "N:7"; normal completion.
