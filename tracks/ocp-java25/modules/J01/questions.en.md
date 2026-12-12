# J01 — Question bank (English only)

30 original questions. Assume independent snippets inside a valid main method unless otherwise stated. Java SE 25 without preview features. Select one answer unless explicitly asked to select two. No answers on this page. Suggested time: 45–60 minutes.

## OCP25-J01-001

**Topic:** Numeric types · **Difficulty:** Foundation · **Select one**

What is the output?

```java
System.out.println(7 / 2);
```

- A. `3`
- B. `3.5`
- C. `4`
- D. `Compilation fails`

---

## OCP25-J01-002

**Topic:** Numeric types · **Difficulty:** Foundation · **Select one**

What is printed?

```java
System.out.println(-7 % 3);
```

- A. `2`
- B. `-1`
- C. `1`
- D. `-2`

---

## OCP25-J01-003

**Topic:** Conversions · **Difficulty:** Intermediate · **Select one**

What happens?

```java
byte b = 100;
byte c = b + 1;
System.out.println(c);
```

- A. `101`
- B. `-101`
- C. `Compilation fails`
- D. `ArithmeticException`

---

## OCP25-J01-004

**Topic:** Conversions · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
byte b = 127;
b += 1;
System.out.println(b);
```

- A. `128`
- B. `127`
- C. `Compilation fails`
- D. `-128`

---

## OCP25-J01-005

**Topic:** Conversions · **Difficulty:** Intermediate · **Select two**

Which two declarations compile? Select two.

- A. `byte x = 127;`
- B. `byte y = 128;`
- C. `final int n = 12; byte z = n;`
- D. `int n = 12; byte z = n;`

---

## OCP25-J01-006

**Topic:** Conversions · **Difficulty:** Advanced · **Select one**

What is printed?

```java
long n = 2_000_000_000 * 2;
System.out.println(n);
```

- A. `4000000000`
- B. `-294967296`
- C. `Compilation fails`
- D. `ArithmeticException`

---

## OCP25-J01-007

**Topic:** Conversions · **Difficulty:** Foundation · **Select one**

What is printed?

```java
System.out.println((int) -3.9);
```

- A. `-4`
- B. `-3`
- C. `3`
- D. `Compilation fails`

---

## OCP25-J01-008

**Topic:** Operators · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
int i = 2;
int x = i++ + ++i;
System.out.println(x + ":" + i);
```

- A. `5:4`
- B. `6:4`
- C. `6:3`
- D. `7:4`

---

## OCP25-J01-009

**Topic:** Operators · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
int n = 0;
boolean b = false && (++n > 0);
System.out.println(b + ":" + n);
```

- A. `false:0`
- B. `false:1`
- C. `true:1`
- D. `Compilation fails`

---

## OCP25-J01-010

**Topic:** Operators · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
int n = 0;
boolean b = true | (++n > 0);
System.out.println(b + ":" + n);
```

- A. `true:0`
- B. `false:1`
- C. `true:1`
- D. `Compilation fails`

---

## OCP25-J01-011

**Topic:** Operators · **Difficulty:** Advanced · **Select one**

What is printed?

```java
System.out.println(1 << 32);
```

- A. `0`
- B. `1`
- C. `4294967296`
- D. `Compilation fails`

---

## OCP25-J01-012

**Topic:** Operators · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
System.out.println(-1 >>> 1);
```

- A. `-1`
- B. `0`
- C. `2147483647`
- D. `-2147483648`

---

## OCP25-J01-013

**Topic:** Wrappers · **Difficulty:** Foundation · **Select one**

What happens?

```java
Integer n = null;
int x = n;
System.out.println(x);
```

- A. `0`
- B. `null`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J01-014

**Topic:** Wrappers · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
Integer a = 42;
Integer b = 42;
System.out.println(a == b);
```

- A. `true`
- B. `false`
- C. `Implementation-dependent`
- D. `Compilation fails`

---

## OCP25-J01-015

**Topic:** Wrappers · **Difficulty:** Advanced · **Select one**

Which statement is guaranteed?

```java
Integer a = 1000;
Integer b = 1000;
```

- A. `a == b is true`
- B. `a == b is false`
- C. `a.equals(b) is true`
- D. `Both references are null`

---

## OCP25-J01-016

**Topic:** Wrappers · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
System.out.println(Integer.valueOf(5).equals(Long.valueOf(5)));
```

- A. `true`
- B. `false`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J01-017

**Topic:** Variables · **Difficulty:** Foundation · **Select two**

Which two declarations compile inside a method? Select two.

- A. `var x = 10;`
- B. `var y = null;`
- C. `var z;`
- D. `var name = "Java";`

---

## OCP25-J01-018

**Topic:** Variables · **Difficulty:** Intermediate · **Select one**

What happens?

```java
var x = 1;
x = 1.5;
System.out.println(x);
```

- A. `1.5`
- B. `1`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J01-019

**Topic:** Variables · **Difficulty:** Intermediate · **Select one**

What happens?

```java
int x;
System.out.println(x);
```

- A. `0`
- B. `null`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J01-020

**Topic:** Strings · **Difficulty:** Foundation · **Select one**

What is printed?

```java
String s = "Java";
s.concat("25");
System.out.println(s);
```

- A. `Java25`
- B. `Java`
- C. `25`
- D. `Compilation fails`

---

## OCP25-J01-021

**Topic:** Strings · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
System.out.println(1 + 2 + "3" + 4 + 5);
```

- A. `12345`
- B. `3345`
- C. `339`
- D. `15`

---

## OCP25-J01-022

**Topic:** Strings · **Difficulty:** Advanced · **Select two**

Which two expressions evaluate to true? Select two.

```java
String a = "ab";
String b = "a" + "b";
String c = new String("ab");
```

- A. `a == b`
- B. `a == c`
- C. `a.equals(c)`
- D. `b == c`

---

## OCP25-J01-023

**Topic:** Strings · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
String a = "Java";
System.out.println(a.substring(1, 3));
```

- A. `av`
- B. `ava`
- C. `Ja`
- D. `jav`

---

## OCP25-J01-024

**Topic:** Strings · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
String s = " Java ";
System.out.println(s.strip().length() + ":" + s.length());
```

- A. `4:4`
- B. `6:6`
- C. `4:6`
- D. `6:4`

---

## OCP25-J01-025

**Topic:** Strings · **Difficulty:** Advanced · **Select one**

What is printed?

```java
String s = "\uD83D\uDE00";
System.out.println(s.length() + ":" + s.codePointCount(0, s.length()));
```

- A. `1:1`
- B. `2:1`
- C. `2:2`
- D. `1:2`

---

## OCP25-J01-026

**Topic:** StringBuilder · **Difficulty:** Foundation · **Select one**

What is printed?

```java
StringBuilder s = new StringBuilder("ab");
s.append("c").reverse();
System.out.println(s);
```

- A. `abc`
- B. `ab`
- C. `cba`
- D. `Compilation fails`

---

## OCP25-J01-027

**Topic:** StringBuilder · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
StringBuilder s = new StringBuilder("abcd");
s.delete(1, 3).insert(1, "X");
System.out.println(s);
```

- A. `aXd`
- B. `aX`
- C. `abXd`
- D. `aXcd`

---

## OCP25-J01-028

**Topic:** StringBuilder · **Difficulty:** Advanced · **Select one**

What is printed?

```java
StringBuilder a = new StringBuilder("x");
StringBuilder b = new StringBuilder("x");
System.out.println(a.equals(b) + ":" + a.toString().equals(b.toString()));
```

- A. `true:true`
- B. `false:false`
- C. `true:false`
- D. `false:true`

---

## OCP25-J01-029

**Topic:** Text blocks · **Difficulty:** Intermediate · **Select one**

What is printed?

```java
String s = """
    A
    B
    """;
System.out.println(s.length());
```

- A. `2`
- B. `3`
- C. `4`
- D. `12`

---

## OCP25-J01-030

**Topic:** Math · **Difficulty:** Advanced · **Select one**

What happens?

```java
int x = Math.addExact(Integer.MAX_VALUE, 1);
System.out.println(x);
```

- A. `-2147483648`
- B. `2147483647`
- C. `Compilation fails`
- D. `ArithmeticException`
