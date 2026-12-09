# J01 — Exam-style and expert extension

38 original single-answer questions. Assume independent snippets inside a main method unless a complete Test class is supplied. Java SE 25, no preview. Select one answer. Suggested time 90 minutes. No answers or trap labels on this page. For output options, line breaks are implied where println is used.

## OCP25-J01-043

Which statement accurately describes the result?

```java
int x = 0xffff_ffff;
System.out.println(x + ":" + (x >>> 30));
```

- A. `4294967295:3`
- B. `-1:-1`
- C. `Compilation fails`
- D. `-1:3`

---

## OCP25-J01-044

What is the result of compiling and running the following code?

```java
int n = 2147483648;
System.out.println(n);
```

- A. `Compilation fails`
- B. `-2147483648`
- C. `2147483648`
- D. `ArithmeticException`

---

## OCP25-J01-045

What is the result?

```java
char c = (char) -1;
System.out.println((int)c + ":" + (short)c);
```

- A. `Compilation fails`
- B. `65535:-1`
- C. `-1:-1`
- D. `65535:65535`

---

## OCP25-J01-046

Which statement accurately describes the result?

```java
int n = 16_777_217;
float f = n;
System.out.println((n == f) + ":" + ((int)f == n));
```

- A. `true:true`
- B. `false:true`
- C. `true:false`
- D. `false:false`

---

## OCP25-J01-047

What is the result of compiling and running the following code?

```java
long n = 1L << 64;
int m = 1 << -1;
System.out.println(n + ":" + m);
```

- A. `0:0`
- B. `1:1`
- C. `Compilation fails`
- D. `1:-2147483648`

---

## OCP25-J01-048

What is the result?

```java
int n = 1;
System.out.println((n++ & ++n) + ":" + n);
```

- A. `1:3`
- B. `0:3`
- C. `3:3`
- D. `1:2`

---

## OCP25-J01-049

Which statement accurately describes the result?

```java
int n = 0;
boolean b = true || false & (++n > 0);
System.out.println(b + ":" + n);
```

- A. `Compilation fails`
- B. `true:0`
- C. `true:1`
- D. `false:1`

---

## OCP25-J01-050

What is the result of compiling and running the following code?

```java
int n = 7;
n *= 0.5;
System.out.println(n);
```

- A. `4`
- B. `Compilation fails`
- C. `3`
- D. `3.5`

---

## OCP25-J01-051

What is the result?

```java
Byte b = 127;
System.out.println(b);
```

- A. `Compilation fails`
- B. `-1`
- C. `ClassCastException`
- D. `127`

---

## OCP25-J01-052

Which statement accurately describes the result?

```java
Long n = 1;
System.out.println(n);
```

- A. `Compilation fails`
- B. `1`
- C. `1L`
- D. `ClassCastException`

---

## OCP25-J01-053

What is the result of compiling and running the following code?

```java
Number n = 1;
System.out.println(n.getClass().getSimpleName());
```

- A. `Compilation fails`
- B. `Integer`
- C. `Number`
- D. `Long`

---

## OCP25-J01-054

What is the result?

```java
Number n = Integer.valueOf(5);
Long x = (Long)n;
System.out.println(x);
```

- A. `Compilation fails`
- B. `NullPointerException`
- C. `ClassCastException`
- D. `5`

---

## OCP25-J01-055

Which statement accurately describes the result?

```java
Integer a = 1;
Long b = 1L;
System.out.println(a == b);
```

- A. `true`
- B. `false`
- C. `ClassCastException`
- D. `Compilation fails`

---

## OCP25-J01-056

What is the result of compiling and running the following code?

```java
Long n = 1L;
System.out.println((n == 1) + ":" + n.equals(1));
```

- A. `true:false`
- B. `false:false`
- C. `true:true`
- D. `Compilation fails`

---

## OCP25-J01-057

What is the result?

```java
Number n = false ? Integer.valueOf(1) : Double.valueOf(2);
System.out.println(n.getClass().getSimpleName() + ":" + n);
```

- A. `Compilation fails`
- B. `Double:2.0`
- C. `Integer:2`
- D. `Double:2`

---

## OCP25-J01-058

Which statement accurately describes the result?

```java
class Test {
    static void f(Object x) { System.out.print("O"); }
    static void f(double x) { System.out.print("D"); }
    public static void main(String[] args) {
        Integer a = 1;
        Double b = 2.0;
        f(true ? a : b);
        f(a);
    }
}
```

- A. `DD`
- B. `OO`
- C. `DO`
- D. `OD`

---

## OCP25-J01-059

What is the result of compiling and running the following code?

```java
var a = {1, 2, 3};
System.out.println(a.length);
```

- A. `3`
- B. `2`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J01-060

What is the result?

```java
var s = (String)null;
System.out.println(s == null);
```

- A. `true`
- B. `false`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J01-061

Which statement accurately describes the result?

```java
int n;
if (true && ((n = 5) > 0)) {
    System.out.print(n);
}
System.out.print(n);
```

- A. `NullPointerException`
- B. `55`
- C. `5`
- D. `Compilation fails`

---

## OCP25-J01-062

What is the result of compiling and running the following code?

```java
int n;
boolean b = Boolean.parseBoolean("true");
if (b || ((n = 5) > 0)) {
    System.out.println(n);
}
```

- A. `5`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `0`

---

## OCP25-J01-063

What is the result?

```java
char c = 'A';
System.out.println(c + 1 + ":" + c + 1);
```

- A. `A1:A1`
- B. `66:B`
- C. `B:B`
- D. `66:A1`

---

## OCP25-J01-064

Which statement accurately describes the result?

```java
String s = null;
System.out.println(s + 1);
System.out.println(s.length());
```

- A. `null1, followed by NullPointerException`
- B. `null1, followed by 0`
- C. `NullPointerException before any output`
- D. `Compilation fails`

---

## OCP25-J01-065

What is the result of compiling and running the following code?

```java
System.out.println(String.valueOf(null));
```

- A. `An empty line`
- B. `NullPointerException`
- C. `null`
- D. `Compilation fails due to ambiguity`

---

## OCP25-J01-066

What is the result?

```java
System.out.print(null);
```

- A. `NullPointerException`
- B. `An empty string`
- C. `Compilation fails due to ambiguity`
- D. `null`

---

## OCP25-J01-067

Which statement accurately describes the result?

```java
String s = "ababa";
System.out.println(s.indexOf("aba", 1) + ":" + s.lastIndexOf("aba", 1));
```

- A. `0:2`
- B. `2:2`
- C. `-1:0`
- D. `2:0`

---

## OCP25-J01-068

What is the result of compiling and running the following code?

```java
String s = "Java";
System.out.print(s.substring(4).length());
System.out.print(s.substring(3, 2));
```

- A. `0, followed by IndexOutOfBoundsException`
- B. `0, followed by a character`
- C. `IndexOutOfBoundsException before any output`
- D. `Compilation fails`

---

## OCP25-J01-069

What is the result?

```java
String s = "a.b.";
System.out.println(s.replace(".", "X") + ":" + s.replaceAll(".", "X"));
```

- A. `XXXX:XXXX`
- B. `aXbX:XXXX`
- C. `XXXX:aXbX`
- D. `aXbX:aXbX`

---

## OCP25-J01-070

Which statement accurately describes the result?

```java
String s = "\u2003x\u2003";
System.out.println(s.trim().length() + ":" + s.strip().length());
```

- A. `3:3`
- B. `1:3`
- C. `3:1`
- D. `1:1`

---

## OCP25-J01-071

What is the result of compiling and running the following code?

```java
String s = " \t\n";
System.out.println(s.isEmpty() + ":" + s.isBlank());
```

- A. `true:true`
- B. `false:false`
- C. `true:false`
- D. `false:true`

---

## OCP25-J01-072

What is the result?

```java
String s = "a,,b,";
System.out.println(s.split(",").length + ":" + s.split(",", -1).length);
```

- A. `3:4`
- B. `4:4`
- C. `2:3`
- D. `3:3`

---

## OCP25-J01-073

Which statement accurately describes the result?

```java
StringBuilder b = new StringBuilder("abc");
b.delete(1, 99).insert(1, "Z");
System.out.println(b);
```

- A. `Compilation fails`
- B. `aZ`
- C. `aZc`
- D. `IndexOutOfBoundsException`

---

## OCP25-J01-074

What is the result of compiling and running the following code?

```java
StringBuilder b = new StringBuilder("ab");
b.setLength(4);
System.out.println(b.length() + ":" + (int)b.charAt(3));
```

- A. `2:0`
- B. `IndexOutOfBoundsException`
- C. `4:0`
- D. `4:32`

---

## OCP25-J01-075

What is the result?

```java
StringBuilder b = new StringBuilder("abcd");
String s = b.substring(1, 3);
b.reverse();
System.out.println(s + ":" + b);
```

- A. `cb:dcba`
- B. `bc:abcd`
- C. `Compilation fails`
- D. `bc:dcba`

---

## OCP25-J01-076

Which statement accurately describes the result?

```java
String s = """
    A\
    B
    """;
System.out.println(s.replace("\n", "#"));
```

- A. `AB#`
- B. `A#B#`
- C. `AB`
- D. `A B#`

---

## OCP25-J01-077

What is the result of compiling and running the following code?

```java
String s = """
    X\s
    """;
System.out.println(s.length() + ":" + (int)s.charAt(1));
```

- A. `3:0`
- B. `3:32`
- C. `2:10`
- D. `2:32`

---

## OCP25-J01-078

What is the result?

```java
System.out.println((-7 / 3) + ":" + Math.floorDiv(-7, 3) + ":" + Math.floorMod(-7, 3));
```

- A. `-3:-3:2`
- B. `-2:-3:-1`
- C. `-2:-3:2`
- D. `-2:-2:-1`

---

## OCP25-J01-079

Which statement accurately describes the result?

```java
System.out.println(Math.round(-2.5) + ":" + Math.round(2.5) + ":" + (int)(0.0 / 0.0));
```

- A. `-3:3:0`
- B. `-2:2:0`
- C. `-2:3:ArithmeticException`
- D. `-2:3:0`

---

## OCP25-J01-080

What is the result of compiling and running the following code?

```java
class Test {
    static void f(int a, int b) { System.out.print("F"); }
    static int g() { System.out.print("G"); return 1; }
    public static void main(String[] args) {
        Integer x = null;
        try { f(x, g()); }
        catch (NullPointerException e) { System.out.print("N"); }
        int i = 2;
        i += (i = 5);
        System.out.print(":" + i);
    }
}
```

- A. `N:10`
- B. `FN:7`
- C. `Compilation fails`
- D. `N:7`
- E. `GN:7`
