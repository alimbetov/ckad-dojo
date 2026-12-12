# J01 — Answer key and detailed explanations

Read only after attempting the question bank. Correct answers are English; explanations are English and Russian.

## OCP25-J01-001

**Correct answer: A — 3**

**Difficulty:** L1

**Reference:** JLS 15.17.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17.2)

### Explanation (English)
Both operands are int. Integer division truncates toward zero. B would require a floating-point operand; C is rounding, not truncation; D is wrong because the expression is legal.

Contrast 7 / 2.0: the promoted double operands produce 3.5, whereas assigning 7 / 2 to double only widens the already truncated 3.

Try changing `7 / 2` to `(double) (7 / 2)`. Predict the result first.

Inside the parentheses both operands are integers, so dividing gives 3. The cast then converts 3 to 3.0. To obtain 3.5, move the cast to the dividend: (double) 7 / 2.

### Пояснение (Русский)
7 и 2 имеют тип int. Сначала Java делит эти два целых числа и отбрасывает дробную часть. Затем println получает уже готовую тройку. Ответ A. Вариант B получился бы при 7 / 2.0, вариант C требует округления вверх. Для D в этой строке нет ошибки компиляции.

Замени `7 / 2` на `(double) (7 / 2)` и предскажи результат.

Сначала вычисли выражение в скобках. Оба числа целые, поэтому 7 / 2 даёт 3. Приведение превращает эту тройку в 3.0. Если перенести приведение на первое число, (double) 7 / 2 даст 3.5.

---

## OCP25-J01-002

**Correct answer: B — -1**

**Difficulty:** L2

**Reference:** JLS 15.17.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17.3)

### Explanation (English)
The quotient is -2, so the remainder is -7 - (-2 * 3) = -1. A and D have the wrong magnitude; C incorrectly assumes a nonnegative remainder.

The remainder has the dividend's sign when nonzero: 7 % -3 is 1, not -1. The divisor's sign does not set the remainder sign.

### Пояснение (Русский)
Частное равно -2, остаток равен -7 - (-2 * 3) = -1. A и D имеют неверный модуль; C ошибочно предполагает неотрицательный остаток.

Ненулевой остаток имеет знак делимого: 7 % -3 равно 1, не -1. Знак делителя не определяет знак остатка.

---

## OCP25-J01-003

**Correct answer: C — Compilation fails**

**Difficulty:** L2

**Reference:** JLS 5.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.6)

### Explanation (English)
Binary numeric promotion converts b to int; the result is int, and the nonconstant expression cannot be implicitly narrowed to byte. A/B assume assignment succeeds; D confuses a compile-time error with an exception.

Even final byte b=100 would change the outcome: b+1 would be a representable constant expression, so byte c=b+1 would compile.

Try changing `byte b = 100;` to `final byte b = 100;`. Predict the result first.

A final byte initialized with a constant is a constant variable. Now b + 1 is an int constant expression whose value 101 fits in byte. The assignment compiles. The same reasoning would reject 128.

### Пояснение (Русский)
Для сложения Java расширяет значение b до int. Результат b + 1 тоже имеет тип int. Хотя человек видит значение 101, переменная b здесь может меняться, поэтому компилятор не разрешает автоматически записать сумму в byte. Ответ C. Ни 101 (A), ни −101 (B) не будут напечатаны. До исключения из D дело тоже не дойдёт.

Замени `byte b = 100;` на `final byte b = 100;` и предскажи результат.

Теперь компилятор знает значение b как константу. Выражение b + 1 по-прежнему имеет тип int, но его значение 101 известно заранее и помещается в byte. Поэтому присваивание разрешено. Для 128 это условие уже не выполнится.

---

## OCP25-J01-004

**Correct answer: D — -128**

**Difficulty:** L2

**Reference:** JLS 15.26.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.26.2)

### Explanation (English)
Compound assignment includes an implicit narrowing conversion back to byte. 128 becomes -128. A exceeds the byte range; B ignores the update; C overlooks the special compound-assignment rule.

The equivalent simple assignment requires a cast: b=(byte)(b+1). Plain b=b+1 is rejected. Arithmetic is int before narrowing.

### Пояснение (Русский)
Составное присваивание включает неявное сужение обратно до byte. 128 превращается в -128. A выходит за диапазон byte; B игнорирует изменение; C не учитывает особое правило составного присваивания.

Эквивалент простого присваивания требует cast: b=(byte)(b+1). Обычное b=b+1 отклоняется. Арифметика int до сужения.

---

## OCP25-J01-005

**Correct answer: A, C — byte x = 127;; final int n = 12; byte z = n;**

**Difficulty:** L3

**Reference:** JLS 5.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.2)

### Explanation (English)
A and C use representable integral constant expressions. B exceeds byte's maximum. D uses a non-final variable, so its expression is not a constant expression eligible for assignment narrowing. Each option is independent.

A final int initialized by a method call is not necessarily a constant variable. For example final int n=Integer.parseInt("12"); byte z=n; fails.

### Пояснение (Русский)
A и C используют целочисленные константные выражения в диапазоне byte. B превышает максимум. D использует переменную без final, поэтому выражение не является константным для неявного сужения. Варианты независимы.

Final int с инициализатором-вызовом метода не обязательно constant variable. Например final int n=Integer.parseInt("12"); byte z=n; не компилируется.

---

## OCP25-J01-006

**Correct answer: B — -294967296**

**Difficulty:** L3

**Reference:** JLS 15.17.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.17.1)

### Explanation (English)
Both multiplication operands are int. Overflow occurs before widening to long; 4,000,000,000 minus 2^32 equals -294,967,296. A would result from 2L; C/D incorrectly assume overflow is rejected or checked.

Casting either operand to long before multiplication fixes the overflow; (long)(2_000_000_000*2) is too late.

### Пояснение (Русский)
Оба операнда умножения int. Переполнение происходит до расширения в long: 4 000 000 000 минус 2^32 равно -294 967 296. A получится при 2L; C/D ошибочно предполагают проверку переполнения.

Cast любого операнда к long до умножения устраняет переполнение; (long)(2_000_000_000*2) слишком поздно.

---

## OCP25-J01-007

**Correct answer: B — -3**

**Difficulty:** L1

**Reference:** JLS 5.1.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.3)

### Explanation (English)
Casting a finite floating-point value to int truncates toward zero within range. A is floor, C loses the sign, and D ignores the explicit cast.

Compare (int)3.9=3 and (int)-3.9=-3; truncation is toward zero in both directions, not floor.

### Пояснение (Русский)
Явное преобразование конечного вещественного значения в int в пределах диапазона усекает к нулю. A соответствует floor, C теряет знак, D игнорирует явное преобразование.

Сравните (int)3.9=3 и (int)-3.9=-3; усечение в обоих направлениях к нулю, не floor.

---

## OCP25-J01-008

**Correct answer: B — 6:4**

**Difficulty:** L3

**Reference:** JLS 15.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.7.1)

### Explanation (English)
The left operand produces 2 and increments i to 3. The right increments i to 4 and produces 4. Thus x=6 and i=4. A/D miscount operand values; C misses the second increment.

A common false trace uses the old value 3 for ++i; prefix increments before producing its expression value, unlike i++.

### Пояснение (Русский)
Левый операнд возвращает 2 и увеличивает i до 3. Правый сначала увеличивает i до 4 и возвращает 4. Следовательно, x=6, i=4. A/D неверно вычисляют операнды; C пропускает второе увеличение.

Типичная неверная трасса использует прежнее 3 для ++i; prefix сначала увеличивает, затем выдаёт значение, в отличие от i++.

---

## OCP25-J01-009

**Correct answer: A — false:0**

**Difficulty:** L2

**Reference:** JLS 15.23 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.23)

### Explanation (English)
&& short-circuits when the left operand is false. The increment is skipped. B would occur with boolean &, C contradicts the false left operand, D is incorrect because both operands are boolean.

Changing && to & evaluates ++n but still produces false, so the result would be false:1. The truth value alone does not reveal side effects.

### Пояснение (Русский)
&& не вычисляет правый операнд, если левый false. Увеличение пропущено. B получилось бы с логическим &, C противоречит false слева, D неверен: оба операнда boolean.

Замена && на & вычисляет ++n, но результат boolean остаётся false: вывод false:1. По одному boolean нельзя судить о side effects.

---

## OCP25-J01-010

**Correct answer: C — true:1**

**Difficulty:** L2

**Reference:** JLS 15.22.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.22.2)

### Explanation (English)
With boolean operands, | evaluates both sides and performs logical OR. n becomes 1; the result is true. A describes ||, B is not OR, D ignores the valid boolean form of |.

Changing | to || keeps true but skips ++n, yielding true:0. Boolean | is eager even though the left operand already determines the truth value.

### Пояснение (Русский)
Для операндов boolean оператор | вычисляет обе стороны и выполняет логическое ИЛИ. n становится 1, результат true. A описывает ||, B не соответствует ИЛИ, D игнорирует допустимую логическую форму |.

Замена | на || сохраняет true, но пропускает ++n: true:0. Boolean | eager даже когда левая часть уже определяет результат.

---

## OCP25-J01-011

**Correct answer: B — 1**

**Difficulty:** L2

**Reference:** JLS 15.19 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.19)

### Explanation (English)
For an int left operand only the lowest five bits of the shift distance are used. 32 becomes 0, so 1 is unchanged. A assumes all bits are shifted out; C treats the operand as long; D is not a Java restriction.

Changing the left operand to 1L uses a six-bit mask, so 1L<<32 gives 4294967296L. Shift width depends on the left operand.

### Пояснение (Русский)
Для левого операнда int учитываются только младшие пять бит величины сдвига. 32 превращается в 0, поэтому 1 не меняется. A предполагает потерю всех бит; C трактует операнд как long; D не является ограничением Java.

Замена левого операнда на 1L использует маску из шести бит, 1L<<32 даёт 4294967296L. Ширина сдвига зависит от левого операнда.

---

## OCP25-J01-012

**Correct answer: C — 2147483647**

**Difficulty:** L2

**Reference:** JLS 15.19 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.19)

### Explanation (English)
Unsigned right shift inserts zero at the high bit. All 31 remaining bits are ones, producing Integer.MAX_VALUE. A describes signed >>; B discards too many bits; D has the sign bit set.

-1 >> 1 is still -1 because it copies the sign bit; >>> fills with zeros. Both results remain int.

### Пояснение (Русский)
Беззнаковый сдвиг вправо заполняет старший бит нулём. Остальные 31 бит равны единице: Integer.MAX_VALUE. A описывает знаковый >>; B теряет лишние биты; D содержит установленный знаковый бит.

-1 >> 1 остаётся -1, поскольку копирует sign bit; >>> заполняет нулями. Оба результата остаются int.

---

## OCP25-J01-013

**Correct answer: D — NullPointerException**

**Difficulty:** L2

**Reference:** JLS 5.1.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.8)

### Explanation (English)
Assignment unboxes the Integer reference. Unboxing null throws NullPointerException. A confuses it with primitive field defaults; B cannot be stored in int; C is wrong because unboxing is legal at compile time.

Printing the Integer reference itself can render null via print(Object); assigning to int necessarily unboxes. The target context matters.

### Пояснение (Русский)
Присваивание распаковывает ссылку Integer. Распаковка null вызывает NullPointerException. A путает это со значением поля по умолчанию; B нельзя хранить в int; C неверен: распаковка допустима при компиляции.

Печать ссылки Integer может дать null через print(Object); присваивание int обязательно распаковывает. Важен target context.

---

## OCP25-J01-014

**Correct answer: A — true**

**Difficulty:** L3

**Reference:** JLS 5.1.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.7)

### Explanation (English)
Boxing constant int values in -128..127 guarantees identical references for repeated boxing of that value. B/C ignore the guaranteed range. D is wrong because reference equality is valid.

This guarantee concerns repeated boxing of qualifying constant expressions, not arbitrary new Integer objects. Do not generalize it to every wrapper or every int value.

### Пояснение (Русский)
Упаковка константных int в диапазоне -128..127 гарантирует идентичность ссылок при повторной упаковке значения. B/C игнорируют гарантированный диапазон. D неверен: сравнение ссылок допустимо.

Гарантия касается повторного boxing подходящих constant expressions, не произвольных new Integer. Не обобщайте её на все wrapper или значения int.

---

## OCP25-J01-015

**Correct answer: C — a.equals(b) is true**

**Difficulty:** L3

**Reference:** JLS 5.1.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.7)

### Explanation (English)
Integer.equals compares int values. Reference reuse for 1000 is not guaranteed, so neither A nor B is portable. D is false because boxing 1000 produces non-null references.

The decisive word is guaranteed: an implementation may cache beyond the minimum range. Use equals for value equality, not an observed == result.

### Пояснение (Русский)
Integer.equals сравнивает значения int. Повторное использование ссылки для 1000 не гарантировано, поэтому ни A, ни B не переносимы. D неверен: упаковка 1000 создаёт ненулевые ссылки.

Ключевое слово guaranteed: реализация может кэшировать за пределами минимального диапазона. Для равенства значений используйте equals, не наблюдаемый ==.

---

## OCP25-J01-016

**Correct answer: B — false**

**Difficulty:** L2

**Reference:** Java SE 25 Integer (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Integer.html)

### Explanation (English)
Integer.equals requires the argument to be an Integer with the same value. Long is a different wrapper class. A treats equals as numeric promotion; C/D are wrong because equals accepts Object and handles mismatched types.

Integer.equals(Long.valueOf(5)) is a legal call because the parameter is Object, but equality returns false. Comparing unboxed int and long using == would return true.

### Пояснение (Русский)
Integer.equals требует Integer с тем же значением. Long — другой класс-обёртка. A ошибочно применяет числовое продвижение к equals; C/D неверны: equals принимает Object и обрабатывает несовпадение типов.

Integer.equals(Long.valueOf(5)) допустим, параметр Object, но результат false. Сравнение распакованных int и long через == дало бы true.

---

## OCP25-J01-017

**Correct answer: A, D — var x = 10;; var name = "Java";**

**Difficulty:** L2

**Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
A and D have initializers with inferable types. B has only the null type, and C lacks an initializer. var requires a suitable initializer and is not dynamically typed.

A cast can supply the missing initializer type: var y=(String)null; compiles and infers String. A bare null does not.

### Пояснение (Русский)
A и D имеют инициализаторы, из которых выводится тип. B содержит только null-тип, C не имеет инициализатора. var требует подходящий инициализатор и не означает динамическую типизацию.

Cast может задать отсутствующий тип initializer: var y=(String)null; компилируется с типом String. Один null — нет.

---

## OCP25-J01-018

**Correct answer: C — Compilation fails**

**Difficulty:** L2

**Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
var infers int from the initializer, and later assignment of double requires explicit narrowing. A assumes a changing type; B assumes implicit truncation; D confuses compile-time checking with runtime casting.

var x=1.0 would infer double and allow later assignment of 1.5. var x=1 cannot change its static type after inference.

### Пояснение (Русский)
var выводит int из инициализатора; последующее присваивание double требует явного сужения. A предполагает смену типа; B — неявное усечение; D путает проверку компилятором с runtime-приведением.

var x=1.0 вывел бы double и разрешил запись 1.5. var x=1 не меняет статический тип после вывода.

---

## OCP25-J01-019

**Correct answer: C — Compilation fails**

**Difficulty:** L2

**Reference:** JLS 16 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16)

### Explanation (English)
A local variable must be definitely assigned before being read. A applies field defaults to locals; B cannot be an int; D is not a runtime issue.

Compare a class instance field int x; it receives default 0. A local int x; requires definite assignment before every reachable read.

### Пояснение (Русский)
Локальная переменная должна быть определённо инициализирована перед чтением. A переносит значения полей по умолчанию на локальные переменные; B не может быть int; D неверно относит проблему к выполнению.

Сравните instance field int x; получает default 0. Локальная int x; требует definite assignment до каждого достижимого чтения.

---

## OCP25-J01-020

**Correct answer: B — Java**

**Difficulty:** L1

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
String is immutable. concat returns a result but the reference s was not reassigned. A assumes mutation, C ignores the original string, D is wrong because ignoring a return value is legal.

Writing s=s.concat("25") would update the variable to Java25, not mutate the original String object.

### Пояснение (Русский)
String неизменяем. concat возвращает результат, но ссылка s не переназначена. A предполагает изменение объекта, C игнорирует исходную строку, D неверен: результат метода можно не использовать.

Запись s=s.concat("25") обновила бы переменную до Java25, не изменила бы исходный String.

---

## OCP25-J01-021

**Correct answer: B — 3345**

**Difficulty:** L2

**Reference:** JLS 15.18.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.18.1)

### Explanation (English)
The left-associative + first adds 1 and 2, then concatenates "3", 4, and 5, producing "3345". A concatenates too early; C adds 4 and 5 incorrectly; D ignores the String operand.

Parentheses change the grouping: 1+2+"3"+(4+5) yields 339. Without them, the final additions are concatenation.

### Пояснение (Русский)
Левоассоциативный + сначала складывает 1 и 2, затем конкатенирует "3", 4 и 5: "3345". A начинает конкатенацию слишком рано; C ошибочно складывает 4 и 5; D игнорирует строковый операнд.

Скобки меняют группировку: 1+2+"3"+(4+5) даёт 339. Без них последние сложения — конкатенация.

---

## OCP25-J01-022

**Correct answer: A, C — a == b; a.equals(c)**

**Difficulty:** L3

**Reference:** JLS 15.29 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.29)

### Explanation (English)
The compile-time constant concatenation is interned, so a and b share a reference. new String creates a distinct object; equals compares contents. B and D compare distinct object identities.

c.intern()==a is true for this literal, but c==a is false. Interning returns the canonical reference, not a mutation of c.

### Пояснение (Русский)
Конкатенация констант вычисляется при компиляции и интернируется: a и b имеют общую ссылку. new String создаёт отдельный объект; equals сравнивает содержимое. B и D сравнивают разные объекты.

c.intern()==a true для этого литерала, но c==a false. Intern возвращает каноническую ссылку, не меняет c.

---

## OCP25-J01-023

**Correct answer: A — av**

**Difficulty:** L1

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
substring includes the start index and excludes the end index. Indices 1 and 2 are a and v. B includes index 3; C starts at index 0; D also uses the wrong case.

substring(3,3) is legal and empty; substring(3,1) throws IndexOutOfBoundsException. Both bounds are indices, not a starting index and length.

### Пояснение (Русский)
substring включает начальный индекс и исключает конечный. Индексы 1 и 2 — a и v. B включает индекс 3; C начинает с индекса 0; D также меняет регистр.

substring(3,3) допустим и пуст; substring(3,1) выбрасывает IndexOutOfBoundsException. Оба аргумента — индексы, не начало и длина.

---

## OCP25-J01-024

**Correct answer: C — 4:6**

**Difficulty:** L2

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
strip removes surrounding whitespace from the returned String, leaving four characters. The original remains six characters. A/D assume mutation; B ignores strip's result.

The returned String may be different from the original; only assignment changes which object s denotes. Here s=s.strip() would make both lengths 4.

### Пояснение (Русский)
strip удаляет окружающие пробельные символы в возвращаемой строке, оставляя четыре символа. Исходная строка сохраняет шесть. A/D предполагают изменение исходного объекта; B игнорирует результат strip.

Возвращаемая String может отличаться от исходной; только присваивание меняет ссылку s. Здесь s=s.strip() дало бы обе длины 4.

---

## OCP25-J01-025

**Correct answer: B — 2:1**

**Difficulty:** L3

**Reference:** Java SE 25 String (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html)

### Explanation (English)
The supplementary Unicode character is encoded as a surrogate pair: two UTF-16 code units but one code point. A counts length as code points; C treats surrogate halves as separate code points; D reverses the measures.

charAt(0) returns only the high surrogate, whereas codePointAt(0) returns the full code point U+1F600. length counts code units.

### Пояснение (Русский)
Дополнительный символ Unicode представлен суррогатной парой: две кодовые единицы UTF-16, но одна кодовая точка. A считает length по кодовым точкам; C считает половины пары отдельными точками; D меняет меры местами.

charAt(0) возвращает только high surrogate, codePointAt(0) — полную code point U+1F600. length считает code units.

---

## OCP25-J01-026

**Correct answer: C — cba**

**Difficulty:** L2

**Reference:** Java SE 25 StringBuilder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### Explanation (English)
StringBuilder is mutable. append creates the contents abc in the same builder; reverse mutates it to cba. A omits reverse, B assumes immutability, D ignores the fluent return type.

append and reverse both return the same builder; assigning their result to another variable creates an alias, not a copy.

### Пояснение (Русский)
StringBuilder изменяем. append формирует abc в том же объекте; reverse меняет содержимое на cba. A пропускает reverse, B предполагает неизменяемость, D игнорирует тип возвращаемого значения.

append и reverse возвращают тот же builder; присваивание результата другой переменной создаёт alias, не копию.

---

## OCP25-J01-027

**Correct answer: A — aXd**

**Difficulty:** L2

**Reference:** Java SE 25 StringBuilder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### Explanation (English)
delete removes indices 1 and 2 (b and c), leaving ad. insert at index 1 produces aXd. B wrongly deletes d; C/D retain a deleted character.

The end index is exclusive, and the later insert uses the shortened builder's indices. After delete, index 1 is immediately before d.

### Пояснение (Русский)
delete удаляет индексы 1 и 2 (b и c), остаётся ad. insert по индексу 1 даёт aXd. B ошибочно удаляет d; C/D сохраняют удалённый символ.

Конечный индекс исключён, последующий insert использует индексы укороченного builder. После delete индекс 1 непосредственно перед d.

---

## OCP25-J01-028

**Correct answer: D — false:true**

**Difficulty:** L3

**Reference:** Java SE 25 StringBuilder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html)

### Explanation (English)
StringBuilder does not override Object.equals for content equality. Distinct instances compare false; their String snapshots compare by contents and are equal. A/C assume builder content equality; B assumes String equality is identity.

StringBuilder.compareTo can compare content ordering, but equals still uses identity. Identical text does not establish builder equality.

### Пояснение (Русский)
StringBuilder не переопределяет Object.equals для сравнения содержимого. Разные экземпляры дают false; строки, полученные через toString, равны по содержимому. A/C предполагают сравнение содержимого builder; B ошибочно сравнивает строки по ссылке.

StringBuilder.compareTo сравнивает порядок содержимого, но equals остаётся identity. Одинаковый текст не устанавливает равенство builder.

---

## OCP25-J01-029

**Correct answer: C — 4**

**Difficulty:** L3

**Reference:** JLS 3.10.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html#jls-3.10.6)

### Explanation (English)
Incidental indentation is stripped; the value is A, newline, B, newline. Four UTF-16 units. A ignores both newlines, B ignores the final newline, D retains incidental indentation.

Closing delimiter placement matters: moving it immediately after B removes the final newline in this example, giving length 3.

### Пояснение (Русский)
Случайные отступы удаляются; значение состоит из A, перевода строки, B и перевода строки. Четыре единицы UTF-16. A игнорирует оба перевода строки, B — последний, D сохраняет служебные отступы.

Расположение закрывающего delimiter важно: перенос непосредственно после B убирает последний newline в примере, длина 3.

---

## OCP25-J01-030

**Correct answer: D — ArithmeticException**

**Difficulty:** L2

**Reference:** Java SE 25 Math (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)

### Explanation (English)
Math.addExact checks overflow and throws ArithmeticException when the mathematical sum is outside int range. A is ordinary unchecked addition; B is saturation; C is wrong because the overload exists.

Math.addExact differs from plain int addition: Integer.MAX_VALUE+1 wraps to MIN_VALUE without throwing. The exception is API-specific.

### Пояснение (Русский)
Math.addExact проверяет переполнение и выбрасывает ArithmeticException, если математическая сумма выходит за диапазон int. A соответствует обычному сложению; B предполагает насыщение; C неверен: перегрузка существует.

Math.addExact отличается от обычного int-сложения: Integer.MAX_VALUE+1 даёт MIN_VALUE без исключения. Исключение определяется API.
