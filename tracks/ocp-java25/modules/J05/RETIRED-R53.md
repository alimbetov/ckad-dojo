# R5.3 retired J05 questions and explanations

Supplementary; original evidence is historical.

## OCP25-J05-017

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<Number> n=new ArrayList<>();n.add(1);n.add(2.5);System.out.print(n.size());
    }
}
```

- A. `ClassCastException`
- B. `2`
- C. `1`
- D. `Compilation fails`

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


## OCP25-J05-023

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        Object o=List.of(1);System.out.print(o instanceof List<?>);
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `true`
- D. `false`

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


## OCP25-J05-026

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T> T id(T x){return x;}
    public static void main(String[] args) {
        String s=id("x");System.out.print(s);
    }
}
```

- A. `x`
- B. `null`
- C. `Compilation fails`
- D. `ClassCastException`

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

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T extends Number> double f(T x){return x.doubleValue();}
    public static void main(String[] args) {
        System.out.print(f(3));
    }
}
```

- A. `ClassCastException`
- B. `3.0`
- C. `3`
- D. `Compilation fails`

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

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T extends Number> void f(T x){}
    public static void main(String[] args) {
        f("3");
    }
}
```

- A. `The compiler converts the String argument to a Number`
- B. `Compilation fails`
- C. `No output`
- D. `ClassCastException`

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


## OCP25-J05-030

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static class Box<T>{static <U> U f(U x){return x;}}
    public static void main(String[] args) {
        System.out.print(Box.f(2));
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `2`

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

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static class Box<T>{T x;Box(T x){this.x=x;}}
    public static void main(String[] args) {
        Box<Number> b=new Box<>(1);System.out.print(b.x);
    }
}
```

- A. `1`
- B. `0`
- C. `Compilation fails`
- D. `ClassCastException`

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


## OCP25-J05-041

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? extends Number> a=List.of(1,2);Number n=a.get(0);System.out.print(n);
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `1`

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


## OCP25-J05-047

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? super Integer> a=new ArrayList<Object>();a.add(1);Object n=a.get(0);System.out.print(n);
    }
}
```

- A. `1`
- B. `0`
- C. `Compilation fails`
- D. `ClassCastException`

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


## OCP25-J05-055

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? super Number> a=new ArrayList<Object>();a.add(1);a.add(2.5);System.out.print(a.size());
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `2`
- D. `1`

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

