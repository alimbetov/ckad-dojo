# J07 — 70 English questions

Independent classes; Java 25 standard mode; 62 single-answer and 8 multi-select; follow each instruction. Output means stdout and exceptions are uncaught unless caught by code.

## OCP25-J07-001

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
throw new IOException();
}
}
```

- A. `Uncaught IOException`
- B. `Compilation fails`
- C. `Uncaught RuntimeException`
- D. `Compiles because main is a JVM entry point`

---

## OCP25-J07-002

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
throw new IllegalArgumentException();
}
}
```

- A. `Compilation fails`
- B. `Uncaught RuntimeException instead of IllegalArgumentException`
- C. `IllegalArgumentException`
- D. `Normal completion`

---

## OCP25-J07-003

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
throw new AssertionError();
}
}
```

- A. `Compilation fails`
- B. `No exception unless -ea is supplied`
- C. `Uncaught RuntimeException`
- D. `AssertionError`

---

## OCP25-J07-004

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
System.out.print(new IOException() instanceof Exception);
}
}
```

- A. `false`
- B. `Compilation fails because IOException is checked`
- C. `Uncaught IOException`
- D. `true`

---

## OCP25-J07-005

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
System.out.print(new ArithmeticException() instanceof RuntimeException);
}
}
```

- A. `true`
- B. `false`
- C. `Uncaught ArithmeticException`
- D. `Compilation fails`

---

## OCP25-J07-006

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
Throwable t=new Error();System.out.print(t instanceof Exception);
}
}
```

- A. `true`
- B. `false`
- C. `Compilation fails because Error and Exception are unrelated`
- D. `ClassCastException`

---

## OCP25-J07-007

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
Exception e=new IOException();throw e;
}
}
```

- A. `Uncaught IOException`
- B. `Uncaught Exception`
- C. `Compilation fails`
- D. `Normal completion because e is only a reference`

---

## OCP25-J07-008

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
RuntimeException e=new IllegalStateException();throw e;
}
}
```

- A. `Compilation fails`
- B. `Uncaught RuntimeException rather than IllegalStateException`
- C. `IllegalStateException`
- D. `Normal completion`

---

## OCP25-J07-009

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
throw null;
}
}
```

- A. `Compilation fails`
- B. `Uncaught Throwable with a null message`
- C. `Normal completion`
- D. `NullPointerException`

---

## OCP25-J07-010

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
int n=0;System.out.print(1/n);
}
}
```

- A. `ArithmeticException`
- B. `Infinity`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J07-011

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
System.out.print(1.0/0.0);
}
}
```

- A. `ArithmeticException`
- B. `Infinity`
- C. `NaN`
- D. `-Infinity`

---

## OCP25-J07-012

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
String s=null;System.out.print(s.length());
}
}
```

- A. `0`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `The text null is printed`

---

## OCP25-J07-013

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static void f() throws IOException{}
public static void main(String[] args) {
f();
}
}
```

- A. `Normal completion`
- B. `Uncaught IOException`
- C. `Compilation fails`
- D. `Compiles because f is static`

---

## OCP25-J07-014

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static void f() throws RuntimeException{}
public static void main(String[] args) {
f();System.out.print("D");
}
}
```

- A. `Compilation fails`
- B. `Uncaught RuntimeException`
- C. `No output; normal completion`
- D. `D`

---

## OCP25-J07-015

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static void f() throws String{}
public static void main(String[] args) {
f();
}
}
```

- A. `Compilation fails`
- B. `Normal completion`
- C. `Uncaught String`
- D. `Compiles if f is never called`

---

## OCP25-J07-016

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try{throw new IllegalArgumentException();}catch(RuntimeException e){System.out.print("R");}
}
}
```

- A. `R`
- B. `Uncaught IllegalArgumentException`
- C. `Compilation fails`
- D. `No output; normal completion`

---

## OCP25-J07-017

Which two statements are correct about the code? (Choose two.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try{throw new IllegalArgumentException();}catch(Exception e){System.out.print("E");}catch(RuntimeException e){System.out.print("R");}
}
}
```

- A. `The first catch covers RuntimeException.`
- B. `Both catches execute.`
- C. `The code throws an uncaught RuntimeException.`
- D. `The source fails compilation.`
- E. `The second catch executes first.`

---

## OCP25-J07-018

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IOException();}catch(IOException e){System.out.print("I");}catch(Exception e){System.out.print("E");}
}
}
```

- A. `IE`
- B. `E`
- C. `I`
- D. `Compilation fails`

---

## OCP25-J07-019

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{System.out.print("T");}catch(IOException e){System.out.print("I");}
}
}
```

- A. `T`
- B. `TI`
- C. `Compiles because print might have an I/O problem`
- D. `Compilation fails`

---

## OCP25-J07-020

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try{System.out.print("T");}catch(RuntimeException e){System.out.print("R");}
}
}
```

- A. `TR`
- B. `R`
- C. `Compilation fails`
- D. `T`

---

## OCP25-J07-021

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{System.out.print("T");}catch(Exception e){System.out.print("E");}
}
}
```

- A. `T`
- B. `Compilation fails because Exception is checked`
- C. `TE`
- D. `E`

---

## OCP25-J07-022

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IOException();}catch(IOException|RuntimeException e){System.out.print("M");}
}
}
```

- A. `Compilation fails because one alternative is unchecked`
- B. `M`
- C. `MM`
- D. `Uncaught IOException`

---

## OCP25-J07-023

Which two statements are correct about the code? (Choose two.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IOException();}catch(IOException|Exception e){System.out.print("M");}
}
}
```

- A. `IOException is a subtype of Exception.`
- B. `The compiler resolves the conflict at runtime.`
- C. `The source fails compilation.`
- D. `The output is M.`
- E. `Both alternatives must be checked exceptions.`

---

## OCP25-J07-024

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IOException();}catch(IOException|RuntimeException e){e=new IOException();}
}
}
```

- A. `No output; normal completion`
- B. `Uncaught IOException`
- C. `Compilation fails`
- D. `Compiles because e is assigned a listed alternative`

---

## OCP25-J07-025

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IOException();}catch(IOException e){e=new IOException("B");System.out.print(e.getMessage());}
}
}
```

- A. `Compilation fails because all catch parameters are final`
- B. `null`
- C. `Uncaught IOException`
- D. `B`

---

## OCP25-J07-026

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{System.out.print("T");}finally{System.out.print("F");}
}
}
```

- A. `TF`
- B. `T`
- C. `FT`
- D. `Compilation fails because catch is missing`

---

## OCP25-J07-027

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IllegalStateException();}finally{System.out.print("F");}
}
}
```

- A. `IllegalStateException with no output`
- B. `F followed by IllegalStateException`
- C. `F; normal completion`
- D. `Compilation fails because catch is missing`

---

## OCP25-J07-028

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IllegalStateException();}catch(RuntimeException e){System.out.print("C");}finally{System.out.print("F");}
}
}
```

- A. `FC`
- B. `CF`
- C. `F followed by IllegalStateException`
- D. `C`

---

## OCP25-J07-029

Which two statements are correct about the code? (Choose two.)

```java
import java.io.*;
class Test {
static int f(){try{return 1;}finally{return 2;}}
public static void main(String[] args) {
System.out.print(f());
}
}
```

- A. `Both values are returned.`
- B. `The method returns 1.`
- C. `The method returns 2.`
- D. `Abrupt completion of finally replaces the earlier return.`
- E. `The source fails compilation.`

---

## OCP25-J07-030

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static int f(){int n=1;try{return n;}finally{n=2;}}
public static void main(String[] args) {
System.out.print(f());
}
}
```

- A. `2`
- B. `12`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J07-031

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static StringBuilder f(){var b=new StringBuilder("A");try{return b;}finally{b.append("B");}}
public static void main(String[] args) {
System.out.print(f());
}
}
```

- A. `AB`
- B. `A`
- C. `B`
- D. `Compilation fails`

---

## OCP25-J07-032

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new IllegalStateException("T");}finally{throw new IllegalArgumentException("F");}
}
}
```

- A. `IllegalArgumentException`
- B. `IllegalStateException`
- C. `IllegalArgumentException with T automatically suppressed`
- D. `Compilation fails because finally always throws`

---

## OCP25-J07-033

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static int f(){try{throw new RuntimeException();}finally{return 3;}}
public static void main(String[] args) {
System.out.print(f());
}
}
```

- A. `Uncaught RuntimeException`
- B. `3`
- C. `Compilation fails because finally returns`
- D. `No output; normal completion`

---

## OCP25-J07-034

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
for(int i=0;i<2;i++){try{continue;}finally{System.out.print(i);}}
}
}
```

- A. `No output`
- B. `12`
- C. `01`
- D. `Compilation fails`

---

## OCP25-J07-035

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{int x=1;}catch(Exception e){System.out.print(x);}
}
}
```

- A. `No output; normal completion`
- B. `1`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J07-036

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",false)){System.out.print("T");}
}
}
```

- A. `Compilation fails`
- B. `IllegalStateException`
- C. `AT`
- D. `TA`

---

## OCP25-J07-037

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",false);R b=new R("B",false)){System.out.print("T");}
}
}
```

- A. `TBA`
- B. `Compilation fails`
- C. `IllegalStateException`
- D. `ABT`

---

## OCP25-J07-038

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",true)){System.out.print("T");}catch(Exception e){System.out.print(e.getMessage());}
}
}
```

- A. `AAT`
- B. `TAA`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J07-039

Which three statements are correct about the code? (Choose three.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",true)){throw new IllegalStateException("T");}catch(Exception e){System.out.print(e.getMessage()+":"+e.getSuppressed()[0].getMessage());}
}
}
```

- A. `The body exception is lost automatically.`
- B. `The output is AT:A.`
- C. `The close failure is primary.`
- D. `T is the primary exception.`
- E. `A is suppressed on the primary exception.`

---

## OCP25-J07-040

Which three statements are correct about the code? (Choose three.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",true);R b=new R("B",true)){throw new IllegalStateException("T");}catch(Exception e){System.out.print(e.getMessage()+":"+e.getSuppressed()[0].getMessage()+e.getSuppressed()[1].getMessage());}
}
}
```

- A. `The resources close A then B.`
- B. `The resources close B then A.`
- C. `The primary exception is T.`
- D. `The suppressed list is ordered A then B.`
- E. `The suppressed list is ordered B then A.`

---

## OCP25-J07-041

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",true);R b=new R("B",true)){}catch(Exception e){System.out.print(e.getMessage()+":"+e.getSuppressed()[0].getMessage());}
}
}
```

- A. `Compilation fails`
- B. `IllegalStateException`
- C. `A:BAB`
- D. `BAB:A`

---

## OCP25-J07-042

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",false);R b=new R("B",true)){}catch(Exception e){System.out.print(e.getMessage()+":"+e.getSuppressed().length);}
}
}
```

- A. `BAB:0`
- B. `Compilation fails`
- C. `IllegalStateException`
- D. `0:BAB`

---

## OCP25-J07-043

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=null){System.out.print("T");}
}
}
```

- A. `TF`
- B. `T`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J07-044

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
R a=new R("A",false);try(a){System.out.print("T");}
}
}
```

- A. `AT`
- B. `TA`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J07-045

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
R a=new R("A",false);a=new R("B",false);try(a){}
}
}
```

- A. `IllegalStateException`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `No output; normal completion`

---

## OCP25-J07-046

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",false)){a=new R("B",false);}
}
}
```

- A. `No output; normal completion`
- B. `IllegalStateException`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J07-047

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",false)){}System.out.print(a);
}
}
```

- A. `Compilation fails`
- B. `No output; normal completion`
- C. `IllegalStateException`
- D. `NullPointerException`

---

## OCP25-J07-048

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",false)){}catch(Exception e){System.out.print(a);}
}
}
```

- A. `Compilation fails`
- B. `No output; normal completion`
- C. `IllegalStateException`
- D. `NullPointerException`

---

## OCP25-J07-049

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",false)){}finally{System.out.print("F");}
}
}
```

- A. `FA`
- B. `AF`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J07-050

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",true)){}catch(Exception e){System.out.print("C");}finally{System.out.print("F");}
}
}
```

- A. `IllegalStateException`
- B. `FCA`
- C. `ACF`
- D. `Compilation fails`

---

## OCP25-J07-051

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
static R fail(){throw new IllegalStateException("X");}
public static void main(String[] args) {
try(R a=new R("A",false);R b=fail()){}catch(Exception e){System.out.print(e.getMessage());}
}
}
```

- A. `Compilation fails`
- B. `IllegalStateException`
- C. `XA`
- D. `AX`

---

## OCP25-J07-052

Which three statements are correct about the code? (Choose three.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
static R fail(){throw new IllegalStateException("X");}
public static void main(String[] args) {
try(R a=new R("A",true);R b=fail()){}catch(Exception e){System.out.print(e.getMessage()+":"+e.getSuppressed()[0].getMessage());}
}
}
```

- A. `The failed resource B is closed.`
- B. `A's close failure is suppressed.`
- C. `The try body executes.`
- D. `The primary failure is X.`
- E. `Previously initialized A is closed.`

---

## OCP25-J07-053

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
static R fail(){throw new IllegalStateException("X");}
public static void main(String[] args) {
try(R a=fail();R b=new R("B",false)){}catch(Exception e){System.out.print(e.getMessage());}
}
}
```

- A. `X`
- B. `Compilation fails`
- C. `IllegalStateException`
- D. `XF`

---

## OCP25-J07-054

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class S implements AutoCloseable{public void close()throws IOException{}}
public static void main(String[] args) {
try(S s=new S()){}
}
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `No output; normal completion`
- D. `IllegalStateException`

---

## OCP25-J07-055

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class S implements AutoCloseable{public void close()throws IOException{throw new IOException("I");}}
public static void main(String[] args) {
try(S s=new S()){}catch(IOException e){System.out.print(e.getMessage());}
}
}
```

- A. `IllegalStateException`
- B. `IF`
- C. `I`
- D. `Compilation fails`

---

## OCP25-J07-056

Which two statements are correct about the code? (Choose two.)

```java
import java.io.*;
class Test {
static class S implements AutoCloseable{public void close(){}}
public static void main(String[] args) {
try(AutoCloseable s=new S()){}
}
}
```

- A. `The actual implementation removes all checked-exception obligations.`
- B. `The declared AutoCloseable.close may throw Exception.`
- C. `A runtime failure must occur.`
- D. `The resource type is inferred from the runtime instance.`
- E. `The source fails compilation.`

---

## OCP25-J07-057

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try(String s="a"){}
}
}
```

- A. `No output; normal completion`
- B. `IllegalStateException`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J07-058

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
R a=new R("A",false);try(a;a){}
}
}
```

- A. `AA`
- B. `Compilation fails`
- C. `IllegalStateException`
- D. `AAF`

---

## OCP25-J07-059

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
public static void main(String[] args) {
try(R a=new R("A",true);R b=null){}catch(Exception e){System.out.print(e.getSuppressed().length);}
}
}
```

- A. `0A`
- B. `A0`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J07-060

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
static int f(){try(R a=new R("A",false)){return 1;}}
public static void main(String[] args) {
System.out.print(f());
}
}
```

- A. `1A`
- B. `A1`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J07-061

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
static int f(){try(R a=new R("A",true)){return 1;}catch(RuntimeException e){return 2;}}
public static void main(String[] args) {
System.out.print(f());
}
}
```

- A. `IllegalStateException`
- B. `2A`
- C. `A2`
- D. `Compilation fails`

---

## OCP25-J07-062

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
var e=new Exception("E");e.addSuppressed(new IOException("I"));System.out.print(e.getCause()==null);
}
}
```

- A. `Compilation fails`
- B. `IllegalStateException`
- C. `false`
- D. `true`

---

## OCP25-J07-063

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
var e=new Exception("E");e.addSuppressed(e);
}
}
```

- A. `IllegalArgumentException`
- B. `Compilation fails`
- C. `No output; normal completion`
- D. `IOException`

---

## OCP25-J07-064

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
var e=new Exception("E");e.addSuppressed(null);
}
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `No output; normal completion`
- D. `IOException`

---

## OCP25-J07-065

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
var e=new Exception("E",new IOException("I"));System.out.print(e.getSuppressed().length+":"+e.getCause().getMessage());
}
}
```

- A. `I:0`
- B. `0:I`
- C. `Compilation fails`
- D. `IllegalStateException`

---

## OCP25-J07-066

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class X extends Exception{X(){super("X",null,false,true);}}
public static void main(String[] args) {
var e=new X();e.addSuppressed(new IOException());System.out.print(e.getSuppressed().length);
}
}
```

- A. `IllegalStateException`
- B. `0F`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J07-067

Which two statements are correct about the code? (Choose two.)

```java
import java.io.*;
class Test {
static void f()throws IOException{try{throw new IOException();}catch(Exception e){throw e;}}
public static void main(String[] args) {
try{f();}catch(IOException e){System.out.print("I");}
}
}
```

- A. `The catch parameter must explicitly be final.`
- B. `Precise rethrow permits the IOException declaration here.`
- C. `The method must declare Throwable.`
- D. `The source fails because catch uses Exception.`
- E. `The source compiles.`

---

## OCP25-J07-068

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static void f()throws IOException{try{throw new IOException();}catch(Exception e){e=new Exception();throw e;}}
public static void main(String[] args) {
try{f();}catch(IOException e){}
}
}
```

- A. `No output; normal completion`
- B. `IllegalStateException`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J07-069

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
public static void main(String[] args) {
try{throw new AssertionError();}catch(Exception e){System.out.print("E");}catch(Throwable t){System.out.print("T");}
}
}
```

- A. `T`
- B. `Compilation fails`
- C. `IllegalStateException`
- D. `TF`

---

## OCP25-J07-070

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.io.*;
class Test {
static class R implements AutoCloseable { final String name; final boolean fail; R(String n,boolean f){name=n;fail=f;} public void close(){System.out.print(name);if(fail)throw new IllegalStateException(name);} }
static void f(){try(R a=new R("A",true)){throw new IllegalStateException("T");}finally{throw new IllegalArgumentException("F");}}
public static void main(String[] args) {
try{f();}catch(Exception e){System.out.print(e.getMessage()+":"+e.getSuppressed().length);}
}
}
```

- A. `0:FA`
- B. `AF:0`
- C. `Compilation fails`
- D. `IllegalStateException`
