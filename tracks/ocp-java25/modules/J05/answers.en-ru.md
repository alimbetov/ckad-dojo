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
int[] cannot widen to Object[]; primitive components do not participate in reference-array covariance. Compilation fails. A,D predict runtime failures before a valid program exists; C assumes a legal widening. Object a=new int[2] would compile.

### Пояснение (Русский)
int[] не расширяется до Object[]; примитивные компоненты не участвуют в ковариантности ссылочных массивов. Ошибка компиляции. A,D предсказывают runtime до получения корректной программы; C предполагает допустимое расширение. Object a=new int[2] компилируется.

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
Generics are invariant: Integer extends Number does not imply List<Integer> extends List<Number>. Otherwise a caller could insert Double through the Number reference. A correct; B assumes covariance; C,D predict runtime rather than the compile-time rejection.

### Пояснение (Русский)
Generics инвариантны: Integer extends Number не означает List<Integer> extends List<Number>. Иначе через ссылку Number можно было бы вставить Double. A верно; B предполагает ковариантность; C,D предсказывают runtime вместо ошибки компиляции.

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
List<String> is non-reifiable; new List<String>[2] cannot support the required runtime component checks and is forbidden. A correct; B assumes creation is legal; C,D defer the rejection to runtime. A declaration of List<String>[] alone is not the same as creation.

### Пояснение (Русский)
List<String> non-reifiable; new List<String>[2] не может обеспечить требуемую runtime-проверку компонента и запрещён. A верно; B считает создание допустимым; C,D откладывают отказ до runtime. Само объявление List<String>[] отличается от создания.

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
String cannot satisfy T extends Number. Java does not parse numeric strings during generic inference. B correct; A assumes parsing; C assumes legal invocation; D defers an unsatisfied bound to runtime.

### Пояснение (Русский)
String не удовлетворяет T extends Number. Java не разбирает числовые строки при generic inference. B верно; A предполагает parsing; C предполагает допустимый вызов; D переносит нарушение bound на runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-029

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 8.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.1)

### Explanation (English)
T belongs to a generic class instance type, but static field x belongs to the class independent of its type arguments. Using T there is forbidden. C correct; A,D assume the illegal declaration is ignored because unused; B predicts runtime.

### Пояснение (Русский)
T принадлежит параметризации экземпляра класса, static field x — классу независимо от аргументов типа. Использование T запрещено. C верно; A,D считают неиспользуемое объявление игнорируемым; B предсказывает runtime.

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
A class instance creation expression must name an instantiable class, not type variable T. Erasure does not supply a constructor for the unknown runtime type. B correct; A,D predict runtime; C assumes the unused local makes invalid source legal. A factory or Supplier<T> can provide instances.

### Пояснение (Русский)
Создание экземпляра должно именовать создаваемый класс, не переменную типа T. Erasure не предоставляет конструктор неизвестного типа. B верно; A,D предсказывают runtime; C считает неиспользуемую переменную оправданием. Экземпляр может предоставить фабрика или Supplier<T>.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-034

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L3 · **Reference:** JLS 15.10.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.10.1)

### Explanation (English)
T is non-reifiable; array creation requires a reifiable component type. new T[2] is rejected. A,B predict runtime failures; D assumes no use makes it legal. Passing an array factory avoids the generic creation restriction.

### Пояснение (Русский)
T non-reifiable; создание массива требует reifiable-компонент. new T[2] отклоняется. A,B предсказывают runtime; D считает отсутствие использования оправданием. Передача фабрики массива обходит ограничение создания.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-035

**Correct answer: D — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 8.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.2)

### Explanation (English)
Both f declarations erase to f(List), so their signatures clash in the same class. javac rejects the declarations before selecting an overload at the call. A assumes successful execution; B predicts runtime cast; C assumes runtime overload selection.

### Пояснение (Русский)
Оба объявления f стираются до f(List), сигнатуры конфликтуют в одном классе. javac отклоняет объявления до выбора перегрузки. A предполагает успех; B предсказывает runtime cast; C предполагает выбор перегрузки при выполнении.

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
If an intersection bound contains a class, it must be the first bound; subsequent bounds must be interfaces. Comparable<T> & Number violates this grammar/constraint. B correct; A,D predict runtime; C assumes the declaration is legal. Number & Comparable<T> is the valid order.

### Пояснение (Русский)
Если intersection bound содержит класс, он должен стоять первым; последующие границы — интерфейсы. Comparable<T> & Number нарушает правило. B верно; A,D предсказывают runtime; C считает объявление допустимым. Number & Comparable<T> — допустимый порядок.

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

### Пояснение (Русский)
Объявленная lower bound — Integer. Capture мог бы быть List<Integer>, поэтому Double нельзя безопасно добавить, хотя инициализатор ArrayList<Number>. C верно; A,B предсказывают runtime; D считает инициализатор определяющим статический доступ.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-046

**Correct answer: D — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L3 · **Reference:** JLS 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
? super Integer permits insertion of Integer, but a get may retrieve some other Object from a List<Number> or List<Object>. Its upper bound is Object; assigning directly to Integer is invalid. D correct; A assumes type is known from this insertion; B,C predict runtime before compilation.

### Пояснение (Русский)
? super Integer разрешает вставку Integer, но get может получить другой Object из List<Number> или List<Object>. Upper bound — Object; прямое присваивание Integer недопустимо. D верно; A считает тип известным по этой вставке; B,C предсказывают runtime до компиляции.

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
List<?> has unknown captured element type. String cannot be proven compatible, regardless of the initializer. A correct; B assumes assignment through declared wildcard is legal; C,D predict runtime. A wildcard is not a raw List.

### Пояснение (Русский)
List<?> имеет неизвестный capture элемента. Совместимость String не доказана независимо от инициализатора. A верно; B считает запись через wildcard допустимой; C,D предсказывают runtime. Wildcard — не raw List.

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

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
Index-based remove works without inserting an element; its return can be used as Object.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
remove по индексу работает без записи элемента; результат допустим как Object.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-052

**Correct answer: B, C, E — The original code fails compilation.; A generic helper can capture the unknown type once.; The wildcard does not make the ArrayList immutable.**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
Separate uses of the wildcard are not proven to share a capture for this set/get expression. A helper <T> void fix(List<T> x){x.set(0,x.get(0));} establishes one T. A/D ignore the compile-time error; E is true because the backing list is mutable.

### Пояснение (Русский)
Отдельные использования wildcard не доказывают общий capture для set/get. Helper <T> void fix(List<T> x){x.set(0,x.get(0));} устанавливает один T. A/D игнорируют ошибку компиляции; E верно: исходный список изменяем.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-053

**Correct answer: A — [1]**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
The helper captures the unknown element type once as T, making get and set compatible.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Helper один раз захватывает неизвестный тип как T, делая get и set совместимыми.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1]"; normal completion.

---

## OCP25-J05-054

**Correct answer: B — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
The upper-bounded reference could denote List<Double>; it does not establish the Integer lower-bound guarantee.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Ссылка с верхней границей могла бы обозначать List<Double>; гарантия нижней границы Integer не установлена.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-055

**Correct answer: C — 2**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
Both boxed values are Number subtypes and can be consumed by the lower-bounded list.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Оба упакованных значения — подтипы Number и допустимы в списке с нижней границей.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-056

**Correct answer: C — [3]**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
The source produces Number and destination consumes Number; the PECS bounds support safe transfer.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Источник производит Number, назначение потребляет Number; границы PECS обеспечивают безопасную передачу.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[3]"; normal completion.

---

## OCP25-J05-057

**Correct answer: D — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
List<Integer> is not a consumer of arbitrary Number, so it cannot satisfy ? super Number.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
List<Integer> не потребитель произвольного Number, поэтому не удовлетворяет ? super Number.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-058

**Correct answer: A — [1, 2]**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
Collections.copy replaces existing elements; its source/destination bounds allow Integer into Number.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Collections.copy заменяет существующие элементы; границы источника и назначения допускают Integer в Number.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J05-059

**Correct answer: A, D — The call compiles.; IndexOutOfBoundsException is thrown.**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
The source and destination types satisfy copy's variance contract. Destination size must already be sufficient; copy replaces elements, not appends. B/C assume growth, E incorrectly rejects compatible types.

### Пояснение (Русский)
Типы источника и назначения удовлетворяют variance-контракту copy. Размер назначения должен быть достаточным заранее; copy заменяет, не добавляет. B/C предполагают рост, E ошибочно отвергает совместимые типы.

**Verification expectation:** "" then IndexOutOfBoundsException.

---

## OCP25-J05-060

**Correct answer: B — UnsupportedOperationException**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
Null insertion passes the type check, but List.of is unmodifiable. A wildcard does not determine mutability.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Вставка null проходит проверку типов, но List.of неизменяемый. Wildcard не определяет изменяемость.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-061

**Correct answer: C — [1, 1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
int argument selects remove(int index), removing the second element.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Аргумент int выбирает remove(int index), удаляя второй элемент.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1, 1]"; normal completion.

---

## OCP25-J05-062

**Correct answer: D — [2, 1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
Integer selects remove(Object) in strict reference invocation; first equal element is removed.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Integer выбирает remove(Object) на строгой ссылочной фазе; удаляется первый равный элемент.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[2, 1]"; normal completion.

---

## OCP25-J05-063

**Correct answer: A — UnsupportedOperationException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
List.of is unmodifiable; even replacement via set is prohibited.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
List.of неизменяемый; даже замена через set запрещена.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-064

**Correct answer: A — UnsupportedOperationException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
Arrays.asList is fixed-size; unlike set, structural add is unsupported.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Arrays.asList фиксированного размера; в отличие от set структурный add не поддерживается.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-065

**Correct answer: B — [1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
subList is a backed range view; clearing indices 1 and 2 removes them from the parent.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
subList — представление диапазона; очистка индексов 1 и 2 удаляет их из исходного списка.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1]"; normal completion.

---

## OCP25-J05-066

**Correct answer: B, C, D — The output is [1, 2].; A mutation through a is visible through b.; Calling b.add(3) throws UnsupportedOperationException.**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L4 · **Reference:** Java 25 API java.util

### Explanation (English)
Unmodifiable wrapper delegates reads to the original list and blocks writes through itself. The source remains mutable; A/E confuse view with snapshot or freeze.

### Пояснение (Русский)
Unmodifiable-обёртка делегирует чтение исходному списку и блокирует запись через себя. Источник остаётся изменяемым; A/E путают view со снимком или заморозкой.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J05-067

**Correct answer: D — [1]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
copyOf produces an unmodifiable list whose contents do not track later source modifications.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
copyOf создаёт неизменяемый список, содержимое которого не отслеживает дальнейшие изменения источника.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1]"; normal completion.

---

## OCP25-J05-068

**Correct answer: D — NullPointerException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
List.of rejects null elements at creation; type inference is not the problem.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
List.of отклоняет null при создании; проблема не в выводе типа.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J05-069

**Correct answer: A — IllegalArgumentException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
Set.of rejects duplicate elements instead of silently collapsing them.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Set.of отклоняет дубликаты, а не молча объединяет их.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J05-070

**Correct answer: B — 2**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
HashSet collapses equal elements; the two occurrences of 1 form one member.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
HashSet объединяет равные элементы; два вхождения 1 образуют один элемент.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-071

**Correct answer: C — [3, 1, 2]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
LinkedHashSet keeps insertion encounter order and suppresses duplicate 3.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
LinkedHashSet сохраняет порядок вставки и устраняет повтор 3.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[3, 1, 2]"; normal completion.

---

## OCP25-J05-072

**Correct answer: C — [1, 2, 3]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
TreeSet uses natural ordering by default, not insertion order.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
TreeSet по умолчанию использует естественный порядок, а не порядок вставки.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J05-073

**Correct answer: D — 1:2**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
put returns the previous mapping and replaces it with the new value.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
put возвращает предыдущее отображение и заменяет его новым значением.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-074

**Correct answer: A — null**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
getOrDefault returns the mapped null for an existing key; the default is only for absence.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
getOrDefault возвращает отображённый null для существующего ключа; default только для отсутствия.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J05-075

**Correct answer: B — 3**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
putIfAbsent treats a null mapping like absence and associates the supplied value.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
putIfAbsent трактует null-отображение как отсутствие и записывает переданное значение.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J05-076

**Correct answer: B — false**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
A null remapping result removes the entry; it is not stored as a null value.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Null-результат remapping удаляет запись, а не сохраняет null как значение.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J05-077

**Correct answer: C — 5**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
First merge inserts 2; second remaps existing 2 and supplied 3 to 5.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Первый merge вставляет 2; второй объединяет существующее 2 и переданное 3 в 5.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J05-078

**Correct answer: D — IllegalArgumentException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
Map.of requires distinct keys and rejects duplicates at creation.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Map.of требует различные ключи и отклоняет дубликаты при создании.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J05-079

**Correct answer: A — 1**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
keySet is a backed view; removing a key removes its map entry.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
keySet — представление на основе map; удаление ключа удаляет запись.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-080

**Correct answer: A — null**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
poll returns null when the queue is empty; remove would throw.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
poll возвращает null при пустой очереди; remove выбросил бы исключение.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J05-081

**Correct answer: B — NoSuchElementException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
The no-argument remove throws when the queue is empty, unlike poll.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
remove без аргументов выбрасывает исключение при пустой очереди, в отличие от poll.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then NoSuchElementException.

---

## OCP25-J05-082

**Correct answer: C — BA**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
push and pop operate at the front; removeLast removes A from the rear.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
push и pop работают с началом; removeLast удаляет A с конца.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "BA"; normal completion.

---

## OCP25-J05-083

**Correct answer: D — NullPointerException**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
ArrayDeque prohibits null elements, including via offer.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
ArrayDeque запрещает null-элементы, в том числе через offer.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J05-084

**Correct answer: D — 1:2**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
Natural-order priority queue removes the least element first; iteration order is a separate contract.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
PriorityQueue с естественным порядком удаляет минимум первым; порядок итерации — отдельный контракт.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-085

**Correct answer: A — [2]**

**Topic:** List, Set, Map, Queue, Deque · **Difficulty:** L3 · **Reference:** Java 25 API java.util

### Explanation (English)
Iterator.remove after a successful next removes the last returned element once.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Iterator.remove после успешного next удаляет последний возвращённый элемент один раз.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[2]"; normal completion.

---

## OCP25-J05-086

**Correct answer: B — [b, c, aa]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
Length is the primary key; natural string order breaks the tie between b and c.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Длина — первичный ключ; естественный порядок строк разрешает равенство b и c.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[b, c, aa]"; normal completion.

---

## OCP25-J05-087

**Correct answer: C — [aa, b, c]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
Only the length comparator is reversed before the ascending tie-breaker is appended.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Только компаратор длины разворачивается до добавления возрастающего tie-breaker.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[aa, b, c]"; normal completion.

---

## OCP25-J05-088

**Correct answer: C — [aa, c, b]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
Reversing after composition reverses both primary and secondary comparisons.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Разворот после композиции разворачивает и первичное, и вторичное сравнение.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[aa, c, b]"; normal completion.

---

## OCP25-J05-089

**Correct answer: A, C, D — The set has size 1.; The comparator considers the two strings equal in ordering.; The ordering is inconsistent with String.equals.**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
Length comparator returns zero for both one-character strings; TreeSet treats them as one position. equals distinguishes a and b, hence inconsistency. B uses equals rather than compare, E invents an exception.

### Пояснение (Русский)
Компаратор длины возвращает ноль для односимвольных строк; TreeSet считает их одной позицией. equals различает a и b, поэтому есть несогласованность. B использует equals вместо compare, E придумывает исключение.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-090

**Correct answer: A — 1:2**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
The comparator treats a and A as equal keys; the second put replaces the value.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Компаратор считает a и A равными ключами; второй put заменяет значение.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-091

**Correct answer: B — [null, a, b]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
nullsFirst handles null before applying natural order to non-null strings.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
nullsFirst обрабатывает null перед естественным порядком ненулевых строк.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[null, a, b]"; normal completion.

---

## OCP25-J05-092

**Correct answer: B — [1, 2, 9]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
The reverse view's first index maps to the backing list's last index; set writes through.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Первый индекс reverse-view соответствует последнему индексу исходного списка; set меняет его.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1, 2, 9]"; normal completion.

---

## OCP25-J05-093

**Correct answer: C — [1, 2, 3]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
The reverse view swaps first and last, so addFirst there appends to the backing list.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Reverse-view меняет начало и конец местами; addFirst там добавляет в конец исходного списка.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---

## OCP25-J05-094

**Correct answer: D — 1:3**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
Sequenced list operations expose the first and last elements, not their indices.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Sequenced-операции списка возвращают первый и последний элементы, не индексы.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J05-095

**Correct answer: A — NoSuchElementException**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
getFirst on an empty List throws NoSuchElementException by the sequenced API contract.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
getFirst пустого List выбрасывает NoSuchElementException по контракту sequenced API.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then NoSuchElementException.

---

## OCP25-J05-096

**Correct answer: A — [3, 1, 2]**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
LinkedHashSet.addFirst repositions an existing member without duplicating it.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
LinkedHashSet.addFirst перемещает существующий элемент, не дублируя его.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "[3, 1, 2]"; normal completion.

---

## OCP25-J05-097

**Correct answer: B — UnsupportedOperationException**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
Sorted sets determine positions by comparison; explicit positional insertion is unsupported.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Sorted set определяет позиции сравнением; явная позиционная вставка не поддерживается.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J05-098

**Correct answer: C — b:a**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
putFirst repositions existing b and updates its value; a becomes last.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
putFirst перемещает существующий b и обновляет значение; a становится последним.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "b:a"; normal completion.

---

## OCP25-J05-099

**Correct answer: D — b**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
A reversed sequenced map view has the original last entry first.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
В reverse-view sequenced map первой становится последняя исходная запись.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "b"; normal completion.

---

## OCP25-J05-100

**Correct answer: A, C — The code compiles.; setValue throws UnsupportedOperationException.**

**Topic:** Comparable, Comparator, Sequenced Collections · **Difficulty:** L4 · **Reference:** Java 25 API Comparator, Comparable, SequencedCollection, SequencedMap

### Explanation (English)
firstEntry returns a snapshot entry that cannot be mutated. setValue is declared but unsupported; B/D assume iterator-entry semantics, E contradicts nonempty map behavior.

### Пояснение (Русский)
firstEntry возвращает неизменяемый снимок записи. setValue объявлен, но не поддерживается; B/D предполагают семантику записи итератора, E противоречит непустой map.

**Verification expectation:** "" then UnsupportedOperationException.
