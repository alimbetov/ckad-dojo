# J12 — 80 English questions

Fresh isolated JDK25 workspace. Standard mode, no preview. Commands are part of each question; for version comparisons evaluate both compilation commands independently. 72 single-answer and 8 multi-select; follow the individual instructions.

## OCP25-J12-001

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
int _=1;System.out.print("D");
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Only release 25 compiles.`
- B. `Both releases compile.`
- C. `Only release 21 compiles.`
- D. `Neither standard release compiles.`

---

## OCP25-J12-002

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
try{throw new RuntimeException();}catch(RuntimeException _){System.out.print("C");}
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Neither standard release compiles.`
- B. `Only release 25 compiles.`
- C. `Both releases compile.`
- D. `Only release 21 compiles.`

---

## OCP25-J12-003

Evaluate each release compilation independently (no preview), then launch the release 25 class only if it compiles. Which result is correct? (Select one.)

```java
import java.util.function.*;import java.util.stream.*;
class Test{public static void main(String[] args){BiFunction<Integer,Integer,Integer> f=(_,b)->b*2;System.out.print(Stream.of(1,2,3).map(n->f.apply(100,n)).reduce(0,Integer::sum));}}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 6`
- B. `Compilation fails on release 25`
- C. `Both releases compile and print 12`
- D. `Only release 25 compiles; Output: 12`

---

## OCP25-J12-004

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
record P(int x,int y){}
public static void main(String[] args) throws Exception {
Object o=new P(1,2);if(o instanceof P(int x,_))System.out.print(x);
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Both releases compile.`
- B. `Only release 21 compiles.`
- C. `Neither standard release compiles.`
- D. `Only release 25 compiles.`

---

## OCP25-J12-005

Which two statements are correct? (Choose two.) Compare standard --release 21 and 25 without preview.

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
int _=1;System.out.print(_);
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Neither standard release compiles.`
- B. `Java 25 allows reading _ as an ordinary local.`
- C. `Java 25 allows declaring an unnamed local but not referencing it.`
- D. `Java 21 without preview accepts the unnamed declaration.`
- E. `The code must print 1 on Java 25.`

---

## OCP25-J12-006

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
record P(int x,int y){}
public static void main(String[] args) throws Exception {
Object o=new P(1,2);if(o instanceof P(int a,int b))System.out.print(a+b);
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Both releases compile.`
- B. `Only release 21 compiles.`
- C. `Only release 25 compiles.`
- D. `Neither standard release compiles.`

---

## OCP25-J12-007

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
Object o="x";System.out.print(switch(o){case String s when s.length()==1->1;default->0;});
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Neither standard release compiles.`
- B. `Both releases compile.`
- C. `Only release 21 compiles.`
- D. `Only release 25 compiles.`

---

## OCP25-J12-008

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new ArrayList<>(List.of(1,2));a.addFirst(0);System.out.print(a);
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Only release 25 compiles.`
- B. `Neither standard release compiles.`
- C. `Both releases compile.`
- D. `Only release 21 compiles.`

---

## OCP25-J12-009

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofVirtual().unstarted(()->{});System.out.print(t.isVirtual());
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Only release 25 compiles.`
- B. `Neither standard release compiles.`
- C. `Both releases compile.`
- D. `Only release 21 compiles.`

---

## OCP25-J12-010

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Stream.of(2,3).gather(Gatherers.scan(()->1,(a,b)->a*b)).toList());
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Both releases compile.`
- B. `Only release 21 compiles.`
- C. `Neither standard release compiles.`
- D. `Only release 25 compiles.`

---

## OCP25-J12-011

Evaluate each release compilation independently (no preview), then launch the release 25 class only if it compiles. Which result is correct? (Select one.)

```java
import java.util.stream.*;
class Test{public static void main(String[] args){var w=Stream.of(1,2,3,4,5).gather(Gatherers.windowFixed(2)).toList();System.out.print(w+":"+w.stream().mapToInt(java.util.List::size).sum());}}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Only release 25 compiles; Output: [[1, 2], [3, 4], [5]]:5`
- B. `Output: [[1, 2], [3, 4]]:4`
- C. `Output: [[1, 2], [2, 3], [3, 4], [4, 5]]:8`
- D. `Both releases compile and produce the same output`

---

## OCP25-J12-012

Which two statements are correct? (Choose two.) Compare standard --release 21 and 25 without preview.

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static final ScopedValue<Integer> K=ScopedValue.newInstance();
public static void main(String[] args) throws Exception {
ScopedValue.where(K,3).run(()->System.out.print(K.get()*2));
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `The binding is shared globally forever.`
- B. `The output under Java 25 is 6.`
- C. `The code requires preview in Java 25.`
- D. `Only release 25 compiles.`
- E. `ScopedValue is final in standard Java 21.`

---

## OCP25-J12-013

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static class A{A(int x){System.out.print(x);}}static class B extends A{B(){int n=2;super(n+1);}}
public static void main(String[] args) throws Exception {
new B();
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Neither standard release compiles.`
- B. `Only release 25 compiles.`
- C. `Both releases compile.`
- D. `Only release 21 compiles.`

---

## OCP25-J12-014

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static class A{A(){}}static class B extends A{int n;B(){this.n=3;super();}}
public static void main(String[] args) throws Exception {
System.out.print(new B().n);
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Only release 21 compiles.`
- B. `Neither standard release compiles.`
- C. `Only release 25 compiles.`
- D. `Both releases compile.`

---

## OCP25-J12-015

Which two statements are correct? (Choose two.) Compare standard --release 21 and 25 without preview.

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static class A{A(){}}static class B extends A{int n=1;B(){n=2;super();}}
public static void main(String[] args) throws Exception {
new B();
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Neither standard release compiles.`
- B. `Any own field can be assigned before super in Java 25.`
- C. `A declaration initializer makes this early assignment illegal.`
- D. `Java 21 allows the constructor prologue.`
- E. `The code prints 2.`

---

## OCP25-J12-016

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
long x=2;System.out.print(switch(x){case 2L->1;default->0;});
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Neither standard release compiles.`
- B. `Both releases compile.`
- C. `Only release 21 compiles.`
- D. `Only release 25 compiles.`

---

## OCP25-J12-017

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
int x=3;if(x instanceof int n)System.out.print(n);
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Neither standard release compiles.`
- B. `Both releases compile.`
- C. `Only release 21 compiles.`
- D. `Only release 25 compiles.`

---

## OCP25-J12-018

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
String s="A";System.out.print(STR."Value: \{s}");
}
}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Only release 25 compiles.`
- B. `Neither standard release compiles.`
- C. `Both releases compile.`
- D. `Only release 21 compiles.`

---

## OCP25-J12-019

Evaluate each release compilation independently (no preview), then launch the release 25 class only if it compiles. Which result is correct? (Select one.)

```java
import module java.base;
class Test{public static void main(String[] args){var a=new ArrayList<>(List.of(1,2,3));var r=a.reversed();r.addFirst(4);System.out.print(a+":"+r.getLast());}}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: [4, 1, 2, 3]:3`
- B. `Only release 25 compiles; Output: [1, 2, 3, 4]:1`
- C. `Output: [1, 2, 3]:1`
- D. `Both releases compile and produce the same output`

---

## OCP25-J12-020

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
void main(){System.out.print("OK");}
```

```sh
javac --release 21 -encoding UTF-8 -d out21 Test.java
javac --release 25 -encoding UTF-8 -d out25 Test.java
```

- A. `Both releases compile.`
- B. `Only release 21 compiles.`
- C. `Neither standard release compiles.`
- D. `Only release 25 compiles.`

---

## OCP25-J12-021

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
void main(){System.out.print(List.of(1,2).size());}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: 0`
- C. `Compilation succeeds; launch fails`
- D. `Output: 2`

---

## OCP25-J12-022

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
int n=2;
int f(long x){return n+1;} int f(Integer x){return n+2;}
void main(){n++;System.out.print(f(1)+":"+f(Integer.valueOf(1))+":"+n);}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 5:5:3`
- B. `Output: 3:4:2`
- C. `Output: 4:5:3`
- D. `Compilation fails`

---

## OCP25-J12-023

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
List<Integer> values=List.of(1,2,3,4);
void main(){var m=values.stream().collect(Collectors.partitioningBy(n->n%2==0));System.out.print(m.get(true)+":"+m.get(false));}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: [1, 3]:[2, 4]`
- B. `Output: [2, 4]:[]`
- C. `Compilation fails`
- D. `Output: [2, 4]:[1, 3]`

---

## OCP25-J12-024

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
StringBuilder b=new StringBuilder("A");
String get(){return b.toString();}
void main(){Supplier<String> s=this::get;b.append("B");System.out.print(s.get()+":"+b.length());}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: AB:2`
- B. `Output: A:2`
- C. `Output: AB:1`
- D. `Compilation fails`

---

## OCP25-J12-025

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
private void main(){System.out.print("A");}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation succeeds; launch fails`
- B. `Output: null`
- C. `Compilation fails`
- D. `Output: A`

---

## OCP25-J12-026

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
class Test{static{System.out.print("S");}{System.out.print("I");}Test(){System.out.print("C");}void main(){System.out.print("M");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: SM`
- B. `Output: SICM`
- C. `Output: SIMC`
- D. `Launch fails`

---

## OCP25-J12-027

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {private void main(){System.out.print("A");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation succeeds; launch fails`
- B. `Compilation fails`
- C. `Output: A`
- D. `Output: null`

---

## OCP25-J12-028

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
class Test{void main(){System.out.print("N");}static void main(String[] args){System.out.print("A"+args.length);}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: N`
- B. `Output: A1`
- C. `Output: A0`
- D. `Compilation fails`

---

## OCP25-J12-029

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
class Base{void main(String[] args){System.out.print("B"+args.length);}}class Test extends Base{Test(){System.out.print("T");}void main(){System.out.print("N");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: TN`
- B. `Output: B0`
- C. `Launch fails`
- D. `Output: TB0`

---

## OCP25-J12-030

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

```java
class Test {void main(){System.out.print("N");} static void main(String... args){System.out.print("A");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `The output is A.`
- B. `A no-argument instance main always wins.`
- C. `A String[] candidate has priority over a no-argument candidate.`
- D. `Varargs is not eligible as a main signature.`
- E. `The code fails compilation.`

---

## OCP25-J12-031

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {Test(int x){} void main(){System.out.print("A");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: A`
- C. `Output: 0`
- D. `Compilation succeeds; launch fails`

---

## OCP25-J12-032

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
class Test{static class A{A(int x){System.out.print("A"+x);}}static class B extends A{B(int x){int n=Math.abs(x);System.out.print("P");super(n);System.out.print("B");}}static void main(){new B(-3);}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: PA3B`
- B. `Output: A3PB`
- C. `Output: PA-3B`
- D. `Compilation fails`

---

## OCP25-J12-033

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {private Test(){} void main(){System.out.print("I");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation succeeds; launch fails`
- B. `Compilation fails`
- C. `Output: I`
- D. `Output: 0`

---

## OCP25-J12-034

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
class Test{static class A{int x=mark("I");static int mark(String s){System.out.print(s);return 1;}A(){int n=3;System.out.print("P");this(n);System.out.print(x);}A(int n){x+=n;System.out.print("C");}}static void main(){new A();}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: IPC4`
- B. `Output: PIC4`
- C. `Output: PIC1`
- D. `Compilation fails`

---

## OCP25-J12-035

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
import module java.base;
class Test{static void main(){Map<Integer,List<String>> m=Stream.of("a","bb","c").collect(Collectors.groupingBy(String::length));System.out.print(m.get(1)+":"+m.get(2));}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: [a]:[bb]`
- B. `Output: [bb]:[a, c]`
- C. `Output: [a, c]:[bb]`
- D. `Compilation fails`

---

## OCP25-J12-036

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import module java.sql;
class Test {static void main(){System.out.print(Logger.class.getModule().getName());}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: java.sql`
- C. `Output: java.base`
- D. `Output: java.logging`

---

## OCP25-J12-037

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

```java
import module java.base; import module java.sql;
class Test {static void main(){Date d=null;}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Both imported modules make a public Date type available.`
- B. `The compiler automatically chooses java.util.Date.`
- C. `An ambiguous type name is resolved at runtime.`
- D. `Compilation fails.`
- E. `The compiler selects the most recently imported module.`

---

## OCP25-J12-038

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import module java.base; import module java.sql; import java.sql.Date;
class Test {static void main(){System.out.print(Date.class.getModule().getName());}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: java.sql`
- B. `Compilation fails`
- C. `Output: java.base`
- D. `Compilation succeeds; launch fails`

---

## OCP25-J12-039

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
import module java.base;import module java.sql;import java.util.Date;
class Test{static void main(){Date d=new Date(0);System.out.print(d.getClass().getModule().getName()+":"+d.getTime());}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: java.sql:0`
- B. `Compilation fails due to ambiguous Date`
- C. `Output: java.base:1`
- D. `Output: java.base:0`

---

## OCP25-J12-040

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
class Test{static final ScopedValue<String> V=ScopedValue.newInstance();static void main(){ScopedValue.where(V,"A").run(()->{System.out.print(V.get());ScopedValue.where(V,"B").run(()->System.out.print(V.get()));System.out.print(V.get());});System.out.print(":"+V.isBound());}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: ABA:false`
- B. `Output: ABB:true`
- C. `Output: ABA:true`
- D. `Compilation fails`

---

## OCP25-J12-041

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
int i=1;var a=List.of(i++,++i);System.out.print(a+":"+i);
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: [2, 3]:3`
- B. `Compilation fails`
- C. `Output: [1, 3]:3`
- D. `Output: [1, 2]:2`

---

## OCP25-J12-042

Compile and, only if compilation succeeds, launch with the shown commands on JDK 25 without preview. What happens? (Select one.)

```java
import module java.base;
class Test{sealed interface S permits A,B{}record A(int n)implements S{}record B(String s)implements S{}static int f(S s){return switch(s){case A(int n) when n>0->n;case A(int n)->0;case B(String t)->t.length();};}static void main(){System.out.print(Stream.<S>of(new A(3),new A(-2),new B("xy")).mapToInt(Test::f).sum());}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 3`
- B. `Output: 5`
- C. `Output: 7`
- D. `Compilation fails`

---

## OCP25-J12-043

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
Integer a=null;System.out.print(false&a>0);
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Throws NullPointerException`
- B. `Output: false`
- C. `Output: true`
- D. `Compilation fails`

---

## OCP25-J12-044

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
record R(StringBuilder b){}
public static void main(String[] args) throws Exception {
var b=new StringBuilder("A");var r=new R(b);b.append("B");System.out.print(r.b());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: AB`
- C. `Output: A`
- D. `Output: B`

---

## OCP25-J12-045

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
record R(int n){R{n=Math.abs(n);}}
public static void main(String[] args) throws Exception {
Object o=new R(-4);System.out.print(switch(o){case R(int n) when n>2->n;default->0;});
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: 4`
- C. `Output: -4`
- D. `Output: 0`

---

## OCP25-J12-046

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
record R(String s){}
public static void main(String[] args) throws Exception {
Object o=new R(null);System.out.print(switch(o){case R(String s) when s==null->1;case R(var s)->2;default->3;});
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 3`
- B. `Throws NullPointerException`
- C. `Output: 1`
- D. `Output: 2`

---

## OCP25-J12-047

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
sealed interface S permits R{}record R(int n)implements S{}
public static void main(String[] args) throws Exception {
S s=null;System.out.print(switch(s){case R r->r.n();});
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 0`
- B. `Compilation fails`
- C. `Throws MatchException`
- D. `Throws NullPointerException`

---

## OCP25-J12-048

Which three statements are correct? (Choose three.) Compile first; launch only if compilation succeeds, where applicable.

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static class A{int f(Object o){return 1;}}static class B extends A{int f(Object o){return 2;}int f(String s){return 3;}}
public static void main(String[] args) throws Exception {
A a=new B();Function<String,Integer> f=a::f;System.out.print(f.apply("x"));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Runtime overriding selects B.f(Object).`
- B. `Method references disable overriding.`
- C. `The output is 2.`
- D. `The target method is B.f(String).`
- E. `The declared receiver type controls overload selection.`

---

## OCP25-J12-049

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static class A{static int n=1;int f(){return n;}}static class B extends A{static int n=2;int f(){return n;}}
public static void main(String[] args) throws Exception {
A a=new B();System.out.print(a.n+":"+a.f());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 1:2`
- B. `Output: 2:2`
- C. `Output: 1:1`
- D. `Compilation fails`

---

## OCP25-J12-050

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static class A{A(){f();}void f(){}}static class B extends A{int n;B(){n=4;super();n++;}void f(){System.out.print(n);}}
public static void main(String[] args) throws Exception {
var b=new B();System.out.print(":"+b.n);
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: 4:5`
- C. `Output: 0:5`
- D. `Output: 5:5`

---

## OCP25-J12-051

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static <T> T id(T x){return x;}
public static void main(String[] args) throws Exception {
var x=id(1);x=2.5;
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Throws ClassCastException`
- B. `The inferred type widens to Number on reassignment.`
- C. `Compilation fails`
- D. `Output: 2.5`

---

## OCP25-J12-052

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
List<? extends Number> a=new ArrayList<>(List.of(1));a.add(null);System.out.print(a.stream().filter(Objects::nonNull).count());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 2`
- B. `Compilation fails`
- C. `Throws UnsupportedOperationException`
- D. `Output: 1`

---

## OCP25-J12-053

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
List<? super Integer> a=new ArrayList<Number>();a.add(1);System.out.print(a.stream().mapToInt(x->x.intValue()).sum());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `The program returns 1.`
- B. `The wildcard disappears after calling stream.`
- C. `Compilation fails.`
- D. `The stream guarantees elements statically typed Number.`
- E. `Reading a lower-bounded wildcard does not expose Number.intValue.`

---

## OCP25-J12-054

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
List<String> a=new ArrayList<>();List raw=a;raw.add(1);System.out.print(a.stream().map(String::length).toList());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Throws ClassCastException`
- B. `The raw add is rejected because a was declared List<String>.`
- C. `Output: [1]`
- D. `Throws ArrayStoreException`

---

## OCP25-J12-055

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new ArrayList<>(List.of(1,2,3));var b=a.reversed();b.removeFirst();System.out.print(a);
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Throws UnsupportedOperationException`
- B. `Output: [1, 2]`
- C. `Output: [2, 3]`
- D. `Output: [1, 2, 3]`

---

## OCP25-J12-056

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new TreeSet<String>(Comparator.comparingInt(String::length));a.addAll(List.of("a","b","cc"));System.out.print(a.stream().mapToInt(String::length).sum());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 2`
- B. `Compilation fails`
- C. `Output: 3`
- D. `Output: 4`

---

## OCP25-J12-057

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new ArrayList<>(List.of(1,2));var b=List.copyOf(a);a.add(3);System.out.print(Stream.concat(a.stream(),b.stream()).count());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 4`
- B. `copyOf also freezes the mutable source list.`
- C. `Output: 5`
- D. `Output: 6`

---

## OCP25-J12-058

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new HashMap<String,Integer>();m.put("a",null);System.out.print(Optional.ofNullable(m.getOrDefault("a",9)).orElse(3));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 9`
- B. `Output: null`
- C. `ofNullable rejects the mapped null value.`
- D. `Output: 3`

---

## OCP25-J12-059

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new ArrayList<>(List.of(1,2,1));a.remove(Integer.valueOf(1));System.out.print(a.stream().reduce(0,Integer::sum));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 3`
- B. `Output: 2`
- C. `Output: 4`
- D. `Compilation fails`

---

## OCP25-J12-060

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new ArrayList<>(List.of(1,2,1));a.remove(1);System.out.print(a.stream().reduce(0,Integer::sum));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: 2`
- C. `Output: 3`
- D. `Output: 4`

---

## OCP25-J12-061

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
String s=null;Supplier<Integer> f=()->s.length();System.out.print(Optional.of(4).orElseGet(f));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: 4`
- C. `Throws NullPointerException`
- D. `Output: 0`

---

## OCP25-J12-062

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
String s=null;Supplier<Integer> f=s::length;System.out.print(Optional.of(4).orElseGet(f));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `The receiver is checked only when Supplier.get executes.`
- C. `Throws NullPointerException`
- D. `Output: 4`

---

## OCP25-J12-063

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var m=Stream.of("a","bb","c").collect(Collectors.groupingBy(String::length,Collectors.filtering(s->s.startsWith("z"),Collectors.counting())));System.out.print(m.get(1)+":"+m.get(2));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: null:null`
- B. `Output: 2:1`
- C. `Compilation fails`
- D. `Output: 0:0`

---

## OCP25-J12-064

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var m=Stream.of("a","bb","c").filter(s->s.startsWith("z")).collect(Collectors.groupingBy(String::length,Collectors.counting()));System.out.print(m.size());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 0`
- B. `Output: 2`
- C. `Output: 3`
- D. `Compilation fails`

---

## OCP25-J12-065

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=Stream.of("x",null).toList();System.out.print(Optional.ofNullable(a.get(1)).orElse("z"));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: z`
- B. `Throws NullPointerException`
- C. `Output: null`
- D. `Reading index 1 is unsupported because toList is unmodifiable.`

---

## OCP25-J12-066

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
Stream.of("x",null).collect(Collectors.toUnmodifiableList());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `The collector silently drops the null element.`
- B. `Throws NullPointerException`
- C. `Compilation fails`
- D. `Throws UnsupportedOperationException`

---

## OCP25-J12-067

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var n=IntStream.of(Integer.MAX_VALUE,1).sum();System.out.print(Optional.of(n).filter(x->x>0).orElse(7));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: -2147483648`
- B. `Throws ArithmeticException`
- C. `Output: 7`
- D. `Output: 2147483648`

---

## OCP25-J12-068

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var n=IntStream.of(Integer.MAX_VALUE,1).asLongStream().sum();System.out.print(Optional.of(n).filter(x->x>0).orElse(7L));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 7`
- B. `Output: -2147483648`
- C. `Compilation fails`
- D. `Output: 2147483648`

---

## OCP25-J12-069

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static class R implements AutoCloseable{public void close(){throw new IllegalStateException("C");}}
public static void main(String[] args) throws Exception {
try(R r=new R()){Optional.empty().orElseThrow();}catch(Exception e){System.out.print(e.getClass().getSimpleName()+":"+e.getSuppressed()[0].getMessage());}
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: IllegalStateException:C`
- B. `Throws IllegalStateException`
- C. `Compilation fails`
- D. `Output: NoSuchElementException:C`

---

## OCP25-J12-070

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static int f(){try{return Stream.of(1,2).mapToInt(x->x).sum();}finally{return 0;}}
public static void main(String[] args) throws Exception {
System.out.print(f());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 0`
- B. `Output: 3`
- C. `Compilation fails`
- D. `Throws IllegalStateException`

---

## OCP25-J12-071

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"1\n2");try(var s=Files.lines(p)){System.out.print(s.mapToInt(Integer::parseInt).sum());}
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Throws IOException`
- B. `Output: 3`
- C. `Output: 12`
- D. `Output: 2`

---

## OCP25-J12-072

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"a\nb\na");try(var s=Files.lines(p)){System.out.print(s.distinct().sorted().collect(Collectors.joining()));}
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: aab`
- B. `Compilation fails`
- C. `Output: ab`
- D. `Output: aba`

---

## OCP25-J12-073

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var dates=Stream.of(LocalDate.of(2024,1,31),LocalDate.of(2024,2,29)).map(x->x.plusMonths(1)).toList();System.out.print(dates);
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: [2024-01-31, 2024-02-29]`
- B. `Throws DateTimeException`
- C. `Output: [2024-02-29, 2024-03-29]`
- D. `Output: [2024-02-29, 2024-03-31]`

---

## OCP25-J12-074

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var d=LocalDate.of(2024,1,1);Supplier<LocalDate> s=()->d.plusDays(1);System.out.print(s.get()+":"+d);
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 2024-01-02:2024-01-02`
- B. `Compilation fails`
- C. `Output: 2024-01-01:2024-01-01`
- D. `Output: 2024-01-02:2024-01-01`

---

## OCP25-J12-075

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger();try(var e=Executors.newVirtualThreadPerTaskExecutor()){var f=e.submit(()->IntStream.range(0,10).forEach(i->a.incrementAndGet()));f.get();}System.out.print(a.get());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 10`
- B. `Output: 9`
- C. `Output: 0`
- D. `Compilation fails`

---

## OCP25-J12-076

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger();IntStream.range(0,100).parallel().forEach(i->a.incrementAndGet());System.out.print(a.get());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: 100`
- C. `Output: 99`
- D. `Output: 0`

---

## OCP25-J12-077

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new ConcurrentHashMap<String,Integer>();IntStream.range(0,100).parallel().forEach(i->m.merge("x",1,Integer::sum));System.out.print(m.get("x"));
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Output: 100`
- C. `Output: 99`
- D. `Output: null`

---

## OCP25-J12-078

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){var f=e.submit(()->Optional.<Integer>empty().orElseThrow());try{f.get();}catch(ExecutionException x){System.out.print(x.getCause().getClass().getSimpleName());}}
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Throws NoSuchElementException`
- B. `The submitted lambda must catch ExecutionException itself.`
- C. `Output: NoSuchElementException`
- D. `Output: ExecutionException`

---

## OCP25-J12-079

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
public static void main(String[] args) throws Exception {
var f=CompletableFuture.completedFuture(List.of(1,2,3)).thenApply(l->l.stream().mapToInt(i->i).sum());System.out.print(f.join());
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 3`
- B. `Output: [1, 2, 3]`
- C. `Compilation fails`
- D. `Output: 6`

---

## OCP25-J12-080

Which three statements are correct? (Choose three.) Compile first; launch only if compilation succeeds, where applicable.

```java
import java.util.*;
import java.util.function.*;
import java.util.stream.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.time.*;
import java.io.*;
import java.nio.file.*;
class Test {
static final ScopedValue<String> K=ScopedValue.newInstance();
public static void main(String[] args) throws Exception {
ScopedValue.where(K,"A").run(()->{Supplier<String> s=K::get;ScopedValue.where(K,"B").run(()->System.out.print(s.get()));System.out.print(s.get());});
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `The output is BA.`
- B. `The method reference permanently captures the value A.`
- C. `The reference captures the ScopedValue key.`
- D. `The outer binding is restored after the inner scope exits.`
- E. `The inner binding remains B after the inner scope exits.`
