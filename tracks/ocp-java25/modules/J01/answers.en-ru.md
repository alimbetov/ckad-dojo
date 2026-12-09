# J01 — Answer key and detailed explanations

Read only after attempting the question bank. Correct answers are English; explanations are English and Russian.

## OCP25-J01-001

**Correct answer: A — 3**

### Explanation (English)
Both operands are int. Integer division truncates toward zero. B would require a floating-point operand; C is rounding, not truncation; D is wrong because the expression is legal.

### Пояснение (Русский)
Оба операнда int. Целочисленное деление отбрасывает дробную часть по направлению к нулю. B требует вещественного операнда; C предполагает округление, а не усечение; D неверен: выражение корректно.

---

## OCP25-J01-002

**Correct answer: B — -1**

### Explanation (English)
The quotient is -2, so the remainder is -7 - (-2 * 3) = -1. A and D have the wrong magnitude; C incorrectly assumes a nonnegative remainder.

### Пояснение (Русский)
Частное равно -2, остаток равен -7 - (-2 * 3) = -1. A и D имеют неверный модуль; C ошибочно предполагает неотрицательный остаток.

---

## OCP25-J01-003

**Correct answer: C — Compilation fails**

### Explanation (English)
Binary numeric promotion converts b to int; the result is int, and the nonconstant expression cannot be implicitly narrowed to byte. A/B assume assignment succeeds; D confuses a compile-time error with an exception.

### Пояснение (Русский)
При бинарном числовом продвижении b преобразуется в int; результат int, а неконстантное выражение нельзя неявно сузить до byte. A/B предполагают успешное присваивание; D путает ошибку компиляции с исключением.

---

## OCP25-J01-004

**Correct answer: D — -128**

### Explanation (English)
Compound assignment includes an implicit narrowing conversion back to byte. 128 becomes -128. A exceeds the byte range; B ignores the update; C overlooks the special compound-assignment rule.

### Пояснение (Русский)
Составное присваивание включает неявное сужение обратно до byte. 128 превращается в -128. A выходит за диапазон byte; B игнорирует изменение; C не учитывает особое правило составного присваивания.

---

## OCP25-J01-005

**Correct answer: A, C — byte x = 127;; final int n = 12; byte z = n;**

### Explanation (English)
A and C use representable integral constant expressions. B exceeds byte's maximum. D uses a non-final variable, so its expression is not a constant expression eligible for assignment narrowing. Each option is independent.

### Пояснение (Русский)
A и C используют целочисленные константные выражения в диапазоне byte. B превышает максимум. D использует переменную без final, поэтому выражение не является константным для неявного сужения. Варианты независимы.

---

## OCP25-J01-006

**Correct answer: B — -294967296**

### Explanation (English)
Both multiplication operands are int. Overflow occurs before widening to long; 4,000,000,000 minus 2^32 equals -294,967,296. A would result from 2L; C/D incorrectly assume overflow is rejected or checked.

### Пояснение (Русский)
Оба операнда умножения int. Переполнение происходит до расширения в long: 4 000 000 000 минус 2^32 равно -294 967 296. A получится при 2L; C/D ошибочно предполагают проверку переполнения.

---

## OCP25-J01-007

**Correct answer: B — -3**

### Explanation (English)
Casting a finite floating-point value to int truncates toward zero within range. A is floor, C loses the sign, and D ignores the explicit cast.

### Пояснение (Русский)
Явное преобразование конечного вещественного значения в int в пределах диапазона усекает к нулю. A соответствует floor, C теряет знак, D игнорирует явное преобразование.

---

## OCP25-J01-008

**Correct answer: B — 6:4**

### Explanation (English)
The left operand produces 2 and increments i to 3. The right increments i to 4 and produces 4. Thus x=6 and i=4. A/D miscount operand values; C misses the second increment.

### Пояснение (Русский)
Левый операнд возвращает 2 и увеличивает i до 3. Правый сначала увеличивает i до 4 и возвращает 4. Следовательно, x=6, i=4. A/D неверно вычисляют операнды; C пропускает второе увеличение.

---

## OCP25-J01-009

**Correct answer: A — false:0**

### Explanation (English)
&& short-circuits when the left operand is false. The increment is skipped. B would occur with boolean &, C contradicts the false left operand, D is incorrect because both operands are boolean.

### Пояснение (Русский)
&& не вычисляет правый операнд, если левый false. Увеличение пропущено. B получилось бы с логическим &, C противоречит false слева, D неверен: оба операнда boolean.

---

## OCP25-J01-010

**Correct answer: C — true:1**

### Explanation (English)
With boolean operands, | evaluates both sides and performs logical OR. n becomes 1; the result is true. A describes ||, B is not OR, D ignores the valid boolean form of |.

### Пояснение (Русский)
Для операндов boolean оператор | вычисляет обе стороны и выполняет логическое ИЛИ. n становится 1, результат true. A описывает ||, B не соответствует ИЛИ, D игнорирует допустимую логическую форму |.

---

## OCP25-J01-011

**Correct answer: B — 1**

### Explanation (English)
For an int left operand only the lowest five bits of the shift distance are used. 32 becomes 0, so 1 is unchanged. A assumes all bits are shifted out; C treats the operand as long; D is not a Java restriction.

### Пояснение (Русский)
Для левого операнда int учитываются только младшие пять бит величины сдвига. 32 превращается в 0, поэтому 1 не меняется. A предполагает потерю всех бит; C трактует операнд как long; D не является ограничением Java.

---

## OCP25-J01-012

**Correct answer: C — 2147483647**

### Explanation (English)
Unsigned right shift inserts zero at the high bit. All 31 remaining bits are ones, producing Integer.MAX_VALUE. A describes signed >>; B discards too many bits; D has the sign bit set.

### Пояснение (Русский)
Беззнаковый сдвиг вправо заполняет старший бит нулём. Остальные 31 бит равны единице: Integer.MAX_VALUE. A описывает знаковый >>; B теряет лишние биты; D содержит установленный знаковый бит.

---

## OCP25-J01-013

**Correct answer: D — NullPointerException**

### Explanation (English)
Assignment unboxes the Integer reference. Unboxing null throws NullPointerException. A confuses it with primitive field defaults; B cannot be stored in int; C is wrong because unboxing is legal at compile time.

### Пояснение (Русский)
Присваивание распаковывает ссылку Integer. Распаковка null вызывает NullPointerException. A путает это со значением поля по умолчанию; B нельзя хранить в int; C неверен: распаковка допустима при компиляции.

---

## OCP25-J01-014

**Correct answer: A — true**

### Explanation (English)
Boxing constant int values in -128..127 guarantees identical references for repeated boxing of that value. B/C ignore the guaranteed range. D is wrong because reference equality is valid.

### Пояснение (Русский)
Упаковка константных int в диапазоне -128..127 гарантирует идентичность ссылок при повторной упаковке значения. B/C игнорируют гарантированный диапазон. D неверен: сравнение ссылок допустимо.

---

## OCP25-J01-015

**Correct answer: C — a.equals(b) is true**

### Explanation (English)
Integer.equals compares int values. Reference reuse for 1000 is not guaranteed, so neither A nor B is portable. D is false because boxing 1000 produces non-null references.

### Пояснение (Русский)
Integer.equals сравнивает значения int. Повторное использование ссылки для 1000 не гарантировано, поэтому ни A, ни B не переносимы. D неверен: упаковка 1000 создаёт ненулевые ссылки.

---

## OCP25-J01-016

**Correct answer: B — false**

### Explanation (English)
Integer.equals requires the argument to be an Integer with the same value. Long is a different wrapper class. A treats equals as numeric promotion; C/D are wrong because equals accepts Object and handles mismatched types.

### Пояснение (Русский)
Integer.equals требует Integer с тем же значением. Long — другой класс-обёртка. A ошибочно применяет числовое продвижение к equals; C/D неверны: equals принимает Object и обрабатывает несовпадение типов.

---

## OCP25-J01-017

**Correct answer: A, D — var x = 10;; var name = "Java";**

### Explanation (English)
A and D have initializers with inferable types. B has only the null type, and C lacks an initializer. var requires a suitable initializer and is not dynamically typed.

### Пояснение (Русский)
A и D имеют инициализаторы, из которых выводится тип. B содержит только null-тип, C не имеет инициализатора. var требует подходящий инициализатор и не означает динамическую типизацию.

---

## OCP25-J01-018

**Correct answer: C — Compilation fails**

### Explanation (English)
var infers int from the initializer, and later assignment of double requires explicit narrowing. A assumes a changing type; B assumes implicit truncation; D confuses compile-time checking with runtime casting.

### Пояснение (Русский)
var выводит int из инициализатора; последующее присваивание double требует явного сужения. A предполагает смену типа; B — неявное усечение; D путает проверку компилятором с runtime-приведением.

---

## OCP25-J01-019

**Correct answer: C — Compilation fails**

### Explanation (English)
A local variable must be definitely assigned before being read. A applies field defaults to locals; B cannot be an int; D is not a runtime issue.

### Пояснение (Русский)
Локальная переменная должна быть определённо инициализирована перед чтением. A переносит значения полей по умолчанию на локальные переменные; B не может быть int; D неверно относит проблему к выполнению.

---

## OCP25-J01-020

**Correct answer: B — Java**

### Explanation (English)
String is immutable. concat returns a result but the reference s was not reassigned. A assumes mutation, C ignores the original string, D is wrong because ignoring a return value is legal.

### Пояснение (Русский)
String неизменяем. concat возвращает результат, но ссылка s не переназначена. A предполагает изменение объекта, C игнорирует исходную строку, D неверен: результат метода можно не использовать.

---

## OCP25-J01-021

**Correct answer: B — 3345**

### Explanation (English)
The left-associative + first adds 1 and 2, then concatenates "3", 4, and 5, producing "3345". A concatenates too early; C adds 4 and 5 incorrectly; D ignores the String operand.

### Пояснение (Русский)
Левоассоциативный + сначала складывает 1 и 2, затем конкатенирует "3", 4 и 5: "3345". A начинает конкатенацию слишком рано; C ошибочно складывает 4 и 5; D игнорирует строковый операнд.

---

## OCP25-J01-022

**Correct answer: A, C — a == b; a.equals(c)**

### Explanation (English)
The compile-time constant concatenation is interned, so a and b share a reference. new String creates a distinct object; equals compares contents. B and D compare distinct object identities.

### Пояснение (Русский)
Конкатенация констант вычисляется при компиляции и интернируется: a и b имеют общую ссылку. new String создаёт отдельный объект; equals сравнивает содержимое. B и D сравнивают разные объекты.

---

## OCP25-J01-023

**Correct answer: A — av**

### Explanation (English)
substring includes the start index and excludes the end index. Indices 1 and 2 are a and v. B includes index 3; C starts at index 0; D also uses the wrong case.

### Пояснение (Русский)
substring включает начальный индекс и исключает конечный. Индексы 1 и 2 — a и v. B включает индекс 3; C начинает с индекса 0; D также меняет регистр.

---

## OCP25-J01-024

**Correct answer: C — 4:6**

### Explanation (English)
strip removes surrounding whitespace from the returned String, leaving four characters. The original remains six characters. A/D assume mutation; B ignores strip's result.

### Пояснение (Русский)
strip удаляет окружающие пробельные символы в возвращаемой строке, оставляя четыре символа. Исходная строка сохраняет шесть. A/D предполагают изменение исходного объекта; B игнорирует результат strip.

---

## OCP25-J01-025

**Correct answer: B — 2:1**

### Explanation (English)
The supplementary Unicode character is encoded as a surrogate pair: two UTF-16 code units but one code point. A counts length as code points; C treats surrogate halves as separate code points; D reverses the measures.

### Пояснение (Русский)
Дополнительный символ Unicode представлен суррогатной парой: две кодовые единицы UTF-16, но одна кодовая точка. A считает length по кодовым точкам; C считает половины пары отдельными точками; D меняет меры местами.

---

## OCP25-J01-026

**Correct answer: C — cba**

### Explanation (English)
StringBuilder is mutable. append creates the contents abc in the same builder; reverse mutates it to cba. A omits reverse, B assumes immutability, D ignores the fluent return type.

### Пояснение (Русский)
StringBuilder изменяем. append формирует abc в том же объекте; reverse меняет содержимое на cba. A пропускает reverse, B предполагает неизменяемость, D игнорирует тип возвращаемого значения.

---

## OCP25-J01-027

**Correct answer: A — aXd**

### Explanation (English)
delete removes indices 1 and 2 (b and c), leaving ad. insert at index 1 produces aXd. B wrongly deletes d; C/D retain a deleted character.

### Пояснение (Русский)
delete удаляет индексы 1 и 2 (b и c), остаётся ad. insert по индексу 1 даёт aXd. B ошибочно удаляет d; C/D сохраняют удалённый символ.

---

## OCP25-J01-028

**Correct answer: D — false:true**

### Explanation (English)
StringBuilder does not override Object.equals for content equality. Distinct instances compare false; their String snapshots compare by contents and are equal. A/C assume builder content equality; B assumes String equality is identity.

### Пояснение (Русский)
StringBuilder не переопределяет Object.equals для сравнения содержимого. Разные экземпляры дают false; строки, полученные через toString, равны по содержимому. A/C предполагают сравнение содержимого builder; B ошибочно сравнивает строки по ссылке.

---

## OCP25-J01-029

**Correct answer: C — 4**

### Explanation (English)
Incidental indentation is stripped; the value is A, newline, B, newline. Four UTF-16 units. A ignores both newlines, B ignores the final newline, D retains incidental indentation.

### Пояснение (Русский)
Случайные отступы удаляются; значение состоит из A, перевода строки, B и перевода строки. Четыре единицы UTF-16. A игнорирует оба перевода строки, B — последний, D сохраняет служебные отступы.

---

## OCP25-J01-030

**Correct answer: D — ArithmeticException**

### Explanation (English)
Math.addExact checks overflow and throws ArithmeticException when the mathematical sum is outside int range. A is ordinary unchecked addition; B is saturation; C is wrong because the overload exists.

### Пояснение (Русский)
Math.addExact проверяет переполнение и выбрасывает ArithmeticException, если математическая сумма выходит за диапазон int. A соответствует обычному сложению; B предполагает насыщение; C неверен: перегрузка существует.
