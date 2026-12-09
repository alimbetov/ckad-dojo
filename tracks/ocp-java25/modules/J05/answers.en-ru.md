# J05 — Answer key and bilingual explanations

Authored; actual runtime and independent review pending. See guide for references.

## OCP25-J05-001

**Correct answer: B — 3**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L2 · **Reference:** JLS 10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10)

### Explanation (English)
b=a copies the reference, not the array. b[0]=3 mutates the shared object; a[0] is 3. A rejects valid assignment; C assumes a copy; D reads the wrong index.

### Пояснение (Русский)
b=a копирует ссылку, не массив. b[0]=3 меняет общий объект; a[0]=3. A отвергает допустимое присваивание; C предполагает копию; D читает другой индекс.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J05-002

**Correct answer: C — 1:3**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L2 · **Reference:** JLS 10.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10.7)

### Explanation (English)
clone creates a separate int[] with copied primitive values. Modifying b leaves a[0]=1 and b[0]=3. A ignores the write; B rejects the array clone; D assumes aliasing.

### Пояснение (Русский)
clone создаёт отдельный int[] с копиями примитивов. Изменение b оставляет a[0]=1, b[0]=3. A игнорирует запись; B отвергает clone массива; D предполагает общую ссылку.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J05-003

**Correct answer: D — 9**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10.7)

### Explanation (English)
Only the outer array is cloned. Both outer arrays still reference the same inner int[] at index 0. The nested write changes that row to 9. A assumes deep cloning; B reads row 1; C rejects a legal clone.

### Пояснение (Русский)
Клонируется только внешний массив. Оба массива ссылаются на один внутренний int[] по индексу 0. Вложенная запись меняет строку на 9. A предполагает deep clone; B читает строку 1; C отклоняет допустимый clone.

**Verification expectation:** "9"; normal completion.

---

## OCP25-J05-004

**Correct answer: A, C, D — The assignment to a compiles.; The runtime array type is String[].; ArrayStoreException is thrown.**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L4 · **Reference:** JLS 10.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10.5)

### Explanation (English)
String[] is assignable to Object[] (array covariance). The int literal is boxed to Integer, allowed by the static Object component type. Runtime store checking rejects Integer in a String[] with ArrayStoreException. A,C,D true; B ignores the reified component; E confuses store checking with a cast.

### Пояснение (Русский)
String[] совместим с Object[] (ковариантность). int упаковывается в Integer, допустимый для статического Object. Runtime-проверка записи отклоняет Integer в String[] через ArrayStoreException. A,C,D верны; B игнорирует фактический компонент; E путает запись с cast.

**Verification expectation:** "" then ArrayStoreException.

---

## OCP25-J05-005

**Correct answer: A — false**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 4.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.10.3)

### Explanation (English)
int[] is an Object but not an Object[]: its component is primitive, not a reference subtype of Object. instanceof returns false without casting. B confuses Object and Object[]; C invents a cast; D ignores operand type Object.

### Пояснение (Русский)
int[] является Object, но не Object[]: компонент примитивный, не ссылочный подтип Object. instanceof возвращает false без cast. B путает Object и Object[]; C придумывает cast; D игнорирует тип операнда Object.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J05-006

**Correct answer: B — Compilation fails**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L2 · **Reference:** JLS 4.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.10.3)

### Explanation (English)
int[] cannot widen to Object[]; primitive components do not participate in reference-array covariance. Compilation fails. A,D predict runtime failures before a valid program exists; C confuses Object with Object[]. Object a=new int[2] would compile.

### Пояснение (Русский)
int[] не расширяется до Object[]; примитивные компоненты не участвуют в ковариантности ссылочных массивов. Ошибка компиляции. A,D предсказывают runtime до получения корректной программы; C путает Object и Object[]. Object a=new int[2] компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-007

**Correct answer: C — 2**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 4.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.10.3)

### Explanation (English)
int[][] has reference components of type int[], and int[] is an Object. Consequently int[][] is an Object[]; its outer length is 2 even though the two rows are null. A,B confuse one and two dimensions; D counts allocated inner arrays.

### Пояснение (Русский)
int[][] содержит ссылочные компоненты int[], а int[] является Object. Поэтому int[][] — Object[]; внешняя длина 2, хотя две строки null. A,B путают одну и две размерности; D считает созданные внутренние массивы.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-008

**Correct answer: C — NullPointerException**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L2 · **Reference:** JLS 15.10.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.10.2)

### Explanation (English)
new int[2][] allocates only the outer array; a[0] defaults to null. Reading its length dereferences null. A uses outer length; D assumes an allocated empty row; B mistakes runtime dereference for a compile error.

### Пояснение (Русский)
new int[2][] выделяет только внешний массив; a[0] по умолчанию null. Чтение length разыменовывает null. A использует внешнюю длину; D предполагает выделенную пустую строку; B путает runtime с компиляцией.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J05-009

**Correct answer: D — 1:2**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L1 · **Reference:** JLS 10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10)

### Explanation (English)
Each row is an independently allocated array. Row 0 has one int and row 1 has two, yielding 1:2. A assumes a rectangular array of width 2; B assumes equal width 1; C incorrectly rejects ragged initializers.

### Пояснение (Русский)
Каждая строка — отдельный массив. Строка 0 содержит один int, строка 1 — два, вывод 1:2. A предполагает прямоугольный массив ширины 2; B — одинаковую ширину 1; C отклоняет допустимый ragged initializer.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-010

**Correct answer: A — NegativeArraySizeException**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L2 · **Reference:** JLS 15.10.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.10.2)

### Explanation (English)
The int dimension expression is valid source, but evaluation of -1 causes NegativeArraySizeException before allocation. B assumes zero-length allocation; C concerns indexing an existing array; D confuses value validation with typing.

### Пояснение (Русский)
Размерность int допустима в исходнике, но вычисление -1 вызывает NegativeArraySizeException до выделения. B предполагает пустой массив; C относится к индексации существующего; D путает проверку значения с типизацией.

**Verification expectation:** "" then NegativeArraySizeException.

---

## OCP25-J05-011

**Correct answer: B — ArrayIndexOutOfBoundsException**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L2 · **Reference:** JLS 15.10.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.10.4)

### Explanation (English)
The sole valid index is 0. Access at index 1 fails before print receives an argument. A incorrectly expects static bounds analysis; C assumes a default value for out-of-range access; D treats indexing as one-based.

### Пояснение (Русский)
Единственный допустимый индекс 0. Доступ по 1 падает до передачи аргумента print. A ожидает статическую проверку границ; C предполагает значение по умолчанию вне диапазона; D использует индексацию с единицы.

**Verification expectation:** "" then ArrayIndexOutOfBoundsException.

---

## OCP25-J05-012

**Correct answer: B — 1**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L2 · **Reference:** Java SE 25 Arrays (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html)

### Explanation (English)
sort mutates a to [1,2,3]; binarySearch finds 2 at zero-based index 1. A assumes absence; C uses one-based index or element value; D identifies the position of 1.

### Пояснение (Русский)
sort меняет a на [1,2,3]; binarySearch находит 2 по индексу 1. A предполагает отсутствие; C использует индекс с единицы или значение; D указывает позицию 1.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-013

**Correct answer: C — -3**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** Java SE 25 Arrays (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html)

### Explanation (English)
4 is absent; its insertion point is 2, before 5. binarySearch encodes absence as -(insertionPoint)-1 = -3. A returns the insertion point itself; B assumes insertion at zero; D omits the extra -1.

### Пояснение (Русский)
4 отсутствует; точка вставки 2 перед 5. binarySearch кодирует отсутствие как -(insertionPoint)-1 = -3. A возвращает саму точку; B предполагает вставку в начало; D пропускает дополнительное -1.

**Verification expectation:** "-3"; normal completion.

---

## OCP25-J05-014

**Correct answer: D — z**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** Java SE 25 Arrays (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html)

### Explanation (English)
Arrays.asList(a) returns a fixed-size list backed by a. set replaces an existing element and writes through to a[0], so z prints. A assumes a copy; B confuses fixed size with unmodifiable; C ignores the generic varargs signature.

### Пояснение (Русский)
Arrays.asList(a) возвращает список фиксированной длины поверх a. set заменяет элемент и меняет a[0], печатается z. A предполагает копию; B путает фиксированный размер с unmodifiable; C игнорирует generic varargs.

**Verification expectation:** "z"; normal completion.

---

## OCP25-J05-015

**Correct answer: A, B, E — The list has one element.; The element has array type int[].; The output is 1:3.**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L4 · **Reference:** Java SE 25 Arrays (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html)

### Explanation (English)
The generic varargs method cannot infer primitive int as T. It treats int[] as one reference element (T=int[]), so the list size is 1 and the sole array length is 3. A,B,E true; C,D assume automatic element-wise boxing, which does not occur.

### Пояснение (Русский)
Generic varargs не выводит примитивный int как T. int[] становится одним ссылочным элементом (T=int[]), размер списка 1, длина массива 3. A,B,E верны; C,D предполагают автоматическую поэлементную упаковку, которой нет.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J05-016

**Correct answer: A — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 4.10.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.10.2)

### Explanation (English)
Generics are invariant: Integer extends Number does not imply List<Integer> extends List<Number>. Otherwise a caller could insert Double through the Number reference. A correct; B incorrectly transfers array covariance to generic lists; C,D predict runtime rather than the compile-time rejection.

### Пояснение (Русский)
Generics инвариантны: Integer extends Number не означает List<Integer> extends List<Number>. Иначе через ссылку Number можно было бы вставить Double. A верно; B ошибочно переносит ковариантность массивов на generic lists; C,D предсказывают runtime вместо ошибки компиляции.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-017

**Correct answer: B — 2**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L2 · **Reference:** JLS 15.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.9)

### Explanation (English)
The target List<Number> constrains diamond inference to Number. Both 1 (Integer) and 2.5 (Double) box and widen to Number. Two additions succeed. A assumes a failing cast; C drops one insertion; D assumes only one concrete subtype is allowed.

### Пояснение (Русский)
Target List<Number> ограничивает вывод diamond типом Number. 1 (Integer) и 2.5 (Double) упаковываются и расширяются до Number. Две вставки успешны. A предполагает cast; C теряет вставку; D считает допустимым только один конкретный подтип.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-018

**Correct answer: C — 2**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 14.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.4.1)

### Explanation (English)
var provides no target type to the diamond initializer; with no constructor constraints, the inferred type is ArrayList<Object>. Integer and String are both valid elements. A assumes no inference is possible; B invents a cast; D drops an insertion.

### Пояснение (Русский)
var не даёт target type diamond-инициализатору; без ограничений конструктора выводится ArrayList<Object>. Integer и String допустимы. A считает вывод невозможным; B придумывает cast; D теряет вставку.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-019

**Correct answer: D — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L1 · **Reference:** JLS 4.5.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.5.1)

### Explanation (English)
A type argument must be a reference type or wildcard; int is primitive. javac rejects List<int>. A assumes automatic boxing of the type argument itself; B,C predict runtime failures for invalid source. Use List<Integer>.

### Пояснение (Русский)
Аргумент типа — ссылочный тип или wildcard; int примитивный. javac отклоняет List<int>. A предполагает упаковку самого аргумента типа; B,C предсказывают runtime для недопустимого исходника. Используйте List<Integer>.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-020

**Correct answer: D — true**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 4.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.6)

### Explanation (English)
Both lists are instances of the same erased ArrayList class. getClass returns the same Class object; comparison is true. A assumes separate runtime classes for type arguments; B overlooks getClass's erased receiver-based type; C invents a cast.

### Пояснение (Русский)
Оба списка — экземпляры одного стёртого класса ArrayList. getClass возвращает один Class; сравнение true. A предполагает отдельные runtime-классы по аргументам типа; B игнорирует тип getClass на основе erasure receiver; C придумывает cast.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J05-021

**Correct answer: A — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 15.10.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.10.1)

### Explanation (English)
List<String> is non-reifiable; new List<String>[2] cannot support the required runtime component checks and is forbidden. A correct; B confuses declaration of an array variable with array creation; C,D defer the rejection to runtime. A declaration of List<String>[] alone is not the same as creation.

### Пояснение (Русский)
List<String> non-reifiable; new List<String>[2] не может обеспечить требуемую runtime-проверку компонента и запрещён. A верно; B путает объявление переменной массива с созданием массива; C,D откладывают отказ до runtime. Само объявление List<String>[] отличается от создания.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-022

**Correct answer: B — 1**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 4.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.7)

### Explanation (English)
List<?> is reifiable because all arguments are unbounded wildcards. The array creation is legal; List.of(1) stores a List reference and size returns 1. A assumes a failed store; C counts the uninitialized second slot instead; D overgeneralizes the generic-array restriction.

### Пояснение (Русский)
List<?> reifiable, поскольку все аргументы — unbounded wildcard. Создание массива допустимо; List.of(1) записывает ссылку List, size=1. A предполагает сбой записи; C считает незаполненную вторую ячейку; D чрезмерно обобщает запрет generic arrays.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-023

**Correct answer: C — true**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L2 · **Reference:** JLS 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
The unbounded wildcard List<?> is reifiable; the test checks List membership without asking for the element type. List.of(1) implements List, so true. A rejects a legal test; B confuses instanceof with cast; D assumes an element-type check.

### Пояснение (Русский)
Unbounded wildcard List<?> reifiable; проверяется принадлежность List без типа элемента. List.of(1) реализует List, поэтому true. A отклоняет допустимый тест; B путает instanceof с cast; D предполагает проверку типа элемента.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J05-024

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
From static Object, instanceof List<String> would require an unchecked narrowing conversion; runtime cannot establish String element type. Compilation fails. A,D assume an executable test; B assumes a runtime cast. Some non-reifiable tests are legal when the static type permits checked narrowing, but not this one.

### Пояснение (Русский)
Из статического Object тест instanceof List<String> потребовал бы unchecked narrowing; runtime не устанавливает тип String элементов. Ошибка компиляции. A,D предполагают выполняемый тест; B — runtime cast. Некоторые non-reifiable тесты допустимы при checked narrowing из статического типа, но не этот.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-025

**Correct answer: A, C, D — The raw add call can compile with an unchecked warning.; The raw alias permits heap pollution.; A cast to String on retrieval fails.**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.2)

### Explanation (English)
Raw alias raw bypasses generic element checking with an unchecked warning. add stores Integer in the ArrayList; a.get(0) is statically String and the inserted runtime cast fails before length. A,C,D true; B applies array store checks to a list; E incorrectly assumes reification.

### Пояснение (Русский)
Raw-ссылка raw обходит проверку типа элемента с unchecked warning. add сохраняет Integer в ArrayList; a.get(0) статически String, вставленный runtime cast падает до length. A,C,D верны; B переносит проверку массива на список; E ошибочно предполагает reification.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J05-026

**Correct answer: A — x**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L2 · **Reference:** JLS 18.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-18.html#jls-18.5)

### Explanation (English)
The argument and assignment target constrain T to String. id returns its argument unchanged, so x prints. B assumes a default value; C rejects valid inference; D invents an incompatible runtime object.

### Пояснение (Русский)
Аргумент и target присваивания ограничивают T типом String. id возвращает аргумент без изменений, печатается x. B предполагает default; C отвергает вывод; D придумывает несовместимый объект.

**Verification expectation:** "x"; normal completion.

---

## OCP25-J05-027

**Correct answer: B — 3.0**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L2 · **Reference:** JLS 4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.4)

### Explanation (English)
3 boxes to Integer, satisfying T extends Number. The bound exposes doubleValue(), whose double result prints as 3.0. A invents a cast; C uses int formatting; D incorrectly rejects boxing at invocation.

### Пояснение (Русский)
3 упаковывается в Integer, удовлетворяющий T extends Number. Bound предоставляет doubleValue(), double печатается как 3.0. A придумывает cast; C использует int-формат; D отклоняет boxing при вызове.

**Verification expectation:** "3.0"; normal completion.

---

## OCP25-J05-028

**Correct answer: B — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L2 · **Reference:** JLS 18.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-18.html#jls-18.5)

### Explanation (English)
String cannot satisfy T extends Number. Java does not parse numeric strings during generic inference. B correct; A assumes an implicit numeric conversion from String; C assumes legal invocation; D defers an unsatisfied bound to runtime.

### Пояснение (Русский)
String не удовлетворяет T extends Number. Java не разбирает числовые строки при generic inference. B верно; A предполагает неявное преобразование String в число; C предполагает допустимый вызов; D переносит нарушение bound на runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-029

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 8.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.1)

### Explanation (English)
T belongs to a generic class instance type, but static field x belongs to the class independent of its type arguments. Using T there is forbidden. C correct; A incorrectly gives a static field a per-instance type; D assumes the invalid declaration is ignored; B predicts runtime.

### Пояснение (Русский)
T принадлежит параметризации экземпляра класса, static field x — классу независимо от аргументов типа. Использование T запрещено. C верно; A ошибочно задаёт static field отдельный тип экземпляра; D считает недопустимое объявление игнорируемым; B предсказывает runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-030

**Correct answer: D — 2**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L2 · **Reference:** JLS 8.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.4)

### Explanation (English)
Static f declares its own independent method type variable U; it does not use Box's T. Invocation infers Integer and returns 2. A assumes a static default value; B confuses U with class T; C invents a cast failure.

### Пояснение (Русский)
Static f объявляет собственную независимую переменную типа U, не использует T класса Box. Выводится Integer, возвращается 2. A предполагает static default; B путает U с T класса; C придумывает сбой cast.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-031

**Correct answer: A — 1**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L2 · **Reference:** JLS 15.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.9)

### Explanation (English)
The target Box<Number> fixes diamond to Number; constructor accepts boxed Integer as Number. Field x contains 1. B assumes an uninitialized field; C assumes diamond must infer Integer despite the target; D invents an incompatible cast.

### Пояснение (Русский)
Target Box<Number> фиксирует diamond как Number; конструктор принимает упакованный Integer как Number. x содержит 1. B предполагает неинициализированное поле; C считает diamond обязанным выбрать Integer вопреки target; D придумывает cast.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-032

**Correct answer: B, D — The inferred Box type is Box<Integer>.; The assignment of 2.5 fails compilation.**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 18.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-18.html#jls-18.5)

### Explanation (English)
Without a target type, constructor argument 1 constrains diamond to Integer, so var b is Box<Integer>. Assigning boxed Double to its field fails. B,D true; A invents a Number target; C assumes later assignments change the inferred type; E invents runtime repair.

### Пояснение (Русский)
Без target type аргумент конструктора 1 ограничивает diamond типом Integer, var b — Box<Integer>. Присваивание Double полю не компилируется. B,D верны; A придумывает target Number; C считает последующие записи меняющими выведенный тип; E придумывает runtime-исправление.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-033

**Correct answer: B — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 15.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.9)

### Explanation (English)
A class instance creation expression must name an instantiable class, not type variable T. Erasure does not supply a constructor for the unknown runtime type. B correct; A,D predict runtime; C incorrectly treats erasure as permission to instantiate T. A factory or Supplier<T> can provide instances.

### Пояснение (Русский)
Создание экземпляра должно именовать создаваемый класс, не переменную типа T. Erasure не предоставляет конструктор неизвестного типа. B верно; A,D предсказывают runtime; C ошибочно считает erasure разрешением создавать T. Экземпляр может предоставить фабрика или Supplier<T>.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-034

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 15.10.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.10.1)

### Explanation (English)
T is non-reifiable; array creation requires a reifiable component type. new T[2] is rejected. A,B predict runtime failures; D assumes erasure authorizes a generic array creation. Passing an array factory avoids the generic creation restriction.

### Пояснение (Русский)
T non-reifiable; создание массива требует reifiable-компонент. new T[2] отклоняется. A,B предсказывают runtime; D считает erasure разрешением создавать generic array. Передача фабрики массива обходит ограничение создания.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-035

**Correct answer: D — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 8.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.2)

### Explanation (English)
Both f declarations erase to f(List), so their signatures clash in the same class. javac rejects the declarations before selecting an overload at the call. A assumes successful execution; B predicts runtime cast; C overlooks the erased signature clash.

### Пояснение (Русский)
Оба объявления f стираются до f(List), сигнатуры конфликтуют в одном классе. javac отклоняет объявления до выбора перегрузки. A предполагает успех; B предсказывает runtime cast; C игнорирует конфликт стёртых сигнатур.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-036

**Correct answer: D — aa**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 8.4.8.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.1)

### Explanation (English)
For A<String>, f has the substituted signature String f(String). B overrides it; dynamic dispatch invokes B.f and returns aa. The compiler can generate an erasure bridge. A assumes static dispatch; B mistakes erased signatures for no override; C invents a cast failure.

### Пояснение (Русский)
Для A<String> сигнатура после подстановки — String f(String). B переопределяет её; dynamic dispatch вызывает B.f и возвращает aa. Компилятор может создать bridge для erasure. A предполагает статическую диспетчеризацию; B путает erasure с отсутствием override; C придумывает cast.

**Verification expectation:** "aa"; normal completion.

---

## OCP25-J05-037

**Correct answer: A — -1**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.4)

### Explanation (English)
Integer satisfies both Number and Comparable<Integer>. compareTo(2) for 1 is negative; signum normalizes it to -1. B reverses ordering; C assumes equality; D ignores the legal class-first intersection bound.

### Пояснение (Русский)
Integer удовлетворяет Number и Comparable<Integer>. compareTo(2) для 1 отрицателен; signum нормализует до -1. B меняет порядок; C предполагает равенство; D отвергает допустимый intersection bound с классом первым.

**Verification expectation:** "-1"; normal completion.

---

## OCP25-J05-038

**Correct answer: B — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.4)

### Explanation (English)
If an intersection bound contains a class, it must be the first bound; subsequent bounds must be interfaces. Comparable<T> & Number violates this grammar/constraint. B correct; A,D predict runtime; C ignores the class-first requirement. Number & Comparable<T> is the valid order.

### Пояснение (Русский)
Если intersection bound содержит класс, он должен стоять первым; последующие границы — интерфейсы. Comparable<T> & Number нарушает правило. B верно; A,D предсказывают runtime; C игнорирует правило class-first. Number & Comparable<T> — допустимый порядок.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-039

**Correct answer: C — 1:2.5**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 15.12 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12)

### Explanation (English)
Explicit <Number> fixes T, allowing boxed Integer and Double to widen to Number. The first concatenation uses a String colon, and the values render 1:2.5. A assumes both arguments must have the identical runtime class; B invents a cast; D truncates Double.

### Пояснение (Русский)
Явный <Number> фиксирует T, позволяя Integer и Double расшириться до Number. Конкатенация с двоеточием String выводит 1:2.5. A требует одинаковый runtime-класс; B придумывает cast; D усекает Double.

**Verification expectation:** "1:2.5"; normal completion.

---

## OCP25-J05-040

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 18.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-18.html#jls-18.5)

### Explanation (English)
The argument 2.5 requires Double to be convertible to inferred T; the assignment requires T convertible to Integer. These constraints cannot both hold. C correct; A violates the target; B assumes inference inserts an unchecked cast; D assumes implicit numeric conversion between wrapper objects.

### Пояснение (Русский)
Аргумент 2.5 требует совместимости Double с T; присваивание требует совместимости T с Integer. Ограничения несовместимы. C верно; A нарушает target; B предполагает unchecked cast; D предполагает неявное числовое преобразование wrapper-объектов.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-041

**Correct answer: D — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L2 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
Capture of ? extends Number has upper bound Number; get may safely widen to Number. The first element is Integer 1. A invents a default; B assumes wildcard prevents reads; C assumes an unsafe cast.

### Пояснение (Русский)
Capture ? extends Number имеет upper bound Number; get безопасно расширяется до Number. Первый элемент Integer 1. A придумывает default; B считает wildcard запретом чтения; C предполагает небезопасный cast.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-042

**Correct answer: A, C, D — The original add fails compilation.; Reading as Number is allowed.; Replacing add(1) with add(null) compiles.**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
The static wildcard denotes an unknown subtype of Number, not necessarily Integer. add(1) is rejected; Number reads and add(null) type-check. A,C,D true; B relies on initializer rather than declared type; E confuses restricted insertion with immutability (clear/remove remain possible if supported).

### Пояснение (Русский)
Статический wildcard обозначает неизвестный подтип Number, не обязательно Integer. add(1) отклоняется; чтение Number и add(null) проходят типизацию. A,C,D верны; B опирается на инициализатор вместо объявленного типа; E путает ограничение вставки с неизменяемостью (clear/remove возможны при поддержке).

**Verification expectation:** Compilation failure.

---

## OCP25-J05-043

**Correct answer: B — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
null is compatible with any captured reference type. The concrete ArrayList accepts null, so size becomes 1. A assumes a null-rejecting implementation; C assumes null is ignored; D confuses null with a nonnull value of unknown subtype.

### Пояснение (Русский)
null совместим с любым захваченным ссылочным типом. Конкретный ArrayList принимает null, size=1. A предполагает реализацию с запретом null; C считает null игнорируемым; D путает null с ненулевым значением неизвестного подтипа.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-044

**Correct answer: B — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
? super Integer guarantees a captured type that can accept Integer. The add succeeds; get is statically compatible with Object, and print renders the stored Integer 1. A invents a cast; C drops the addition; D incorrectly prohibits lower-bound insertion.

### Пояснение (Русский)
? super Integer гарантирует capture, принимающий Integer. add успешен; get статически совместим с Object, print выводит Integer 1. A придумывает cast; C теряет вставку; D ошибочно запрещает вставку при lower bound.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-045

**Correct answer: C — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
The declared lower bound is Integer. The captured list might be List<Integer>, so Double cannot safely be added even though this initializer is ArrayList<Number>. C correct; A,B predict runtime; D assumes initializer decides static access.

Try changing `a.add(2.5);` to `a.add(2);System.out.print(a.size());`. Predict the result first.

The literal 2 boxes to Integer. A list whose element type is Integer or a supertype can accept that value. The only insertion succeeds, giving size 1. The original 2.5 boxes to Double, which lacks this guarantee.

### Пояснение (Русский)
Представь, что за ссылкой List<? super Integer> оказался List<Integer>. Это допустимо. Тогда добавление 2.5 положило бы Double в список целых чисел. Компилятор должен обеспечивать безопасность для любого разрешённого списка и отклоняет вызов add. Ответ C. Исключения A и B возникают при выполнении, а программа до него не доходит. В D опираются на new ArrayList<Number>(), хотя для проверки вызова важен объявленный тип ссылки.

Замени `a.add(2.5);` на `a.add(2);System.out.print(a.size());` и предскажи результат.

Литерал 2 упаковывается в Integer. Список с нижней границей ? super Integer гарантированно принимает Integer. Добавился один элемент. Исходное 2.5 упаковывается в Double, для которого такой гарантии нет.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-046

**Correct answer: D — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
? super Integer permits insertion of Integer, but a get may retrieve some other Object from a List<Number> or List<Object>. Its upper bound is Object; assigning directly to Integer is invalid. D correct; A assumes type is known from this insertion; B,C predict runtime before compilation.

Try changing `Integer n=a.get(0);` to `Object n=a.get(0);System.out.print(n);`. Predict the result first.

The declared list type guarantees that get can be assigned to Object. Here the retrieved object is the Integer inserted earlier, so print writes 1. What a particular object contains and what the type checker can prove are separate questions.

### Пояснение (Русский)
Проверь две операции отдельно. Записать 1 можно, поскольку список гарантированно принимает Integer. Читать сложнее: за той же ссылкой мог оказаться List<Object> с элементами другого типа. Поэтому результат get(0) можно без приведения присвоить Object, а присвоить Integer здесь нельзя. Ответ D. Компилятор не выводит тип элемента из предыдущего add (A). До исключений B или C выполнение не доходит.

Замени `Integer n=a.get(0);` на `Object n=a.get(0);System.out.print(n);` и предскажи результат.

Для результата get здесь гарантирован тип Object. В этом запуске внутри лежит только что добавленный Integer, поэтому print выводит 1. На экзамене проверь отдельно, какой тип разрешает компилятор и какой объект действительно лежит в списке.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-047

**Correct answer: A — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L2 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
Lower-bound capture accepts Integer; upper bound Object permits the read into Object. The actual value is 1. B assumes default; C confuses Object read with Integer read; D invents a cast.

### Пояснение (Русский)
Lower-bound capture принимает Integer; upper bound Object допускает чтение в Object. Фактическое значение 1. B предполагает default; C путает чтение Object с Integer; D придумывает cast.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-048

**Correct answer: A — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
List<?> has unknown captured element type. String cannot be proven compatible, regardless of the initializer. A correct; B conflates an unknown captured type with a raw type; C,D predict runtime. A wildcard is not a raw List.

### Пояснение (Русский)
List<?> имеет неизвестный capture элемента. Совместимость String не доказана независимо от инициализатора. A верно; B смешивает неизвестный captured type с raw type; C,D предсказывают runtime. Wildcard — не raw List.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-049

**Correct answer: B — true**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
null is convertible to the unknown captured reference type, and ArrayList accepts it. The retrieved reference is null, so == null is true. A assumes a null ban; C assumes insertion was skipped; D incorrectly forbids even null.

### Пояснение (Русский)
null совместим с неизвестным capture, ArrayList принимает его. Прочитанная ссылка null, поэтому == null true. A предполагает запрет null; C считает вставку пропущенной; D запрещает даже null.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J05-050

**Correct answer: C — 0**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
Wildcard restrictions apply to operations requiring an element of the captured type; clear takes no such argument. The ArrayList is mutable, so clear removes both elements and size is 0. A assumes all mutation is forbidden; B confuses mutable copy with List.of; D ignores clear.

### Пояснение (Русский)
Ограничение wildcard действует для операций с аргументом захваченного типа; clear такого аргумента не принимает. ArrayList изменяем, clear удаляет оба элемента, size=0. A считает любые изменения запрещёнными; B путает mutable copy с List.of; D игнорирует clear.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J05-051

**Correct answer: D — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
The int literal 0 selects remove(int), not remove(Object). It removes and returns the first element 1; the wildcard allows this method because it accepts an index, not an element of capture type. A describes the boolean overload; B wrongly forbids removal; C assumes an unmodifiable list.

### Пояснение (Русский)
Литерал int 0 выбирает remove(int), не remove(Object). Удаляется и возвращается первый элемент 1; wildcard допустим, поскольку аргумент — индекс, не элемент capture type. A описывает boolean-перегрузку; B запрещает допустимое удаление; C предполагает неизменяемый список.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-052

**Correct answer: B, C, E — The original code fails compilation.; A generic helper can capture the unknown type once.; The wildcard does not make the ArrayList immutable.**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
The receiver and argument expressions undergo separate capture conversions: javac cannot prove the retrieved unknown element fits the capture required by set. B,C,E true. A incorrectly equates the captures; D predicts runtime instead of compilation failure. A helper <T> void fix(List<T> x) captures T once.

### Пояснение (Русский)
Receiver и аргумент проходят отдельные capture conversions: javac не доказывает совместимость прочитанного неизвестного элемента с capture для set. B,C,E верны. A отождествляет captures; D предсказывает runtime вместо ошибки компиляции. Helper <T> void fix(List<T> x) фиксирует T один раз.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-053

**Correct answer: A — [1]**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
Invocation infers T as the captured element type. Inside fix, both get and set refer to the same T, so replacement with the existing element type-checks. The mutable list remains [1]. B assumes removal; C misses capture inference; D confuses ArrayList with List.of.

### Пояснение (Русский)
Вызов выводит T как захваченный тип элемента. В fix get и set используют один T, замена существующим элементом типобезопасна. Изменяемый список остаётся [1]. B предполагает удаление; C игнорирует capture inference; D путает ArrayList с List.of.

**Verification expectation:** "[1]"; normal completion.

---

## OCP25-J05-054

**Correct answer: B — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 4.5.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.5.1)

### Explanation (English)
? extends Number could designate List<Double>, which cannot accept Integer. It is therefore not assignable to List<? super Integer>. B correct; A,D postpone static incompatibility to runtime; C assumes the initializer's Integer type survives widening.

### Пояснение (Русский)
? extends Number может обозначать List<Double>, который не принимает Integer. Поэтому присваивание List<? super Integer> недопустимо. B верно; A,D переносят статическую несовместимость на runtime; C предполагает сохранение Integer из инициализатора.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-055

**Correct answer: C — 2**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L2 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
The lower bound Number guarantees acceptance of Number and its subtypes. 1 and 2.5 box to Integer and Double; both are Numbers. Size is 2. A incorrectly restricts insertion to exact Number; B invents a cast; D drops one insertion.

### Пояснение (Русский)
Lower bound Number гарантирует приём Number и подтипов. 1 и 2.5 упаковываются в Integer и Double, оба Number. Size=2. A ограничивает вставку точным Number; B придумывает cast; D теряет вставку.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-056

**Correct answer: C — [3]**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
The source produces a Number; the destination accepts Number, including the actual Integer 3. The ArrayList<Object> is a valid consumer. C [3] correct; A confuses invariance with wildcard compatibility; B invents a cast; D ignores add.

### Пояснение (Русский)
Источник производит Number; назначение принимает Number, включая фактический Integer 3. ArrayList<Object> — допустимый consumer. C [3] верно; A путает инвариантность с wildcard-совместимостью; B придумывает cast; D игнорирует add.

**Verification expectation:** "[3]"; normal completion.

---

## OCP25-J05-057

**Correct answer: D — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 4.5.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.5.1)

### Explanation (English)
The method contract allows reading any Number subtype and adding it to dst. List<Integer> cannot accept every Number (e.g. Double), so it is not a List<? super Number>. D correct; A assumes the specific source narrows the declared contract; B,C predict runtime for invalid source.

### Пояснение (Русский)
Контракт метода разрешает читать любой подтип Number и добавлять в dst. List<Integer> не принимает любой Number (например Double), значит не является List<? super Number>. D верно; A предполагает сужение контракта конкретным источником; B,C предсказывают runtime для недопустимого исходника.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-058

**Correct answer: A — [1, 2]**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** Java SE 25 Collections (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html)

### Explanation (English)
Collections.copy replaces destination elements by index; it neither appends nor grows the list. Two existing slots accept Integer values via Number. A correct; B assumes addAll; C rejects valid PECS bounds; D assumes the destination is too short.

### Пояснение (Русский)
Collections.copy заменяет элементы назначения по индексам, не добавляет и не расширяет список. Две существующие позиции принимают Integer через Number. A верно; B предполагает addAll; C отвергает PECS; D считает назначение слишком коротким.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J05-059

**Correct answer: A, D — The call compiles.; IndexOutOfBoundsException is thrown.**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** Java SE 25 Collections (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html)

### Explanation (English)
The generic bounds allow copying Integer into Number, so the call compiles. Destination size 0 is less than source size 1, causing IndexOutOfBoundsException. A,D true; B,C incorrectly assume append or resizing; E misunderstands the producer/consumer bounds. Capacity alone would not help.

### Пояснение (Русский)
Generic bounds позволяют копировать Integer в Number, вызов компилируется. Size назначения 0 меньше size источника 1, возникает IndexOutOfBoundsException. A,D верны; B,C предполагают append или расширение; E неверно понимает producer/consumer bounds. Одной capacity недостаточно.

**Verification expectation:** "" then IndexOutOfBoundsException.

---

## OCP25-J05-060

**Correct answer: B — UnsupportedOperationException**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
add(null) is legal with an extends wildcard at compile time. However, List.of is unmodifiable; add throws UnsupportedOperationException. A predicts a cast; C assumes mutation succeeds; D confuses type checking with implementation behavior.

### Пояснение (Русский)
add(null) типобезопасен для extends wildcard. Однако List.of — unmodifiable, add выбрасывает UnsupportedOperationException. A предполагает cast; C — успешную мутацию; D путает типизацию с поведением реализации.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-061

**Correct answer: C — [1, 1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 ArrayList (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html)

### Explanation (English)
remove(1) selects remove(int index) by strict invocation before considering boxing. It removes the element 2 at index 1, leaving [1,1]. A removes the last 1; D removes the first occurrence by value; B rejects valid overload resolution.

### Пояснение (Русский)
remove(1) выбирает remove(int index) на фазе strict invocation до boxing. Удаляется 2 по индексу 1, остаётся [1,1]. A удаляет последнюю 1; D удаляет первое совпадение по значению; B отклоняет допустимую перегрузку.

**Verification expectation:** "[1, 1]"; normal completion.

---

## OCP25-J05-062

**Correct answer: D — [2, 1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 ArrayList (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayList.html)

### Explanation (English)
Integer.valueOf(1) is an Integer reference; remove(Object) is applicable by reference widening in the first phase, before unboxing for remove(int). First matching 1 is removed, leaving [2,1]. A uses index; B removes last occurrence; C wrongly treats the overload as ambiguous.

### Пояснение (Русский)
Integer.valueOf(1) — ссылка Integer; remove(Object) применим через widening на первой фазе, до unboxing для remove(int). Удаляется первое совпадение 1, остаётся [2,1]. A использует индекс; B удаляет последнее совпадение; C считает перегрузку неоднозначной.

**Verification expectation:** "[2, 1]"; normal completion.

---

## OCP25-J05-063

**Correct answer: A — UnsupportedOperationException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
List.of returns an unmodifiable list. Its set method exists and type-checks, but replacement is unsupported at runtime. A correct; B assumes mutability; C confuses List.of with a fixed-size mutable view; D names the wrong exception.

### Пояснение (Русский)
List.of возвращает unmodifiable list. set существует и проходит типизацию, но замена не поддерживается при выполнении. A верно; B предполагает изменяемость; C путает List.of с изменяемым fixed-size view; D называет другое исключение.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-064

**Correct answer: A — UnsupportedOperationException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 Arrays (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Arrays.html)

### Explanation (English)
Arrays.asList returns a fixed-size view backed by the array. set is supported, but add changes the size and throws UnsupportedOperationException. B assumes resizing; C assumes the fixed-size backing array can resize; D names a wrong exception.

### Пояснение (Русский)
Arrays.asList возвращает fixed-size view поверх массива. set поддерживается, add меняет размер и выбрасывает UnsupportedOperationException. B предполагает расширение; C предполагает изменение размера backing array; D называет другое исключение.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-065

**Correct answer: B — [1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
subList(1,3) is a backed view of indices 1 and 2. Clearing it removes 2 and 3 from the original, leaving [1]. A assumes unsupported mutation; C treats the view as a detached copy; D clears the entire original rather than the range.

### Пояснение (Русский)
subList(1,3) — backed view индексов 1 и 2. clear удаляет 2 и 3 из исходного списка, остаётся [1]. A предполагает запрет мутации; C считает view отдельной копией; D очищает весь список вместо диапазона.

**Verification expectation:** "[1]"; normal completion.

---

## OCP25-J05-066

**Correct answer: B, C, D — The output is [1, 2].; A mutation through a is visible through b.; Calling b.add(3) throws UnsupportedOperationException.**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L4 · **Reference:** Java SE 25 Collections (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Collections.html)

### Explanation (English)
unmodifiableList creates a read-through wrapper, not a snapshot. Adding 2 through a changes what b observes; b.add is prohibited. B,C,D true; A assumes copy semantics; E incorrectly freezes the mutable source.

### Пояснение (Русский)
unmodifiableList создаёт read-through wrapper, не snapshot. Добавление 2 через a меняет наблюдаемое b; b.add запрещён. B,C,D верны; A предполагает копию; E ошибочно замораживает изменяемый источник.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J05-067

**Correct answer: D — [1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
List.copyOf snapshots the source elements into an unmodifiable list; subsequent structural changes to mutable a are not reflected in b. D [1] correct; A assumes a live view; B applies immutability to a; C rejects valid inference. Element objects themselves are not deep-cloned.

### Пояснение (Русский)
List.copyOf фиксирует элементы источника в unmodifiable list; последующие структурные изменения mutable a не отражаются в b. D [1] верно; A предполагает live view; B распространяет запрет на a; C отклоняет вывод типа. Сами объекты элементов не deep-clone.

**Verification expectation:** "[1]"; normal completion.

---

## OCP25-J05-068

**Correct answer: D — NullPointerException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
List.of rejects null elements during factory execution. The null reference is type-compatible with String, so compilation succeeds but NullPointerException occurs. A assumes null support; B confuses the exception with duplicate checks of Set.of; C treats runtime validation as static typing.

### Пояснение (Русский)
List.of запрещает null при выполнении фабрики. Null совместим со String, компиляция успешна, но возникает NullPointerException. A предполагает поддержку null; B путает с проверкой дублей Set.of; C считает runtime-проверку статической типизацией.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J05-069

**Correct answer: A — IllegalArgumentException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 Set (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Set.html)

### Explanation (English)
Set.of rejects duplicate elements rather than silently deduplicating them. Equal Integer values 1 and 1 trigger IllegalArgumentException. B assumes HashSet construction behavior; C describes a null element; D wrongly rejects valid varargs invocation.

### Пояснение (Русский)
Set.of отклоняет дубли вместо молчаливого удаления повторов. Равные Integer 1 и 1 вызывают IllegalArgumentException. B предполагает поведение конструктора HashSet; C описывает null; D отвергает допустимый вызов.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J05-070

**Correct answer: B — 2**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L1 · **Reference:** Java SE 25 HashSet (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/HashSet.html)

### Explanation (English)
HashSet construction adds elements according to set equality. Repeated Integer 1 contributes one element, while 2 contributes another. Size is 2. A rejects a valid constructor; C counts the duplicate; D incorrectly merges distinct integers.

### Пояснение (Русский)
Конструктор HashSet добавляет элементы по равенству множества. Повтор Integer 1 даёт один элемент, 2 — другой. Size=2. A отклоняет конструктор; C считает дубль; D объединяет разные числа.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-071

**Correct answer: C — [3, 1, 2]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 LinkedHashSet (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashSet.html)

### Explanation (English)
The encounter order is insertion order: 3,1, then duplicate 3 (no change), then 2. C correct; A retains a duplicate; B rejects a valid collection constructor; D assumes sorted TreeSet semantics.

### Пояснение (Русский)
Encounter order — порядок вставки: 3,1, затем дубль 3 (без изменения), затем 2. C верно; A сохраняет дубль; B отвергает конструктор; D предполагает сортировку TreeSet.

**Verification expectation:** "[3, 1, 2]"; normal completion.

---

## OCP25-J05-072

**Correct answer: C — [1, 2, 3]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 TreeSet (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeSet.html)

### Explanation (English)
Without a comparator, TreeSet uses natural ordering. Integers 3,1,2 iterate as 1,2,3. A assumes descending order; B rejects a valid constructor; D uses insertion order instead.

### Пояснение (Русский)
Без comparator TreeSet использует natural ordering. Integer 3,1,2 обходятся как 1,2,3. A предполагает убывание; B отвергает конструктор; D использует порядок вставки.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J05-073

**Correct answer: D — 1:2**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
First put stores x=1; second put replaces it with 2 and returns the previous value 1. get reads 2. A returns the new rather than old value; B assumes no previous entry; C rejects valid calls.

### Пояснение (Русский)
Первый put хранит x=1; второй заменяет на 2 и возвращает прежнее 1. get читает 2. A возвращает новое вместо старого; B предполагает отсутствие записи; C отклоняет вызовы.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-074

**Correct answer: A — null**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
The key x exists with a null value. getOrDefault uses the default only when no mapping exists, so returns null; print(Object) renders null without unboxing. B treats null as absence; C assumes primitive zero; D assumes unboxing.

### Пояснение (Русский)
Ключ x существует со значением null. getOrDefault использует default только при отсутствии отображения, возвращает null; print(Object) печатает null без unboxing. B считает null отсутствием; C предполагает primitive zero; D предполагает распаковку.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J05-075

**Correct answer: B — 3**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
putIfAbsent treats an absent mapping or one currently mapped to null as eligible for replacement. It stores 3; get returns 3. A assumes null values are forbidden in HashMap; C treats a null mapping as protected; D assumes a primitive default.

### Пояснение (Русский)
putIfAbsent заменяет отсутствующее отображение или отображение с null. Сохраняется 3; get=3. A предполагает запрет null в HashMap; C считает null-отображение защищённым; D предполагает primitive default.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J05-076

**Correct answer: B — false**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
x maps to a nonnull 1, so computeIfPresent invokes the remapping function. Returning null removes the mapping. containsKey is false. A rejects valid lambda; C assumes a null mapping remains; D confuses removal sentinel with forbidden null.

### Пояснение (Русский)
x отображён в ненулевое 1, computeIfPresent вызывает remapping function. Возврат null удаляет отображение. containsKey=false. A отвергает lambda; C предполагает сохранение null-отображения; D путает маркер удаления с запрещённым null.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J05-077

**Correct answer: C — 5**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
First merge sees absence and stores 2 without calling Integer::sum. Second merge combines old 2 and incoming 3, storing 5. A ignores the second merge; B assumes absence causes null arithmetic; D treats merge as put.

### Пояснение (Русский)
Первый merge видит отсутствие и сохраняет 2 без Integer::sum. Второй объединяет прежнее 2 и входное 3, сохраняя 5. A игнорирует второй merge; B предполагает арифметику с null; D трактует merge как put.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J05-078

**Correct answer: D — IllegalArgumentException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
Map.of rejects duplicate keys, even if their values differ. The second a causes IllegalArgumentException at factory execution. A assumes last-write-wins; B describes a null key/value; C incorrectly rejects the valid signature.

### Пояснение (Русский)
Map.of запрещает повтор ключа даже при разных значениях. Второй a вызывает IllegalArgumentException при выполнении фабрики. A предполагает last-write-wins; B описывает null key/value; C отвергает допустимую сигнатуру.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J05-079

**Correct answer: A — 1**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
keySet is a view backed by the HashMap. Removing a deletes its mapping, leaving only b. A correct; B assumes detached keys; C removes every mapping; D incorrectly treats the key view of this mutable map as read-only.

### Пояснение (Русский)
keySet — view поверх HashMap. Удаление a удаляет его отображение, остаётся b. A верно; B предполагает отдельные ключи; C удаляет все записи; D ошибочно считает key view изменяемой map доступным только для чтения.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-080

**Correct answer: A — null**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 ArrayDeque (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html)

### Explanation (English)
poll retrieves and removes the head or returns null when empty. The empty deque returns null, rendered by print(Object). B assumes primitive zero; C describes remove(); D rejects the API.

### Пояснение (Русский)
poll извлекает и удаляет голову или возвращает null для пустой очереди. Пустой deque возвращает null, print(Object) выводит его. B предполагает primitive zero; C описывает remove(); D отвергает API.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J05-081

**Correct answer: B — NoSuchElementException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 ArrayDeque (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html)

### Explanation (English)
remove() is the throwing head-removal variant; an empty deque has no element and throws NoSuchElementException. A rejects legal code; C applies poll semantics; D confuses absence with a null reference.

### Пояснение (Русский)
remove() — выбрасывающий вариант удаления головы; пустой deque не имеет элемента и выбрасывает NoSuchElementException. A отклоняет код; C применяет poll; D путает отсутствие с null-ссылкой.

**Verification expectation:** "" then NoSuchElementException.

---

## OCP25-J05-082

**Correct answer: C — BA**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java SE 25 Deque (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Deque.html)

### Explanation (English)
addLast A creates [A]; push B inserts at the front, [B,A]. pop removes B from front; removeLast removes A from tail. Concatenation BA. A repeats A; B assumes empty before second removal; D treats push as append.

### Пояснение (Русский)
addLast A создаёт [A]; push B вставляет в начало, [B,A]. pop удаляет B с начала; removeLast удаляет A с конца. Конкатенация BA. A повторяет A; B предполагает пустую очередь до второго удаления; D трактует push как append.

**Verification expectation:** "BA"; normal completion.

---

## OCP25-J05-083

**Correct answer: D — NullPointerException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 ArrayDeque (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ArrayDeque.html)

### Explanation (English)
ArrayDeque prohibits null elements. The argument is statically compatible with String but offer throws NullPointerException at runtime. A assumes acceptance or silent failure; B names the wrong exception; C treats null validation as compilation.

### Пояснение (Русский)
ArrayDeque запрещает null-элементы. Аргумент статически совместим со String, но offer выбрасывает NullPointerException. A предполагает принятие или молчаливый отказ; B называет другое исключение; C считает null-проверку компиляцией.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J05-084

**Correct answer: D — 1:2**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 PriorityQueue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/PriorityQueue.html)

### Explanation (English)
The default priority queue uses natural ordering, and poll removes the least element each time. First 1, then 2. A assumes insertion order; B skips 2; C reverses the first two minima. Iterator order would not be guaranteed sorted.

### Пояснение (Русский)
PriorityQueue по умолчанию использует natural ordering, poll каждый раз удаляет наименьший элемент. Сначала 1, затем 2. A предполагает порядок вставки; B пропускает 2; C меняет минимумы местами. Порядок iterator не гарантированно отсортирован.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-085

**Correct answer: A — [2]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L2 · **Reference:** Java SE 25 Iterator (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Iterator.html)

### Explanation (English)
next returns the first element 1 and enables one remove for that element. ArrayList iterator supports removal; list becomes [2]. B removes the second element; C ignores the backed iterator; D would fit remove before next or a second remove without next.

### Пояснение (Русский)
next возвращает первый элемент 1 и разрешает одно remove для него. Iterator ArrayList поддерживает удаление; список [2]. B удаляет второй элемент; C игнорирует backed iterator; D подходит для remove до next или второго remove без next.

**Verification expectation:** "[2]"; normal completion.

---

## OCP25-J05-086

**Correct answer: B — [b, c, aa]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L3 · **Reference:** Java SE 25 Comparator (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html)

### Explanation (English)
Primary comparison is ascending length; b and c have length 1, aa length 2. Natural-order tie-break puts b before c. B correct; C sorts lexically first; D reverses the tie-break; A rejects valid method-reference inference.

### Пояснение (Русский)
Первичное сравнение — длина по возрастанию; b и c длины 1, aa длины 2. Natural-order tie-break ставит b перед c. B верно; C сначала сортирует лексически; D обращает tie-break; A отвергает вывод method reference.

**Verification expectation:** "[b, c, aa]"; normal completion.

---

## OCP25-J05-087

**Correct answer: C — [aa, b, c]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java SE 25 Comparator (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html)

### Explanation (English)
reversed is applied to the length comparator before thenComparing adds a new ascending lexical tie-break. aa first (length 2), then b,c (length 1). C correct; A ignores reversal; D reverses the later tie-break too; B rejects valid chaining.

### Пояснение (Русский)
reversed применяется к comparator длины до thenComparing, добавляющего новый возрастающий лексический tie-break. aa сначала (длина 2), затем b,c (длина 1). C верно; A игнорирует reverse; D обращает и последующий tie-break; B отклоняет chaining.

**Verification expectation:** "[aa, b, c]"; normal completion.

---

## OCP25-J05-088

**Correct answer: C — [aa, c, b]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java SE 25 Comparator (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html)

### Explanation (English)
Here reversed is called after the composite comparator has been built; it reverses both primary length and secondary natural order. Result [aa,c,b]. A ignores reversal; D reverses only length; B wrongly rejects valid chaining.

### Пояснение (Русский)
Здесь reversed вызван после построения составного comparator; обращаются и длина, и secondary natural order. Результат [aa,c,b]. A игнорирует reverse; D обращает только длину; B отклоняет допустимый chaining.

**Verification expectation:** "[aa, c, b]"; normal completion.

---

## OCP25-J05-089

**Correct answer: A, C, D — The set has size 1.; The comparator considers the two strings equal in ordering.; The ordering is inconsistent with String.equals.**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java SE 25 TreeSet (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeSet.html)

### Explanation (English)
Both strings have length 1, so compare returns zero although String.equals is false. TreeSet treats comparator-equivalent elements as the same set position, size 1. A,C,D true; B applies equals rather than comparator; E invents automatic enforcement of consistency with equals.

### Пояснение (Русский)
Обе строки длины 1, compare возвращает ноль при String.equals=false. TreeSet считает эквивалентные по comparator элементы одной позицией, size=1. A,C,D верны; B использует equals вместо comparator; E придумывает автоматическую проверку согласованности с equals.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-090

**Correct answer: A — 1:2**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L3 · **Reference:** Java SE 25 TreeMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeMap.html)

### Explanation (English)
CASE_INSENSITIVE_ORDER compares a and A as zero, so the second put updates the existing mapping, not a distinct key. Size=1 and get(a)=2. B,C count both keys; D assumes duplicate insertion is ignored rather than replacing the value.

### Пояснение (Русский)
CASE_INSENSITIVE_ORDER сравнивает a и A как ноль, второй put обновляет существующее отображение, не новый ключ. Size=1, get(a)=2. B,C считают оба ключа; D предполагает игнорирование повтора вместо замены значения.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-091

**Correct answer: B — [null, a, b]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L3 · **Reference:** Java SE 25 Comparator (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html)

### Explanation (English)
nullsFirst handles null before delegating nonnull comparisons to naturalOrder. Null comes first, then a,b in ascending order. B correct; A omits the wrapper's null handling; C uses nullsLast; D preserves the original nonnull order instead of sorting.

### Пояснение (Русский)
nullsFirst обрабатывает null до передачи ненулевых сравнений naturalOrder. Null первый, затем a,b по возрастанию. B верно; A игнорирует обработку null; C использует nullsLast; D сохраняет исходный порядок ненулевых вместо сортировки.

**Verification expectation:** "[null, a, b]"; normal completion.

---

## OCP25-J05-092

**Correct answer: B — [1, 2, 9]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
reversed returns a reverse-order view, initially [3,2,1]. set(0,9) changes the last element of the backing ArrayList. Original becomes [1,2,9]. A assumes unsupported set; C uses original indices; D treats the view as a snapshot.

### Пояснение (Русский)
reversed возвращает reverse-order view, изначально [3,2,1]. set(0,9) меняет последний элемент исходного ArrayList. Исходный [1,2,9]. A предполагает unsupported set; C использует исходные индексы; D считает view снимком.

**Verification expectation:** "[1, 2, 9]"; normal completion.

---

## OCP25-J05-093

**Correct answer: C — [1, 2, 3]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L3 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
The reversed view's first end corresponds to the original list's last end. addFirst(3) appends 3 to a. C correct; A ignores write-through; B assumes the view is unmodifiable; D adds at the original first end.

### Пояснение (Русский)
Начало reversed view соответствует концу исходного списка. addFirst(3) добавляет 3 в конец a. C верно; A игнорирует write-through; B считает view неизменяемым; D добавляет в начало оригинала.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J05-094

**Correct answer: D — 1:3**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L1 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
getFirst and getLast return the elements at the encounter-order ends, 1 and 3, not their indices. D correct; A reverses ends; B returns indices; C uses an outdated pre-Java-21 API assumption.

### Пояснение (Русский)
getFirst/getLast возвращают элементы на концах encounter order, 1 и 3, не индексы. D верно; A меняет концы; B возвращает индексы; C опирается на API до Java 21.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J05-095

**Correct answer: A — NoSuchElementException**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L2 · **Reference:** Java SE 25 List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
getFirst on an empty list throws NoSuchElementException by its sequenced contract. B assumes a null/no-op; C uses get(0) exception semantics; D assumes the API is absent in Java 25.

### Пояснение (Русский)
getFirst пустого списка выбрасывает NoSuchElementException по sequenced-контракту. B предполагает null/no-op; C использует исключение get(0); D считает API отсутствующим в Java 25.

**Verification expectation:** "" then NoSuchElementException.

---

## OCP25-J05-096

**Correct answer: A — [3, 1, 2]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L3 · **Reference:** Java SE 25 LinkedHashSet (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashSet.html)

### Explanation (English)
Unlike ordinary add of an existing element, addFirst explicitly repositions the existing 3 to the front. Size remains 3; order [3,1,2]. B ignores repositioning; C creates an impossible duplicate; D assumes explicit positioning unsupported.

### Пояснение (Русский)
В отличие от обычного add существующего элемента, addFirst явно перемещает 3 в начало. Size остаётся 3, порядок [3,1,2]. B игнорирует перемещение; C создаёт невозможный дубль; D считает явное позиционирование неподдерживаемым.

**Verification expectation:** "[3, 1, 2]"; normal completion.

---

## OCP25-J05-097

**Correct answer: B — UnsupportedOperationException**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L3 · **Reference:** Java SE 25 TreeSet (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeSet.html)

### Explanation (English)
TreeSet encounter order is determined by its comparator/natural order, not caller-selected positions. addFirst is present but always unsupported. B correct; A mistakes unsupported operation for missing method; C assumes successful insertion; D names the wrong exception.

### Пояснение (Русский)
Encounter order TreeSet определяется comparator/natural order, не выбранными пользователем позициями. addFirst существует, но всегда unsupported. B верно; A путает unsupported с отсутствием метода; C предполагает успех; D называет другое исключение.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-098

**Correct answer: C — b:a**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L3 · **Reference:** Java SE 25 LinkedHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashMap.html)

### Explanation (English)
putFirst(b,3) updates b and relocates its mapping to the front. Order b,a; firstEntry key b and lastEntry key a. A duplicates the first key; B assumes unsupported positioning; D applies ordinary put behavior without relocation.

### Пояснение (Русский)
putFirst(b,3) обновляет b и перемещает отображение в начало. Порядок b,a; firstEntry key b, lastEntry key a. A повторяет первый ключ; B предполагает unsupported positioning; D применяет обычный put без перемещения.

**Verification expectation:** "b:a"; normal completion.

---

## OCP25-J05-099

**Correct answer: D — b**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L2 · **Reference:** Java SE 25 LinkedHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/LinkedHashMap.html)

### Explanation (English)
The original encounter order is a,b. reversed exposes b,a, so its firstEntry key is b. A reads the original first entry; B assumes empty map; C rejects a supported view operation.

### Пояснение (Русский)
Исходный encounter order a,b. reversed представляет b,a, firstEntry key b. A читает исходный первый entry; B предполагает пустую map; C отклоняет поддерживаемую операцию.

**Verification expectation:** "b"; normal completion.

---

## OCP25-J05-100

**Correct answer: A, C — The code compiles.; setValue throws UnsupportedOperationException.**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java SE 25 SequencedMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/SequencedMap.html)

### Explanation (English)
firstEntry returns an entry snapshot of the first mapping; the returned entry does not support setValue. The method call type-checks, but throws UnsupportedOperationException. A,C true; B,D assume a write-through entry such as an eligible entrySet iterator entry; E confuses nonempty and empty maps.

### Пояснение (Русский)
firstEntry возвращает snapshot первого отображения; entry не поддерживает setValue. Вызов типизируется, но выбрасывает UnsupportedOperationException. A,C верны; B,D предполагают write-through entry как у подходящего entrySet iterator; E путает непустую и пустую map.

**Verification expectation:** "" then UnsupportedOperationException.
