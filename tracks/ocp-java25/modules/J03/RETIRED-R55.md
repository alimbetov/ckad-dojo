# Retired R5.5 — J03

Historical only, baseline e04141792ecc0918997fd5b96df1d34922f7c16c.

## OCP25-J03-002

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static int n; A(){n++;}}
    public static void main(String[] args) {
        A a=new A();A b=new A();System.out.print(a.n+":"+b.n);
    }
}
```

- A. `1:2`
- B. `Compilation fails`
- C. `2:2`
- D. `1:1`

---

## OCP25-J03-002

**Correct answer: C — 2:2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 8.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.1)

### Explanation (English)
Both constructors increment the same static field, initially 0, to 2. Both qualified reads access it after construction. A assumes historical values; B rejects legal (though discouraged) instance qualification; D assumes separate fields.

### Пояснение (Русский)
Оба конструктора увеличивают одно static-поле с 0 до 2. Оба чтения после создания обращаются к нему. A предполагает исторические значения; B запрещает допустимую, хотя нежелательную, квалификацию экземпляром; D предполагает отдельные поля.

**Verification expectation:** "2:2"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-002",
    "questionId": "OCP25-J03-002",
    "code": "class Test {\n    static class A{static int n; A(){n++;}}\n    public static void main(String[] args) {\n        A a=new A();A b=new A();System.out.print(a.n+\":\"+b.n);\n    }\n}",
    "stdout": "2:2",
    "exception": null
  }
]
```

## OCP25-J03-003

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int n; A(){n++;}}
    public static void main(String[] args) {
        A a=new A();A b=new A();a.n++;System.out.print(a.n+":"+b.n);
    }
}
```

- A. `2:2`
- B. `1:1`
- C. `Compilation fails`
- D. `2:1`

---

## OCP25-J03-003

**Correct answer: D — 2:1**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 8.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.1)

### Explanation (English)
Each object owns a separate n, initialized to 0 and incremented once by its constructor. Only a receives another increment. A assumes shared storage; B ignores a.n++; C rejects legal field access.

### Пояснение (Русский)
Каждый объект имеет отдельное n, изначально 0, конструктор увеличивает его один раз. Только a получает дополнительный инкремент. A предполагает общую память; B игнорирует a.n++; C отвергает допустимый доступ.

**Verification expectation:** "2:1"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-003",
    "questionId": "OCP25-J03-003",
    "code": "class Test {\n    static class A{int n; A(){n++;}}\n    public static void main(String[] args) {\n        A a=new A();A b=new A();a.n++;System.out.print(a.n+\":\"+b.n);\n    }\n}",
    "stdout": "2:1",
    "exception": null
  }
]
```

## OCP25-J03-004

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=4; void f(int x){x++;System.out.print(x+":"+this.x);}}
    public static void main(String[] args) {
        new A().f(8);
    }
}
```

- A. `9:9`
- B. `5:4`
- C. `Compilation fails`
- D. `9:4`

---

## OCP25-J03-004

**Correct answer: D — 9:4**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 6.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4.1)

### Explanation (English)
Parameter x shadows the field. x++ changes 8 to 9; this.x explicitly reads field 4. A treats both as the same variable; B increments the field rather than parameter; C wrongly forbids shadowing.

### Пояснение (Русский)
Параметр x затеняет поле. x++ меняет 8 на 9; this.x явно читает поле 4. A отождествляет переменные; B увеличивает поле вместо параметра; C запрещает допустимое затенение.

**Verification expectation:** "9:4"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-004",
    "questionId": "OCP25-J03-004",
    "code": "class Test {\n    static class A{int x=4; void f(int x){x++;System.out.print(x+\":\"+this.x);}}\n    public static void main(String[] args) {\n        new A().f(8);\n    }\n}",
    "stdout": "9:4",
    "exception": null
  }
]
```

## OCP25-J03-005

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=4; static int f(){return x;}}
    public static void main(String[] args) {
        System.out.print(A.f());
    }
}
```

- A. `Compilation fails`
- B. `4`
- C. `0`
- D. `The static method implicitly reads x from a new A instance`

---

## OCP25-J03-005

**Correct answer: A — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 6.5.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.6.1)

### Explanation (English)
A static method has no implicit current A instance; unqualified instance field x is illegal. B assumes an object exists; C uses a default instead of a source error; D invents implicit object creation. Use an explicit A receiver or a nonstatic method.

### Пояснение (Русский)
Static-метод не имеет неявного экземпляра A; неквалифицированное instance-поле x недопустимо. B предполагает наличие объекта; C подставляет default вместо ошибки исходника; D придумывает неявное создание объекта. Нужен явный receiver A или нестатический метод.

**Verification expectation:** Compilation failure.

---

```json
[
  {
    "id": "OCP25-J03-005",
    "questionId": "OCP25-J03-005",
    "code": "class Test {\n    static class A{int x=4; static int f(){return x;}}\n    public static void main(String[] args) {\n        System.out.print(A.f());\n    }\n}",
    "stdout": null,
    "exception": null
  }
]
```

## OCP25-J03-008

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=7;}
    public static void main(String[] args) {
        A a=null;System.out.print(a.x);
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `NullPointerException before any output`
- D. `7`

---

## OCP25-J03-008

**Correct answer: C — NullPointerException before any output**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 15.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.11.1)

### Explanation (English)
x is an instance field; evaluating a.x requires a nonnull object. a is null, so NPE occurs before print. A assumes a default on a nonexistent object; B confuses runtime and compile time; D assumes access to an uncreated instance.

### Пояснение (Русский)
x — instance field; a.x требует ненулевого объекта. a=null, NPE до print. A предполагает default несуществующего объекта; B путает runtime и компиляцию; D предполагает доступ к несозданному экземпляру.

**Verification expectation:** "" then NullPointerException.

---

```json
[
  {
    "id": "OCP25-J03-008",
    "questionId": "OCP25-J03-008",
    "code": "class Test {\n    static class A{int x=7;}\n    public static void main(String[] args) {\n        A a=null;System.out.print(a.x);\n    }\n}",
    "stdout": "",
    "exception": "NullPointerException"
  }
]
```

## OCP25-J03-011

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f(int n){n++;}}
    public static void main(String[] args) {
        int n=2;new A().f(n);System.out.print(n);
    }
}
```

- A. `Compilation fails`
- B. `2`
- C. `3`
- D. `0`

---

## OCP25-J03-011

**Correct answer: B — 2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 15.12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.2)

### Explanation (English)
The argument value 2 is copied into the parameter n. Incrementing that independent local does not modify main's n. C assumes pass-by-reference; A rejects legal invocation; D assumes resetting the caller variable.

### Пояснение (Русский)
Значение 2 копируется в параметр n. Инкремент независимой локальной не меняет n в main. C предполагает pass-by-reference; A отвергает вызов; D предполагает сброс переменной вызывающего.

**Verification expectation:** "2"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-011",
    "questionId": "OCP25-J03-011",
    "code": "class Test {\n    static class A{void f(int n){n++;}}\n    public static void main(String[] args) {\n        int n=2;new A().f(n);System.out.print(n);\n    }\n}",
    "stdout": "2",
    "exception": null
  }
]
```

## OCP25-J03-013

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{final StringBuilder b=new StringBuilder("A");}
    public static void main(String[] args) {
        A a=new A();a.b.append("B");System.out.print(a.b);
    }
}
```

- A. `Compilation fails`
- B. `IllegalStateException`
- C. `AB`
- D. `A`

---

## OCP25-J03-013

**Correct answer: C — AB**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 4.12.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.4)

### Explanation (English)
final forbids reassigning field b, not modifying the object it references. append changes the builder to AB. A confuses final with immutability; B invents an exception; D ignores mutation.

### Пояснение (Русский)
final запрещает переназначать b, не менять объект по ссылке. append меняет builder на AB. A путает final с неизменяемостью; B придумывает исключение; D игнорирует изменение.

**Verification expectation:** "AB"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-013",
    "questionId": "OCP25-J03-013",
    "code": "class Test {\n    static class A{final StringBuilder b=new StringBuilder(\"A\");}\n    public static void main(String[] args) {\n        A a=new A();a.b.append(\"B\");System.out.print(a.b);\n    }\n}",
    "stdout": "AB",
    "exception": null
  }
]
```

## OCP25-J03-015

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static int n=2; void f(){int n=3;System.out.print(n+":"+A.n);}}
    public static void main(String[] args) {
        new A().f();
    }
}
```

- A. `3:2`
- B. `2:2`
- C. `3:3`
- D. `Compilation fails`

---

## OCP25-J03-015

**Correct answer: A — 3:2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 6.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4.1)

### Explanation (English)
Local n=3 shadows the static field; A.n explicitly reads class field 2. A correct; B ignores shadowing; C treats local assignment as a field write; D rejects valid syntax.

### Пояснение (Русский)
Локальная n=3 затеняет static field; A.n явно читает поле 2. A верно; B игнорирует затенение; C считает локальную запись записью поля; D отвергает синтаксис.

**Verification expectation:** "3:2"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-015",
    "questionId": "OCP25-J03-015",
    "code": "class Test {\n    static class A{static int n=2; void f(){int n=3;System.out.print(n+\":\"+A.n);}}\n    public static void main(String[] args) {\n        new A().f();\n    }\n}",
    "stdout": "3:2",
    "exception": null
  }
]
```

## OCP25-J03-023

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static{System.out.print("A");}}
    public static void main(String[] args) {
        A[] a=new A[3];System.out.print(a.length);
    }
}
```

- A. `AAA3`
- B. `NullPointerException`
- C. `3`
- D. `A3`

---

## OCP25-J03-023

**Correct answer: C — 3**

**Topic:** Initialization Order · **Difficulty:** L2 · **JLS:** 12.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)

### Explanation (English)
Creating A[] creates an array of three null references, not three A instances, and does not initialize A. length=3. A assumes element construction; B dereferences a nonexistent element although none is read; D assumes array creation initializes the component class.

### Пояснение (Русский)
Создание A[] создаёт массив трёх null-ссылок, не три экземпляра A, и не инициализирует A. length=3. A предполагает создание элементов; B предполагает разыменование, которого нет; D считает создание массива триггером класса компонента.

**Verification expectation:** "3"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-023",
    "questionId": "OCP25-J03-023",
    "code": "class Test {\n    static class A{static{System.out.print(\"A\");}}\n    public static void main(String[] args) {\n        A[] a=new A[3];System.out.print(a.length);\n    }\n}",
    "stdout": "3",
    "exception": null
  }
]
```

## OCP25-J03-029

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int n=1;{n*=2;}A(){n+=3;}}
    public static void main(String[] args) {
        System.out.print(new A().n);
    }
}
```

- A. `3`
- B. `2`
- C. `5`
- D. `8`

---

## OCP25-J03-029

**Correct answer: C — 5**

**Topic:** Initialization Order · **Difficulty:** L2 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
Field initializer sets n=1, instance block doubles to 2, constructor adds 3 to 5. C correct; A ignores initializers; B ignores constructor; D uses another operation order.

### Пояснение (Русский)
Field initializer задаёт n=1, instance block удваивает до 2, constructor добавляет 3 до 5. C верно; A игнорирует initializers; B — constructor; D меняет порядок.

**Verification expectation:** "5"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-029",
    "questionId": "OCP25-J03-029",
    "code": "class Test {\n    static class A{int n=1;{n*=2;}A(){n+=3;}}\n    public static void main(String[] args) {\n        System.out.print(new A().n);\n    }\n}",
    "stdout": "5",
    "exception": null
  }
]
```

## OCP25-J03-033

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){System.out.print("A");}}
    static class B extends A{B(){System.out.print("B");}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `Compilation fails`
- B. `AB`
- C. `BA`
- D. `B`

---

## OCP25-J03-033

**Correct answer: B — AB**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
B() has no explicit constructor invocation, so implicit super() executes before its body. A prints A then B prints B. A option rejects accessible super(); C reverses order; D omits superclass construction.

### Пояснение (Русский)
B() не имеет explicit constructor invocation, значит implicit super() выполняется до тела. A печатает A, затем B печатает B. Вариант A отвергает доступный super(); C обращает порядок; D пропускает superclass construction.

**Verification expectation:** "AB"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-033",
    "questionId": "OCP25-J03-033",
    "code": "class Test {\n    static class A{A(){System.out.print(\"A\");}}\n    static class B extends A{B(){System.out.print(\"B\");}}\n    public static void main(String[] args) {\n        new B();\n    }\n}",
    "stdout": "AB",
    "exception": null
  }
]
```

## OCP25-J03-035

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int x){System.out.print(x);}}
    static class B extends A{B(){super(4);System.out.print("B");}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `B4`
- B. `4`
- C. `Compilation fails`
- D. `4B`

---

## OCP25-J03-035

**Correct answer: D — 4B**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
Explicit super(4) invokes A(int), printing 4 before B's epilogue prints B. D correct; A reverses order; B omits epilogue; C rejects valid super invocation.

### Пояснение (Русский)
Явный super(4) вызывает A(int), вывод 4 до B в epilogue. D верно; A обращает порядок; B пропускает epilogue; C отвергает вызов super.

**Verification expectation:** "4B"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-035",
    "questionId": "OCP25-J03-035",
    "code": "class Test {\n    static class A{A(int x){System.out.print(x);}}\n    static class B extends A{B(){super(4);System.out.print(\"B\");}}\n    public static void main(String[] args) {\n        new B();\n    }\n}",
    "stdout": "4B",
    "exception": null
  }
]
```

## OCP25-J03-036

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){this(2);System.out.print("A");}A(int x){System.out.print(x);}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `A2`
- B. `2`
- C. `Compilation fails`
- D. `2A`

---

## OCP25-J03-036

**Correct answer: D — 2A**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
this(2) invokes A(int) first, printing 2. Once it returns, the delegating constructor prints A. D correct; A reverses delegation; B omits caller epilogue; C rejects a legal constructor chain.

### Пояснение (Русский)
this(2) сначала вызывает A(int), вывод 2. После возврата делегирующий constructor печатает A. D верно; A обращает делегирование; B пропускает epilogue; C отвергает допустимую цепочку.

**Verification expectation:** "2A"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-036",
    "questionId": "OCP25-J03-036",
    "code": "class Test {\n    static class A{A(){this(2);System.out.print(\"A\");}A(int x){System.out.print(x);}}\n    public static void main(String[] args) {\n        new A();\n    }\n}",
    "stdout": "2A",
    "exception": null
  }
]
```

## OCP25-J03-039

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static A make(){return new A();}private A(){System.out.print("A");}}
    public static void main(String[] args) {
        A.make();
    }
}
```

- A. `Compilation fails`
- B. `NullPointerException`
- C. `A`
- D. `No output`

---

## OCP25-J03-039

**Correct answer: C — A**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 6.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.1)

### Explanation (English)
The static factory is inside A and may invoke A's private constructor. The constructor prints A. C correct; option A assumes private forbids same-class access; B invents null; D ignores construction.

### Пояснение (Русский)
Static factory внутри A может вызвать private constructor A. Конструктор печатает A. C верно; вариант A считает private запретом внутри класса; B придумывает null; D игнорирует создание.

**Verification expectation:** "A"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-039",
    "questionId": "OCP25-J03-039",
    "code": "class Test {\n    static class A{static A make(){return new A();}private A(){System.out.print(\"A\");}}\n    public static void main(String[] args) {\n        A.make();\n    }\n}",
    "stdout": "A",
    "exception": null
  }
]
```

## OCP25-J03-044

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int... n){System.out.print(n.length);}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `NullPointerException`
- B. `0`
- C. `1`
- D. `Compilation fails`

---

## OCP25-J03-044

**Correct answer: B — 0**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 15.12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.2)

### Explanation (English)
The varargs invocation with zero arguments creates an empty int[] and passes it. length=0. A assumes a null array; C assumes one dummy element; D rejects a legal zero-argument variable-arity invocation.

### Пояснение (Русский)
Varargs-вызов без аргументов создаёт пустой int[] и передаёт его. length=0. A предполагает null-массив; C — фиктивный элемент; D отвергает допустимый вызов.

**Verification expectation:** "0"; normal completion.

---

```json
[
  {
    "id": "OCP25-J03-044",
    "questionId": "OCP25-J03-044",
    "code": "class Test {\n    static class A{A(int... n){System.out.print(n.length);}}\n    public static void main(String[] args) {\n        new A();\n    }\n}",
    "stdout": "0",
    "exception": null
  }
]
```

