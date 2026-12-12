# J01 — Java data types, operators, strings and text blocks

**Level:** foundational → advanced. **Target:** Java SE 25, no preview features. **Study time:** 4–6 hours, then 45–60 minutes for the bank. This is a provisional study module, not a verbatim Oracle exam objective. 

## Learning objectives / Цели обучения

EN: predict expression types, compile errors, exact results and exceptions; distinguish numeric promotion, boxing, identity, mutability and text block normalization.

RU: определять тип выражения, ошибки компиляции, точный результат и исключения; различать числовое продвижение, упаковку, идентичность, изменяемость и нормализацию текстовых блоков.

[Glossary / Словарь](glossary.en-ru.md)

## 1. Primitive types and numeric arithmetic
**EN:** Java has eight primitive types. Integral types are byte (8-bit signed), short (16-bit signed), int (32-bit signed), long (64-bit signed), char (16-bit unsigned UTF-16 code unit); float/double are IEEE 754 binary32/binary64; boolean has true/false only. An integer literal defaults to int when representable; L denotes long. Integer division truncates toward zero, remainder follows the dividend sign when nonzero. Integer overflow normally wraps modulo 2^n; Math.addExact checks overflow. Promote before multiplication when a long result is required.
**RU:** В Java восемь примитивных типов. Целочисленные byte, short, int и long имеют 8, 16, 32 и 64 знаковых бита соответственно; char — 16-битная беззнаковая кодовая единица UTF-16. float/double соответствуют IEEE 754 binary32/binary64; boolean принимает только true/false. Целочисленный литерал без суффикса обычно int; L задаёт long. Деление усекает к нулю, ненулевой остаток имеет знак делимого. Обычное целочисленное переполнение происходит по модулю 2^n; Math.addExact проверяет его. Для результата long расширяйте операнд до умножения.

| Expression | Result | Rule / Правило |
|---|---|---|
| 7 / 2 | 3 | Integer division / целочисленное деление |
| 7 / 2.0 | 3.5 | Floating-point division / вещественное деление |
| -7 % 3 | -1 | Sign of dividend / знак делимого |
| 2_000_000_000 * 2L | 4000000000L | Promote before multiplication / расширение до умножения |

## 2. Conversions and promotion
**EN:** Widening conversion is often implicit, but widening from large integral values to float/double can lose precision. Narrowing generally needs a cast; a representable int constant expression can be implicitly narrowed to byte, short or char in assignment contexts. Arithmetic involving byte/short/char typically promotes operands to int. Compound assignment contains an implicit conversion to the left-hand type, unlike simple assignment. Floating-to-int narrowing truncates toward zero within range.
**RU:** Расширение часто неявно, однако переход больших целых чисел в float/double может терять точность. Сужение обычно требует cast; константное int-выражение в допустимом диапазоне можно присвоить byte, short или char без cast. При арифметике byte/short/char обычно продвигаются до int. Составное присваивание включает неявное преобразование к типу левого операнда, в отличие от обычного. Преобразование вещественного числа в int в пределах диапазона усекает к нулю.

```java
byte x = 127;
x += 1;                 // -128
// x = x + 1;           // compilation error
final int n = 12;
byte y = n;             // constant expression
```

## 3. Operators
**EN:** Evaluate operand order separately from precedence. Java evaluates operands left to right; prefix ++ returns the updated value; postfix ++ returns the old value. && and || may skip the right operand. Boolean & and | evaluate both operands. For int shifts, only five low bits of the distance are used; for long, six. >> propagates the sign bit; >>> fills with zeros.
**RU:** Различайте порядок вычисления и приоритет операторов. Java вычисляет операнды слева направо; префиксный ++ возвращает обновлённое значение, постфиксный ++ — прежнее. && и || могут пропустить правый операнд, логические & и | вычисляют обе стороны. При сдвиге int учитываются пять младших бит расстояния, для long — шесть. >> сохраняет знак, >>> заполняет нулями.

## 4. Wrapper classes and null
**EN:** Boxing turns primitive values into wrapper references; unboxing extracts primitive values and fails on null. == on two wrapper references tests identity; equals on Integer checks type and value. Repeated boxing of constant int values -128..127 guarantees reference identity; do not rely on identity outside the guaranteed range.
**RU:** Boxing упаковывает примитив в объект-обёртку; unboxing извлекает примитив, а при null вызывает исключение. == для двух ссылок-обёрток проверяет идентичность; Integer.equals проверяет тип и значение. Для повторной упаковки константных int от -128 до 127 гарантируется идентичность ссылок; за пределами диапазона не полагайтесь на неё.

## 5. Variables and type inference
**EN:** Local variables need definite assignment before use. var infers a fixed static type from a suitable initializer; it is not a field type or dynamic typing. An initializer consisting only of null is insufficient. Fields have default values, unlike uninitialized locals.
**RU:** Локальные переменные требуют определённого присваивания до чтения. var выводит фиксированный статический тип из подходящего инициализатора, не является типом поля и не означает динамическую типизацию. Инициализатор только из null недостаточен. Поля получают значения по умолчанию, в отличие от неинициализированных локальных переменных.

## 6. Strings and StringBuilder
**EN:** String is immutable; StringBuilder is mutable and supports fluent operations. == compares reference identity, String.equals compares contents, and StringBuilder retains identity-based equals. Constant string expressions are interned. substring and delete use start-inclusive/end-exclusive indices. String.length counts UTF-16 units, not Unicode code points. Concatenation is left-associative; once an operand is a String, + performs concatenation.
**RU:** String неизменяем; StringBuilder изменяем и поддерживает цепочки вызовов. == сравнивает ссылки, String.equals — содержимое, StringBuilder сохраняет сравнение по идентичности. Константные строковые выражения интернируются. substring и delete используют включённую начальную и исключённую конечную границу. String.length считает единицы UTF-16, а не кодовые точки. + левоассоциативен; при строковом операнде выполняется конкатенация.

## 7. Text blocks
**EN:** The opening delimiter is followed by a line terminator. Incidental indentation is removed. A closing delimiter on its own line normally leaves the preceding newline in the content. Escape processing follows indentation stripping. A backslash at the end of a line can suppress that line terminator.
**RU:** После открывающего разделителя следует перевод строки. Служебные отступы удаляются. Закрывающий разделитель на отдельной строке обычно сохраняет предшествующий перевод строки в содержимом. Escape-последовательности обрабатываются после удаления отступов. Обратная косая черта в конце строки позволяет подавить перевод строки.

## Exam traps / Экзаменационные ловушки
| Trap | EN | RU |
|---|---|---|
| Compile vs runtime | Check typing before predicting output. | Сначала проверьте компиляцию. |
| Overflow | Determine operand types, not destination type. | Определяйте типы операндов, а не результата присваивания. |
| Boxing | Separate identity and value equality. | Различайте идентичность и равенство значений. |
| String | Check whether a return value is assigned. | Проверьте, сохранён ли результат метода. |
| Index range | Trace inclusive/exclusive boundaries. | Отслеживайте включённую/исключённую границы. |

## Practice workflow
1. Read theory, reproduce examples in JShell with JDK 25.
2. Attempt [30 questions](questions.en.md) without viewing answers.
3. Check [bilingual explanations](answers.en-ru.md); log each wrong answer with a rule and counterexample.
4. Change operand types, boundary values and reference identities; predict results before executing.
5. Reattempt errors after 1, 3, 7 and 14 days. Do not treat repeated memorized questions as an independent mock.

## References
- [JLS SE 25 §3](https://docs.oracle.com/javase/specs/jls/se25/html/jls-3.html), [§4](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html), [§5](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html), [§15](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html)
- [String](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/String.html), [StringBuilder](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/StringBuilder.html), [Math](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Math.html)
- [Exam overview](https://dev.java/learn/java-cert-overview/)

Status: AUTHORED. Structural check passed: 30 unique matching question/answer IDs, four options each, correct selection cardinality, bilingual explanation sections. Independent technical review and JDK 25 runtime qualification pending.

## Advanced trap extension
[12 exam-style advanced questions](advanced-questions.en.md) · [Bilingual explanations](advanced-answers.en-ru.md). Attempt separately without hints. J01 has 42 authored items; expanded target 80. Cross-topic items must be aligned with objectives before mock use. JDK 25 qualification pending.

## Exam-style extension (043–080)
[38 questions](exam-questions.en.md) · [Detailed EN/RU answers](exam-answers.en-ru.md) · [Executable expectations](qualification-cases.json). Total authored: 80/80. Study in three blocks of 30, 12 and 38; do not count them as unseen mocks after reading. The executable manifest covers all 80 question IDs, with individual multi-select and replacement checks. Q015 tests value equality; non-guaranteed identity is a specification assertion, not a runtime claim. Runtime status pending.

Historical JDK25 CI on 41fa063: [run 48245004135](https://github.com/alimbetov/ckad-dojo/actions/runs/48245004135) and [run 48244995493](https://github.com/alimbetov/ckad-dojo/actions/runs/48244995493) both GREEN. Historical 106-case manifest passed; independent specification review and successor regression separate.
