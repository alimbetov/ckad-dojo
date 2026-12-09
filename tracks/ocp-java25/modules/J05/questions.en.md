# J05 — English question bank

100 independent complete classes, Java SE 25 without preview. 90 single-answer and 10 multi-select questions; follow each selection instruction; exceptions are uncaught unless stated. Output means stdout.

## OCP25-J05-001

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[] a={1,2};int[] b=a;b[0]=3;System.out.print(a[0]);
    }
}
```

- A. `Compilation fails`
- B. `3`
- C. `1`
- D. `2`

---

## OCP25-J05-002

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[] a={1,2};int[] b=a.clone();b[0]=3;System.out.print(a[0]+":"+b[0]);
    }
}
```

- A. `1:1`
- B. `Compilation fails`
- C. `1:3`
- D. `3:3`

---

## OCP25-J05-003

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[][] a={{1},{2}};int[][] b=a.clone();b[0][0]=9;System.out.print(a[0][0]);
    }
}
```

- A. `1`
- B. `2`
- C. `Compilation fails`
- D. `9`

---

## OCP25-J05-004

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        Object[] a=new String[2];a[0]=42;
    }
}
```

- A. `The assignment to a compiles.`
- B. `The array store succeeds.`
- C. `The runtime array type is String[].`
- D. `ArrayStoreException is thrown.`
- E. `ClassCastException is thrown.`

---

## OCP25-J05-005

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        Object o=new int[]{1};System.out.print(o instanceof Object[]);
    }
}
```

- A. `false`
- B. `true`
- C. `ClassCastException`
- D. `Compilation fails`

---

## OCP25-J05-006

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        Object[] a=new int[2];
    }
}
```

- A. `ArrayStoreException`
- B. `Compilation fails`
- C. `The assignment succeeds because every array is an Object`
- D. `ClassCastException`

---

## OCP25-J05-007

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        Object[] a=new int[2][];System.out.print(a.length);
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `2`
- D. `0`

---

## OCP25-J05-008

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[][] a=new int[2][];System.out.print(a[0].length);
    }
}
```

- A. `2`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `0`

---

## OCP25-J05-009

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[][] a={{1},{2,3}};System.out.print(a[0].length+":"+a[1].length);
    }
}
```

- A. `2:2`
- B. `1:1`
- C. `Compilation fails`
- D. `1:2`

---

## OCP25-J05-010

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[] a=new int[-1];
    }
}
```

- A. `NegativeArraySizeException`
- B. `No output`
- C. `ArrayIndexOutOfBoundsException`
- D. `Compilation fails`

---

## OCP25-J05-011

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[] a={1};System.out.print(a[1]);
    }
}
```

- A. `Compilation fails`
- B. `ArrayIndexOutOfBoundsException`
- C. `0`
- D. `1`

---

## OCP25-J05-012

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[] a={3,1,2};Arrays.sort(a);System.out.print(Arrays.binarySearch(a,2));
    }
}
```

- A. `-2`
- B. `1`
- C. `2`
- D. `0`

---

## OCP25-J05-013

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        int[] a={1,3,5};System.out.print(Arrays.binarySearch(a,4));
    }
}
```

- A. `2`
- B. `-1`
- C. `-3`
- D. `-2`

---

## OCP25-J05-014

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        String[] a={"x","y"};var l=Arrays.asList(a);l.set(0,"z");System.out.print(a[0]);
    }
}
```

- A. `x`
- B. `UnsupportedOperationException`
- C. `Compilation fails`
- D. `z`

---

## OCP25-J05-015

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var l=Arrays.asList(new int[]{1,2,3});System.out.print(l.size()+":"+l.get(0).length);
    }
}
```

- A. `The list has one element.`
- B. `The element has array type int[].`
- C. `The list has three Integer elements.`
- D. `Arrays.asList boxes every primitive array element.`
- E. `The output is 1:3.`

---

## OCP25-J05-016

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<Number> n=new ArrayList<Integer>();
    }
}
```

- A. `Compilation fails`
- B. `The assignment succeeds because Integer extends Number`
- C. `ClassCastException`
- D. `ArrayStoreException`

---

## OCP25-J05-017

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static void f(List<String> x){} static void f(List<Integer> x){}
public static void main(String[] args) throws Exception {

}
}
```

- A. `Both overloads are legal.`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `The String overload is selected.`

---

## OCP25-J05-018

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var n=new ArrayList<>();n.add(1);n.add("x");System.out.print(n.size());
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `2`
- D. `1`

---

## OCP25-J05-019

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<int> a=new ArrayList<>();
    }
}
```

- A. `The compiler automatically converts List<int> to List<Integer>`
- B. `NullPointerException`
- C. `ClassCastException`
- D. `Compilation fails`

---

## OCP25-J05-020

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<String> a=new ArrayList<>();List<Integer> b=new ArrayList<>();System.out.print(a.getClass()==b.getClass());
    }
}
```

- A. `false`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `true`

---

## OCP25-J05-021

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<String>[] a=new List<String>[2];
    }
}
```

- A. `Compilation fails`
- B. `The creation succeeds because List<String>[] is a legal variable type`
- C. `ArrayStoreException`
- D. `ClassCastException`

---

## OCP25-J05-022

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<?>[] a=new List<?>[2];a[0]=List.of(1);System.out.print(a[0].size());
    }
}
```

- A. `ArrayStoreException`
- B. `1`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J05-023

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static <T extends Number & Comparable<T>> T f(T x){return x;}
public static void main(String[] args) throws Exception {
System.out.print(Test.class.getDeclaredMethod("f",Number.class).getReturnType().getSimpleName());
}
}
```

- A. `Comparable`
- B. `Integer`
- C. `Number`
- D. `Object`

---

## OCP25-J05-024

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        Object o=List.of(1);System.out.print(o instanceof List<String>);
    }
}
```

- A. `false`
- B. `ClassCastException`
- C. `Compilation fails`
- D. `true`

---

## OCP25-J05-025

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<String> a=new ArrayList<>();List raw=a;raw.add(1);System.out.print(a.get(0).length());
    }
}
```

- A. `The raw add call can compile with an unchecked warning.`
- B. `The raw add must throw ArrayStoreException.`
- C. `The raw alias permits heap pollution.`
- D. `A cast to String on retrieval fails.`
- E. `List<String> is reified at runtime.`

---

## OCP25-J05-026

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {

public static void main(String[] args) throws Exception {
List<String> a=new ArrayList<>();List raw=a;raw.add(7);Object x=a.get(0);System.out.print(x+":");System.out.print(a.get(0).length());
}
}
```

- A. `7:1`
- B. `Compilation fails`
- C. `ClassCastException before output`
- D. `7: then ClassCastException`

---

## OCP25-J05-027

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static <T> List<T> one(T x){return List.of(x);}
public static void main(String[] args) throws Exception {
List<Number> n=one(1);var i=one(1);System.out.print(n.get(0).intValue()+i.get(0));
}
}
```

- A. `2`
- B. `Compilation fails at n`
- C. `Compilation fails at i`
- D. `ClassCastException`

---

## OCP25-J05-028

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static void bad(List<String>... a){Object[] b=a;b[0]=List.of(1);System.out.print(a[0].get(0).length());}
public static void main(String[] args) throws Exception {
bad(List.of("x"));
}
}
```

- A. `ArrayStoreException`
- B. `ClassCastException`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J05-029

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static class Box<T>{static T x;}
    public static void main(String[] args) {
        System.out.print("D");
    }
}
```

- A. `The field type is inferred separately for each Box instance`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `D`

---

## OCP25-J05-030

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static void f(List<?> x){x.set(0,x.get(0));}
public static void main(String[] args) throws Exception {
f(new ArrayList<>(List.of(1)));
}
}
```

- A. `1`
- B. `No output`
- C. `Compilation fails`
- D. `UnsupportedOperationException`

---

## OCP25-J05-031

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static void f(List<?> x){g(x);} static <T> void g(List<T> x){x.set(0,x.get(1));}
public static void main(String[] args) throws Exception {
var a=new ArrayList<>(List.of(1,2));f(a);System.out.print(a);
}
}
```

- A. `[1, 2]`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `[2, 2]`

---

## OCP25-J05-032

Which two statements are correct about the code and the Java SE 25 contract? (Choose two.)

```java
import java.util.*;
class Test {
    static class Box<T>{T x;Box(T x){this.x=x;}}
    public static void main(String[] args) {
        var b=new Box<>(1);b.x=2.5;
    }
}
```

- A. `The inferred Box type is Box<Number>.`
- B. `The inferred Box type is Box<Integer>.`
- C. `The later assignment changes T to Double.`
- D. `The assignment of 2.5 fails compilation.`
- E. `A runtime cast fixes the assignment automatically.`

---

## OCP25-J05-033

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T> void f(){T x=new T();}
    public static void main(String[] args) {
        f();
    }
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `The compiler substitutes Object and calls its constructor`
- D. `InstantiationException`

---

## OCP25-J05-034

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T> void f(){T[] a=new T[2];}
    public static void main(String[] args) {
        f();
    }
}
```

- A. `ArrayStoreException`
- B. `ClassCastException`
- C. `Compilation fails`
- D. `The compiler creates Object[] and safely treats it as T[]`

---

## OCP25-J05-035

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static void f(List<String> a){}static void f(List<Integer> a){}
    public static void main(String[] args) {
        f(List.of(1));
    }
}
```

- A. `No output`
- B. `ClassCastException`
- C. `Both declarations compile; the List<Integer> overload is selected`
- D. `Compilation fails`

---

## OCP25-J05-036

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static class A<T>{T f(T x){return x;}}static class B extends A<String>{String f(String x){return x+x;}}
    public static void main(String[] args) {
        A<String>a=new B();System.out.print(a.f("a"));
    }
}
```

- A. `a`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `aa`

---

## OCP25-J05-037

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T extends Number & Comparable<T>> int f(T a,T b){return Integer.signum(a.compareTo(b));}
    public static void main(String[] args) {
        System.out.print(f(1,2));
    }
}
```

- A. `-1`
- B. `1`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J05-038

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T extends Comparable<T> & Number> void f(T x){}
    public static void main(String[] args) {
        f(1);
    }
}
```

- A. `IllegalArgumentException`
- B. `Compilation fails`
- C. `Intersection bounds may be written in either order`
- D. `ClassCastException`

---

## OCP25-J05-039

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T> void f(T a,T b){System.out.print(a+":"+b);}
    public static void main(String[] args) {
        Test.<Number>f(1,2.5);
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `1:2.5`
- D. `1:2`

---

## OCP25-J05-040

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T extends Number> T f(T a){return a;}
    public static void main(String[] args) {
        Integer x=f(2.5);System.out.print(x);
    }
}
```

- A. `2.5`
- B. `ClassCastException`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J05-041

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static <T> void copy(List<? extends T> src,List<? super T> dst){dst.add(src.get(0));}
public static void main(String[] args) throws Exception {
List<Integer> a=List.of(3);List<Number> b=new ArrayList<>();copy(a,b);System.out.print(b.get(0));
}
}
```

- A. `3`
- B. `Compilation fails`
- C. `null`
- D. `UnsupportedOperationException`

---

## OCP25-J05-042

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? extends Number> a=new ArrayList<Integer>();a.add(1);
    }
}
```

- A. `The original add fails compilation.`
- B. `The actual ArrayList<Integer> initializer makes add(1) legal.`
- C. `Reading as Number is allowed.`
- D. `Replacing add(1) with add(null) compiles.`
- E. `The wildcard guarantees an immutable collection.`

---

## OCP25-J05-043

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? extends Number> a=new ArrayList<Integer>();a.add(null);System.out.print(a.size());
    }
}
```

- A. `NullPointerException`
- B. `1`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J05-044

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? super Integer> a=new ArrayList<Number>();a.add(1);System.out.print(a.get(0));
    }
}
```

- A. `ClassCastException`
- B. `1`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J05-045

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? super Integer> a=new ArrayList<Number>();a.add(2.5);
    }
}
```

- A. `ClassCastException`
- B. `UnsupportedOperationException`
- C. `Compilation fails`
- D. `The insertion succeeds because the backing list stores Number`

---

## OCP25-J05-046

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? super Integer> a=new ArrayList<Number>();a.add(1);Integer n=a.get(0);
    }
}
```

- A. `The compiler knows the element just inserted is an Integer`
- B. `ClassCastException`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J05-047

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static <T> void copy(List<? extends T> src,List<? super T> dst){dst.add(src.get(0));}
public static void main(String[] args) throws Exception {
List<Number> a=List.of(2.5);List<Integer> b=new ArrayList<>();copy(a,b);
}
}
```

- A. `Normal completion`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `ArrayStoreException`

---

## OCP25-J05-048

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<?> a=new ArrayList<String>();a.add("x");
    }
}
```

- A. `Compilation fails`
- B. `List<?> is equivalent to raw List, so the insertion compiles`
- C. `ClassCastException`
- D. `UnsupportedOperationException`

---

## OCP25-J05-049

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<?> a=new ArrayList<String>();a.add(null);System.out.print(a.get(0)==null);
    }
}
```

- A. `NullPointerException`
- B. `true`
- C. `false`
- D. `Compilation fails`

---

## OCP25-J05-050

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<?> a=new ArrayList<>(List.of(1,2));a.clear();System.out.print(a.size());
    }
}
```

- A. `Compilation fails`
- B. `UnsupportedOperationException`
- C. `0`
- D. `2`

---

## OCP25-J05-051

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<?> a=new ArrayList<>(List.of(1,2));System.out.print(a.remove(0));
    }
}
```

- A. `true`
- B. `Compilation fails`
- C. `UnsupportedOperationException`
- D. `1`

---

## OCP25-J05-052

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<?> a=new ArrayList<>(List.of(1));a.set(0,a.get(0));
    }
}
```

- A. `The original set compiles because the same list is used.`
- B. `The original code fails compilation.`
- C. `A generic helper can capture the unknown type once.`
- D. `The failure must be a ClassCastException.`
- E. `The wildcard does not make the ArrayList immutable.`

---

## OCP25-J05-053

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static <T> void fix(List<T> a){a.set(0,a.get(0));}
    public static void main(String[] args) {
        List<?> a=new ArrayList<>(List.of(1));fix(a);System.out.print(a);
    }
}
```

- A. `[1]`
- B. `[]`
- C. `Compilation fails`
- D. `UnsupportedOperationException`

---

## OCP25-J05-054

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? extends Number> a=new ArrayList<Integer>();List<? super Integer> b=a;
    }
}
```

- A. `ArrayStoreException`
- B. `Compilation fails`
- C. `The assignment succeeds because the initializer is ArrayList<Integer>`
- D. `ClassCastException`

---

## OCP25-J05-055

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
class Test {
static <T extends Number & Comparable<T>> int cmp(T a,T b){return a.compareTo(b);}
public static void main(String[] args) throws Exception {
System.out.print(cmp(2,3));
}
}
```

- A. `1`
- B. `Compilation fails`
- C. `-1`
- D. `0`

---

## OCP25-J05-056

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static void copy(List<? extends Number> src,List<? super Number> dst){dst.add(src.get(0));}
    public static void main(String[] args) {
        var dst=new ArrayList<Object>();copy(List.of(3),dst);System.out.print(dst);
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `[3]`
- D. `[]`

---

## OCP25-J05-057

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    static void copy(List<? extends Number> src,List<? super Number> dst){dst.add(src.get(0));}
    public static void main(String[] args) {
        copy(List.of(3),new ArrayList<Integer>());
    }
}
```

- A. `The call succeeds because the source contains only Integer`
- B. `ClassCastException`
- C. `UnsupportedOperationException`
- D. `Compilation fails`

---

## OCP25-J05-058

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var dst=new ArrayList<Number>(List.of(0,0));Collections.copy(dst,List.of(1,2));System.out.print(dst);
    }
}
```

- A. `[1, 2]`
- B. `[0, 0, 1, 2]`
- C. `Compilation fails`
- D. `IndexOutOfBoundsException`

---

## OCP25-J05-059

Which two statements are correct about the code and the Java SE 25 contract? (Choose two.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var dst=new ArrayList<Number>();Collections.copy(dst,List.of(1));
    }
}
```

- A. `The call compiles.`
- B. `The copy appends the source element.`
- C. `The destination is automatically resized.`
- D. `IndexOutOfBoundsException is thrown.`
- E. `The generic bounds forbid Integer into Number.`

---

## OCP25-J05-060

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        List<? extends Number> a=List.of(1);a.add(null);
    }
}
```

- A. `ClassCastException`
- B. `UnsupportedOperationException`
- C. `No output`
- D. `Compilation fails`

---

## OCP25-J05-061

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1,2,1));a.remove(1);System.out.print(a);
    }
}
```

- A. `[1, 2]`
- B. `Compilation fails`
- C. `[1, 1]`
- D. `[2, 1]`

---

## OCP25-J05-062

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1,2,1));a.remove(Integer.valueOf(1));System.out.print(a);
    }
}
```

- A. `[1, 1]`
- B. `[1, 2]`
- C. `Compilation fails`
- D. `[2, 1]`

---

## OCP25-J05-063

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=List.of("a","b");a.set(0,"c");
    }
}
```

- A. `UnsupportedOperationException`
- B. `No output`
- C. `set is permitted because it preserves the list size`
- D. `IllegalArgumentException`

---

## OCP25-J05-064

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=Arrays.asList("a","b");a.add("c");
    }
}
```

- A. `UnsupportedOperationException`
- B. `No output`
- C. `The original array automatically expands`
- D. `IllegalArgumentException`

---

## OCP25-J05-065

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1,2,3));var b=a.subList(1,3);b.clear();System.out.print(a);
    }
}
```

- A. `UnsupportedOperationException`
- B. `[1]`
- C. `[1, 2, 3]`
- D. `[]`

---

## OCP25-J05-066

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1));var b=Collections.unmodifiableList(a);a.add(2);System.out.print(b);
    }
}
```

- A. `The wrapper is a detached snapshot.`
- B. `The output is [1, 2].`
- C. `A mutation through a is visible through b.`
- D. `Calling b.add(3) throws UnsupportedOperationException.`
- E. `The source a becomes immutable.`

---

## OCP25-J05-067

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1));var b=List.copyOf(a);a.add(2);System.out.print(b);
    }
}
```

- A. `[1, 2]`
- B. `UnsupportedOperationException`
- C. `Compilation fails`
- D. `[1]`

---

## OCP25-J05-068

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=List.of("a",null);
    }
}
```

- A. `No output`
- B. `IllegalArgumentException`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J05-069

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=Set.of(1,1);
    }
}
```

- A. `IllegalArgumentException`
- B. `No output`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J05-070

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new HashSet<>(List.of(1,1,2));System.out.print(a.size());
    }
}
```

- A. `Compilation fails`
- B. `2`
- C. `3`
- D. `1`

---

## OCP25-J05-071

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new LinkedHashSet<>(List.of(3,1,3,2));System.out.print(a);
    }
}
```

- A. `[3, 1, 3, 2]`
- B. `Compilation fails`
- C. `[3, 1, 2]`
- D. `[1, 2, 3]`

---

## OCP25-J05-072

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new TreeSet<>(List.of(3,1,2));System.out.print(a);
    }
}
```

- A. `[3, 2, 1]`
- B. `Compilation fails`
- C. `[1, 2, 3]`
- D. `[3, 1, 2]`

---

## OCP25-J05-073

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new HashMap<String,Integer>();m.put("x",1);System.out.print(m.put("x",2)+":"+m.get("x"));
    }
}
```

- A. `2:2`
- B. `null:2`
- C. `Compilation fails`
- D. `1:2`

---

## OCP25-J05-074

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new HashMap<String,Integer>();m.put("x",null);System.out.print(m.getOrDefault("x",9));
    }
}
```

- A. `null`
- B. `9`
- C. `0`
- D. `NullPointerException`

---

## OCP25-J05-075

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new HashMap<String,Integer>();m.put("x",null);m.putIfAbsent("x",3);System.out.print(m.get("x"));
    }
}
```

- A. `NullPointerException`
- B. `3`
- C. `null`
- D. `0`

---

## OCP25-J05-076

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new HashMap<String,Integer>();m.put("x",1);m.computeIfPresent("x",(k,v)->null);System.out.print(m.containsKey("x"));
    }
}
```

- A. `Compilation fails`
- B. `false`
- C. `true`
- D. `NullPointerException`

---

## OCP25-J05-077

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new HashMap<String,Integer>();m.merge("x",2,Integer::sum);m.merge("x",3,Integer::sum);System.out.print(m.get("x"));
    }
}
```

- A. `2`
- B. `NullPointerException`
- C. `5`
- D. `3`

---

## OCP25-J05-078

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=Map.of("a",1,"a",2);
    }
}
```

- A. `No output`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `IllegalArgumentException`

---

## OCP25-J05-079

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new HashMap<>(Map.of("a",1,"b",2));m.keySet().remove("a");System.out.print(m.size());
    }
}
```

- A. `1`
- B. `2`
- C. `0`
- D. `The keySet can be read but never modified`

---

## OCP25-J05-080

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var q=new ArrayDeque<Integer>();System.out.print(q.poll());
    }
}
```

- A. `null`
- B. `0`
- C. `NoSuchElementException`
- D. `Compilation fails`

---

## OCP25-J05-081

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var q=new ArrayDeque<Integer>();q.remove();
    }
}
```

- A. `Compilation fails`
- B. `NoSuchElementException`
- C. `No output`
- D. `NullPointerException`

---

## OCP25-J05-082

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var q=new ArrayDeque<String>();q.addLast("A");q.push("B");System.out.print(q.pop()+q.removeLast());
    }
}
```

- A. `AA`
- B. `NoSuchElementException`
- C. `BA`
- D. `AB`

---

## OCP25-J05-083

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var q=new ArrayDeque<String>();q.offer(null);
    }
}
```

- A. `No output`
- B. `IllegalArgumentException`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J05-084

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var q=new PriorityQueue<>(List.of(3,1,2));System.out.print(q.poll()+":"+q.poll());
    }
}
```

- A. `3:1`
- B. `1:3`
- C. `2:1`
- D. `1:2`

---

## OCP25-J05-085

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1,2));var it=a.iterator();it.next();it.remove();System.out.print(a);
    }
}
```

- A. `[2]`
- B. `[1]`
- C. `[1, 2]`
- D. `IllegalStateException`

---

## OCP25-J05-086

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of("b","aa","c"));a.sort(Comparator.comparingInt(String::length).thenComparing(Comparator.naturalOrder()));System.out.print(a);
    }
}
```

- A. `Compilation fails`
- B. `[b, c, aa]`
- C. `[aa, b, c]`
- D. `[c, b, aa]`

---

## OCP25-J05-087

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of("b","aa","c"));a.sort(Comparator.comparingInt(String::length).reversed().thenComparing(Comparator.naturalOrder()));System.out.print(a);
    }
}
```

- A. `[b, c, aa]`
- B. `Compilation fails`
- C. `[aa, b, c]`
- D. `[aa, c, b]`

---

## OCP25-J05-088

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of("b","aa","c"));a.sort(Comparator.comparingInt(String::length).thenComparing(Comparator.naturalOrder()).reversed());System.out.print(a);
    }
}
```

- A. `[b, c, aa]`
- B. `Compilation fails`
- C. `[aa, c, b]`
- D. `[aa, b, c]`

---

## OCP25-J05-089

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new TreeSet<String>(Comparator.comparingInt(String::length));a.add("a");a.add("b");System.out.print(a.size());
    }
}
```

- A. `The set has size 1.`
- B. `The set has size 2 because a.equals(b) is false.`
- C. `The comparator considers the two strings equal in ordering.`
- D. `The ordering is inconsistent with String.equals.`
- E. `TreeSet must throw when compare returns zero for unequal strings.`

---

## OCP25-J05-090

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new TreeMap<String,Integer>(String.CASE_INSENSITIVE_ORDER);a.put("a",1);a.put("A",2);System.out.print(a.size()+":"+a.get("a"));
    }
}
```

- A. `1:2`
- B. `2:1`
- C. `2:2`
- D. `1:1`

---

## OCP25-J05-091

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(Arrays.asList("b",null,"a"));a.sort(Comparator.nullsFirst(Comparator.naturalOrder()));System.out.print(a);
    }
}
```

- A. `NullPointerException`
- B. `[null, a, b]`
- C. `[a, b, null]`
- D. `[null, b, a]`

---

## OCP25-J05-092

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1,2,3));var b=a.reversed();b.set(0,9);System.out.print(a);
    }
}
```

- A. `UnsupportedOperationException`
- B. `[1, 2, 9]`
- C. `[9, 2, 3]`
- D. `[1, 2, 3]`

---

## OCP25-J05-093

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1,2));a.reversed().addFirst(3);System.out.print(a);
    }
}
```

- A. `[1, 2]`
- B. `UnsupportedOperationException`
- C. `[1, 2, 3]`
- D. `[3, 1, 2]`

---

## OCP25-J05-094

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<>(List.of(1,2,3));System.out.print(a.getFirst()+":"+a.getLast());
    }
}
```

- A. `3:1`
- B. `0:2`
- C. `Compilation fails`
- D. `1:3`

---

## OCP25-J05-095

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<Integer>();a.getFirst();
    }
}
```

- A. `NoSuchElementException`
- B. `No output`
- C. `IndexOutOfBoundsException`
- D. `Compilation fails`

---

## OCP25-J05-096

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var s=new LinkedHashSet<>(List.of(1,2,3));s.addFirst(3);System.out.print(s);
    }
}
```

- A. `[3, 1, 2]`
- B. `[1, 2, 3]`
- C. `[3, 1, 2, 3]`
- D. `UnsupportedOperationException`

---

## OCP25-J05-097

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var s=new TreeSet<>(List.of(1,2));s.addFirst(3);
    }
}
```

- A. `Compilation fails`
- B. `UnsupportedOperationException`
- C. `No output`
- D. `IllegalArgumentException`

---

## OCP25-J05-098

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new LinkedHashMap<String,Integer>();m.put("a",1);m.put("b",2);m.putFirst("b",3);System.out.print(m.firstEntry().getKey()+":"+m.lastEntry().getKey());
    }
}
```

- A. `b:b`
- B. `UnsupportedOperationException`
- C. `b:a`
- D. `a:b`

---

## OCP25-J05-099

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new LinkedHashMap<String,Integer>();m.put("a",1);m.put("b",2);System.out.print(m.reversed().firstEntry().getKey());
    }
}
```

- A. `a`
- B. `null`
- C. `UnsupportedOperationException`
- D. `b`

---

## OCP25-J05-100

Which two statements are correct about the code and the Java SE 25 contract? (Choose two.)

```java
import java.util.*;
class Test {
    public static void main(String[] args) {
        var m=new LinkedHashMap<String,Integer>();m.put("a",1);m.firstEntry().setValue(2);
    }
}
```

- A. `The code compiles.`
- B. `firstEntry returns a write-through entry.`
- C. `setValue throws UnsupportedOperationException.`
- D. `The map value becomes 2.`
- E. `firstEntry must return null for a nonempty map.`
