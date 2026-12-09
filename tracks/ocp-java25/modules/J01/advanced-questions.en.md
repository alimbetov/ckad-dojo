# J01 — Advanced question bank (English only)

12 original questions. Java SE 25, no preview. Each snippet is independent; assume a valid main method unless a complete class is supplied. Choose one unless the question specifies otherwise. Suggested time: 30 minutes. Do not consult answers until finished.

## OCP25-J01-031

What is the result of executing the following code?

```java
Integer n = null;
Number result = true ? n : 0;
System.out.println(result);
```

- A. `null`
- B. `0`
- C. `Compilation fails`
- D. `A NullPointerException is thrown`
- E. `A ClassCastException is thrown`

---

## OCP25-J01-032

Which of the following describes the output?

```java
int[] a = {10, 20};
int i = 0;
a[i++] += i++;
System.out.println(a[0] + ":" + a[1] + ":" + i);
```

- A. `10:21:2`
- B. `11:20:2`
- C. `12:20:2`
- D. `10:20:2`
- E. `An ArrayIndexOutOfBoundsException is thrown`

---

## OCP25-J01-033

What is printed?

```java
int i = 3;
i = i++ + ++i;
System.out.println(i++ + ":" + i);
```

- A. `7:8`
- B. `8:9`
- C. `9:10`
- D. `8:8`
- E. `Compilation fails`

---

## OCP25-J01-034

Which two statements are guaranteed to be true? Choose two.

```java
double x = 0.0;
double y = -0.0;
double z = x / x;
```

- A. `x == y`
- B. `Double.valueOf(x).equals(Double.valueOf(y))`
- C. `z == z`
- D. `Double.isNaN(z)`
- E. `z == Double.NaN`

---

## OCP25-J01-035

Which two expressions evaluate to true? Choose two.

```java
final String a = "a";
String b = "a";
String c = "ab";
String d = a + "b";
String e = b + "b";
```

- A. `c == d`
- B. `c == e`
- C. `d == e`
- D. `c == e.intern()`
- E. `b + "b" == c`

---

## OCP25-J01-036

Given the following complete class, what is printed?

```java
class Test {
    static void f(long n) { System.out.print("L"); }
    static void f(Integer n) { System.out.print("I"); }
    static void f(int... n) { System.out.print("V"); }
    public static void main(String[] args) {
        f(1);
        f(Integer.valueOf(1));
        f();
    }
}
```

- A. `LIV`
- B. `IIV`
- C. `VIV`
- D. `LLV`
- E. `Compilation fails due to ambiguity`

---

## OCP25-J01-037

All of the following replacements for the comment compile EXCEPT which one? Assume each replacement is independent.

```java
class Test {
    static void f(byte b) {}
    public static void main(String[] args) {
        // replacement
    }
}
```

- A. `byte x = 1; f(x);`
- B. `f((byte) 1);`
- C. `final int n = 1; byte x = n; f(x);`
- D. `f(1);`
- E. `f((byte) 128);`

---

## OCP25-J01-038

Given the complete class, what is printed before the program terminates normally?

```java
class Test {
    static int side() { System.out.print("S"); return 1; }
    public static void main(String[] args) {
        int[] a = null;
        try { a[0] = side(); }
        catch (NullPointerException e) { System.out.print("N"); }
        try { a[0] += side(); }
        catch (NullPointerException e) { System.out.print("N"); }
    }
}
```

- A. `NN`
- B. `SNSN`
- C. `SNN`
- D. `NSN`
- E. `Compilation fails`

---

## OCP25-J01-039

What is printed?

```java
StringBuilder a = new StringBuilder("ab");
StringBuilder b = a.append("c");
String snapshot = b.toString();
a.setCharAt(0, 'X');
b.deleteCharAt(2);
System.out.println(a + ":" + b + ":" + snapshot);
```

- A. `Xb:Xb:abc`
- B. `Xbc:Xb:abc`
- C. `Xb:Xb:Xb`
- D. `ab:Xb:abc`
- E. `Compilation fails`

---

## OCP25-J01-040

Given the complete class, what is printed?

```java
class Test {
    static void f(byte n) { System.out.print("B"); }
    static void f(int n) { System.out.print("I"); }
    public static void main(String[] args) {
        byte b = 1;
        int n = 2;
        var x = true ? b : 2;
        var y = true ? b : n;
        f(x); f(y);
    }
}
```

- A. `BB`
- B. `BI`
- C. `IB`
- D. `II`
- E. `Compilation fails`

---

## OCP25-J01-041

Which statement accurately describes the result?

```java
Integer x = null;
Integer y = 0;
System.out.print(x == y);
System.out.print(":" + (x != null && x == 0));
System.out.print(":" + (x == 0));
```

- A. `false:false:false`
- B. `false:false:null`
- C. `false:false, followed by NullPointerException`
- D. `NullPointerException before any output`
- E. `Compilation fails`

---

## OCP25-J01-042

Which three expressions evaluate to true? Choose three.

```java
double d = Double.NaN;
int m = Integer.MIN_VALUE;
```

- A. `(int) d == 0`
- B. `m / -1 == Integer.MAX_VALUE`
- C. `m / -1 == m`
- D. `(int) Double.POSITIVE_INFINITY == Integer.MAX_VALUE`
- E. `Double.NaN == d`
- F. `Math.abs(m) > 0`
