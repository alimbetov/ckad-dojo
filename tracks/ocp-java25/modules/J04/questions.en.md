# J04 — 90 original English questions

Java SE 25, no preview; complete classes. 82 single-answer and 8 multi-select questions; follow the selection instruction. Output is stdout. Answer key is separate.

## OCP25-J04-001

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{int x=1;}
    static class B extends A{int x=2;}
    public static void main(String[] args) {
        A a=new B();System.out.print(a.x+":"+((B)a).x);
    }
}
```

- A. `The output is 1:2.`
- B. `The first field read resolves through A.`
- C. `Both fields resolve through B because the object is B.`
- D. `The cast changes the object's runtime class.`
- E. `Field hiding is not virtual overriding.`

---

## OCP25-J04-002

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;}}
    static class B extends A{int f(){return 2;}}
    public static void main(String[] args) {
        A a=new B();System.out.print(a.f());
    }
}
```

- A. `Compilation fails`
- B. `2`
- C. `1`
- D. `0`

---

## OCP25-J04-003

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static int f(){return 1;}}
    static class B extends A{static int f(){return 2;}}
    public static void main(String[] args) {
        A a=new B();System.out.print(a.f()+":"+((B)a).f());
    }
}
```

- A. `1:1`
- B. `Compilation fails`
- C. `1:2`
- D. `2:2`

---

## OCP25-J04-004

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{private int f(){return 1;}int g(){return f();}}
    static class B extends A{int f(){return 2;}}
    public static void main(String[] args) {
        System.out.print(new B().g());
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `1`
- D. `2`

---

## OCP25-J04-005

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{String f(Object x){return "AO";}String f(String x){return "AS";}}static class B extends A{String f(Object x){return "BO";}String f(String x){return "BS";}String f(Integer x){return "BI";}}
public static void main(String[] args){
A a=new B();Object x="x";System.out.print(a.f(x)+":"+a.f("x")+":"+((B)a).f(1));
}
}
```

- A. `AO:AS:BI`
- B. `BS:BS:BI`
- C. `BO:BS:BI`
- D. `BO:BS:BO`

---

## OCP25-J04-006

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static String f(long n){return "L";}static String f(Integer n){return "I";}static String f(int... n){return "V";}
public static void main(String[] args){
System.out.print(f(1)+":"+f(Integer.valueOf(1))+":"+f(new int[]{1}));
}
}
```

- A. `I:I:V`
- B. `V:I:V`
- C. `L:L:V`
- D. `L:I:V`

---

## OCP25-J04-007

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{int n=1;A f(){return this;}}static class B extends A{int n=2;B f(){return this;}}
public static void main(String[] args){
A a=new B();System.out.print(a.f().n+":"+((B)a).f().n+":"+(a.f()==a));
}
}
```

- A. `1:2:true`
- B. `2:2:true`
- C. `1:1:true`
- D. `1:2:false`

---

## OCP25-J04-008

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}
    static class B extends A{}
    public static void main(String[] args) {
        A a=new A();B b=(B)a;System.out.print("B");
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException before any output`
- C. `B`
- D. `NullPointerException`

---

## OCP25-J04-009

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static String f(Object o){return "O";}static String f(CharSequence c){return "C";}static String f(String s){return "S";}
public static void main(String[] args){
Object o=null;System.out.print(f(o)+":"+f(null)+":"+f((CharSequence)null));
}
}
```

- A. `S:S:S`
- B. `O:S:C`
- C. `O:C:C`
- D. `O:S:O`

---

## OCP25-J04-010

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{}static class B extends A{}static class C extends A{}
public static void main(String[] args){
A[] a=new B[2];a[0]=new B();try{a[1]=new C();}catch(ArrayStoreException e){System.out.print("X:");}System.out.print((a[0] instanceof B)+":"+(a[1]==null));
}
}
```

- A. `true:false`
- B. `X:true:false`
- C. `X:true:true`
- D. `ClassCastException`

---

## OCP25-J04-011

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}
    static class B extends A{}
    static class C extends A{}
    public static void main(String[] args) {
        B b=new B();C c=(C)b;
    }
}
```

- A. `Compilation fails`
- B. `The cast succeeds because B and C share superclass A`
- C. `ClassCastException`
- D. `NullPointerException`

---

## OCP25-J04-012

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{}
    static class B extends A{}
    static class C extends A{}
    public static void main(String[] args) {
        B b=new B();C c=(C)(A)b;
    }
}
```

- A. `ClassCastException before any output`
- B. `No output`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J04-013

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{private String f(){return "A";}String g(){return f();}}static class B extends A{String f(){return "B";}}
public static void main(String[] args){
B b=new B();A a=b;System.out.print(a.g()+":"+b.f()+":"+b.g());
}
}
```

- A. `B:B:B`
- B. `A:A:A`
- C. `A:B:B`
- D. `A:B:A`

---

## OCP25-J04-014

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{}
    static class B extends A{}
    public static void main(String[] args) {
        A[] a=new B[1];a[0]=new A();System.out.print("D");
    }
}
```

- A. `The assignment compiles.`
- B. `The runtime array type is B[].`
- C. `The program prints D.`
- D. `ArrayStoreException is thrown.`
- E. `The declared A[] changes the runtime array class.`

---

## OCP25-J04-015

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{static String s(){return "A";}String f(){return "a";}}static class B extends A{static String s(){return "B";}String f(){return "b";}}
public static void main(String[] args){
A a=new B();System.out.print(a.s()+a.f()+":"+((B)a).s()+((B)a).f());
}
}
```

- A. `Ab:Bb`
- B. `Bb:Bb`
- C. `Aa:Bb`
- D. `Ab:Ba`

---

## OCP25-J04-016

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=1;int f(){return x;}}
    static class B extends A{int x=2;}
    public static void main(String[] args) {
        A a=new B();System.out.print(a.f()+":"+((B)a).x);
    }
}
```

- A. `2:2`
- B. `1:1`
- C. `Compilation fails`
- D. `1:2`

---

## OCP25-J04-017

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;}int g(){return f();}}
    static class B extends A{int f(){return 2;}}
    public static void main(String[] args) {
        System.out.print(new B().g());
    }
}
```

- A. `2`
- B. `1`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J04-018

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
interface A{default String f(){return "A";}}interface B extends A{default String f(){return "B";}}static class C implements B{public String f(){return B.super.f()+"C";}}
public static void main(String[] args){
A a=new C();System.out.print(a.f()+":"+((B)a).f());
}
}
```

- A. `AC:BC`
- B. `BC:BC`
- C. `B:B`
- D. `A:B`

---

## OCP25-J04-019

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;}}
    static class B extends A{int f(){return 2;}}
    public static void main(String[] args) {
        B b=new B();System.out.print(((A)b).f());
    }
}
```

- A. `ClassCastException`
- B. `Compilation fails`
- C. `2`
- D. `1`

---

## OCP25-J04-020

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
interface I{default String f(){return "I";}}static class A{public String f(){return "A";}}static class B extends A implements I{}
public static void main(String[] args){
I i=new B();A a=(A)i;System.out.print(i.f()+":"+a.f());
}
}
```

- A. `I:A`
- B. `I:I`
- C. `A:A`
- D. `Compilation fails`

---

## OCP25-J04-021

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(long x){System.out.print("L");}
    static void f(Integer x){System.out.print("I");}
    static void f(int... x){System.out.print("V");}
    public static void main(String[] args) {
        f(1);
    }
}
```

- A. `I`
- B. `V`
- C. `Compilation fails`
- D. `L`

---

## OCP25-J04-022

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(Integer x){System.out.print("I");}
    static void f(Object x){System.out.print("O");}
    static void f(int x){System.out.print("P");}
    public static void main(String[] args) {
        Integer n=1;f(n);
    }
}
```

- A. `I`
- B. `O`
- C. `P`
- D. `Compilation fails`

---

## OCP25-J04-023

Which two statements are correct about the code? (Choose two.)

```java
class Test {
    static void f(Object x){System.out.print("O");}
    static void f(int x){System.out.print("P");}
    public static void main(String[] args) {
        Integer n=1;f(n);
    }
}
```

- A. `The output is O.`
- B. `The output is P.`
- C. `Reference widening is applicable in strict invocation.`
- D. `Unboxing must be preferred.`
- E. `Selection depends on the numeric value.`

---

## OCP25-J04-024

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(Integer x){System.out.print("I");}
    static void f(long... x){System.out.print("V");}
    public static void main(String[] args) {
        f(1);
    }
}
```

- A. `No output`
- B. `I`
- C. `V`
- D. `Compilation fails`

---

## OCP25-J04-025

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(int x){System.out.print("I");}
    static void f(int... x){System.out.print("V");}
    public static void main(String[] args) {
        f();f(1);f(new int[]{1});
    }
}
```

- A. `III`
- B. `Compilation fails`
- C. `VIV`
- D. `VVV`

---

## OCP25-J04-026

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static <T> String f(T t){return "G";}static String f(Number n){return "N";}static String f(Integer n){return "I";}
public static void main(String[] args){
Number n=1;Object o=n;System.out.print(f(n)+":"+f(o)+":"+f(1));
}
}
```

- A. `I:I:I`
- B. `N:N:I`
- C. `G:G:G`
- D. `N:G:I`

---

## OCP25-J04-027

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(String s){}
    static void f(Integer n){}
    public static void main(String[] args) {
        f(null);
    }
}
```

- A. `Compilation fails`
- B. `The compiler chooses the first declared overload`
- C. `NullPointerException`
- D. `IllegalArgumentException`

---

## OCP25-J04-028

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static String f(Object o){return "O";}static String f(String... s){return s==null?"N":"V"+s.length;}
public static void main(String[] args){
System.out.print(f((String[])null)+":"+f((Object)null)+":"+f("x"));
}
}
```

- A. `N:O:O`
- B. `V1:O:V1`
- C. `N:O:V1`
- D. `N:N:O`

---

## OCP25-J04-029

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(short n){System.out.print("S");}
    public static void main(String[] args) {
        f(1);
    }
}
```

- A. `ArithmeticException`
- B. `Compilation fails`
- C. `S`
- D. `The literal is narrowed automatically because its value fits in short`

---

## OCP25-J04-030

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static void f(int a,long b){}
    static void f(long a,int b){}
    public static void main(String[] args) {
        f(1,1);
    }
}
```

- A. `IllegalArgumentException`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `The compiler prefers the overload with an exact first argument`

---

## OCP25-J04-031

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f(Object o){System.out.print("AO");}}
    static class B extends A{void f(String s){System.out.print("BS");}}
    public static void main(String[] args) {
        A a=new B();a.f("x");
    }
}
```

- A. `BS`
- B. `Compilation fails`
- C. `No output`
- D. `AO`

---

## OCP25-J04-032

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{void f(Object o){System.out.print("AO");}}
    static class B extends A{void f(Object o){System.out.print("BO");}void f(String s){System.out.print("BS");}}
    public static void main(String[] args) {
        A a=new B();a.f("x");((B)a).f("x");
    }
}
```

- A. `The output is BOBS.`
- B. `The first signature is A.f(Object).`
- C. `The first call dispatches to B.f(Object).`
- D. `A downcast is required for dynamic dispatch to B.f(Object).`
- E. `The first call selects B.f(String).`

---

## OCP25-J04-033

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{Number f(){return 1;}}
    static class B extends A{Integer f(){return 2;}}
    public static void main(String[] args) {
        A a=new B();System.out.print(a.f());
    }
}
```

- A. `2`
- B. `1`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J04-034

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;}}
    static class B extends A{long f(){return 2;}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `2`
- B. `Compilation fails`
- C. `The override is valid because int can widen to long`
- D. `1`

---

## OCP25-J04-035

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{public void f(){}}
    static class B extends A{protected void f(){}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `IllegalAccessError`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `The override is legal because protected permits subclass access`

---

## OCP25-J04-036

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{Number f()throws java.io.IOException{return 1;}}static class B extends A{Integer f(){return 2;}}
public static void main(String[] args){
B b=new B();A a=b;try{System.out.print(a.f().intValue()+":"+b.f());}catch(java.io.IOException e){System.out.print("X");}
}
}
```

- A. `1:2`
- B. `2:2`
- C. `2:X`
- D. `Compilation fails`

---

## OCP25-J04-037

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{final void f(){}}
    static class B extends A{void f(){}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `A final method can be overridden if the overriding method is never called`
- B. `IllegalAccessError`
- C. `StackOverflowError`
- D. `Compilation fails`

---

## OCP25-J04-038

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f() throws java.io.IOException{}}
    static class B extends A{void f() throws Exception{}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `Compilation fails`
- B. `The wider throws clause is allowed because the body never throws`
- C. `Exception`
- D. `IOException`

---

## OCP25-J04-039

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f() throws java.io.IOException{}}
    static class B extends A{void f(){System.out.print("B");}}
    public static void main(String[] args) {
        new B().f();
    }
}
```

- A. `IOException`
- B. `B`
- C. `A`
- D. `Compilation fails`

---

## OCP25-J04-040

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static void f(){}}
    static class B extends A{void f(){}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `IllegalAccessError`
- B. `Compilation fails`
- C. `The two methods are legal overloads because one is static`
- D. `NullPointerException`

---

## OCP25-J04-041

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    abstract static class A{}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `InstantiationException`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `No output`

---

## OCP25-J04-042

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    abstract static class A{A(){System.out.print("A");}}
    static class B extends A{B(){System.out.print("B");}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `B`
- B. `BA`
- C. `Compilation fails`
- D. `AB`

---

## OCP25-J04-043

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    abstract static class A{abstract void f();}
    static class B extends A{}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `Compilation fails`
- B. `The class can be instantiated because f is never called`
- C. `AbstractMethodError`
- D. `NullPointerException`

---

## OCP25-J04-044

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    abstract static class A{abstract int f();}abstract static class B extends A{}
    static class C extends B{int f(){return 4;}}
    public static void main(String[] args) {
        System.out.print(new C().f());
    }
}
```

- A. `4`
- B. `0`
- C. `Compilation fails`
- D. `AbstractMethodError`

---

## OCP25-J04-045

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    abstract static class A{abstract final void f();}
    public static void main(String[] args) {
        System.out.print("D");
    }
}
```

- A. `AbstractMethodError`
- B. `Compilation fails`
- C. `D`
- D. `No output`

---

## OCP25-J04-046

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    abstract static class A{private abstract void f();}
    public static void main(String[] args) {
        System.out.print("D");
    }
}
```

- A. `No output`
- B. `IllegalAccessError`
- C. `Compilation fails`
- D. `D`

---

## OCP25-J04-047

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{int N=3;}
    public static void main(String[] args) {
        System.out.print(I.N);
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `3`

---

## OCP25-J04-048

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{int N=3;}
    public static void main(String[] args) {
        I.N++;
    }
}
```

- A. `No output`
- B. `4`
- C. `IllegalAccessError`
- D. `Compilation fails`

---

## OCP25-J04-049

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{int N;}
    public static void main(String[] args) {
        System.out.print(I.N);
    }
}
```

- A. `Compilation fails`
- B. `The field is implicitly initialized to 0 as an ordinary instance field`
- C. `No output`
- D. `NullPointerException`

---

## OCP25-J04-050

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{void f();}
    static class A implements I{void f(){}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `AbstractMethodError`
- B. `Compilation fails`
- C. `Package access is sufficient because the class and interface share a package`
- D. `IllegalAccessError`

---

## OCP25-J04-051

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{default void f(){System.out.print("I");}}
    static class A implements I{}
    public static void main(String[] args) {
        new A().f();
    }
}
```

- A. `Compilation fails`
- B. `AbstractMethodError`
- C. `I`
- D. `No output`

---

## OCP25-J04-052

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{default void f(){System.out.print("I");}}
    static class P{public void f(){System.out.print("P");}}
    static class A extends P implements I{}
    public static void main(String[] args) {
        new A().f();
    }
}
```

- A. `Compilation fails`
- B. `No output`
- C. `P`
- D. `I`

---

## OCP25-J04-053

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{default void f(){System.out.print("I");}}
    interface J extends I{default void f(){System.out.print("J");}}
    static class A implements J{}
    public static void main(String[] args) {
        new A().f();
    }
}
```

- A. `I`
- B. `IJ`
- C. `Compilation fails`
- D. `J`

---

## OCP25-J04-054

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{default void f(){}}
    interface J{default void f(){}}
    static class A implements I,J{}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `Compilation fails`
- B. `The first interface listed in implements wins`
- C. `AbstractMethodError`
- D. `IllegalStateException`

---

## OCP25-J04-055

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    interface I{default void f(){System.out.print("I");}}
    interface J{default void f(){System.out.print("J");}}
    static class A implements I,J{public void f(){I.super.f();J.super.f();}}
    public static void main(String[] args) {
        new A().f();
    }
}
```

- A. `The code compiles.`
- B. `The output is IJ.`
- C. `A.f resolves the unrelated default conflict.`
- D. `Only one default may be invoked in an override.`
- E. `I.super.f() redispatches to A.f.`

---

## OCP25-J04-056

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{static void f(){System.out.print("I");}}
    static class A implements I{}
    public static void main(String[] args) {
        A.f();
    }
}
```

- A. `IllegalAccessError`
- B. `Compilation fails`
- C. `I`
- D. `The method is inherited but requires an instance receiver`

---

## OCP25-J04-057

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{private int h(){return 2;}default int f(){return h();}}
    static class A implements I{}
    public static void main(String[] args) {
        System.out.print(new A().f());
    }
}
```

- A. `Compilation fails`
- B. `IllegalAccessError`
- C. `2`
- D. `0`

---

## OCP25-J04-058

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{private void h(){}}
    static class A implements I{}
    public static void main(String[] args) {
        new A().h();
    }
}
```

- A. `No output`
- B. `IllegalAccessError`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J04-059

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{default String toString(){return "I";}}
    public static void main(String[] args) {
        System.out.print("D");
    }
}
```

- A. `Compilation fails`
- B. `D`
- C. `I`
- D. `No output`

---

## OCP25-J04-060

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{void f();}
    static class A implements I{public void f(){System.out.print("A");}}
    public static void main(String[] args) {
        I i=new A();i.f();
    }
}
```

- A. `A`
- B. `No output`
- C. `Compilation fails`
- D. `AbstractMethodError`

---

## OCP25-J04-061

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
sealed interface S permits A,B{}record A(int n)implements S{}non-sealed static class B implements S{}static class C extends B{}static int f(S s){return switch(s){case A(int n)->n;case B b->2;};}
public static void main(String[] args){
System.out.print(f(new A(5))+":"+f(new C()));
}
}
```

- A. `5:0`
- B. `Compilation fails`
- C. `5:2`
- D. `MatchException`

---

## OCP25-J04-062

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed static class A permits B{}
    static class B extends A{}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `IllegalAccessError`
- B. `InstantiationException`
- C. `Compilation fails`
- D. `The permits clause alone makes B a valid direct subclass`

---

## OCP25-J04-063

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed static class A permits B{}non-sealed static class B extends A{}
    static class C extends B{}
    public static void main(String[] args) {
        System.out.print(new C() instanceof A);
    }
}
```

- A. `false`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `true`

---

## OCP25-J04-064

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
sealed interface S permits R,T{}record R(int n)implements S{}record T()implements S{}static String f(S s){return switch(s){case R(int n) when n>0->"P";case R(int n)->"R"+n;case T t->"T";};}
public static void main(String[] args){
System.out.print(f(new R(2))+":"+f(new R(-1))+":"+f(new T()));
}
}
```

- A. `P:P:T`
- B. `R2:R-1:T`
- C. `Compilation fails`
- D. `P:R-1:T`

---

## OCP25-J04-065

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
sealed interface I permits A,B{default String f(){return "I";}}final static class A implements I{public String f(){return "A";}}non-sealed static class B implements I{}static class C extends B{public String f(){return "C";}}static String g(I i){return switch(i){case A a->a.f();case B b->b.f();};}
public static void main(String[] args){
System.out.print(g(new A())+":"+g(new B())+":"+g(new C()));
}
}
```

- A. `A:I:C`
- B. `A:I:I`
- C. `A:B:C`
- D. `Compilation fails`

---

## OCP25-J04-066

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed static class A permits B{}final static class B extends A{}
    static class C extends B{}
    public static void main(String[] args) {
        new C();
    }
}
```

- A. `ClassCastException`
- B. `Compilation fails`
- C. `A permitted final subclass can have indirect subclasses`
- D. `IllegalAccessError`

---

## OCP25-J04-067

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed interface I permits R{}
    record R(int x) implements I{}
    public static void main(String[] args) {
        System.out.print(new R(2).x());
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `2`
- D. `0`

---

## OCP25-J04-068

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed interface I permits E{}enum E implements I{A,B}
    public static void main(String[] args) {
        System.out.print(E.A instanceof I);
    }
}
```

- A. `Compilation fails`
- B. `ClassCastException`
- C. `true`
- D. `false`

---

## OCP25-J04-069

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed interface I permits J{}non-sealed interface J extends I{}
    static class A implements J{}
    public static void main(String[] args) {
        System.out.print(new A() instanceof I);
    }
}
```

- A. `false`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `true`

---

## OCP25-J04-070

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    sealed interface I permits A,B{}
    record A(int x)implements I{}
    record B(int x)implements I{}
    public static void main(String[] args) {
        I i=new B(3);System.out.print(switch(i){case A a->a.x();case B b->b.x()*2;});
    }
}
```

- A. `The output is 6.`
- B. `The switch is exhaustive.`
- C. `Removing the B case breaks exhaustiveness.`
- D. `A default is mandatory even with all permitted final types covered.`
- E. `The actual initializer alone establishes exhaustiveness.`

---

## OCP25-J04-071

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed interface I permits A,B{}
    record A(int x)implements I{}
    record B(int x)implements I{}
    public static void main(String[] args) {
        I i=new A(3);System.out.print(switch(i){case A a->a.x();});
    }
}
```

- A. `MatchException`
- B. `Compilation fails`
- C. `3`
- D. `0`

---

## OCP25-J04-072

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{private int x=3;}
    static class B extends A{}
    public static void main(String[] args) {
        System.out.print(((A)new B()).x);
    }
}
```

- A. `IllegalAccessError`
- B. `3`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J04-073

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{private int x=3;}
    static class B extends A{}
    public static void main(String[] args) {
        System.out.print(new B().x);
    }
}
```

- A. `0`
- B. `IllegalAccessError`
- C. `Compilation fails`
- D. `3`

---

## OCP25-J04-074

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{protected int x=3;}
    static class B extends A{}
    public static void main(String[] args) {
        System.out.print(new B().x);
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `IllegalAccessError`
- D. `3`

---

## OCP25-J04-075

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed static class A{}final static class B extends A{}
    public static void main(String[] args) {
        System.out.print(new B() instanceof A);
    }
}
```

- A. `true`
- B. `false`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J04-076

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=1;A(){f();}void f(){System.out.print(x);}}
    static class B extends A{int x=2;void f(){System.out.print(x);}}
    public static void main(String[] args) {
        A a=new B();System.out.print(":"+a.x+":"+((B)a).x);
    }
}
```

- A. `0:1:2`
- B. `2:1:2`
- C. `1:1:2`
- D. `0:2:2`

---

## OCP25-J04-077

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){f();}void f(){}}
    static class B extends A{int x;B(){x=4;super();x++;}void f(){System.out.print(x);}}
    public static void main(String[] args) {
        B b=new B();System.out.print(":"+b.x);
    }
}
```

- A. `Compilation fails`
- B. `4:5`
- C. `0:5`
- D. `4:4`

---

## OCP25-J04-078

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f(Object o){System.out.print("A");}}
    static class B extends A{void f(Object o){System.out.print("B");}void f(Integer i){System.out.print("I");}}
    public static void main(String[] args) {
        A a=new B();a.f(1);((B)a).f(1);
    }
}
```

- A. `II`
- B. `BB`
- C. `BI`
- D. `AI`

---

## OCP25-J04-079

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static void f(){System.out.print("S");}void g(){System.out.print("G");}}
    static class B extends A{static void f(){System.out.print("B");}void g(){System.out.print("H");}}
    public static void main(String[] args) {
        A a=null;a.f();a.g();
    }
}
```

- A. `B followed by NullPointerException`
- B. `SG`
- C. `Compilation fails`
- D. `S followed by NullPointerException`

---

## OCP25-J04-080

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{default String f(){return "I";}}
    static class A implements I{public String f(){return "A";}}
    static class B extends A{public String f(){return "B"+super.f();}}
    public static void main(String[] args) {
        I i=new B();System.out.print(i.f());
    }
}
```

- A. `BI`
- B. `A`
- C. `Compilation fails`
- D. `BA`

---

## OCP25-J04-081

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    interface I{default int f(){return 1;}}abstract static class A implements I{public abstract int f();}
    static class B extends A{public int f(){return 3;}}
    public static void main(String[] args) {
        I i=new B();System.out.print(i.f());
    }
}
```

- A. `3`
- B. `1`
- C. `Compilation fails`
- D. `AbstractMethodError`

---

## OCP25-J04-082

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{void f()throws java.io.IOException{}}
    static class B extends A{void f(){}}
    public static void main(String[] args) {
        A a=new B();a.f();
    }
}
```

- A. `The source fails compilation.`
- B. `B.f declares no IOException.`
- C. `The declared A type controls checked-exception analysis.`
- D. `The compiler ignores A.f's throws clause because B is allocated.`
- E. `The source reaches normal execution of B.f.`

---

## OCP25-J04-083

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{Number f(){return 1;}}
    static class B extends A{Integer f(){return 2;}}
    public static void main(String[] args) {
        A a=new B();Integer n=a.f();System.out.print(n);
    }
}
```

- A. `1`
- B. `The compiler inserts a cast to Integer because B.f returns Integer`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J04-084

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f(Object o){System.out.print("O");}void f(String s){System.out.print("S");}}
    static class B extends A{void f(Object o){System.out.print("B");}}
    public static void main(String[] args) {
        A a=new B();a.f(null);a.f((Object)null);
    }
}
```

- A. `BB`
- B. `OB`
- C. `SB`
- D. `SS`

---

## OCP25-J04-085

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static int f(){return 1;}int g(){return 2;}}
    static class B extends A{static int f(){return 3;}int g(){return 4;}}
    public static void main(String[] args) {
        A a=new B();System.out.print(a.f()+":"+a.g());
    }
}
```

- A. `3:4`
- B. `1:2`
- C. `3:2`
- D. `1:4`

---

## OCP25-J04-086

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed interface I permits A,B{}
    record A(String s)implements I{}
    record B(int n)implements I{}
    public static void main(String[] args) {
        I i=new A(null);System.out.print(switch(i){case A(String s) when s==null->1;case A(var s)->2;case B(var n)->3;});
    }
}
```

- A. `1`
- B. `2`
- C. `3`
- D. `NullPointerException`

---

## OCP25-J04-087

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    sealed interface I permits A,B{}
    record A(int n)implements I{}
    record B(int n)implements I{}
    public static void main(String[] args) {
        I i=null;System.out.print(switch(i){case A a->1;case B b->2;});
    }
}
```

- A. `Compilation fails`
- B. `NullPointerException before any output`
- C. `1`
- D. `2`

---

## OCP25-J04-088

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{private void f(){System.out.print("A");}void g(){f();}}
    static class B extends A{public void f(){System.out.print("B");}}
    public static void main(String[] args) {
        B b=new B();b.g();b.f();
    }
}
```

- A. `Compilation fails`
- B. `AB`
- C. `BB`
- D. `AA`

---

## OCP25-J04-089

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f(int... n){System.out.print("A");}}
    static class B extends A{void f(int[] n){System.out.print("B");}}
    public static void main(String[] args) {
        A a=new B();a.f(1,2);
    }
}
```

- A. `Compilation fails`
- B. `No output`
- C. `B`
- D. `A`

---

## OCP25-J04-090

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{void f(int... n){}}
    static class B extends A{void f(int[] n){}}
    public static void main(String[] args) {
        B b=new B();b.f(1,2);
    }
}
```

- A. `The source fails compilation.`
- B. `Changing the declared B type to A makes the call legal.`
- C. `B.f is fixed arity with an int[] parameter.`
- D. `int[] cannot override int....`
- E. `Variable-arity invocation behavior is always inherited.`
