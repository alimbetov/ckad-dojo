# J06 — English question bank

110 independent complete classes, Java SE 25 without preview. 100 single-answer and 10 multi-select questions; follow each selection instruction; exceptions are uncaught unless stated. Output means stdout. Distinguish guaranteed behavior from implementation observation.

## OCP25-J06-001

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Predicate<Integer> p=x->x>2;System.out.print(p.test(3));
    }
}
```

- A. `true`
- B. `false`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J06-002

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Function<Integer,String> f=x->"N"+x;System.out.print(f.apply(2));
    }
}
```

- A. `ClassCastException`
- B. `N2`
- C. `2`
- D. `Compilation fails`

---

## OCP25-J06-003

Which two statements are correct about the code and the Java SE 25 contract? (Choose two.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Consumer<String> c=s->s.length();c.accept("abc");System.out.print("D");
    }
}
```

- A. `The lambda is valid for Consumer<String>.`
- B. `Consumer.accept returns the string length.`
- C. `The length result is discarded.`
- D. `A Consumer lambda can never contain a value-returning method invocation.`
- E. `The output is 3D.`

---

## OCP25-J06-004

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Consumer<Integer> c=x->x+1;c.accept(2);
    }
}
```

- A. `The lambda compiles and discards the arithmetic result`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `3`

---

## OCP25-J06-005

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Supplier<Integer> s=()->{return 3;};System.out.print(s.get());
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `3`

---

## OCP25-J06-006

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Function<Integer,Integer> f=x->{x++;};System.out.print(f.apply(1));
    }
}
```

- A. `Compilation fails`
- B. `2`
- C. `1`
- D. `The lambda compiles because x++ is a statement expression`

---

## OCP25-J06-007

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        BiFunction<Integer,Integer,Integer> f=(var a,var b)->a+b;System.out.print(f.apply(2,3));
    }
}
```

- A. `ClassCastException`
- B. `5`
- C. `23`
- D. `Compilation fails`

---

## OCP25-J06-008

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        BiFunction<Integer,Integer,Integer> f=(var a,b)->a+b;
    }
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `The second parameter inherits var from the first`
- D. `ClassCastException`

---

## OCP25-J06-009

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        BiFunction<Integer,Integer,Integer> f=(Integer a,var b)->a+b;
    }
}
```

- A. `ClassCastException`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `The target interface makes mixing Integer and var legal`

---

## OCP25-J06-010

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var f=x->x+1;
    }
}
```

- A. `The compiler infers IntUnaryOperator from x+1`
- B. `ClassCastException`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J06-011

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        int n=2;Supplier<Integer> s=()->n+1;System.out.print(s.get());
    }
}
```

- A. `3`
- B. `2`
- C. `Compilation fails`
- D. `The lambda must declare n as a parameter`

---

## OCP25-J06-012

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        int n=2;Supplier<Integer> s=()->n+1;n++;System.out.print(s.get());
    }
}
```

- A. `The code prints 3.`
- B. `The source fails compilation.`
- C. `The later increment makes n non-effectively-final.`
- D. `The lambda captures a mutable local by reference.`
- E. `Removing n++ makes the code compile.`

---

## OCP25-J06-013

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        int[] n={2};Supplier<Integer> s=()->++n[0];System.out.print(s.get()+":"+s.get());
    }
}
```

- A. `Compilation fails`
- B. `3:4`
- C. `3:3`
- D. `2:3`

---

## OCP25-J06-014

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    static int n=2;
    public static void main(String[] args) {
        Supplier<Integer> s=()->++n;System.out.print(s.get()+":"+n);
    }
}
```

- A. `2:3`
- B. `Compilation fails`
- C. `3:3`
- D. `3:2`

---

## OCP25-J06-015

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        int x=1;Function<Integer,Integer> f=x->x+1;
    }
}
```

- A. `Lambda parameters may shadow enclosing local variables`
- B. `ClassCastException`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J06-016

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Predicate<String> p=s->s!=null&&s.length()>0;System.out.print(p.test(null));
    }
}
```

- A. `true`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `false`

---

## OCP25-J06-017

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Predicate<Integer> p=x->x>0;Predicate<Integer> q=x->x%2==0;System.out.print(p.and(q).test(-2));
    }
}
```

- A. `false`
- B. `true`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J06-018

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Function<Integer,Integer> f=x->x+1,g=x->x*2;System.out.print(f.andThen(g).apply(3)+":"+f.compose(g).apply(3));
    }
}
```

- A. `7:7`
- B. `8:7`
- C. `7:8`
- D. `8:8`

---

## OCP25-J06-019

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    @FunctionalInterface interface F{int f();default int g(){return 2;}static int h(){return 3;}}
    public static void main(String[] args) {
        F f=()->1;System.out.print(f.f()+f.g()+F.h());
    }
}
```

- A. `The interface has three abstract methods`
- B. `AbstractMethodError`
- C. `6`
- D. `1`

---

## OCP25-J06-020

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    @FunctionalInterface interface F{boolean equals(Object o);int f();}
    public static void main(String[] args) {
        F f=()->5;System.out.print(f.f());
    }
}
```

- A. `0`
- B. `equals(Object) must be implemented by a second lambda`
- C. `5`
- D. `Compilation fails`

---

## OCP25-J06-021

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
static void f(Function<String,Integer> x){} static void f(ToIntFunction<String> x){}
public static void main(String[] args) throws Exception {
f(s->s.length());
}
}
```

- A. `Compilation fails`
- B. `Function is selected`
- C. `ToIntFunction is selected`
- D. `ClassCastException`

---

## OCP25-J06-022

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Supplier<Integer> s="abc"::length;System.out.print(s.get());
    }
}
```

- A. `3`
- B. `0`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J06-023

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        String s=null;Supplier<Integer> f=s::length;System.out.print("D");
    }
}
```

- A. `The source compiles.`
- B. `The output is D.`
- C. `The bound reference creation throws NullPointerException.`
- D. `Replacing s::length with ()->s.length() defers dereference.`
- E. `A bound reference always delays receiver evaluation until get().`

---

## OCP25-J06-024

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        String s=null;Supplier<Integer> f=()->s.length();System.out.print("D");
    }
}
```

- A. `Compilation fails`
- B. `D`
- C. `NullPointerException`
- D. `0`

---

## OCP25-J06-025

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
static void f(Function<String,Integer> x){System.out.print("F");} static void f(ToIntFunction<String> x){System.out.print("I");}
public static void main(String[] args) throws Exception {
f((String s)->s.length());
}
}
```

- A. `F`
- B. `I`
- C. `Compilation fails`
- D. `FI`

---

## OCP25-J06-026

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        BiFunction<String,String,String> f=String::concat;System.out.print(f.apply("a","b"));
    }
}
```

- A. `ba`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `ab`

---

## OCP25-J06-027

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Supplier<ArrayList<String>> s=ArrayList::new;var a=s.get();var b=s.get();System.out.print(a==b);
    }
}
```

- A. `false`
- B. `true`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J06-028

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        IntFunction<int[]> f=int[]::new;System.out.print(f.apply(4).length);
    }
}
```

- A. `4`
- B. `0`
- C. `Compilation fails`
- D. `NegativeArraySizeException`

---

## OCP25-J06-029

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Function<Integer,String> f=String::valueOf;System.out.print(f.apply(5));
    }
}
```

- A. `ClassCastException`
- B. `5`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J06-030

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Consumer<String> c=System.out::print;c.accept("A");
    }
}
```

- A. `Compilation fails`
- B. `NullPointerException`
- C. `A`
- D. `No output`

---

## OCP25-J06-031

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var f=String::length;
    }
}
```

- A. `The inferred type is Function<String,Integer>`
- B. `NullPointerException`
- C. `ClassCastException`
- D. `Compilation fails`

---

## OCP25-J06-032

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Function<String,Integer> f=String::length;System.out.print(f.apply(null));
    }
}
```

- A. `0`
- B. `null`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J06-033

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    static void f(Predicate<String> p){System.out.print(p.test("x"));}
    public static void main(String[] args) {
        f(String::isEmpty);
    }
}
```

- A. `false`
- B. `true`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J06-034

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        BiFunction<Integer,Integer,Integer> f=Math::max;System.out.print(f.apply(2,5));
    }
}
```

- A. `ClassCastException`
- B. `5`
- C. `2`
- D. `Compilation fails`

---

## OCP25-J06-035

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    static class A{String f(){return "A";}}static class B extends A{String f(){return "B";}}
    public static void main(String[] args) {
        A a=new B();Supplier<String> f=a::f;System.out.print(f.get());
    }
}
```

- A. `Compilation fails`
- B. `NullPointerException`
- C. `B`
- D. `A`

---

## OCP25-J06-036

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var s=Stream.of(1,2,3).map(x->{System.out.print(x);return x*2;});System.out.print("D");
    }
}
```

- A. `246D`
- B. `Compilation fails`
- C. `D`
- D. `123D`

---

## OCP25-J06-037

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).filter(x->x>1).map(x->x*2).toList());
    }
}
```

- A. `[2, 4, 6]`
- B. `[2, 3]`
- C. `Compilation fails`
- D. `[4, 6]`

---

## OCP25-J06-038

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of("a","bb","c").map(String::length).distinct().toList());
    }
}
```

- A. `[1, 2]`
- B. `[1, 2, 1]`
- C. `[2, 1]`
- D. `Compilation fails`

---

## OCP25-J06-039

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(3,1,2).sorted().limit(2).toList());
    }
}
```

- A. `Compilation fails`
- B. `[1, 2]`
- C. `[3, 1]`
- D. `[1, 3]`

---

## OCP25-J06-040

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(3,1,2).limit(2).sorted().toList());
    }
}
```

- A. `Compilation fails`
- B. `[1, 3]`
- C. `[1, 2]`
- D. `[3, 1]`

---

## OCP25-J06-041

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3,4).skip(2).limit(1).toList());
    }
}
```

- A. `[4]`
- B. `[3, 4]`
- C. `[3]`
- D. `[2]`

---

## OCP25-J06-042

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2).flatMap(x->Stream.of(x,-x)).toList());
    }
}
```

- A. `[1, 2, -1, -2]`
- B. `[1, 2]`
- C. `Compilation fails`
- D. `[1, -1, 2, -2]`

---

## OCP25-J06-043

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).flatMap(x->x==2?null:Stream.of(x)).toList());
    }
}
```

- A. `[1, 3]`
- B. `NullPointerException`
- C. `[1, 2, 3]`
- D. `A null mapped stream contributes one null element`

---

## OCP25-J06-044

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).<Integer>mapMulti((x,out)->{out.accept(x);if(x%2==0)out.accept(-x);}).toList());
    }
}
```

- A. `[1, 2, -2, 3]`
- B. `[1, -1, 2, -2, 3, -3]`
- C. `[2, -2]`
- D. `Compilation fails`

---

## OCP25-J06-045

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.iterate(1,n->n<5,n->n+2).toList());
    }
}
```

- A. `Compilation fails`
- B. `[1, 3]`
- C. `[1, 3, 5]`
- D. `[3, 5]`

---

## OCP25-J06-046

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.generate(()->2).limit(3).toList());
    }
}
```

- A. `Infinite execution`
- B. `Compilation fails`
- C. `[2, 2, 2]`
- D. `[2]`

---

## OCP25-J06-047

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3,1).takeWhile(x->x<3).toList());
    }
}
```

- A. `The output includes the last 1.`
- B. `The output is [1, 2].`
- C. `takeWhile uses the longest matching prefix for ordered input.`
- D. `takeWhile is equivalent to filter for any ordered stream.`
- E. `Replacing takeWhile with filter would retain the last 1.`

---

## OCP25-J06-048

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3,1).dropWhile(x->x<3).toList());
    }
}
```

- A. `[3]`
- B. `[1, 2]`
- C. `Compilation fails`
- D. `[3, 1]`

---

## OCP25-J06-049

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.<Integer>empty().allMatch(x->false));
    }
}
```

- A. `true`
- B. `false`
- C. `NoSuchElementException`
- D. `The result depends on the predicate evaluation order`

---

## OCP25-J06-050

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.<Integer>empty().anyMatch(x->true));
    }
}
```

- A. `Compilation fails`
- B. `false`
- C. `true`
- D. `NoSuchElementException`

---

## OCP25-J06-051

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.<Integer>empty().noneMatch(x->true));
    }
}
```

- A. `NoSuchElementException`
- B. `Compilation fails`
- C. `true`
- D. `false`

---

## OCP25-J06-052

Which statement is guaranteed by the API contract? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).anyMatch(x->{System.out.print(x);return x==2;}));
    }
}
```

- A. `The final boolean is true; exact predicate side effects are not a portable guarantee.`
- B. `Every implementation must print 123true.`
- C. `The final boolean is false.`
- D. `The stream must evaluate the predicate on all elements.`

---

## OCP25-J06-053

Which statement correctly describes the stream reuse contract? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var s=Stream.of(1,2);System.out.print(s.count());s.count();
    }
}
```

- A. `The second count is always legal.`
- B. `A stream must not be reused; this implementation detects reuse and throws IllegalStateException.`
- C. `Reuse is legal if the second operation is also count.`
- D. `The second count is guaranteed to return zero.`

---

## OCP25-J06-054

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(3,1,2).parallel().findFirst().orElse(0));
    }
}
```

- A. `3`
- B. `1`
- C. `2`
- D. `0`

---

## OCP25-J06-055

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var a=new ArrayList<Integer>();Stream.of(3,1,2).parallel().forEachOrdered(a::add);System.out.print(a);
    }
}
```

- A. `Compilation fails`
- B. `[3, 1, 2]`
- C. `[1, 2, 3]`
- D. `[2, 1, 3]`

---

## OCP25-J06-056

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var a=Stream.of(1,2).toList();a.add(3);
    }
}
```

- A. `IllegalStateException`
- B. `UnsupportedOperationException`
- C. `No output; normal completion`
- D. `The list is mutable because it is newly allocated`

---

## OCP25-J06-057

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of("a",null).toList().get(1)==null);
    }
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `true`
- D. `false`

---

## OCP25-J06-058

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Stream.of((String)null).findFirst();
    }
}
```

- A. `NoSuchElementException`
- B. `No output; normal completion`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J06-059

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.concat(Stream.of(1,2),Stream.of(3)).toList());
    }
}
```

- A. `[1, 2, 3]`
- B. `[3, 1, 2]`
- C. `[1, 3, 2]`
- D. `Compilation fails`

---

## OCP25-J06-060

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test { public static void main(String[] args) { System.out.print(Stream.of(1,2,3).peek(x->System.out.print(x)).count()==3); } }
```

- A. `The final boolean is true.`
- B. `Every compliant implementation must print 123true.`
- C. `peek invocation may be elided for a size-preserving pipeline followed by count.`
- D. `The exact preceding peek output is not guaranteed.`
- E. `count must traverse every element even when the size is known.`

---

## OCP25-J06-061

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
var c=Collectors.collectingAndThen(Collectors.<Integer>toList(),List::copyOf);var r=Stream.of(1,2).collect(c);System.out.print(c.characteristics().contains(Collector.Characteristics.IDENTITY_FINISH)+":");r.add(3);
}
}
```

- A. `true: then UnsupportedOperationException`
- B. `false:3`
- C. `false: then UnsupportedOperationException`
- D. `Compilation fails`

---

## OCP25-J06-062

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.<String>empty().collect(Collectors.joining(",","[","]")));
    }
}
```

- A. `[,] `
- B. `NullPointerException`
- C. `[]`
- D. `An empty string`

---

## OCP25-J06-063

Which statement correctly describes the reduction contract? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).reduce(10,Integer::sum));
    }
}
```

- A. `10 is a valid identity for addition.`
- B. `The source fails compilation.`
- C. `10 violates the identity requirement; do not assume a portable reduction result from this use.`
- D. `Parallel and sequential evaluation must both return 16 for this invalid identity.`

---

## OCP25-J06-064

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
var a=Collectors.groupingByConcurrent(String::length);var b=Collectors.groupingBy(String::length);System.out.print(a.characteristics().contains(Collector.Characteristics.CONCURRENT)+":"+a.characteristics().contains(Collector.Characteristics.UNORDERED)+":"+b.characteristics().contains(Collector.Characteristics.CONCURRENT));
}
}
```

- A. `true:false:true`
- B. `false:true:false`
- C. `true:true:true`
- D. `true:true:false`

---

## OCP25-J06-065

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
IntBinaryOperator op=(x,y)->x-y;System.out.print(op.applyAsInt(op.applyAsInt(8,3),2)+":"+op.applyAsInt(8,op.applyAsInt(3,2))+":"+op.applyAsInt(0,3));
}
}
```

- A. `3:7:-3`
- B. `3:3:3`
- C. `7:7:-3`
- D. `Compilation fails`

---

## OCP25-J06-066

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).reduce(0,Integer::sum,Integer::sum));
    }
}
```

- A. `Compilation fails`
- B. `6`
- C. `0`
- D. `3`

---

## OCP25-J06-067

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of("a","bb").reduce(0,(n,s)->n+s.length(),Integer::sum));
    }
}
```

- A. `abb`
- B. `Compilation fails`
- C. `3`
- D. `2`

---

## OCP25-J06-068

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
BiFunction<Integer,String,Integer> acc=(n,s)->n+s.length();BinaryOperator<Integer> comb=(x,y)->x*y;System.out.print(comb.apply(4,acc.apply(0,"ab"))+":"+acc.apply(4,"ab"));
}
}
```

- A. `6:6`
- B. `8:6`
- C. `4:6`
- D. `Compilation fails`

---

## OCP25-J06-069

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
var x=IntStream.rangeClosed(1,100).parallel().boxed().collect(ArrayList<Integer>::new,ArrayList::add,ArrayList::addAll);System.out.print(x.size()+":"+x.getFirst()+":"+x.getLast());
}
}
```

- A. `Compilation fails`
- B. `100 with unspecified first and last`
- C. `100:1:100`
- D. `ConcurrentModificationException`

---

## OCP25-J06-070

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Stream.of("a",null).collect(Collectors.toUnmodifiableList());
    }
}
```

- A. `NullPointerException`
- B. `No output; normal completion`
- C. `IllegalArgumentException`
- D. `Compilation fails`

---

## OCP25-J06-071

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
var m=Stream.of("a","bb").collect(Collectors.groupingBy(String::length,Collectors.filtering(s->s.length()>1,Collectors.counting())));System.out.print(m.get(1)+":"+m.get(2));
}
}
```

- A. `null:1`
- B. `1:1`
- C. `Compilation fails`
- D. `0:1`

---

## OCP25-J06-072

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Stream.of("a","b").collect(Collectors.toMap(String::length,Function.identity()));
    }
}
```

- A. `The code compiles.`
- B. `The collector silently keeps the first value.`
- C. `The two keys collide.`
- D. `IllegalStateException is thrown.`
- E. `The collector silently keeps the last value.`

---

## OCP25-J06-073

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of("a","b").collect(Collectors.toMap(String::length,Function.identity(),(a,b)->a+b));System.out.print(m.get(1));
    }
}
```

- A. `a`
- B. `IllegalStateException`
- C. `ab`
- D. `b`

---

## OCP25-J06-074

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of("b","a").collect(Collectors.toMap(Function.identity(),String::length,(a,b)->a,LinkedHashMap::new));System.out.print(m.keySet());
    }
}
```

- A. `[a, b]`
- B. `[1]`
- C. `Compilation fails`
- D. `[b, a]`

---

## OCP25-J06-075

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of("a","bb","c").collect(Collectors.groupingBy(String::length));System.out.print(m.get(1));
    }
}
```

- A. `[a, c]`
- B. `[c, a]`
- C. `[a, bb, c]`
- D. `Compilation fails`

---

## OCP25-J06-076

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of("a","bb","c").collect(Collectors.groupingBy(String::length,Collectors.counting()));System.out.print(m.get(1));
    }
}
```

- A. `2`
- B. `1`
- C. `[a, c]`
- D. `Compilation fails`

---

## OCP25-J06-077

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of("a","bb","c").collect(Collectors.groupingBy(String::length,Collectors.mapping(String::toUpperCase,Collectors.joining())));System.out.print(m.get(1));
    }
}
```

- A. `Compilation fails`
- B. `AC`
- C. `ac`
- D. `A,C`

---

## OCP25-J06-078

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of(1,3).collect(Collectors.partitioningBy(x->x%2==0));System.out.print(m.containsKey(true)+":"+m.get(true).size());
    }
}
```

- A. `true:2`
- B. `NullPointerException`
- C. `true:0`
- D. `false:0`

---

## OCP25-J06-079

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of(1,3).collect(Collectors.groupingBy(x->x%2==0));System.out.print(m.containsKey(true));
    }
}
```

- A. `true`
- B. `The map includes both Boolean keys with empty missing groups`
- C. `Compilation fails`
- D. `false`

---

## OCP25-J06-080

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of(1,2).collect(Collectors.groupingBy(x->0,Collectors.filtering(x->x>9,Collectors.toList())));System.out.print(m.get(0));
    }
}
```

- A. `The map has no key 0.`
- B. `The downstream result is an empty list.`
- C. `The downstream filter removes the entire group.`
- D. `Grouping occurs before downstream filtering.`
- E. `Moving the filter upstream would eliminate the group.`

---

## OCP25-J06-081

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var m=Stream.of(1,2).filter(x->x>9).collect(Collectors.groupingBy(x->0));System.out.print(m.containsKey(0));
    }
}
```

- A. `false`
- B. `true`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J06-082

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).collect(Collectors.teeing(Collectors.summingInt(x->x),Collectors.counting(),(sum,n)->sum+":"+n)));
    }
}
```

- A. `Compilation fails`
- B. `6:3`
- C. `3:6`
- D. `6:6`

---

## OCP25-J06-083

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).collect(Collectors.collectingAndThen(Collectors.toList(),List::size)));
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `3`
- D. `[1, 2, 3]`

---

## OCP25-J06-084

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test { public static void main(String[] args) { var c=Collectors.toList();System.out.print(Stream.of(1,2).parallel().collect(c).size()); } }
```

- A. `The resulting list has size 2.`
- B. `Parallel collection requires the CONCURRENT characteristic.`
- C. `Parallel reduction can use separate accumulation containers.`
- D. `The API does not promise that Collectors.toList returns ArrayList.`
- E. `The returned list is guaranteed thread-safe.`

---

## OCP25-J06-085

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var a=Stream.of("a","b").collect(StringBuilder::new,StringBuilder::append,StringBuilder::append);System.out.print(a);
    }
}
```

- A. `ba`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `ab`

---

## OCP25-J06-086

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Optional.ofNullable(null).isEmpty());
    }
}
```

- A. `true`
- B. `false`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J06-087

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Optional.of(null);
    }
}
```

- A. `Compilation fails`
- B. `NullPointerException`
- C. `No output; normal completion`
- D. `An Optional containing null is created`

---

## OCP25-J06-088

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Optional.empty().get();
    }
}
```

- A. `Compilation fails`
- B. `NoSuchElementException`
- C. `null`
- D. `NullPointerException`

---

## OCP25-J06-089

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    static String fallback(){System.out.print("F");return "B";}
    public static void main(String[] args) {
        System.out.print(Optional.of("A").orElse(fallback()));
    }
}
```

- A. `The output is FA.`
- B. `The present Optional prevents evaluation of fallback().`
- C. `The argument to orElse is evaluated eagerly.`
- D. `The Optional becomes empty after fallback evaluation.`
- E. `Replacing orElse(fallback()) with orElseGet(Test::fallback) would print only A.`

---

## OCP25-J06-090

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    static String fallback(){System.out.print("F");return "B";}
    public static void main(String[] args) {
        System.out.print(Optional.of("A").orElseGet(Test::fallback));
    }
}
```

- A. `FA`
- B. `FB`
- C. `Compilation fails`
- D. `A`

---

## OCP25-J06-091

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Optional.of("a").map(s->(String)null).isEmpty());
    }
}
```

- A. `true`
- B. `false`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J06-092

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Optional.of("a").flatMap(s->null);
    }
}
```

- A. `NullPointerException`
- B. `No output; normal completion`
- C. `NoSuchElementException`
- D. `flatMap automatically wraps the null result in Optional.empty()`

---

## OCP25-J06-093

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Optional.of(3).filter(x->x>4).orElse(9));
    }
}
```

- A. `NoSuchElementException`
- B. `9`
- C. `3`
- D. `0`

---

## OCP25-J06-094

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(Optional.of(1),Optional.<Integer>empty(),Optional.of(2)).flatMap(Optional::stream).toList());
    }
}
```

- A. `[1, null, 2]`
- B. `Compilation fails`
- C. `[1, 2]`
- D. `[Optional[1], Optional[2]]`

---

## OCP25-J06-095

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(IntStream.range(1,4).sum()+":"+IntStream.rangeClosed(1,4).sum());
    }
}
```

- A. `10:10`
- B. `6:6`
- C. `Compilation fails`
- D. `6:10`

---

## OCP25-J06-096

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(IntStream.empty().average().isPresent());
    }
}
```

- A. `true`
- B. `ArithmeticException`
- C. `Compilation fails`
- D. `false`

---

## OCP25-J06-097

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(IntStream.of(1,2,3).boxed().toList());
    }
}
```

- A. `[1, 2, 3]`
- B. `[1.0, 2.0, 3.0]`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J06-098

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of("ab","c").mapToInt(String::length).sum());
    }
}
```

- A. `Compilation fails`
- B. `3`
- C. `2`
- D. `abc`

---

## OCP25-J06-099

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(IntStream.of(Integer.MAX_VALUE,1).sum());
    }
}
```

- A. `ArithmeticException`
- B. `Compilation fails`
- C. `-2147483648`
- D. `2147483648`

---

## OCP25-J06-100

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(IntStream.of(Integer.MAX_VALUE,1).asLongStream().sum());
    }
}
```

- A. `ArithmeticException`
- B. `Compilation fails`
- C. `2147483648`
- D. `-2147483648`

---

## OCP25-J06-101

Which three statements are correct about the code and the Java SE 25 contract? (Choose three.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3,4,5).gather(Gatherers.windowFixed(2)).toList());
    }
}
```

- A. `The output is [[1, 2], [3, 4], [5]].`
- B. `The final partial window is retained.`
- C. `The windows overlap by one element.`
- D. `Each emitted window is unmodifiable.`
- E. `Standard Java 21 supports this API.`

---

## OCP25-J06-102

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
var r=Stream.of(2,3,4).gather(Gatherers.scan(()->1,(a,b)->a*b)).limit(2).toList();System.out.print(r);
}
}
```

- A. `[2, 6]`
- B. `[1, 2]`
- C. `[6, 24]`
- D. `[24]`

---

## OCP25-J06-103

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2).gather(Gatherers.windowSliding(3)).toList());
    }
}
```

- A. `IllegalArgumentException`
- B. `[[1, 2]]`
- C. `[]`
- D. `[[1], [2]]`

---

## OCP25-J06-104

What is the result of compiling and running with standard JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {

public static void main(String[] args) throws Exception {
var r=Stream.of(1,2,3,4,5).gather(Gatherers.windowFixed(2)).map(List::size).gather(Gatherers.scan(()->0,Integer::sum)).toList();System.out.print(r);
}
}
```

- A. `[2, 4]`
- B. `[2, 4, 5]`
- C. `[0, 2, 4, 5]`
- D. `[5]`

---

## OCP25-J06-105

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        Gatherers.windowFixed(0);
    }
}
```

- A. `ArithmeticException`
- B. `Compilation fails`
- C. `IllegalArgumentException`
- D. `No output; normal completion`

---

## OCP25-J06-106

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        var w=Stream.of(1,2).gather(Gatherers.windowFixed(2)).findFirst().orElseThrow();w.add(3);
    }
}
```

- A. `No output; normal completion`
- B. `Compilation fails`
- C. `IllegalArgumentException`
- D. `UnsupportedOperationException`

---

## OCP25-J06-107

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).gather(Gatherers.scan(()->0,Integer::sum)).toList());
    }
}
```

- A. `[1, 3, 6]`
- B. `[0, 1, 3, 6]`
- C. `[6]`
- D. `Compilation fails`

---

## OCP25-J06-108

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3).gather(Gatherers.fold(()->0,Integer::sum)).toList());
    }
}
```

- A. `[6]`
- B. `[1, 3, 6]`
- C. `6`
- D. `Compilation fails`

---

## OCP25-J06-109

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(3,1,2).gather(Gatherers.mapConcurrent(2,x->x*2)).toList());
    }
}
```

- A. `Compilation fails`
- B. `[6, 2, 4]`
- C. `[2, 4, 6]`
- D. `[6, 4, 2]`

---

## OCP25-J06-110

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
class Test {
    public static void main(String[] args) {
        System.out.print(Stream.of(1,2,3,4).gather(Gatherers.windowFixed(2)).mapToInt(List::size).sum());
    }
}
```

- A. `8`
- B. `Compilation fails`
- C. `4`
- D. `2`
