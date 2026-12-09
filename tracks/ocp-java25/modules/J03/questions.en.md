# J03 — 90 original English questions

Java SE 25, no preview; complete classes. 82 single-answer and 8 multi-select questions; follow the selection instruction. Output is stdout. Answer key is separate.

## OCP25-J03-001

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x; boolean b; String s;}
    public static void main(String[] args) {
        A a=new A();System.out.print(a.x+":"+a.b+":"+a.s);
    }
}
```

- A. `Compilation fails`
- B. `0:false:null`
- C. `0:true:null`
- D. `0:false:`

---

## OCP25-J03-002

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{static int n=mark("A");} static class B extends A{static int x=mark("B");} static int mark(String s){System.out.print(s);return 7;}
public static void main(String[] args){
System.out.print(B.n);System.out.print(B.x);
}
}
```

- A. `AB77`
- B. `A7B7`
- C. `A77`
- D. `B7A7`

---

## OCP25-J03-003

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{A(){show();}void show(){}} static class B extends A{int n=8;{n++;}void show(){System.out.print(n+":");} B(){show();}}
public static void main(String[] args){
new B();
}
}
```

- A. `8:9:`
- B. `9:9:`
- C. `0:9:`
- D. `0:8:`

---

## OCP25-J03-004

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{int n=2;{n*=3;} A(){this(5);n++;}A(int n){this.n+=n;}}
public static void main(String[] args){
System.out.print(new A().n+":"+new A(1).n);
}
}
```

- A. `11:7`
- B. `18:7`
- C. `12:1`
- D. `12:7`

---

## OCP25-J03-005

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
int n; Test(int n){this.n=n;} class Inner{int n=2;int get(){return n+Test.this.n;}}
public static void main(String[] args){
var a=new Test(3);var b=new Test(7);var i=a.new Inner();var j=b.new Inner();a.n=5;System.out.print(i.get()+":"+j.get());
}
}
```

- A. `7:9`
- B. `5:9`
- C. `9:9`
- D. `7:7`

---

## OCP25-J03-006

Which two statements are correct about the code? (Choose two.)

```java
class Test {
    static class A{static int f(){return 7;}}
    public static void main(String[] args) {
        A a=null;System.out.print(a.f());
    }
}
```

- A. `The output is 7.`
- B. `The call throws NullPointerException.`
- C. `Static lookup uses declared type A.`
- D. `A non-null receiver is required.`
- E. `A variable cannot qualify a static call.`

---

## OCP25-J03-007

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static int x=7;}
    public static void main(String[] args) {
        A a=null;System.out.print(a.x);
    }
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `7`
- D. `0`

---

## OCP25-J03-008

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {

public static void main(String[] args){
var b=new StringBuilder("A");class L{String read(){return b.toString();}}var l=new L();b.append("B");System.out.print(l.read()+":"+b.length());
}
}
```

- A. `A:2`
- B. `AB:2`
- C. `Compilation fails`
- D. `AB:1`

---

## OCP25-J03-009

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int f(){return 1;} long f(){return 2L;}}
    public static void main(String[] args) {
        System.out.print(new A().f());
    }
}
```

- A. `1`
- B. `2`
- C. `The return type is used to choose the overload at runtime`
- D. `Compilation fails`

---

## OCP25-J03-010

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void f(int... x){} void f(int[] x){}}
    public static void main(String[] args) {
        new A().f(1);
    }
}
```

- A. `Compilation fails`
- B. `The two overloads differ because varargs is not an array type`
- C. `ArrayIndexOutOfBoundsException`
- D. `NullPointerException`

---

## OCP25-J03-011

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
interface F{int get();}int n=4; F make(int n){return new F(){int x=2;public int get(){return x+n+Test.this.n;}};}
public static void main(String[] args){
var t=new Test();var f=t.make(3);t.n=7;System.out.print(f.get());
}
}
```

- A. `9`
- B. `7`
- C. `12`
- D. `Compilation fails`

---

## OCP25-J03-012

Which two statements are correct about the code? (Choose two.)

```java
class Test {
    static class A{void f(StringBuilder b){b.append("B");b=new StringBuilder("C");}}
    public static void main(String[] args) {
        var b=new StringBuilder("A");new A().f(b);System.out.print(b);
    }
}
```

- A. `The output is AB.`
- B. `Reassigning b replaces the caller reference.`
- C. `Java passes the reference value by value.`
- D. `append changes only a private object copy.`
- E. `The output is C.`

---

## OCP25-J03-013

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
record R(StringBuilder b){R{b.append("B");}}
public static void main(String[] args){
final var b=new StringBuilder("A");var r=new R(b);b.append("C");System.out.print(r.b()+":"+(r.b()==b));
}
}
```

- A. `AB:false`
- B. `ABC:false`
- C. `Compilation fails`
- D. `ABC:true`

---

## OCP25-J03-014

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{final int n; A(boolean b){if(b)n=1;}}
    public static void main(String[] args) {
        new A(true);
    }
}
```

- A. `The constructor is valid because the only call passes true`
- B. `1`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J03-015

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{static{System.out.print("I");}static final int C=3;static final Integer B=4;}
public static void main(String[] args){
System.out.print(A.C);System.out.print(A.B);
}
}
```

- A. `3I4`
- B. `I34`
- C. `34`
- D. `3I0`

---

## OCP25-J03-016

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static{System.out.print("S");}{System.out.print("I");}A(){System.out.print("C");}}
    public static void main(String[] args) {
        new A();new A();
    }
}
```

- A. `SICIC`
- B. `SICSIC`
- C. `ISCC`
- D. `ICIC`

---

## OCP25-J03-017

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static int a=mark("A");static{mark("B");}
    static int c=mark("C");static int mark(String s){System.out.print(s);return 1;}}
    public static void main(String[] args) {
        System.out.print(A.c);
    }
}
```

- A. `Compilation fails`
- B. `ABC1`
- C. `ACB1`
- D. `C1`

---

## OCP25-J03-018

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int a=mark("A");{mark("B");}int c=mark("C");int mark(String s){System.out.print(s);return 1;}A(){mark("D");}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `ACBD`
- B. `ABC`
- C. `ABCD`
- D. `DABC`

---

## OCP25-J03-019

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static{System.out.print("A");}A(){System.out.print("a");}}
    static class B extends A{static{System.out.print("B");}B(){System.out.print("b");}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `AaBb`
- B. `BAba`
- C. `ABba`
- D. `ABab`

---

## OCP25-J03-020

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static{System.out.print("A");}
    static int x=5;}
    static class B extends A{static{System.out.print("B");}}
    public static void main(String[] args) {
        System.out.print(B.x);
    }
}
```

- A. `AB5`
- B. `B5`
- C. `5`
- D. `A5`

---

## OCP25-J03-021

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{static{System.out.print("A");}
    static final int N=4;}
    public static void main(String[] args) {
        System.out.print(A.N);
    }
}
```

- A. `The output is 4.`
- B. `A's static initializer runs before print.`
- C. `N is a constant variable.`
- D. `Changing N to static final Integer can trigger class initialization.`
- E. `Mentioning any field always initializes its class.`

---

## OCP25-J03-022

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static{System.out.print("A");}
    static final Integer N=4;}
    public static void main(String[] args) {
        System.out.print(A.N);
    }
}
```

- A. `Compilation fails`
- B. `A4`
- C. `4`
- D. `A0`

---

## OCP25-J03-023

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{static{System.out.print("S");} {System.out.print("I");} A(){System.out.print("C");}}
public static void main(String[] args){
var a=new A[2];System.out.print(a.length);a[0]=new A();a[1]=new A();
}
}
```

- A. `S2ICIC`
- B. `2SICIC`
- C. `2SICSIC`
- D. `2CC`

---

## OCP25-J03-024

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static{System.out.print("A");}}
    public static void main(String[] args) {
        System.out.print(A.class.getSimpleName());
    }
}
```

- A. `Compilation fails`
- B. `ExceptionInInitializerError`
- C. `A`
- D. `AA`

---

## OCP25-J03-025

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=y;int y=5;}
    public static void main(String[] args) {
        System.out.print(new A().x);
    }
}
```

- A. `0`
- B. `5`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J03-026

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=this.y;int y=5;}
    public static void main(String[] args) {
        A a=new A();System.out.print(a.x+":"+a.y);
    }
}
```

- A. `0:5`
- B. `5:5`
- C. `Compilation fails`
- D. `0:0`

---

## OCP25-J03-027

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{static int x=A.y;static int y=5;}
    public static void main(String[] args) {
        System.out.print(A.x+":"+A.y);
    }
}
```

- A. `0:0`
- B. `0:5`
- C. `5:5`
- D. `Compilation fails`

---

## OCP25-J03-028

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x=3;A(){f();}void f(){System.out.print(x);}}
    static class B extends A{int y=7;void f(){System.out.print(y);}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `Compilation fails`
- B. `0`
- C. `3`
- D. `7`

---

## OCP25-J03-029

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static int mark(String s){System.out.print(s);return 1;}static class A{static int a=mark("S");int x=mark("A");A(){System.out.print("a");}}static class B extends A{static int b=mark("T");int y=mark("B");B(){System.out.print("b");}}
public static void main(String[] args){
new B();new B();
}
}
```

- A. `TSAaBbAaBb`
- B. `STABabABab`
- C. `STAaBbAaBb`
- D. `STAaBbSTAaBb`

---

## OCP25-J03-030

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{static int n=0;{n++;}A(){this(1);n++;}A(int x){n+=x;}}
    public static void main(String[] args) {
        new A();System.out.print(A.n);
    }
}
```

- A. `The output is 3.`
- B. `The instance initializer runs twice.`
- C. `this(1) delegates to the int constructor.`
- D. `The no-argument epilogue runs first.`
- E. `The instance initializer runs once for the object.`

---

## OCP25-J03-031

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int x){}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `Compilation fails`
- B. `A default no-argument constructor is still generated`
- C. `0`
- D. `IllegalArgumentException`

---

## OCP25-J03-032

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{void A(){System.out.print("M");}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `No output; normal completion`
- B. `M`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J03-033

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
static class A{A(int n){System.out.print(n);}} static class B extends A{B(int n){int k=n*2;System.out.print("P");super(k);System.out.print("E");}}
public static void main(String[] args){
new B(3);
}
}
```

- A. `6PE`
- B. `P3E`
- C. `Compilation fails`
- D. `P6E`

---

## OCP25-J03-034

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int x){}}
    static class B extends A{B(){}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `0`
- B. `IllegalArgumentException`
- C. `Compilation fails`
- D. `The implicit superclass constructor call is omitted`

---

## OCP25-J03-035

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
record R(int a,int b){R{if(a>b){int t=a;a=b;b=t;}b+=a;}}
public static void main(String[] args){
var r=new R(5,2);System.out.print(r.a()+":"+r.b()+":"+r.equals(new R(2,5)));
}
}
```

- A. `2:7:true`
- B. `5:7:false`
- C. `2:5:true`
- D. `Compilation fails`

---

## OCP25-J03-036

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
record R(int n){R{n=Math.abs(n);}R(){this(-4);}}
public static void main(String[] args){
var a=new R();var b=new R(-4);System.out.print(a.n()+":"+a.equals(b)+":"+(a==b));
}
}
```

- A. `-4:true:false`
- B. `4:true:false`
- C. `4:false:false`
- D. `4:true:true`

---

## OCP25-J03-037

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){this(1);}A(int x){this();}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `Compilation fails`
- B. `StackOverflowError`
- C. `The cycle is allowed because the constructors are overloaded`
- D. `1`

---

## OCP25-J03-038

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){this(1);super();}A(int n){}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `IllegalStateException`
- B. `Compilation fails`
- C. `Java 25 permits both this() and super() in one constructor body`
- D. `1`

---

## OCP25-J03-039

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
int n=5;record R(Test t,int k){int sum(){return t.n+k;}}
public static void main(String[] args){
var t=new Test();var r=new R(t,2);t.n=8;System.out.print(r.sum()+":"+r.k());
}
}
```

- A. `7:2`
- B. `10:8`
- C. `10:2`
- D. `Compilation fails`

---

## OCP25-J03-040

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int n){System.out.print("I");}A(long n){System.out.print("L");}}
    public static void main(String[] args) {
        new A((short)1);
    }
}
```

- A. `Compilation fails`
- B. `No output`
- C. `I`
- D. `L`

---

## OCP25-J03-041

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(long n){System.out.print("L");}A(Integer n){System.out.print("I");}}
    public static void main(String[] args) {
        new A(1);
    }
}
```

- A. `I`
- B. `Compilation fails`
- C. `No output`
- D. `L`

---

## OCP25-J03-042

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(String s){}A(Integer n){}}
    public static void main(String[] args) {
        new A(null);
    }
}
```

- A. `Compilation fails`
- B. `No output`
- C. `NullPointerException`
- D. `IllegalArgumentException`

---

## OCP25-J03-043

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(Object s){System.out.print("O");}A(String s){System.out.print("S");}}
    public static void main(String[] args) {
        new A(null);
    }
}
```

- A. `Compilation fails`
- B. `S`
- C. `O`
- D. `NullPointerException`

---

## OCP25-J03-044

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
class Test {
enum E{A(2){int f(){return n*3;}},B(4);final int n;E(int n){this.n=n;}int f(){return n+1;}}
public static void main(String[] args){
System.out.print(E.A.f()+":"+E.B.f()+":"+(E.A.getDeclaringClass()==E.B.getDeclaringClass()));
}
}
```

- A. `3:5:true`
- B. `6:5:false`
- C. `Compilation fails`
- D. `6:5:true`

---

## OCP25-J03-045

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int... n){System.out.print(n.length);}}
    public static void main(String[] args) {
        new A((int[])null);
    }
}
```

- A. `1`
- B. `Compilation fails`
- C. `NullPointerException before any output`
- D. `0`

---

## OCP25-J03-046

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x;A(int x){x=x;}}
    public static void main(String[] args) {
        System.out.print(new A(5).x);
    }
}
```

- A. `5`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `0`

---

## OCP25-J03-047

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{final int x;A(int x){this.x=x;}A(){this(3);}}
    public static void main(String[] args) {
        System.out.print(new A().x);
    }
}
```

- A. `3`
- B. `0`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J03-048

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{final int x;A(int x){this.x=x;}A(){this(3);x=4;}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `The source fails compilation.`
- B. `The int constructor assigns x.`
- C. `Different constructors may each assign the final field on the same path.`
- D. `The path attempts two assignments to x.`
- E. `The source reaches a runtime IllegalStateException.`

---

## OCP25-J03-049

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){return;}}
    public static void main(String[] args) {
        new A();System.out.print("D");
    }
}
```

- A. `IllegalStateException`
- B. `D`
- C. `Compilation fails`
- D. `No output`

---

## OCP25-J03-050

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){return 1;}}
    public static void main(String[] args) {
        new A();
    }
}
```

- A. `No output`
- B. `IllegalStateException`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J03-051

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x,String s){}
    public static void main(String[] args) {
        var r=new R(2,"A");System.out.print(r.x()+":"+r.s());
    }
}
```

- A. `2:null`
- B. `Compilation fails`
- C. `0:A`
- D. `2:A`

---

## OCP25-J03-052

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){}
    public static void main(String[] args) {
        System.out.print(new R(2).equals(new R(2)));
    }
}
```

- A. `false`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `true`

---

## OCP25-J03-053

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int[] x){}
    public static void main(String[] args) {
        System.out.print(new R(new int[]{1}).equals(new R(new int[]{1})));
    }
}
```

- A. `false`
- B. `true`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J03-054

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(StringBuilder b){}
    public static void main(String[] args) {
        var r=new R(new StringBuilder("A"));r.b().append("B");System.out.print(r.b());
    }
}
```

- A. `IllegalStateException`
- B. `AB`
- C. `A`
- D. `Compilation fails`

---

## OCP25-J03-055

Which two statements are correct about the code? (Choose two.)

```java
class Test {
    record R(int x){R{x=Math.abs(x);}}
    public static void main(String[] args) {
        System.out.print(new R(-3).x());
    }
}
```

- A. `The output is 3.`
- B. `The implicit parameter x is normalized before field assignment.`
- C. `A compact constructor must explicitly write this.x.`
- D. `The component field is mutable after construction.`
- E. `The output is -3.`

---

## OCP25-J03-056

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){R{this.x=x;}}
    public static void main(String[] args) {
        new R(2);
    }
}
```

- A. `The explicit assignment replaces the implicit component assignment`
- B. `IllegalStateException`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J03-057

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){R(int x){this.x=x+1;}}
    public static void main(String[] args) {
        System.out.print(new R(2).x());
    }
}
```

- A. `2`
- B. `0`
- C. `Compilation fails`
- D. `3`

---

## OCP25-J03-058

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){R(){this(3);}}
    public static void main(String[] args) {
        System.out.print(new R().x());
    }
}
```

- A. `3`
- B. `0`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J03-059

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){R(){}}
    public static void main(String[] args) {
        new R();
    }
}
```

- A. `IllegalStateException`
- B. `Compilation fails`
- C. `0`
- D. `The canonical constructor is called implicitly with x=0`

---

## OCP25-J03-060

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){int y=1;}
    public static void main(String[] args) {
        new R(2);
    }
}
```

- A. `Additional instance fields are permitted if initialized inline`
- B. `Compilation fails`
- C. `1`
- D. `2`

---

## OCP25-J03-061

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){static int y=1;}
    public static void main(String[] args) {
        System.out.print(R.y+new R(2).x());
    }
}
```

- A. `2`
- B. `Compilation fails`
- C. `3`
- D. `1`

---

## OCP25-J03-062

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){public int x(){return x*2;}}
    public static void main(String[] args) {
        System.out.print(new R(3).x());
    }
}
```

- A. `3`
- B. `Compilation fails`
- C. `StackOverflowError`
- D. `6`

---

## OCP25-J03-063

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){int x(){return x;}}
    public static void main(String[] args) {
        new R(1);
    }
}
```

- A. `Compilation fails`
- B. `No output`
- C. `1`
- D. `IllegalAccessError`

---

## OCP25-J03-064

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){}
    public static void main(String[] args) {
        System.out.print(new R(1) instanceof java.lang.Record);
    }
}
```

- A. `true`
- B. `false`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J03-065

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    enum E{A,B,C}
    public static void main(String[] args) {
        System.out.print(E.B.ordinal()+":"+E.values().length);
    }
}
```

- A. `Compilation fails`
- B. `1:3`
- C. `2:3`
- D. `1:2`

---

## OCP25-J03-066

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    enum E{A,B}
    public static void main(String[] args) {
        System.out.print(E.valueOf("a"));
    }
}
```

- A. `a`
- B. `NullPointerException`
- C. `IllegalArgumentException before any output`
- D. `A`

---

## OCP25-J03-067

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    enum E{A(1),B(2);final int n;E(int n){this.n=n;}}
    public static void main(String[] args) {
        System.out.print(E.B.n);
    }
}
```

- A. `1`
- B. `0`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J03-068

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    enum E{A;public E(){}}
    public static void main(String[] args) {
        System.out.print(E.A);
    }
}
```

- A. `A`
- B. `No output`
- C. `IllegalAccessError`
- D. `Compilation fails`

---

## OCP25-J03-069

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    enum E{A,B}
    public static void main(String[] args) {
        E[] v=E.values();v[0]=E.B;System.out.print(E.values()[0]);
    }
}
```

- A. `A`
- B. `B`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J03-070

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    enum E{A{int f(){return 2;}},B;int f(){return 1;}}
    public static void main(String[] args) {
        System.out.print(E.A.f()+":"+E.B.f());
    }
}
```

- A. `Compilation fails`
- B. `2:1`
- C. `1:1`
- D. `2:2`

---

## OCP25-J03-071

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int n){System.out.print(n);}}
    static class B extends A{B(int n){int k=n*2;super(k);}}
    public static void main(String[] args) {
        new B(3);
    }
}
```

- A. `Compilation fails`
- B. `0`
- C. `6`
- D. `3`

---

## OCP25-J03-072

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){System.out.print("A");}}
    static class B extends A{B(int n){if(n<0)throw new IllegalArgumentException();super();}}
    public static void main(String[] args) {
        new B(-1);
    }
}
```

- A. `A followed by IllegalArgumentException`
- B. `Compilation fails`
- C. `IllegalArgumentException before any output`
- D. `A`

---

## OCP25-J03-073

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){System.out.print("A");}}
    static class B extends A{B(){System.out.print("B");super();System.out.print("C");}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `ABC`
- B. `BCA`
- C. `Compilation fails`
- D. `BAC`

---

## OCP25-J03-074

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

- A. `AB`
- B. `BA`
- C. `B`
- D. `Compilation fails`

---

## OCP25-J03-075

Which two statements are correct about the code? (Choose two.)

```java
class Test {
    static class A{A(){f();}void f(){}}
    static class B extends A{int x;B(){x=7;super();}void f(){System.out.print(x);}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `The source compiles in standard Java 25.`
- B. `The superclass virtual call prints 7.`
- C. `The early assignment is legal in standard Java 21.`
- D. `A declaration initializer resets x to zero.`
- E. `Inherited instance fields are also eligible for early assignment.`

---

## OCP25-J03-076

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){f();}void f(){}}
    static class B extends A{final int x;B(int n){this.x=n;super();}void f(){System.out.print(x);}}
    public static void main(String[] args) {
        new B(9);
    }
}
```

- A. `IllegalStateException`
- B. `9`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J03-077

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{int x=1;B(){x=2;super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `1`
- B. `2`
- C. `Compilation fails`
- D. `The early write is legal because x is not final`

---

## OCP25-J03-078

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{int x;B(){System.out.print(x);super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `0`
- B. `The read is allowed because x has a default value`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J03-079

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{int x;B(){x=2;x++;super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `Compilation fails`
- B. `Both assignments are allowed because x was assigned first`
- C. `2`
- D. `3`

---

## OCP25-J03-080

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{int x;B(){x+=2;super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `Compilation fails`
- B. `2`
- C. `0`
- D. `Compound assignment is permitted because x belongs to B`

---

## OCP25-J03-081

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{int x;A(){}}
    static class B extends A{B(){x=2;super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `2`
- B. `Compilation fails`
- C. `An inherited field is eligible if it has no initializer`
- D. `0`

---

## OCP25-J03-082

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{B(){f();super();}void f(){}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `NullPointerException`
- B. `StackOverflowError`
- C. `Compilation fails`
- D. `The early method call is permitted because f has an empty body`

---

## OCP25-J03-083

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int n){System.out.print(n);}}
    static class B extends A{static int f(){return 4;}B(){super(f());}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `4`

---

## OCP25-J03-084

Which three statements are correct about the code? (Choose three.)

```java
class Test {
    static class A{A(int n){}}
    static class B extends A{int x;B(){x=3;super(x);}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `The source fails compilation.`
- B. `The super(x) argument is in early construction context.`
- C. `Earlier assignment makes reading x legal.`
- D. `Replacing super(x) with super(3) removes the forbidden read.`
- E. `A runtime exception occurs in A's constructor.`

---

## OCP25-J03-085

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{static int x=1;B(){x++;super();}}
    public static void main(String[] args) {
        new B();System.out.print(B.x);
    }
}
```

- A. `2`
- B. `1`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J03-086

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{B(){System.out.print(this);super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `No output`
- D. `null`

---

## OCP25-J03-087

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{B(){if(true)super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `IllegalStateException`
- B. `StackOverflowError`
- C. `Compilation fails`
- D. `A constant true condition permits a nested super() call`

---

## OCP25-J03-088

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(){}}
    static class B extends A{B(){return;super();}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `IllegalStateException`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `A bare return is legal anywhere in a constructor`

---

## OCP25-J03-089

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    record R(int x){R(String s){int n=Integer.parseInt(s);this(n);}}
    public static void main(String[] args) {
        System.out.print(new R("5").x());
    }
}
```

- A. `0`
- B. `Compilation fails`
- C. `NumberFormatException`
- D. `5`

---

## OCP25-J03-090

What is the result of compiling and executing the following complete class? (Select one.)

```java
class Test {
    static class A{A(int n){System.out.print(n);}}
    static class B extends A{B(){int n=3;super(n);System.out.print(n+1);}}
    public static void main(String[] args) {
        new B();
    }
}
```

- A. `34`
- B. `43`
- C. `3`
- D. `Compilation fails`
