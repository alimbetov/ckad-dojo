# J01 — Exam-style answers and bilingual explanations

Sources: [JLS 25](https://docs.oracle.com/javase/specs/jls/se25/html/), [JLS §5](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html), [JLS §15](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html), [JLS §16](https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html), [Java 25 API](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/package-summary.html). Status AUTHORED; actual CI evidence pending.

## OCP25-J01-043

**Correct answer: D — -1:3**

**Difficulty:** L3 · **Rule:** JLS 3.10.1, 15.15.4

### Explanation (English)
Hex int literal has all 32 bits set, hence -1. Unsigned shift by 30 retains two one bits, giving 3. The decimal unsigned magnitude is not the int value; signed shift would retain -1; the literal is legal.

### Пояснение (Русский)
Шестнадцатеричный int содержит 32 единичных бита, то есть -1. Беззнаковый сдвиг на 30 оставляет две единицы, получается 3. Беззнаковый десятичный модуль не является значением int; знаковый сдвиг дал бы -1; литерал допустим.

**Verification expectation:** "-1:3"; normal completion.

---

## OCP25-J01-044

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Rule:** JLS 3.10.1

### Explanation (English)
The special decimal int literal 2147483648 is allowed only as the operand of unary minus. Assignment does not wrap an illegal literal; a long literal needs L, and no runtime exception occurs.

### Пояснение (Русский)
Особый десятичный int-литерал 2147483648 допустим только как операнд унарного минуса. Присваивание не исправляет недопустимый литерал; для long нужен L; до выполнения дело не доходит.

**Verification expectation:** Compile failure.

---

## OCP25-J01-045

**Correct answer: B — 65535:-1**

**Difficulty:** L3 · **Rule:** JLS 5.1.3, 15.16

### Explanation (English)
Narrowing to char keeps the low 16 bits, interpreted unsigned. Widening char to int yields 65535; narrowing to short interprets those bits as -1. Neither conversion is forbidden.

### Пояснение (Русский)
Сужение до char сохраняет младшие 16 бит без знака. Расширение до int даёт 65535; сужение до short интерпретирует эти биты как -1. Оба преобразования разрешены.

**Verification expectation:** "65535:-1"; normal completion.

---

## OCP25-J01-046

**Correct answer: C — true:false**

**Difficulty:** L3 · **Rule:** JLS 5.1.2, 15.21.1

### Explanation (English)
float cannot represent 16777217 exactly and rounds to 16777216. The first comparison promotes n to float, making them equal. The explicit cast back to int reveals lost precision. The three distractors miss either promotion or rounding.

### Пояснение (Русский)
float не представляет 16777217 точно и округляет до 16777216. Первое сравнение продвигает n до float, поэтому значения равны. Явное преобразование обратно в int обнаруживает потерю точности. Остальные варианты игнорируют продвижение или округление.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J01-047

**Correct answer: D — 1:-2147483648**

**Difficulty:** L3 · **Rule:** JLS 15.19

### Explanation (English)
A long shift masks distance to six bits, so 64 becomes 0. An int shift masks to five bits, so -1 becomes 31. The sign bit alone is MIN_VALUE; negative distances are legal.

### Пояснение (Русский)
Для long учитываются шесть младших бит расстояния: 64 превращается в 0. Для int пять бит: -1 превращается в 31. Один знаковый бит означает MIN_VALUE; отрицательный сдвиг допустим.

**Verification expectation:** "1:-2147483648"; normal completion.

---

## OCP25-J01-048

**Correct answer: A — 1:3**

**Difficulty:** L4 · **Rule:** JLS 15.22, 15.7

### Explanation (English)
Postfix returns 1 and updates n to 2; prefix updates to 3 and returns 3. Bitwise 1 & 3 is 1, and n is 3. 0/3 confuse the bitwise result; 1:2 misses the prefix side effect.

### Пояснение (Русский)
Постфикс возвращает 1 и меняет n на 2; префикс меняет n на 3 и возвращает 3. Побитовое 1 & 3 равно 1, n равно 3. 0/3 неверно вычисляют побитовый результат; 1:2 пропускает префиксный эффект.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J01-049

**Correct answer: B — true:0**

**Difficulty:** L4 · **Rule:** JLS 15.23, 15.24, 15.22.2

### Explanation (English)
& binds more tightly than ||, so the entire right operand is skipped by true ||. true:1 ignores short-circuit at the outer operator; false:1 contradicts OR with true; the boolean expression is legal.

### Пояснение (Русский)
& имеет более высокий приоритет, чем ||, поэтому true || пропускает весь правый операнд. true:1 игнорирует сокращение внешнего оператора; false:1 противоречит ИЛИ с true; выражение корректно.

**Verification expectation:** "true:0"; normal completion.

---

## OCP25-J01-050

**Correct answer: C — 3**

**Difficulty:** L4 · **Rule:** JLS 15.26.2, 5.6

### Explanation (English)
Compound assignment multiplies in double then narrows to int, truncating 3.5 to 3. 3.5 ignores int storage; 4 assumes rounding; plain n = n * 0.5 would fail but *= includes a cast.

### Пояснение (Русский)
Составное присваивание умножает в double и затем сужает до int, усекая 3.5 до 3. 3.5 игнорирует int; 4 предполагает округление; обычное n = n * 0.5 не компилируется, но *= включает преобразование.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J01-051

**Correct answer: D — 127**

**Difficulty:** L3 · **Rule:** JLS 5.2, 5.1.7

### Explanation (English)
Assignment permits narrowing a representable int constant followed by boxing to Byte. It is not arbitrary int-to-Byte conversion. -1 uses a different bit pattern; no cast exception occurs.

### Пояснение (Русский)
При присваивании разрешено сузить представимую int-константу и упаковать в Byte. Это не произвольное преобразование int в Byte. -1 имеет иной битовый шаблон; исключения приведения нет.

**Verification expectation:** "127"; normal completion.

---

## OCP25-J01-052

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Rule:** JLS 5.2

### Explanation (English)
Assignment does not combine int-to-long widening followed by boxing to Long. Use 1L. Neither output variant nor runtime exception can occur.

### Пояснение (Русский)
Присваивание не сочетает расширение int до long с последующей упаковкой в Long. Нужно 1L. Ни вывод, ни runtime-исключение невозможны.

**Verification expectation:** Compile failure.

---

## OCP25-J01-053

**Correct answer: B — Integer**

**Difficulty:** L4 · **Rule:** JLS 5.2, 5.1.7

### Explanation (English)
Boxing int to Integer followed by widening reference to Number is legal. getClass reports the actual class, not declared Number. No conversion to Long occurs.

### Пояснение (Русский)
Упаковка int в Integer с последующим расширением ссылки до Number допустима. getClass сообщает фактический класс, а не объявленный Number. Преобразования в Long нет.

**Verification expectation:** "Integer"; normal completion.

---

## OCP25-J01-054

**Correct answer: C — ClassCastException**

**Difficulty:** L4 · **Rule:** JLS 5.5, 5.1.6.3

### Explanation (English)
The reference cast is legal because Number can denote Long, but the actual object is Integer. Cast fails at runtime; it does not numerically convert wrapper values. The reference is non-null.

### Пояснение (Русский)
Приведение ссылки допустимо, поскольку Number может обозначать Long, но фактический объект Integer. Возникает исключение при выполнении; числового преобразования обёрток нет. Ссылка ненулевая.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J01-055

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Rule:** JLS 15.21.3

### Explanation (English)
Both operands are references of unrelated final wrapper classes; neither is cast-convertible to the other. Numeric promotion is not applied to two numeric wrapper references for ==. equals would compile and return false.

### Пояснение (Русский)
Оба операнда — ссылки на несвязанные финальные классы-обёртки; ни один не приводится к другому. Для == двух числовых ссылок числовое продвижение не применяется. equals скомпилировался бы и вернул false.

**Verification expectation:** Compile failure.

---

## OCP25-J01-056

**Correct answer: A — true:false**

**Difficulty:** L4 · **Rule:** JLS 15.21.1, 5.1.8

### Explanation (English)
The first comparison unboxes Long and promotes int to long. equals receives an Integer from boxing the argument, and Long.equals requires Long. The expression is legal; the two comparisons use different rules.

### Пояснение (Русский)
Первое сравнение распаковывает Long и продвигает int до long. equals получает Integer после упаковки аргумента, а Long.equals требует Long. Выражение допустимо; правила сравнений различаются.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J01-057

**Correct answer: B — Double:2.0**

**Difficulty:** L4 · **Rule:** JLS 15.25.2

### Explanation (English)
Numeric conditional unboxes and promotes to double, then boxes into Double for Number assignment. False selects the second branch; Double.toString renders 2.0. The target Number does not make this a reference conditional.

### Пояснение (Русский)
Числовое условное выражение распаковывает и продвигает до double, затем упаковывает в Double при присваивании Number. false выбирает вторую ветку; Double.toString выводит 2.0. Целевой Number не делает выражение ссылочным.

**Verification expectation:** "Double:2.0"; normal completion.

---

## OCP25-J01-058

**Correct answer: C — DO**

**Difficulty:** L5 · **Rule:** JLS 15.25.2, 15.12

### Explanation (English)
The mixed numeric conditional has primitive double type, selecting f(double) by identity. f(a) selects Object by strict reference widening before loose unboxing-to-double. OD reverses both; DD misses strict invocation priority; OO ignores conditional promotion.

### Пояснение (Русский)
Смешанное числовое условие имеет примитивный тип double, выбирается f(double). Для f(a) строгая фаза расширения ссылки до Object предшествует распаковке с расширением до double. OD меняет порядок; DD игнорирует фазы; OO пропускает продвижение условного выражения.

**Verification expectation:** "DO"; normal completion.

---

## OCP25-J01-059

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Rule:** JLS 14.4.1

### Explanation (English)
An array initializer without an explicit array creation expression cannot initialize var. Use var a = new int[]{1,2,3}; or int[] a = {1,2,3};. No array or exception is produced by the invalid source.

### Пояснение (Русский)
Инициализатор массива без явного создания массива не может инициализировать var. Используйте var a = new int[]{1,2,3}; или int[] a = {1,2,3};. Некорректный код не создаёт массив и не выбрасывает runtime-исключение.

**Verification expectation:** Compile failure.

---

## OCP25-J01-060

**Correct answer: A — true**

**Difficulty:** L3 · **Rule:** JLS 14.4.1, 15.25.3

### Explanation (English)
The cast expression has type String, so var can infer String even though the value is null. Reference comparison with null is safe and true. var s = null alone would fail.

### Пояснение (Русский)
Выражение приведения имеет тип String, поэтому var выводит String даже при значении null. Сравнение ссылки с null безопасно и истинно. Только var s = null не скомпилировалось бы.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J01-061

**Correct answer: B — 55**

**Difficulty:** L4 · **Rule:** JLS 16, 15.23

### Explanation (English)
The left operand is constant true, so the assignment executes. Definite assignment rules for conditional AND establish n assigned after the expression on both possible outcomes here. The if body prints 5 and the subsequent print prints 5.

### Пояснение (Русский)
Левый операнд — константа true, присваивание выполняется. Правила definite assignment для && устанавливают, что n присвоено после выражения при обоих возможных исходах здесь. Тело if и последующий print выводят по 5.

**Verification expectation:** "55"; normal completion.

---

## OCP25-J01-062

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Rule:** JLS 16, 15.24

### Explanation (English)
If b is true, || skips the assignment but enters the body. The compiler cannot establish n is definitely assigned. Local int has no default value; the program never reaches runtime.

### Пояснение (Русский)
При b=true оператор || пропускает присваивание, но входит в тело if. Компилятор не может доказать присваивание n. У локального int нет значения по умолчанию; выполнения не будет.

**Verification expectation:** Compile failure.

---

## OCP25-J01-063

**Correct answer: D — 66:A1**

**Difficulty:** L3 · **Rule:** JLS 15.18.1, 5.1.11

### Explanation (English)
Before encountering String, char plus int promotes to int and adds 65+1. After the colon string, c and 1 concatenate. Other results confuse char arithmetic and String concatenation.

### Пояснение (Русский)
До появления String char и int продвигаются до int и складываются: 65+1. После строкового двоеточия c и 1 конкатенируются. Остальные варианты смешивают арифметику char и конкатенацию.

**Verification expectation:** "66:A1"; normal completion.

---

## OCP25-J01-064

**Correct answer: A — null1, followed by NullPointerException**

**Difficulty:** L4 · **Rule:** JLS 15.18.1, 5.1.11

### Explanation (English)
String conversion of a null reference yields the text null, so first line prints null1. Calling an instance method on null then throws. No default length exists, and concatenation itself is legal.

### Пояснение (Русский)
Строковое преобразование null даёт текст null, поэтому сначала выводится null1. Вызов метода экземпляра на null затем выбрасывает исключение. Длины по умолчанию нет; конкатенация допустима.

**Verification expectation:** "null1" then NullPointerException.

---

## OCP25-J01-065

**Correct answer: B — NullPointerException**

**Difficulty:** L4 · **Rule:** String.valueOf API; JLS 15.12.2.5

### Explanation (English)
The most specific applicable overload is valueOf(char[]), because char[] is a subtype of Object. The char[] overload rejects null. Casting null to Object would choose valueOf(Object) and return "null". No ambiguity exists.

### Пояснение (Русский)
Наиболее специфичная применимая перегрузка — valueOf(char[]), поскольку char[] является подтипом Object. Эта перегрузка не принимает null. Приведение null к Object выбрало бы valueOf(Object), возвращающий "null". Неоднозначности нет.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J01-066

**Correct answer: C — Compilation fails due to ambiguity**

**Difficulty:** L4 · **Rule:** PrintStream.print API; JLS 15.12.2.5

### Explanation (English)
print(String) and print(char[]) are both applicable, but neither parameter type is more specific than the other. print(Object) is less specific. An explicit cast resolves the ambiguity; no output occurs.

### Пояснение (Русский)
print(String) и print(char[]) обе применимы, но ни один тип параметра не специфичнее другого. print(Object) менее специфичен. Явное приведение устраняет неоднозначность; вывода нет.

**Verification expectation:** Compile failure.

---

## OCP25-J01-067

**Correct answer: D — 2:0**

**Difficulty:** L3 · **Rule:** String.indexOf, lastIndexOf APIs

### Explanation (English)
Forward search begins at index 1 and finds aba at 2. Backward search considers start positions at most 1 and finds aba at 0. Overlap is allowed; other options reverse directions or omit a match.

### Пояснение (Русский)
Прямой поиск начинается с индекса 1 и находит aba на 2. Обратный поиск рассматривает начальные позиции не больше 1 и находит aba на 0. Перекрытие допустимо; остальные варианты меняют направления или пропускают совпадение.

**Verification expectation:** "2:0"; normal completion.

---

## OCP25-J01-068

**Correct answer: A — 0, followed by IndexOutOfBoundsException**

**Difficulty:** L3 · **Rule:** String.substring API

### Explanation (English)
substring(length) returns empty String, so 0 prints. The second call has start greater than end and throws an IndexOutOfBoundsException (a subclass is allowed). The first call is valid; indices are checked at runtime.

### Пояснение (Русский)
substring(length) возвращает пустую строку, поэтому печатается 0. Во втором вызове начало больше конца, возникает IndexOutOfBoundsException (возможен подкласс). Первый вызов корректен; индексы проверяются при выполнении.

**Verification expectation:** "0" then IndexOutOfBoundsException.

---

## OCP25-J01-069

**Correct answer: B — aXbX:XXXX**

**Difficulty:** L4 · **Rule:** String.replace, replaceAll APIs

### Explanation (English)
replace(CharSequence, CharSequence) treats dot literally. replaceAll interprets dot as a regex matching each non-line-terminator character here. Other options reverse or conflate literal and regex semantics.

### Пояснение (Русский)
replace(CharSequence, CharSequence) трактует точку буквально. replaceAll трактует точку как регулярное выражение, здесь совпадающее с каждым символом. Остальные варианты меняют местами или смешивают семантику.

**Verification expectation:** "aXbX:XXXX"; normal completion.

---

## OCP25-J01-070

**Correct answer: C — 3:1**

**Difficulty:** L4 · **Rule:** String.trim, strip APIs

### Explanation (English)
EM SPACE U+2003 is Unicode whitespace according to Character.isWhitespace but exceeds U+0020. trim only removes code units at most U+0020 from ends; strip uses whitespace classification. Other options treat them as equivalent or reverse them.

### Пояснение (Русский)
EM SPACE U+2003 считается пробельным по Character.isWhitespace, но больше U+0020. trim удаляет по краям только кодовые единицы не больше U+0020; strip использует классификацию пробелов. Остальные варианты приравнивают или меняют методы местами.

**Verification expectation:** "3:1"; normal completion.

---

## OCP25-J01-071

**Correct answer: D — false:true**

**Difficulty:** L3 · **Rule:** String.isBlank, isEmpty API

### Explanation (English)
The string contains three characters, so it is not empty, but each is whitespace, so it is blank. Other choices confuse zero length with whitespace-only content.

### Пояснение (Русский)
Строка содержит три символа, поэтому не пуста, но каждый символ пробельный, значит isBlank истинно. Остальные варианты смешивают нулевую длину и пробельное содержимое.

**Verification expectation:** "false:true"; normal completion.

---

## OCP25-J01-072

**Correct answer: A — 3:4**

**Difficulty:** L4 · **Rule:** String.split API

### Explanation (English)
With zero/default limit, trailing empty strings are discarded but interior empty strings remain. Negative limit preserves all fields including the final empty string. Other options either discard interior empty fields or mishandle the trailing one.

### Пояснение (Русский)
При нулевом/стандартном limit конечные пустые строки отбрасываются, внутренние сохраняются. Отрицательный limit сохраняет все поля, включая последнее пустое. Остальные варианты теряют внутреннее поле или неверно учитывают последнее.

**Verification expectation:** "3:4"; normal completion.

---

## OCP25-J01-073

**Correct answer: B — aZ**

**Difficulty:** L3 · **Rule:** StringBuilder.delete, insert APIs

### Explanation (English)
delete clamps an end index beyond length to the current length. It removes b and c; insert at the new end appends Z. The oversized end alone does not cause failure; start would be checked.

### Пояснение (Русский)
delete ограничивает конечный индекс текущей длиной, если он больше длины. Удаляются b и c; вставка в новый конец добавляет Z. Завышенный конечный индекс сам по себе не вызывает исключения; начальный проверяется.

**Verification expectation:** "aZ"; normal completion.

---

## OCP25-J01-074

**Correct answer: C — 4:0**

**Difficulty:** L4 · **Rule:** StringBuilder.setLength, charAt APIs

### Explanation (English)
Growing setLength pads with null characters U+0000, not spaces or null references. Index 3 is now valid, and casting the char to int yields 0. Capacity is distinct from length.

### Пояснение (Русский)
При увеличении setLength добавляет символы U+0000, а не пробелы или ссылки null. Индекс 3 теперь допустим, преобразование char в int даёт 0. Ёмкость отличается от длины.

**Verification expectation:** "4:0"; normal completion.

---

## OCP25-J01-075

**Correct answer: D — bc:dcba**

**Difficulty:** L4 · **Rule:** StringBuilder.substring API

### Explanation (English)
substring returns a String snapshot bc and does not mutate builder. reverse mutates builder to dcba but cannot change the String. Other options assume a live view, immutability of builder or invalid return type.

### Пояснение (Русский)
substring возвращает строковый снимок bc и не изменяет builder. reverse меняет builder на dcba, но не может изменить String. Остальные варианты предполагают живое представление, неизменяемость builder или неверный тип результата.

**Verification expectation:** "bc:dcba"; normal completion.

---

## OCP25-J01-076

**Correct answer: A — AB#**

**Difficulty:** L4 · **Rule:** JLS 3.10.6, 3.10.7

### Explanation (English)
Text block incidental indentation is removed first. The line continuation escape removes the first newline, while the final newline before the closing delimiter remains. No space is added. Replacing newline produces AB#.

### Пояснение (Русский)
Сначала удаляются служебные отступы текстового блока. Escape продолжения строки удаляет первый перевод строки, а последний перед закрывающим разделителем сохраняется. Пробел не добавляется. После замены получается AB#.

**Verification expectation:** "AB#"; normal completion.

---

## OCP25-J01-077

**Correct answer: B — 3:32**

**Difficulty:** L4 · **Rule:** JLS 3.10.6, 3.10.7

### Explanation (English)
The explicit \s escape produces one space after indentation stripping. Content is X, space, newline. Other options omit the space/newline or mistake space for NUL.

### Пояснение (Русский)
Явный escape \s создаёт пробел после удаления служебных отступов. Содержимое — X, пробел, перевод строки. Остальные варианты пропускают пробел/перевод строки или путают пробел с NUL.

**Verification expectation:** "3:32"; normal completion.

---

## OCP25-J01-078

**Correct answer: C — -2:-3:2**

**Difficulty:** L3 · **Rule:** Math.floorDiv, floorMod API; JLS 15.17

### Explanation (English)
Ordinary division truncates toward zero (-2). floorDiv rounds toward negative infinity (-3). floorMod is -7 - (-3*3) = 2. The other choices confuse floor arithmetic with truncating division/remainder.

### Пояснение (Русский)
Обычное деление усекает к нулю (-2). floorDiv округляет к минус бесконечности (-3). floorMod равно -7 - (-3*3) = 2. Остальные варианты путают floor-арифметику с усечением и обычным остатком.

**Verification expectation:** "-2:-3:2"; normal completion.

---

## OCP25-J01-079

**Correct answer: D — -2:3:0**

**Difficulty:** L5 · **Rule:** Math.round API; JLS 15.17.2

### Explanation (English)
Math.round chooses nearest integer, ties toward positive infinity: -2 and 3. Floating zero/zero is NaN, and narrowing NaN to int yields zero. Distractors use ties away from zero, ties-to-even, or integer division rules.

### Пояснение (Русский)
Math.round выбирает ближайшее целое, при равенстве — к плюс бесконечности: -2 и 3. Вещественное 0/0 даёт NaN, сужение NaN до int даёт ноль. Остальные варианты применяют округление от нуля, к чётному или правила целочисленного деления.

**Verification expectation:** "-2:3:0"; normal completion.

---

## OCP25-J01-080

**Correct answer: D — N:7**

**Difficulty:** L5 · **Rule:** JLS 15.7.4, 15.26.2, 5.1.8

### Explanation (English)
Arguments evaluate left to right; converting x to int throws before g or f runs. Catch prints N. Compound assignment saves old i=2 before RHS sets i=5, then stores 2+5=7. GN evaluates an argument after abrupt completion; N:10 uses updated i twice; FN calls f despite failure.

### Пояснение (Русский)
Аргументы вычисляются слева направо; распаковка x вызывает исключение до g и f. catch печатает N. Составное присваивание сохраняет старое i=2 до того, как RHS присвоит i=5, затем записывает 2+5=7. GN вычисляет аргумент после исключения; N:10 дважды использует новое i; FN вызывает f вопреки сбою.

**Verification expectation:** "N:7"; normal completion.
