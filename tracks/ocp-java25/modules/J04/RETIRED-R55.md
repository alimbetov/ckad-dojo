# Retired R5.5 — J04

Historical only, baseline 89f0dd7f5b0626ea8f27ce7fd41ba3aac35d3589.

## OCP25-J04-005

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;}}
    static class B extends A{int f(){return super.f()+1;}}
    public static void main(String[] args) {
        System.out.print(new B().f());
    }
}
```

- A. `1`
- B. `StackOverflowError`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J04-005

**Correct answer: D — 2**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
super.f invokes A.f directly and returns 1; B adds 1. A omits addition; B assumes recursion; C rejects a legal super call.

### Пояснение (Русский)
super.f непосредственно вызывает A.f и возвращает 1; B добавляет 1. A пропускает сложение; B предполагает рекурсию; C отвергает super.

**Verification expectation:** "2"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-005",
    "questionId": "OCP25-J04-005",
    "code": "class Test {\n    static class A{int f(){return 1;}}\n    static class B extends A{int f(){return super.f()+1;}}\n    public static void main(String[] args) {\n        System.out.print(new B().f());\n    }\n}",
    "stdout": "2",
    "exception": null
  }
]
```

## OCP25-J04-006

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;}}
    static class B extends A{int f(){return 2;}int g(){return 3;}}
    public static void main(String[] args) {
        A a=new B();System.out.print(a.g());
    }
}
```

- A. `Compilation fails`
- B. `3`
- C. `2`
- D. `The method is selected from B at runtime, but only after an implicit cast`

---

## OCP25-J04-006

**Correct answer: A — Compilation fails**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.1)

### Explanation (English)
Lookup starts at static A, which has no g. B's runtime class cannot expand the compile-time method set. B assumes runtime lookup; C confuses f and g; D incorrectly invents an implicit cast to expand the method set.

### Пояснение (Русский)
Поиск начинается со статического A, где нет g. Runtime-класс B не расширяет набор методов на этапе компиляции. B предполагает runtime lookup; C путает f и g; D ошибочно придумывает неявный cast для расширения набора методов.

**Verification expectation:** Compilation failure.

---

```json
[
  {
    "id": "OCP25-J04-006",
    "questionId": "OCP25-J04-006",
    "code": "class Test {\n    static class A{int f(){return 1;}}\n    static class B extends A{int f(){return 2;}int g(){return 3;}}\n    public static void main(String[] args) {\n        A a=new B();System.out.print(a.g());\n    }\n}",
    "stdout": null,
    "exception": null
  }
]
```

## OCP25-J04-007

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}
    static class B extends A{int g(){return 3;}}
    public static void main(String[] args) {
        A a=new B();System.out.print(((B)a).g());
    }
}
```

- A. `Compilation fails`
- B. `3`
- C. `0`
- D. `ClassCastException`

---

## OCP25-J04-007

**Correct answer: B — 3**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.5)

### Explanation (English)
The A-to-B cast is legal and succeeds for the actual B object. The resulting static type exposes g=3. A rejects the cast; C invents default; D assumes the runtime object is not B.

### Пояснение (Русский)
Cast A→B допустим и успешен для фактического B. Новый статический тип открывает g=3. A отвергает cast; C придумывает default; D считает объект не B.

**Verification expectation:** "3"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-007",
    "questionId": "OCP25-J04-007",
    "code": "class Test {\n    static class A{}\n    static class B extends A{int g(){return 3;}}\n    public static void main(String[] args) {\n        A a=new B();System.out.print(((B)a).g());\n    }\n}",
    "stdout": "3",
    "exception": null
  }
]
```

## OCP25-J04-009

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}
    static class B extends A{}
    public static void main(String[] args) {
        A a=null;B b=(B)a;System.out.print(b==null);
    }
}
```

- A. `ClassCastException`
- B. `NullPointerException`
- C. `true`
- D. `false`

---

## OCP25-J04-009

**Correct answer: C — true**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 5.1.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.6)

### Explanation (English)
A reference cast preserves null; no incompatible object exists. b==null is true. A treats null as a wrong type; B invents dereference; D assumes a cast creates an instance.

### Пояснение (Русский)
Cast ссылочного типа сохраняет null; несовместимого объекта нет. b==null true. A считает null неверным типом; B придумывает разыменование; D считает cast созданием экземпляра.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-009",
    "questionId": "OCP25-J04-009",
    "code": "class Test {\n    static class A{}\n    static class B extends A{}\n    public static void main(String[] args) {\n        A a=null;B b=(B)a;System.out.print(b==null);\n    }\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J04-010

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}
    static class B extends A{}
    static class C extends A{}
    public static void main(String[] args) {
        A a=new B();System.out.print(a instanceof C);
    }
}
```

- A. `true`
- B. `ClassCastException`
- C. `Compilation fails`
- D. `false`

---

## OCP25-J04-010

**Correct answer: D — false**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
Static A may denote C, making instanceof legal. Actual B is not C, so false. A confuses common superclass with membership; B treats instanceof as a throwing cast; C uses initializer rather than static type.

### Пояснение (Русский)
Статический A может обозначать C, поэтому instanceof допустим. Фактический B не C, false. A путает общий суперкласс с принадлежностью; B считает instanceof выбрасывающим cast; C опирается на инициализатор вместо статического типа.

**Verification expectation:** "false"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-010",
    "questionId": "OCP25-J04-010",
    "code": "class Test {\n    static class A{}\n    static class B extends A{}\n    static class C extends A{}\n    public static void main(String[] args) {\n        A a=new B();System.out.print(a instanceof C);\n    }\n}",
    "stdout": "false",
    "exception": null
  }
]
```

## OCP25-J04-013

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{String f(){return "A";}}
    static class B extends A{String f(){return "B";}}
    public static void main(String[] args) {
        A[] a={new A(),new B()};for(A x:a)System.out.print(x.f());
    }
}
```

- A. `Compilation fails`
- B. `AB`
- C. `AA`
- D. `BB`

---

## OCP25-J04-013

**Correct answer: B — AB**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
A[] holds an A and a B in order. Each f dispatches by actual object, printing A then B. A rejects valid subtype elements; C uses static binding; D assumes all elements are B.

### Пояснение (Русский)
A[] содержит A и B по порядку. Каждый f диспетчеризуется по объекту, вывод AB. A запрещает subtype elements; C использует static binding; D считает все элементы B.

**Verification expectation:** "AB"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-013",
    "questionId": "OCP25-J04-013",
    "code": "class Test {\n    static class A{String f(){return \"A\";}}\n    static class B extends A{String f(){return \"B\";}}\n    public static void main(String[] args) {\n        A[] a={new A(),new B()};for(A x:a)System.out.print(x.f());\n    }\n}",
    "stdout": "AB",
    "exception": null
  }
]
```

## OCP25-J04-015

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}
    static class B extends A{}
    public static void main(String[] args) {
        A[] a=new B[1];a[0]=null;System.out.print(a[0]==null);
    }
}
```

- A. `false`
- B. `ArrayStoreException`
- C. `Compilation fails`
- D. `true`

---

## OCP25-J04-015

**Correct answer: D — true**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 10.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html#jls-10.5)

### Explanation (English)
Null is compatible with any reference array component, including B. The store succeeds and comparison is true. A denies the stored null; B applies a mismatch check to null; C rejects valid covariance.

### Пояснение (Русский)
Null совместим с любым ссылочным компонентом, включая B. Запись успешна, сравнение true. A отрицает null; B применяет проверку несовместимости к null; C отвергает ковариантность.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-015",
    "questionId": "OCP25-J04-015",
    "code": "class Test {\n    static class A{}\n    static class B extends A{}\n    public static void main(String[] args) {\n        A[] a=new B[1];a[0]=null;System.out.print(a[0]==null);\n    }\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J04-018

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f(){System.out.print("A");}}
    static class B extends A{void f(){System.out.print("B");}}
    static class C extends B{}
    public static void main(String[] args) {
        A a=new C();a.f();
    }
}
```

- A. `Compilation fails`
- B. `B`
- C. `A`
- D. `C`

---

## OCP25-J04-018

**Correct answer: B — B**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
C inherits B.f, the most specific implementation in its class hierarchy. Printing B does not require C to redeclare f. A rejects inheritance; C selects A.f; D invents a C implementation.

### Пояснение (Русский)
C наследует B.f, наиболее специфичную реализацию в иерархии. Для вывода B не требуется повторное объявление. A отвергает наследование; C выбирает A.f; D придумывает C.f.

**Verification expectation:** "B"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-018",
    "questionId": "OCP25-J04-018",
    "code": "class Test {\n    static class A{void f(){System.out.print(\"A\");}}\n    static class B extends A{void f(){System.out.print(\"B\");}}\n    static class C extends B{}\n    public static void main(String[] args) {\n        A a=new C();a.f();\n    }\n}",
    "stdout": "B",
    "exception": null
  }
]
```

## OCP25-J04-020

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;}}
    static class B extends A{int f(){return 2;}}
    public static void main(String[] args) {
        A a=new B();a=new A();System.out.print(a.f());
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `1`
- D. `2`

---

## OCP25-J04-020

**Correct answer: C — 1**

**Topic:** Inheritance & Polymorphism · **Difficulty:** L2 · **JLS:** 15.12.4.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.4)

### Explanation (English)
a is reassigned to a new A object before the invocation. Runtime dispatch uses that object, so 1. D uses the old B reference; A invents default; B rejects assignment.

### Пояснение (Русский)
a переназначается на новый A до вызова. Dispatch использует этот объект, результат 1. D использует старую B-ссылку; A придумывает default; B отвергает присваивание.

**Verification expectation:** "1"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-020",
    "questionId": "OCP25-J04-020",
    "code": "class Test {\n    static class A{int f(){return 1;}}\n    static class B extends A{int f(){return 2;}}\n    public static void main(String[] args) {\n        A a=new B();a=new A();System.out.print(a.f());\n    }\n}",
    "stdout": "1",
    "exception": null
  }
]
```

## OCP25-J04-026

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(String s){System.out.print("S");}
    static void f(Object o){System.out.print("O");}
    public static void main(String[] args) {
        f(null);
    }
}
```

- A. `O`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `S`

---

## OCP25-J04-026

**Correct answer: D — S**

**Topic:** Overloading & Overriding · **Difficulty:** L2 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
Null is compatible with both reference types, and String is more specific than Object. f(String) prints S without dereferencing it. A selects less specific; B invents dereference; C assumes ambiguity.

### Пояснение (Русский)
Null совместим с обоими ссылочными типами, String специфичнее Object. f(String) печатает S без разыменования. A выбирает менее специфичный; B придумывает dereference; C предполагает неоднозначность.

**Verification expectation:** "S"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-026",
    "questionId": "OCP25-J04-026",
    "code": "class Test {\n    static void f(String s){System.out.print(\"S\");}\n    static void f(Object o){System.out.print(\"O\");}\n    public static void main(String[] args) {\n        f(null);\n    }\n}",
    "stdout": "S",
    "exception": null
  }
]
```

## OCP25-J04-028

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(String s){System.out.print("S");}
    static void f(Integer n){System.out.print("I");}
    public static void main(String[] args) {
        f((String)null);
    }
}
```

- A. `S`
- B. `I`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J04-028

**Correct answer: A — S**

**Topic:** Overloading & Overriding · **Difficulty:** L2 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
(String)null has static type String; only f(String) is applicable. The body prints S and does not dereference null. B selects incompatible Integer; C ignores cast; D invents dereference.

### Пояснение (Русский)
(String)null имеет статический String; применим только f(String). Тело печатает S без разыменования. B выбирает несовместимый Integer; C игнорирует cast; D придумывает dereference.

**Verification expectation:** "S"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-028",
    "questionId": "OCP25-J04-028",
    "code": "class Test {\n    static void f(String s){System.out.print(\"S\");}\n    static void f(Integer n){System.out.print(\"I\");}\n    public static void main(String[] args) {\n        f((String)null);\n    }\n}",
    "stdout": "S",
    "exception": null
  }
]
```

## OCP25-J04-036

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{protected void f(){System.out.print("A");}}
    static class B extends A{public void f(){System.out.print("B");}}
    public static void main(String[] args) {
        new B().f();
    }
}
```

- A. `Compilation fails`
- B. `No output`
- C. `B`
- D. `A`

---

## OCP25-J04-036

**Correct answer: C — B**

**Topic:** Overloading & Overriding · **Difficulty:** L2 · **JLS:** 8.4.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.8.3)

### Explanation (English)
Changing protected to public widens access, which is legal. B.f prints B. A wrongly forbids visibility changes; B ignores output; D uses the superclass implementation.

### Пояснение (Русский)
Protected→public расширяет доступ, допустимо. B.f печатает B. A запрещает смену видимости; B игнорирует вывод; D использует реализацию суперкласса.

**Verification expectation:** "B"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-036",
    "questionId": "OCP25-J04-036",
    "code": "class Test {\n    static class A{protected void f(){System.out.print(\"A\");}}\n    static class B extends A{public void f(){System.out.print(\"B\");}}\n    public static void main(String[] args) {\n        new B().f();\n    }\n}",
    "stdout": "B",
    "exception": null
  }
]
```

## OCP25-J04-061

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed static class A permits B{}final static class B extends A{}
    public static void main(String[] args) {
        System.out.print(new B() instanceof A);
    }
}
```

- A. `ClassCastException`
- B. `true`
- C. `false`
- D. `Compilation fails`

---

## OCP25-J04-061

**Correct answer: B — true**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L2 · **JLS:** 8.1.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.6)

### Explanation (English)
B is explicitly permitted and final, satisfying the direct-subclass restriction. Its instance is also an A, so true. A treats instanceof as a cast; C denies inheritance; D rejects a valid sealed hierarchy.

### Пояснение (Русский)
B явно разрешён и final, удовлетворяет ограничению direct subclass. Его экземпляр является A, true. A трактует instanceof как cast; C отрицает наследование; D отвергает корректную sealed hierarchy.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J04-061",
    "questionId": "OCP25-J04-061",
    "code": "class Test {\n    sealed static class A permits B{}final static class B extends A{}\n    public static void main(String[] args) {\n        System.out.print(new B() instanceof A);\n    }\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J04-064

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed static class A permits B{}final static class B extends A{}final static class C extends A{}
    public static void main(String[] args) {
        new C();
    }
}
```

- A. `Any final class may directly extend a sealed class`
- B. `IllegalAccessError`
- C. `ClassCastException`
- D. `Compilation fails`

---

## OCP25-J04-064

**Correct answer: D — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L2 · **JLS:** 8.1.6 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.6)

### Explanation (English)
C is a direct subclass of sealed A but is absent from permits B. Being final does not grant permission. D correct; A assumes final is sufficient; B,C postpone the source error to runtime.

### Пояснение (Русский)
C — прямой подкласс sealed A, но отсутствует в permits B. Final не предоставляет разрешение. D верно; A считает final достаточным; B,C переносят ошибку исходника на runtime.

**Verification expectation:** Compilation failure.

---

```json
[
  {
    "id": "OCP25-J04-064",
    "questionId": "OCP25-J04-064",
    "code": "class Test {\n    sealed static class A permits B{}final static class B extends A{}final static class C extends A{}\n    public static void main(String[] args) {\n        new C();\n    }\n}",
    "stdout": null,
    "exception": null
  }
]
```

## OCP25-J04-065

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}non-sealed static class B extends A{}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `Compilation fails`
- B. `non-sealed is an optional synonym for an ordinary class`
- C. `InstantiationException`
- D. `IllegalAccessError`

---

## OCP25-J04-065

**Correct answer: A — Compilation fails**

**Topic:** Sealed Classes & Access Modifiers · **Difficulty:** L2 · **JLS:** 8.1.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.1.2)

### Explanation (English)
non-sealed is legal only with a sealed direct superclass or superinterface. B has neither; its ordinary superclass A is not sealed. A correct; B assumes non-sealed means a freely usable modifier; C,D predict runtime.

### Пояснение (Русский)
non-sealed допустим только при sealed direct superclass или superinterface. У B их нет; обычный A не sealed. A верно; B считает non-sealed свободно применимым модификатором; C,D предсказывают runtime.

**Verification expectation:** Compilation failure.

---

```json
[
  {
    "id": "OCP25-J04-065",
    "questionId": "OCP25-J04-065",
    "code": "class Test {\n    static class A{}non-sealed static class B extends A{}\n    public static void main(String[] args) {\n        new B();\n    }\n}",
    "stdout": null,
    "exception": null
  }
]
```

