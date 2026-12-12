# R5.3 retired J06 questions and explanations

Supplementary; original evidence is historical.

## OCP25-J06-021

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Function<String,Integer> f=String::length;System.out.print(f.apply("abc"));
    }
}
```

- A. `The reference cannot be invoked without a separate receiver object`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `3`

---


## OCP25-J06-021

**Correct answer: D — 3**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
String::length is an unbound instance-method reference. The Function argument supplies the receiver; apply("abc") invokes its length and boxes 3. A ignores that the Function argument supplies the receiver; B rejects the valid unbound form; C invents null.

### Пояснение (Русский)
String::length — unbound instance-method reference. Аргумент Function становится receiver; apply("abc") вызывает length и упаковывает 3. A игнорирует, что аргумент Function предоставляет receiver; B отклоняет unbound form; C придумывает null.

**Verification expectation:** "3"; normal completion.

---


## OCP25-J06-025

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Function<String,Integer> f=Integer::parseInt;System.out.print(f.apply("12")+1);
    }
}
```

- A. `Compilation fails`
- B. `NumberFormatException`
- C. `13`
- D. `121`

---


## OCP25-J06-025

**Correct answer: C — 13**

**Topic:** Method References, Target Typing · **Difficulty:** L2 · **Reference:** JLS 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
The Function target selects parseInt(String), which returns primitive int 12; adaptation boxes it to Integer. +1 unboxes and performs numeric addition to 13. A rejects compatible adaptation; B assumes valid digits fail; D uses String concatenation.

### Пояснение (Русский)
Target Function выбирает parseInt(String), результат int 12 упаковывается в Integer. +1 распаковывает и численно складывает до 13. A отвергает adaptation; B считает допустимые цифры ошибкой; D использует конкатенацию String.

**Verification expectation:** "13"; normal completion.

---


## OCP25-J06-061

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of("a","b").collect(Collectors.joining(",","[","]")));
    }
}
```

- A. `Compilation fails`
- B. `[a,b]`
- C. `[a, b]`
- D. `a,b`

---


## OCP25-J06-061

**Correct answer: B — [a,b]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
joining inserts the delimiter only between elements and surrounds the whole result with the given prefix and suffix. Thus [a,b], without an added space. A rejects the valid overload; C invents a space; D omits prefix and suffix.

### Пояснение (Русский)
joining вставляет delimiter только между элементами и окружает результат заданными prefix и suffix. Получаем [a,b] без добавленного пробела. A отвергает перегрузку; C придумывает пробел; D пропускает prefix/suffix.

**Verification expectation:** "[a,b]"; normal completion.

---


## OCP25-J06-064

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.<Integer>empty().reduce(0,Integer::sum));
    }
}
```

- A. `null`
- B. `NoSuchElementException`
- C. `The identity is used only for a nonempty stream`
- D. `0`

---


## OCP25-J06-064

**Correct answer: D — 0**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
With identity-based reduce, an empty stream yields the identity itself, 0. A assumes null; B applies Optional retrieval semantics; C misunderstands the identity-based empty-stream result.

### Пояснение (Русский)
Reduce с identity на пустом stream возвращает сам identity, 0. A предполагает null; B применяет семантику извлечения Optional; C неверно понимает результат identity-based reduce на пустом stream.

**Verification expectation:** "0"; normal completion.

---


## OCP25-J06-065

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.<Integer>empty().reduce(Integer::sum).isEmpty());
    }
}
```

- A. `true`
- B. `false`
- C. `NoSuchElementException`
- D. `Compilation fails`

---


## OCP25-J06-065

**Correct answer: A — true**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The no-identity overload returns Optional<Integer>. Empty input has no reduced value, so the Optional is empty and isEmpty returns true. B assumes an implicit numeric identity; C confuses isEmpty with get; D rejects the overload.

Try changing `Stream.<Integer>empty()` to `Stream.of(0)`. Predict the result first.

This reduction has no identity argument. A one-element stream yields an Optional containing its only element, even when that element is zero. An Optional containing zero reports false for isEmpty().

### Пояснение (Русский)
У reduce(Integer::sum) нет начального значения. Когда поток пуст, складывать нечего и метод возвращает пустой Optional. У него isEmpty() даёт true, ответ A. Ноль автоматически не подставляется (B). Проверка isEmpty() безопасна для пустого результата (C). Такая перегрузка reduce существует (D).

Замени `Stream.<Integer>empty()` на `Stream.of(0)` и предскажи результат.

У этой свёртки нет начального значения. Если в потоке один элемент, результат содержит именно его, даже когда это ноль. У Optional со значением 0 метод isEmpty() возвращает false.

**Verification expectation:** "true"; normal completion.

---


## OCP25-J06-068

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of("a","b","a").collect(Collectors.toSet()).size());
    }
}
```

- A. `1`
- B. `Compilation fails`
- C. `2`
- D. `3`

---


## OCP25-J06-068

**Correct answer: C — 2**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
toSet accumulates distinct elements by equality: a and b, size 2. C correct; A merges unequal strings; D counts repeated a; B rejects a valid collector. Encounter order and concrete set implementation are not guaranteed.

### Пояснение (Русский)
toSet накапливает различные по равенству элементы a и b, size=2. C верно; A объединяет разные строки; D считает повтор a; B отвергает collector. Encounter order и конкретная реализация Set не гарантируются.

**Verification expectation:** "2"; normal completion.

---


## OCP25-J06-069

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var a=Stream.of(1,2).collect(Collectors.toCollection(ArrayList::new));a.add(3);System.out.print(a);
    }
}
```

- A. `UnsupportedOperationException`
- B. `[1, 2]`
- C. `Compilation fails`
- D. `[1, 2, 3]`

---


## OCP25-J06-069

**Correct answer: D — [1, 2, 3]**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
toCollection(ArrayList::new) explicitly supplies mutable ArrayList instances. After collecting 1 and 2, add(3) succeeds; D [1,2,3]. A applies Stream.toList immutability; B ignores add; C rejects constructor inference.

### Пояснение (Русский)
toCollection(ArrayList::new) явно предоставляет изменяемые ArrayList. После сбора 1 и 2 add(3) успешен; D [1,2,3]. A переносит неизменяемость Stream.toList; B игнорирует add; C отвергает вывод конструктора.

**Verification expectation:** "[1, 2, 3]"; normal completion.

---


## OCP25-J06-071

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of("a","bb").collect(Collectors.toMap(String::length,Function.identity()));System.out.print(m.get(2));
    }
}
```

- A. `Compilation fails`
- B. `bb`
- C. `a`
- D. `2`

---


## OCP25-J06-071

**Correct answer: B — bb**

**Topic:** Collectors, Grouping, Partitioning, Reduction · **Difficulty:** L2 · **Reference:** Java SE 25 Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Key mapper computes lengths 1 and 2; value mapper identity retains strings a and bb. Lookup key 2 returns bb. A rejects valid mapper inference; C reads key 1; D confuses key with value.

### Пояснение (Русский)
Key mapper вычисляет длины 1 и 2; value mapper identity сохраняет a и bb. По ключу 2 возвращается bb. A отвергает вывод mapper; C читает ключ 1; D путает ключ со значением.

**Verification expectation:** "bb"; normal completion.

---


## OCP25-J06-102

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3,4).gather(Gatherers.windowSliding(2)).toList());
    }
}
```

- A. `[[1, 2], [2, 3], [3, 4]]`
- B. `[[1, 2], [3, 4]]`
- C. `[[1], [2], [3], [4]]`
- D. `Compilation fails`

---


## OCP25-J06-102

**Correct answer: A — [[1, 2], [2, 3], [3, 4]]**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L2 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
windowSliding(2) emits each full overlapping pair in encounter order: [1,2],[2,3],[3,4]. B uses fixed windows; C uses size one; D assumes the stable Java 25 gatherer API is unavailable.

### Пояснение (Русский)
windowSliding(2) выдаёт каждую полную перекрывающуюся пару в encounter order: [1,2],[2,3],[3,4]. B использует fixed windows; C размер один; D считает стабильный Java 25 API отсутствующим.

**Verification expectation:** "[[1, 2], [2, 3], [3, 4]]"; normal completion.

---


## OCP25-J06-104

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.<Integer>empty().gather(Gatherers.windowFixed(3)).count());
    }
}
```

- A. `Compilation fails`
- B. `0`
- C. `1`
- D. `IllegalArgumentException`

---


## OCP25-J06-104

**Correct answer: B — 0**

**Topic:** Gatherers and Java 21–25 Differences · **Difficulty:** L2 · **Reference:** Java SE 25 Gatherers (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html)

### Explanation (English)
An empty input contains no element to form even a partial fixed window, so count returns 0. A rejects a stable API; C invents an empty emitted window; D treats valid size 3 as invalid.

### Пояснение (Русский)
Пустой вход не содержит элементов даже для частичного fixed window, count=0. A отвергает стабильный API; C придумывает выданное пустое окно; D считает размер 3 недопустимым.

**Verification expectation:** "0"; normal completion.

---

