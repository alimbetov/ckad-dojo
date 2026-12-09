# J05 — Answer key and bilingual explanations

Authored; actual runtime and independent review pending. See guide for references.

## OCP25-J05-001

**Correct answer: B — 3**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Assignment copies the array reference; both variables designate the same mutable array.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Присваивание копирует ссылку на массив; обе переменные обозначают один изменяемый массив.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J05-002

**Correct answer: C — 1:3**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Cloning a primitive array creates a distinct array with copied primitive elements.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
clone примитивного массива создаёт отдельный массив с копиями элементов.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J05-003

**Correct answer: D — 9**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
The outer clone is shallow; the inner int[] references are shared.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Клон внешнего массива поверхностный; ссылки на внутренние int[] общие.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "9"; normal completion.

---

## OCP25-J05-004

**Correct answer: A, C, D — The assignment to a compiles.; The runtime array type is String[].; ArrayStoreException is thrown.**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L4 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Reference-array covariance permits Object[] a=new String[2], and a[0]=42 is statically legal. The runtime component check rejects the boxed Integer with ArrayStoreException, not ClassCastException. B ignores the runtime check; E confuses cast with store.

### Пояснение (Русский)
Ковариантность допускает Object[] a=new String[2], запись 42 статически законна. Runtime-проверка компонента отклоняет Integer через ArrayStoreException, не ClassCastException. B игнорирует проверку, E путает cast и запись.

**Verification expectation:** "" then ArrayStoreException.

---

## OCP25-J05-005

**Correct answer: A — false**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
A primitive array is an Object but not an Object[]; its components are not references.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Примитивный массив является Object, но не Object[]: его элементы не ссылки.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J05-006

**Correct answer: B — Compilation fails**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
int[] is not a subtype of Object[]; the assignment fails before execution.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
int[] не подтип Object[]; присваивание не компилируется.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-007

**Correct answer: C — 2**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
int[][] contains references to int[] objects; it is a subtype of Object[]. Outer length is two.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
int[][] содержит ссылки на int[] и является подтипом Object[]. Длина внешнего массива — два.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-008

**Correct answer: C — NullPointerException**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Only the outer array is allocated; each inner reference defaults to null.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Выделен только внешний массив; каждая внутренняя ссылка по умолчанию null.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J05-009

**Correct answer: D — 1:2**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Java arrays of arrays can be ragged; each inner array has its own length.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Массивы массивов могут иметь разную длину строк; у каждого внутреннего массива своя длина.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J05-010

**Correct answer: A — NegativeArraySizeException**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Negative array dimension is checked at runtime; it is not an invalid index or a syntax error.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Отрицательный размер проверяется при выполнении; это не недопустимый индекс и не ошибка синтаксиса.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then NegativeArraySizeException.

---

## OCP25-J05-011

**Correct answer: B — ArrayIndexOutOfBoundsException**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Length one permits index zero only. Index one causes a runtime bounds exception.
The operation is statically valid but fails at runtime; normal completion and compile-error alternatives are incorrect.

### Пояснение (Русский)
Длина один допускает только индекс ноль. Индекс один вызывает исключение границ.
Операция статически допустима, но падает при выполнении; нормальное завершение и ошибка компиляции неверны.

**Verification expectation:** "" then ArrayIndexOutOfBoundsException.

---

## OCP25-J05-012

**Correct answer: B — 1**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Sorting produces [1,2,3]; binary search returns the zero-based position of 2.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Сортировка даёт [1,2,3]; binarySearch возвращает индекс 2, равный одному.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-013

**Correct answer: C — -3**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
The insertion point is 2; absent-key result is -(insertion point)-1 = -3.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Позиция вставки 2; для отсутствующего ключа результат -(позиция)-1 = -3.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "-3"; normal completion.

---

## OCP25-J05-014

**Correct answer: D — z**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L3 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
Arrays.asList provides a fixed-size list backed by the array. set writes through.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Arrays.asList даёт список фиксированного размера на основе массива. set изменяет исходный массив.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "z"; normal completion.

---

## OCP25-J05-015

**Correct answer: A, B, E — The list has one element.; The element has array type int[].; The output is 1:3.**

**Topic:** Arrays, Covariance, Reified Types · **Difficulty:** L4 · **Reference:** JLS 10, 4.7, 5.1.6

### Explanation (English)
The generic varargs invocation receives a single reference of type int[], not three Integer values. The list contains that array and its length is three. C/D incorrectly assume elementwise boxing.

### Пояснение (Русский)
Generic varargs получает одну ссылку int[], не три Integer. Список содержит этот массив длины три. C/D ошибочно предполагают поэлементный boxing.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J05-016

**Correct answer: A — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Generic types are invariant: List<Integer> is not List<Number> even though Integer extends Number.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Generic-типы инвариантны: List<Integer> не List<Number>, хотя Integer наследует Number.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-017

**Correct answer: B — 2**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Diamond infers Number from the target; both Integer and Double can be stored as Number.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Diamond выводит Number из целевого типа; Integer и Double допустимы как Number.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-018

**Correct answer: C — 2**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Without a target or constructor constraints diamond infers Object here, so both values are permitted.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Без целевого типа и ограничений конструктора diamond здесь выводит Object, оба значения допустимы.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-019

**Correct answer: D — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Type arguments must be reference types; use Integer, not int.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Аргументы generic должны быть ссылочными типами; используйте Integer, не int.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-020

**Correct answer: D — true**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Ordinary ArrayList instances share the same erased runtime class regardless of type arguments.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Обычные ArrayList имеют один стёртый runtime-класс независимо от аргументов типа.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J05-021

**Correct answer: A — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Parameterized List<String> is non-reifiable; direct generic array creation is forbidden.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Параметризованный List<String> не reifiable; прямое создание такого массива запрещено.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-022

**Correct answer: B — 1**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
An all-unbounded-wildcard parameterized type is reifiable, so its array can be created.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Тип со всеми неограниченными wildcard reifiable, поэтому его массив можно создать.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-023

**Correct answer: C — true**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
List<?> is reifiable; instanceof checks the runtime List type, not element types.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
List<?> reifiable; instanceof проверяет runtime-тип List, не типы элементов.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J05-024

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
An Object cannot be safely tested against non-reifiable List<String>; no runtime element-type check is available.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Object нельзя безопасно проверить на non-reifiable List<String>; runtime-проверки типа элементов нет.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-025

**Correct answer: A, C, D — The raw add call can compile with an unchecked warning.; The raw alias permits heap pollution.; A cast to String on retrieval fails.**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Erasure and raw access permit insertion of an Integer; the ArrayList stores references without enforcing String. The compiler-inserted cast on a.get(0) fails. B applies array store checking to a generic list, E incorrectly assumes reification.

### Пояснение (Русский)
Erasure и raw-доступ допускают вставку Integer; ArrayList не проверяет String при записи. Вставленный компилятором cast при a.get(0) падает. B применяет проверку массива к generic list, E ошибочно предполагает reification.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J05-026

**Correct answer: A — x**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Method inference chooses String from the argument and target. Generic return type is preserved at compile time.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Вывод типа метода выбирает String по аргументу и цели. Generic-результат сохраняется при компиляции.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "x"; normal completion.

---

## OCP25-J05-027

**Correct answer: B — 3.0**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
T is bounded by Number, so doubleValue is available; int boxes to Integer.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
T ограничен Number, поэтому doubleValue доступен; int упаковывается в Integer.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "3.0"; normal completion.

---

## OCP25-J05-028

**Correct answer: B — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
String violates the upper bound Number; no numeric parsing is performed by inference.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
String нарушает верхнюю границу Number; вывод типов не выполняет числовой парсинг.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-029

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
A static member cannot use the class type parameter T because it is shared by all instantiations.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Static-член не может использовать параметр класса T: он общий для всех параметризаций.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-030

**Correct answer: D — 2**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
A static generic method may declare its own independent type parameter U.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Static generic-метод может объявить собственный независимый параметр U.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J05-031

**Correct answer: A — 1**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Target typing infers Number, and boxed Integer is a valid constructor argument.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Целевой тип выводит Number, упакованный Integer допустим как аргумент конструктора.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-032

**Correct answer: B, D — The inferred Box type is Box<Integer>.; The assignment of 2.5 fails compilation.**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
var provides no target; constructor argument 1 infers Integer. The variable's static parameterization does not change after declaration, so assigning Double is rejected. A/C/E misrepresent inference or runtime checking.

### Пояснение (Русский)
var не предоставляет цели; аргумент 1 выводит Integer. Статическая параметризация не меняется после объявления, поэтому Double запрещён. A/C/E неверно трактуют inference или runtime-проверки.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-033

**Correct answer: B — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
A type variable is not a concrete instantiable class; erasure cannot supply a constructor.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Переменная типа не конкретный создаваемый класс; стирание не даёт конструктор.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-034

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
T is non-reifiable; generic array creation is forbidden.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
T не reifiable; создание generic-массива запрещено.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-035

**Correct answer: D — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Both parameter types erase to List; the methods have a name clash.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Оба типа параметра стираются до List; методы конфликтуют по имени и сигнатуре.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-036

**Correct answer: D — aa**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
The specialized method overrides the substituted signature; a bridge supports erased dispatch.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Специализированный метод переопределяет подставленную сигнатуру; bridge обеспечивает стёртую диспетчеризацию.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "aa"; normal completion.

---

## OCP25-J05-037

**Correct answer: A — -1**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Integer satisfies both bounds; compareTo orders 1 before 2.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Integer удовлетворяет обеим границам; compareTo ставит 1 перед 2.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "-1"; normal completion.

---

## OCP25-J05-038

**Correct answer: B — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
A class bound, if present, must be first in an intersection bound; Number cannot follow an interface.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Граница-класс, если есть, должна быть первой в intersection bound; Number не может следовать за интерфейсом.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-039

**Correct answer: C — 1:2.5**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Explicit type argument Number allows both boxed numeric subtypes. Concatenation uses their string values.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Явный аргумент Number допускает оба упакованных числовых подтипа. Конкатенация использует строковые значения.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1:2.5"; normal completion.

---

## OCP25-J05-040

**Correct answer: C — Compilation fails**

**Topic:** Generics, Bounds, Type Erasure · **Difficulty:** L4 · **Reference:** JLS 4.4,4.5,4.6,8.4.2,18

### Explanation (English)
Argument requires a type accepting Double while the target requires Integer; the inference constraints cannot both hold.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Аргумент требует тип, принимающий Double, цель требует Integer; ограничения вывода несовместимы.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-041

**Correct answer: D — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
The captured element type is a subtype of Number, so reading as Number is safe.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Захваченный тип элемента является подтипом Number, поэтому чтение как Number безопасно.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-042

**Correct answer: A, C, D — The original add fails compilation.; Reading as Number is allowed.; Replacing add(1) with add(null) compiles.**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
Capture is an unknown subtype of Number. It can be read as Number, but an Integer may not fit the capture. Null fits any reference capture; ArrayList permits it. B uses initializer rather than declared type, E confuses wildcard with mutability.

### Пояснение (Русский)
Capture — неизвестный подтип Number. Чтение Number допустимо, но Integer может не соответствовать capture. Null подходит любой ссылочной capture; ArrayList его разрешает. B опирается на инициализатор вместо объявленного типа, E путает wildcard и изменяемость.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-043

**Correct answer: B — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
null is compatible with any reference capture; ArrayList permits null.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
null совместим с любым ссылочным capture; ArrayList разрешает null.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-044

**Correct answer: B — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
The lower bound guarantees Integer can be written; the read has static type Object.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Нижняя граница гарантирует запись Integer; чтение имеет статический тип Object.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-045

**Correct answer: C — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
The actual element type might be Integer; Double is not guaranteed to fit.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Фактическим типом элемента может быть Integer; Double не гарантированно подходит.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-046

**Correct answer: D — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
A lower bound does not guarantee an Integer read; get returns the captured type with upper bound Object.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
Нижняя граница не гарантирует чтение Integer; get возвращает capture с верхней границей Object.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-047

**Correct answer: A — 1**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
Object is a safe read type for this lower-bounded wildcard; insertion of Integer is valid.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Object — безопасный тип чтения для wildcard с нижней границей; вставка Integer допустима.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J05-048

**Correct answer: A — Compilation fails**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
List<?> hides its element type; knowing the initializer does not change the captured static type.
Output and runtime exception alternatives cannot occur because compilation fails.

### Пояснение (Русский)
List<?> скрывает тип элемента; знание инициализатора не меняет статический capture.
Варианты вывода и runtime-исключения невозможны: компиляция не проходит.

**Verification expectation:** Compilation failure.

---

## OCP25-J05-049

**Correct answer: B — true**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
An unbounded wildcard permits null insertion; ArrayList supports it and Object read can compare to null.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
Неограниченный wildcard допускает вставку null; ArrayList поддерживает её, чтение Object можно сравнить с null.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J05-050

**Correct answer: C — 0**

**Topic:** Wildcards, PECS, Capture · **Difficulty:** L4 · **Reference:** JLS 4.5.1,5.1.10,18

### Explanation (English)
clear does not require an element type; wildcard is not a read-only guarantee.
The result follows the contract above; alternative outputs require different code or a different contract.

### Пояснение (Русский)
clear не требует знания типа элемента; wildcard не означает неизменяемость.
Результат следует из указанного контракта; другие варианты требуют иного кода или контракта.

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
