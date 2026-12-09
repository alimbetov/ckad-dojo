# J02 — Original exam-style bank (English)

80 questions: 72 single-answer and 8 multi-select. Java SE 25 without preview. Independent snippets inside a valid main method. No answers or difficulty hints. Output means stdout; runtime exceptions are uncaught unless code catches them. Target 48 minutes per block of 20.

## OCP25-J02-001

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0; switch(2){case 1:x++;case 2:x+=2;case 3:x+=3;break;default:x=9;}System.out.print(x);
```

- A. `2`
- B. `Compilation fails`
- C. `9`
- D. `5`

---

## OCP25-J02-002

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0; switch(2){case 1->x=1;case 2->x=2;case 3->x=3;default->x=9;}System.out.print(x);
```

- A. `9`
- B. `2`
- C. `5`
- D. `3`

---

## OCP25-J02-003

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->{int a=2;yield a*3;}default->0;};System.out.print(x);
```

- A. `2`
- B. `0`
- C. `Compilation fails`
- D. `6`

---

## OCP25-J02-004

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->{int a=2;}default->0;};System.out.print(x);
```

- A. `The block implicitly supplies its final local variable as the result`
- B. `Compilation fails`
- C. `2`
- D. `0`

---

## OCP25-J02-005

What is the result of compiling and executing the following code? (Select one.)

```java
int n=1;int x=switch(n){case 1:yield 10;case 2:yield 20;};System.out.print(x);
```

- A. `The switch expression compiles because n has the known value 1`
- B. `20`
- C. `10`
- D. `Compilation fails`

---

## OCP25-J02-006

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0;switch(8){case 1:x=1;break;}System.out.print(x);
```

- A. `1`
- B. `Compilation fails`
- C. `0`
- D. `MatchException`

---

## OCP25-J02-007

What is the result of compiling and executing the following code? (Select one.)

```java
int n=2;int x=switch(n){case 2:n++;case 3:yield n*2;default:yield 0;};System.out.print(x+":"+n);
```

- A. `4:2`
- B. `0:3`
- C. `Compilation fails`
- D. `6:3`

---

## OCP25-J02-008

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->2;default:yield 3;};System.out.print(x);
```

- A. `Mixing rule styles is legal when each branch supplies a result`
- B. `Compilation fails`
- C. `2`
- D. `3`

---

## OCP25-J02-009

What is the result of compiling and executing the following code? (Select one.)

```java
String s="B";int x=switch(s){case "A","B"->1;default->2;};System.out.print(x);
```

- A. `2`
- B. `Compilation fails`
- C. `0`
- D. `1`

---

## OCP25-J02-010

What is the result of compiling and executing the following code? (Select one.)

```java
String s=null;System.out.print("A");int x=switch(s){case "B"->1;default->2;};System.out.print(x);
```

- A. `Compilation fails`
- B. `A, followed by NullPointerException`
- C. `A2`
- D. `A1`

---

## OCP25-J02-011

What is the result of compiling and executing the following code? (Select one.)

```java
String s=null;int x=switch(s){case "A"->1;case null,default->7;};System.out.print(x);
```

- A. `Compilation fails`
- B. `NullPointerException`
- C. `1`
- D. `7`

---

## OCP25-J02-012

What is the result of compiling and executing the following code? (Select one.)

```java
Integer n=null;switch(n){case 1->System.out.print("A");default->System.out.print("D");}
```

- A. `Compilation fails`
- B. `NullPointerException before any output`
- C. `A`
- D. `D`

---

## OCP25-J02-013

What is the result of compiling and executing the following code? (Select one.)

```java
final int a=1,b=1+0;switch(1){case a:break;case b:break;}
```

- A. `ArithmeticException`
- B. `MatchException`
- C. `Distinct constant variable names make the labels valid`
- D. `Compilation fails`

---

## OCP25-J02-014

What is the result of compiling and executing the following code? (Select one.)

```java
int a=1;switch(1){case a:System.out.print("A");break;default:break;}
```

- A. `MatchException`
- B. `Compilation fails`
- C. `A`
- D. `a is a valid constant because it is effectively final`

---

## OCP25-J02-015

What is the result of compiling and executing the following code? (Select one.)

```java
byte b=1;switch(b){case 128:break;default:System.out.print("D");}
```

- A. `D`
- B. `No output`
- C. `The case is accepted because an unreachable label need not be type-compatible`
- D. `Compilation fails`

---

## OCP25-J02-016

What is the result of compiling and executing the following code? (Select one.)

```java
switch(1){case 1->2+3;default->System.out.print("D");}
```

- A. `The statement compiles and discards the arithmetic result`
- B. `Compilation fails`
- C. `5`
- D. `D`

---

## OCP25-J02-017

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->{break;}default->2;};System.out.print(x);
```

- A. `0`
- B. `2`
- C. `break exits the expression without requiring a result`
- D. `Compilation fails`

---

## OCP25-J02-018

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->throw new IllegalArgumentException();default->0;};System.out.print(x);
```

- A. `Compilation fails`
- B. `IllegalArgumentException before any output`
- C. `0`
- D. `NullPointerException`

---

## OCP25-J02-019

What is the result of compiling and executing the following code? (Select one.)

```java
enum E{A,B} E e=E.B;int x=switch(e){case A->1;case B->2;};System.out.print(x);
```

- A. `Compilation fails`
- B. `0`
- C. `1`
- D. `2`

---

## OCP25-J02-020

Which two statements are correct about the code and the independent modifications described? (Choose two.)

```java
enum E{A,B} E e=E.A;int x=switch(e){case A->1;};System.out.print(x);
```

- A. `The expression is not exhaustive.`
- B. `The initializer E.A makes the expression exhaustive.`
- C. `Adding case B -> 2; makes the expression exhaustive.`
- D. `The original code throws MatchException at runtime.`
- E. `Every enum switch expression requires default.`

---

## OCP25-J02-021

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(o instanceof String s&&s.length()>2)System.out.print(s.length());
```

- A. `2`
- B. `Compilation fails`
- C. `No output`
- D. `3`

---

## OCP25-J02-022

Which two statements are correct about the code and the independent modifications described? (Choose two.)

```java
Object o="abc";if(o instanceof String s||s.isEmpty())System.out.print("X");
```

- A. `The original prints X due to short-circuit.`
- B. `The original throws NullPointerException.`
- C. `The original source fails compilation.`
- D. `Replacing || with && makes the condition compile.`
- E. `Removing s from the pattern makes s accessible in the RHS.`

---

## OCP25-J02-023

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(!(o instanceof String s))throw new IllegalArgumentException();System.out.print(s.toUpperCase());
```

- A. `abc`
- B. `Compilation fails`
- C. `IllegalArgumentException`
- D. `ABC`

---

## OCP25-J02-024

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(!(o instanceof String s))System.out.print("N");System.out.print(s);
```

- A. `The variable s is in scope because the compiler knows o contains a String`
- B. `Compilation fails`
- C. `abc`
- D. `Nabc`

---

## OCP25-J02-025

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(!(o instanceof String s)||s.isEmpty())System.out.print("N");else System.out.print(s);
```

- A. `N`
- B. `Compilation fails`
- C. `No output`
- D. `abc`

---

## OCP25-J02-026

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=null;if(o instanceof String s)System.out.print(s);else System.out.print("N");
```

- A. `null`
- B. `N`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J02-027

What is the result of compiling and executing the following code? (Select one.)

```java
String s="x";if(s instanceof String t)System.out.print(t);
```

- A. `NullPointerException`
- B. `x`
- C. `No output`
- D. `Compilation fails`

---

## OCP25-J02-028

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";if(o instanceof String s){s+="b";System.out.print(s+":"+o);}
```

- A. `Compilation fails`
- B. `ab:ab`
- C. `ab:a`
- D. `a:a`

---

## OCP25-J02-029

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abcd";int x=switch(o){case String s when s.length()>3->1;case String s->2;default->3;};System.out.print(x);
```

- A. `2`
- B. `Compilation fails`
- C. `3`
- D. `1`

---

## OCP25-J02-030

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="ab";int x=switch(o){case String s when s.length()>3->1;case String s->2;default->3;};System.out.print(x);
```

- A. `1`
- B. `2`
- C. `Compilation fails`
- D. `3`

---

## OCP25-J02-031

Which two statements are correct about the code and the independent modifications described? (Choose two.)

```java
Object o="a";int x=switch(o){case CharSequence c->1;case String s->2;default->3;};System.out.print(x);
```

- A. `The earlier CharSequence case dominates String.`
- B. `Removing CharSequence makes the source compile and print 2.`
- C. `Removing default alone fixes the code.`
- D. `Dominance is checked only at runtime.`
- E. `The original prints 1.`

---

## OCP25-J02-032

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";int x=switch(o){case String s->1;case String s when s.length()>0->2;default->3;};System.out.print(x);
```

- A. `Compilation fails`
- B. `1`
- C. `3`
- D. `2`

---

## OCP25-J02-033

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";int x=switch(o){case String s when true->1;case String s->2;default->3;};System.out.print(x);
```

- A. `1`
- B. `3`
- C. `2`
- D. `Compilation fails`

---

## OCP25-J02-034

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";int x=switch(o){case String s when false->1;case String s->2;default->3;};System.out.print(x);
```

- A. `1`
- B. `Compilation fails`
- C. `A constant-false guard is legal if the next case covers its type`
- D. `2`

---

## OCP25-J02-035

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=1;int x=switch(o){case String s->1;case Object a->2;default->3;};System.out.print(x);
```

- A. `3`
- B. `1`
- C. `2`
- D. `Compilation fails`

---

## OCP25-J02-036

Which two statements are correct about the code and the independent modifications described? (Choose two.)

```java
Object o=null;int x=switch(o){case Object a->1;};System.out.print(x);
```

- A. `The expression is exhaustive by type coverage.`
- B. `The Object case automatically matches a null selector.`
- C. `The original prints 1.`
- D. `Adding default alone safely handles null.`
- E. `The original throws NullPointerException.`

---

## OCP25-J02-037

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=null;int x=switch(o){case null->0;case Object a->1;};System.out.print(x);
```

- A. `1`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `0`

---

## OCP25-J02-038

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=1;switch(o){case String s->System.out.print(s);}
```

- A. `No output`
- B. `MatchException`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J02-039

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){} Object o=new P(2,3);if(o instanceof P(int a,int b))System.out.print(a+b);
```

- A. `23`
- B. `No output`
- C. `Compilation fails`
- D. `5`

---

## OCP25-J02-040

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}record R(P p){}Object o=new R(new P(2,4));if(o instanceof R(P(var a,var b)))System.out.print(a*b);
```

- A. `Compilation fails`
- B. `8`
- C. `6`
- D. `24`

---

## OCP25-J02-041

Which two statements are correct about the code and the independent modifications described? (Choose two.)

```java
record P(String s){}Object o=new P(null);if(o instanceof P(String s))System.out.print(s==null);else System.out.print("N");
```

- A. `The outer P record must be non-null for a match.`
- B. `Binding the null component throws NullPointerException.`
- C. `The output is true.`
- D. `The nested String pattern always rejects null.`
- E. `Reference components of records cannot be null.`

---

## OCP25-J02-042

What is the result of compiling and executing the following code? (Select one.)

```java
record P(Object s){}Object o=new P(null);if(o instanceof P(String s))System.out.print("Y");else System.out.print("N");
```

- A. `Y`
- B. `Compilation fails`
- C. `N`
- D. `NullPointerException`

---

## OCP25-J02-043

What is the result of compiling and executing the following code? (Select one.)

```java
record P(String s){}record R(P p){}Object o=new R(null);if(o instanceof R(P(var s)))System.out.print("Y");else System.out.print("N");
```

- A. `Compilation fails`
- B. `Y`
- C. `NullPointerException`
- D. `N`

---

## OCP25-J02-044

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(1,2);if(o instanceof P(int a))System.out.print(a);
```

- A. `Missing component patterns are implicitly ignored`
- B. `1`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J02-045

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(1,2);if(o instanceof P(int a,int a))System.out.print(a);
```

- A. `1`
- B. `The repeated variable name requires both component values to be equal`
- C. `2`
- D. `Compilation fails`

---

## OCP25-J02-046

What is the result of compiling and executing the following code? (Select one.)

```java
record Box<T>(T value){}Box<String>b=new Box<>("ab");if(b instanceof Box(var s))System.out.print(s.length());
```

- A. `No output`
- B. `2`
- C. `Compilation fails`
- D. `ClassCastException`

---

## OCP25-J02-047

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(1,2);int n=switch(o){case P(int x,int y) when x>y->1;case P(int x,int y)->2;default->3;};System.out.print(n);
```

- A. `Compilation fails`
- B. `3`
- C. `1`
- D. `2`

---

## OCP25-J02-048

What is the result of compiling and executing the following code? (Select one.)

```java
record P(String s){}Object o=new P(null);int n=switch(o){case P(String s) when s==null->1;case P(String s)->2;default->3;};System.out.print(n);
```

- A. `1`
- B. `2`
- C. `NullPointerException`
- D. `3`

---

## OCP25-J02-049

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x){public int x(){throw new IllegalStateException();}}Object o=new P(1);if(o instanceof P(int x))System.out.print(x);
```

- A. `1`
- B. `No output`
- C. `IllegalStateException`
- D. `MatchException before any output`

---

## OCP25-J02-050

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x){}Object o=new P(1);if(o instanceof P(long x))System.out.print(x);
```

- A. `ClassCastException`
- B. `Compilation fails`
- C. `1`
- D. `No output`

---

## OCP25-J02-051

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0;if(false)x=1;else x=2;System.out.print(x);
```

- A. `Compilation fails`
- B. `0`
- C. `1`
- D. `2`

---

## OCP25-J02-052

What is the result of compiling and executing the following code? (Select one.)

```java
while(false){System.out.print("X");}System.out.print("Y");
```

- A. `Compilation fails`
- B. `Y`
- C. `The compiler removes the unreachable loop and accepts the source`
- D. `XY`

---

## OCP25-J02-053

What is the result of compiling and executing the following code? (Select one.)

```java
final boolean b=false;for(;b;){System.out.print("X");}System.out.print("Y");
```

- A. `Y`
- B. `X`
- C. `XY`
- D. `Compilation fails`

---

## OCP25-J02-054

What is the result of compiling and executing the following code? (Select one.)

```java
boolean b=false;while(b){System.out.print("X");}System.out.print("Y");
```

- A. `Compilation fails`
- B. `Y`
- C. `X`
- D. `XY`

---

## OCP25-J02-055

What is the result of compiling and executing the following code? (Select one.)

```java
int i=0;do{System.out.print(i++);}while(i<0);System.out.print(":"+i);
```

- A. `0:0`
- B. `:0`
- C. `Compilation fails`
- D. `0:1`

---

## OCP25-J02-056

Which two statements are correct about the code and the independent modifications described? (Choose two.)

```java
int i=0;for(;i<3;System.out.print("U"+i),i++){if(i==1)continue;System.out.print("B"+i);}
```

- A. `continue skips the update expressions.`
- B. `The output includes U1.`
- C. `The final value of i is 3.`
- D. `The output includes B1.`
- E. `The loop terminates at i=1.`

---

## OCP25-J02-057

What is the result of compiling and executing the following code? (Select one.)

```java
int i=0;for(;i<3;i++){if(i==1)break;}System.out.print(i);
```

- A. `2`
- B. `3`
- C. `0`
- D. `1`

---

## OCP25-J02-058

What is the result of compiling and executing the following code? (Select one.)

```java
int i=0;do{if(i++==0)continue;System.out.print(i);}while(i<2);System.out.print(":"+i);
```

- A. `:1`
- B. `2:2`
- C. `1:2`
- D. `2:3`

---

## OCP25-J02-059

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;outer:for(int i=0;i<3;i++){for(int j=0;j<3;j++){if(j==1)continue outer;n++;}}System.out.print(n);
```

- A. `1`
- B. `6`
- C. `9`
- D. `3`

---

## OCP25-J02-060

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;outer:for(int i=0;i<3;i++){for(int j=0;j<3;j++){if(i+j==2)break outer;n++;}}System.out.print(n);
```

- A. `2`
- B. `3`
- C. `9`
- D. `6`

---

## OCP25-J02-061

What is the result of compiling and executing the following code? (Select one.)

```java
int n=1;block:{n++;if(n==2)break block;n+=10;}System.out.print(n);
```

- A. `12`
- B. `1`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J02-062

What is the result of compiling and executing the following code? (Select one.)

```java
block:{continue block;}
```

- A. `IllegalStateException`
- B. `Compilation fails`
- C. `No output`
- D. `A labeled continue may target any enclosing labeled statement`

---

## OCP25-J02-063

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;for(int i=0;i<3;i++){switch(i){case 1:break;default:n++;}n+=10;}System.out.print(n);
```

- A. `22`
- B. `12`
- C. `30`
- D. `32`

---

## OCP25-J02-064

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;for(int i=0;i<3;i++){switch(i){case 1:continue;default:n++;}n+=10;}System.out.print(n);
```

- A. `Compilation fails`
- B. `22`
- C. `32`
- D. `12`

---

## OCP25-J02-065

What is the result of compiling and executing the following code? (Select one.)

```java
StringBuilder[] a={new StringBuilder("a")};for(var b:a){b.append("b");b=new StringBuilder("c");}System.out.print(a[0]);
```

- A. `a`
- B. `Compilation fails`
- C. `c`
- D. `ab`

---

## OCP25-J02-066

What is the result of compiling and executing the following code? (Select one.)

```java
int i=0;for(int j=0;j<2;j++)i+=j;System.out.print(j);
```

- A. `1`
- B. `Compilation fails`
- C. `0`
- D. `2`

---

## OCP25-J02-067

What is the result of compiling and executing the following code? (Select one.)

```java
int n;if(true)n=5;System.out.print(n);
```

- A. `No output`
- B. `Compilation fails`
- C. `0`
- D. `5`

---

## OCP25-J02-068

Which two statements are correct about the code and the independent modifications described? (Choose two.)

```java
int n;boolean b=true;if(b)n=5;System.out.print(n);
```

- A. `The initializer true guarantees compilation.`
- B. `The original fails definite assignment.`
- C. `The original throws an exception at runtime.`
- D. `Local int n is automatically zero.`
- E. `Declaring b final makes it compile and print 5.`

---

## OCP25-J02-069

What is the result of compiling and executing the following code? (Select one.)

```java
int n;do{n=3;}while(false);System.out.print(n);
```

- A. `No output`
- B. `Compilation fails`
- C. `0`
- D. `3`

---

## OCP25-J02-070

What is the result of compiling and executing the following code? (Select one.)

```java
int n;boolean b=true;while(true){if(b)break;n=5;break;}System.out.print(n);
```

- A. `Infinite loop`
- B. `Compilation fails`
- C. `5`
- D. `The final read is legal because while(true) executes at least once`

---

## OCP25-J02-071

What is the result of compiling and executing the following code? (Select one.)

```java
final int n;boolean b=false;if(b)n=1;else n=2;System.out.print(n);
```

- A. `Compilation fails`
- B. `1`
- C. `0`
- D. `2`

---

## OCP25-J02-072

What is the result of compiling and executing the following code? (Select one.)

```java
final int n;for(int i=0;i<2;i++){n=i;System.out.print(n);}
```

- A. `The assignment is valid because n is assigned only once per iteration`
- B. `01`
- C. `Compilation fails`
- D. `0`

---

## OCP25-J02-073

What is the result of compiling and executing the following code? (Select one.)

```java
int n;int k=1;switch(k){case 1:n=10;break;default:n=20;}System.out.print(n);
```

- A. `Compilation fails`
- B. `0`
- C. `20`
- D. `10`

---

## OCP25-J02-074

What is the result of compiling and executing the following code? (Select one.)

```java
int n;int k=1;switch(k){case 1:n=10;break;}System.out.print(n);
```

- A. `10`
- B. `MatchException`
- C. `Compilation fails`
- D. `0`

---

## OCP25-J02-075

Which three statements are correct about the code and the independent modifications described? (Choose three.)

```java
long n=1L;switch(n){case 1L->System.out.print("A");default->System.out.print("D");}
```

- A. `default legalizes long selectors.`
- B. `Standard Java 21 accepts the code.`
- C. `JEP 507 is a preview feature in Java 25.`
- D. `Using int n=1 and case 1 makes this a legal standard switch.`
- E. `Standard Java 25 rejects the code without preview.`
- F. `Generalized primitive patterns are final in Java 25.`

---

## OCP25-J02-076

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=1;if(o instanceof int n)System.out.print(n);
```

- A. `ClassCastException`
- B. `1`
- C. `Compilation fails`
- D. `No output`

---

## OCP25-J02-077

What is the result of compiling and executing the following code? (Select one.)

```java
boolean b=true;int x=switch(b){case true->1;case false->0;};System.out.print(x);
```

- A. `MatchException`
- B. `Listing true and false makes a boolean switch legal without preview`
- C. `1`
- D. `Compilation fails`

---

## OCP25-J02-078

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";if(o instanceof String _)System.out.print("Y");
```

- A. `NullPointerException`
- B. `Y`
- C. `No output`
- D. `Compilation fails`

---

## OCP25-J02-079

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";if(o instanceof String _)System.out.print(_);
```

- A. `No output`
- B. `_`
- C. `a`
- D. `Compilation fails`

---

## OCP25-J02-080

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(3,4);if(o instanceof P(int x,_))System.out.print(x);
```

- A. `No output`
- B. `4`
- C. `3`
- D. `Compilation fails`
