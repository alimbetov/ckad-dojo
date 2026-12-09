# J02 — Original exam-style bank (English)

80 single-answer questions. Java SE 25 without preview. Independent snippets inside a valid main method. No answers or difficulty hints. Output means stdout; runtime exceptions are uncaught unless code catches them. Target 48 minutes per block of 20.

## OCP25-J02-001

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0; switch(2){case 1:x++;case 2:x+=2;case 3:x+=3;break;default:x=9;}System.out.print(x);
```

- A. `2`
- B. `9`
- C. `Compilation fails`
- D. `5`

---

## OCP25-J02-002

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0; switch(2){case 1->x=1;case 2->x=2;case 3->x=3;default->x=9;}System.out.print(x);
```

- A. `2`
- B. `5`
- C. `3`
- D. `9`

---

## OCP25-J02-003

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->{int a=2;yield a*3;}default->0;};System.out.print(x);
```

- A. `Compilation fails`
- B. `6`
- C. `2`
- D. `0`

---

## OCP25-J02-004

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->{int a=2;}default->0;};System.out.print(x);
```

- A. `0`
- B. `IllegalStateException`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J02-005

What is the result of compiling and executing the following code? (Select one.)

```java
int n=1;int x=switch(n){case 1:yield 10;case 2:yield 20;};System.out.print(x);
```

- A. `10`
- B. `20`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J02-006

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0;switch(8){case 1:x=1;break;}System.out.print(x);
```

- A. `0`
- B. `1`
- C. `MatchException`
- D. `Compilation fails`

---

## OCP25-J02-007

What is the result of compiling and executing the following code? (Select one.)

```java
int n=2;int x=switch(n){case 2:n++;case 3:yield n*2;default:yield 0;};System.out.print(x+":"+n);
```

- A. `Compilation fails`
- B. `6:3`
- C. `4:2`
- D. `0:3`

---

## OCP25-J02-008

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->2;default:yield 3;};System.out.print(x);
```

- A. `3`
- B. `0`
- C. `Compilation fails`
- D. `2`

---

## OCP25-J02-009

What is the result of compiling and executing the following code? (Select one.)

```java
String s="B";int x=switch(s){case "A","B"->1;default->2;};System.out.print(x);
```

- A. `2`
- B. `0`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J02-010

What is the result of compiling and executing the following code? (Select one.)

```java
String s=null;System.out.print("A");int x=switch(s){case "B"->1;default->2;};System.out.print(x);
```

- A. `A, followed by NullPointerException`
- B. `A2`
- C. `A1`
- D. `Compilation fails`

---

## OCP25-J02-011

What is the result of compiling and executing the following code? (Select one.)

```java
String s=null;int x=switch(s){case "A"->1;case null,default->7;};System.out.print(x);
```

- A. `Compilation fails`
- B. `7`
- C. `1`
- D. `NullPointerException`

---

## OCP25-J02-012

What is the result of compiling and executing the following code? (Select one.)

```java
Integer n=null;switch(n){case 1->System.out.print("A");default->System.out.print("D");}
```

- A. `D`
- B. `Compilation fails`
- C. `NullPointerException before any output`
- D. `A`

---

## OCP25-J02-013

What is the result of compiling and executing the following code? (Select one.)

```java
final int a=1,b=1+0;switch(1){case a:break;case b:break;}
```

- A. `No output`
- B. `MatchException`
- C. `ArithmeticException`
- D. `Compilation fails`

---

## OCP25-J02-014

What is the result of compiling and executing the following code? (Select one.)

```java
int a=1;switch(1){case a:System.out.print("A");break;default:break;}
```

- A. `Compilation fails`
- B. `A`
- C. `No output`
- D. `MatchException`

---

## OCP25-J02-015

What is the result of compiling and executing the following code? (Select one.)

```java
byte b=1;switch(b){case 128:break;default:System.out.print("D");}
```

- A. `ArithmeticException`
- B. `Compilation fails`
- C. `D`
- D. `No output`

---

## OCP25-J02-016

What is the result of compiling and executing the following code? (Select one.)

```java
switch(1){case 1->2+3;default->System.out.print("D");}
```

- A. `D`
- B. `No output`
- C. `Compilation fails`
- D. `5`

---

## OCP25-J02-017

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->{break;}default->2;};System.out.print(x);
```

- A. `0`
- B. `2`
- C. `No output`
- D. `Compilation fails`

---

## OCP25-J02-018

What is the result of compiling and executing the following code? (Select one.)

```java
int x=switch(1){case 1->throw new IllegalArgumentException();default->0;};System.out.print(x);
```

- A. `IllegalArgumentException before any output`
- B. `0`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J02-019

What is the result of compiling and executing the following code? (Select one.)

```java
enum E{A,B} E e=E.B;int x=switch(e){case A->1;case B->2;};System.out.print(x);
```

- A. `Compilation fails`
- B. `2`
- C. `1`
- D. `0`

---

## OCP25-J02-020

What is the result of compiling and executing the following code? (Select one.)

```java
enum E{A,B} E e=E.A;int x=switch(e){case A->1;};System.out.print(x);
```

- A. `0`
- B. `MatchException`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J02-021

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(o instanceof String s&&s.length()>2)System.out.print(s.length());
```

- A. `2`
- B. `No output`
- C. `Compilation fails`
- D. `3`

---

## OCP25-J02-022

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(o instanceof String s||s.isEmpty())System.out.print("X");
```

- A. `Compilation fails`
- B. `X`
- C. `No output`
- D. `NullPointerException`

---

## OCP25-J02-023

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(!(o instanceof String s))throw new IllegalArgumentException();System.out.print(s.toUpperCase());
```

- A. `IllegalArgumentException`
- B. `ABC`
- C. `abc`
- D. `Compilation fails`

---

## OCP25-J02-024

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abc";if(!(o instanceof String s))System.out.print("N");System.out.print(s);
```

- A. `Nabc`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `abc`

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

- A. `N`
- B. `null`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J02-027

What is the result of compiling and executing the following code? (Select one.)

```java
String s="x";if(s instanceof String t)System.out.print(t);
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `x`
- D. `No output`

---

## OCP25-J02-028

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";if(o instanceof String s){s+="b";System.out.print(s+":"+o);}
```

- A. `a:a`
- B. `Compilation fails`
- C. `ab:a`
- D. `ab:ab`

---

## OCP25-J02-029

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="abcd";int x=switch(o){case String s when s.length()>3->1;case String s->2;default->3;};System.out.print(x);
```

- A. `2`
- B. `3`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J02-030

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="ab";int x=switch(o){case String s when s.length()>3->1;case String s->2;default->3;};System.out.print(x);
```

- A. `2`
- B. `1`
- C. `3`
- D. `Compilation fails`

---

## OCP25-J02-031

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";int x=switch(o){case CharSequence c->1;case String s->2;default->3;};System.out.print(x);
```

- A. `3`
- B. `Compilation fails`
- C. `1`
- D. `2`

---

## OCP25-J02-032

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";int x=switch(o){case String s->1;case String s when s.length()>0->2;default->3;};System.out.print(x);
```

- A. `2`
- B. `3`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J02-033

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";int x=switch(o){case String s when true->1;case String s->2;default->3;};System.out.print(x);
```

- A. `1`
- B. `2`
- C. `3`
- D. `Compilation fails`

---

## OCP25-J02-034

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";int x=switch(o){case String s when false->1;case String s->2;default->3;};System.out.print(x);
```

- A. `Compilation fails`
- B. `1`
- C. `2`
- D. `3`

---

## OCP25-J02-035

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=1;int x=switch(o){case String s->1;case Object a->2;default->3;};System.out.print(x);
```

- A. `3`
- B. `Compilation fails`
- C. `1`
- D. `2`

---

## OCP25-J02-036

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=null;int x=switch(o){case Object a->1;};System.out.print(x);
```

- A. `0`
- B. `Compilation fails`
- C. `NullPointerException before any output`
- D. `1`

---

## OCP25-J02-037

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=null;int x=switch(o){case null->0;case Object a->1;};System.out.print(x);
```

- A. `1`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `0`

---

## OCP25-J02-038

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=1;switch(o){case String s->System.out.print(s);}
```

- A. `Compilation fails`
- B. `No output`
- C. `1`
- D. `MatchException`

---

## OCP25-J02-039

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){} Object o=new P(2,3);if(o instanceof P(int a,int b))System.out.print(a+b);
```

- A. `Compilation fails`
- B. `5`
- C. `23`
- D. `No output`

---

## OCP25-J02-040

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}record R(P p){}Object o=new R(new P(2,4));if(o instanceof R(P(var a,var b)))System.out.print(a*b);
```

- A. `24`
- B. `Compilation fails`
- C. `8`
- D. `6`

---

## OCP25-J02-041

What is the result of compiling and executing the following code? (Select one.)

```java
record P(String s){}Object o=new P(null);if(o instanceof P(String s))System.out.print(s==null);else System.out.print("N");
```

- A. `N`
- B. `false`
- C. `NullPointerException`
- D. `true`

---

## OCP25-J02-042

What is the result of compiling and executing the following code? (Select one.)

```java
record P(Object s){}Object o=new P(null);if(o instanceof P(String s))System.out.print("Y");else System.out.print("N");
```

- A. `N`
- B. `Y`
- C. `NullPointerException`
- D. `Compilation fails`

---

## OCP25-J02-043

What is the result of compiling and executing the following code? (Select one.)

```java
record P(String s){}record R(P p){}Object o=new R(null);if(o instanceof R(P(var s)))System.out.print("Y");else System.out.print("N");
```

- A. `Compilation fails`
- B. `N`
- C. `Y`
- D. `NullPointerException`

---

## OCP25-J02-044

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(1,2);if(o instanceof P(int a))System.out.print(a);
```

- A. `2`
- B. `No output`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J02-045

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(1,2);if(o instanceof P(int a,int a))System.out.print(a);
```

- A. `1`
- B. `2`
- C. `3`
- D. `Compilation fails`

---

## OCP25-J02-046

What is the result of compiling and executing the following code? (Select one.)

```java
record Box<T>(T value){}Box<String>b=new Box<>("ab");if(b instanceof Box(var s))System.out.print(s.length());
```

- A. `2`
- B. `Compilation fails`
- C. `ClassCastException`
- D. `No output`

---

## OCP25-J02-047

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(1,2);int n=switch(o){case P(int x,int y) when x>y->1;case P(int x,int y)->2;default->3;};System.out.print(n);
```

- A. `Compilation fails`
- B. `2`
- C. `1`
- D. `3`

---

## OCP25-J02-048

What is the result of compiling and executing the following code? (Select one.)

```java
record P(String s){}Object o=new P(null);int n=switch(o){case P(String s) when s==null->1;case P(String s)->2;default->3;};System.out.print(n);
```

- A. `3`
- B. `NullPointerException`
- C. `1`
- D. `2`

---

## OCP25-J02-049

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x){public int x(){throw new IllegalStateException();}}Object o=new P(1);if(o instanceof P(int x))System.out.print(x);
```

- A. `1`
- B. `IllegalStateException`
- C. `No output`
- D. `MatchException before any output`

---

## OCP25-J02-050

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x){}Object o=new P(1);if(o instanceof P(long x))System.out.print(x);
```

- A. `Compilation fails`
- B. `1`
- C. `No output`
- D. `ClassCastException`

---

## OCP25-J02-051

What is the result of compiling and executing the following code? (Select one.)

```java
int x=0;if(false)x=1;else x=2;System.out.print(x);
```

- A. `Compilation fails`
- B. `2`
- C. `0`
- D. `1`

---

## OCP25-J02-052

What is the result of compiling and executing the following code? (Select one.)

```java
while(false){System.out.print("X");}System.out.print("Y");
```

- A. `XY`
- B. `No output`
- C. `Compilation fails`
- D. `Y`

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

- A. `Y`
- B. `X`
- C. `XY`
- D. `Compilation fails`

---

## OCP25-J02-055

What is the result of compiling and executing the following code? (Select one.)

```java
int i=0;do{System.out.print(i++);}while(i<0);System.out.print(":"+i);
```

- A. `Compilation fails`
- B. `0:1`
- C. `0:0`
- D. `:0`

---

## OCP25-J02-056

What is the result of compiling and executing the following code? (Select one.)

```java
int i=0;for(;i<3;System.out.print("U"+i),i++){if(i==1)continue;System.out.print("B"+i);}
```

- A. `B0B2U3`
- B. `Compilation fails`
- C. `B0U0U1B2U2`
- D. `B0U0B2U2`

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

- A. `2:2`
- B. `1:2`
- C. `2:3`
- D. `:1`

---

## OCP25-J02-059

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;outer:for(int i=0;i<3;i++){for(int j=0;j<3;j++){if(j==1)continue outer;n++;}}System.out.print(n);
```

- A. `1`
- B. `3`
- C. `6`
- D. `9`

---

## OCP25-J02-060

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;outer:for(int i=0;i<3;i++){for(int j=0;j<3;j++){if(i+j==2)break outer;n++;}}System.out.print(n);
```

- A. `6`
- B. `9`
- C. `2`
- D. `3`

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

- A. `Compilation fails`
- B. `No output`
- C. `Infinite loop`
- D. `IllegalStateException`

---

## OCP25-J02-063

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;for(int i=0;i<3;i++){switch(i){case 1:break;default:n++;}n+=10;}System.out.print(n);
```

- A. `30`
- B. `32`
- C. `22`
- D. `12`

---

## OCP25-J02-064

What is the result of compiling and executing the following code? (Select one.)

```java
int n=0;for(int i=0;i<3;i++){switch(i){case 1:continue;default:n++;}n+=10;}System.out.print(n);
```

- A. `12`
- B. `Compilation fails`
- C. `22`
- D. `32`

---

## OCP25-J02-065

What is the result of compiling and executing the following code? (Select one.)

```java
StringBuilder[] a={new StringBuilder("a")};for(var b:a){b.append("b");b=new StringBuilder("c");}System.out.print(a[0]);
```

- A. `a`
- B. `c`
- C. `Compilation fails`
- D. `ab`

---

## OCP25-J02-066

What is the result of compiling and executing the following code? (Select one.)

```java
int i=0;for(int j=0;j<2;j++)i+=j;System.out.print(j);
```

- A. `Compilation fails`
- B. `1`
- C. `2`
- D. `0`

---

## OCP25-J02-067

What is the result of compiling and executing the following code? (Select one.)

```java
int n;if(true)n=5;System.out.print(n);
```

- A. `No output`
- B. `5`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J02-068

What is the result of compiling and executing the following code? (Select one.)

```java
int n;boolean b=true;if(b)n=5;System.out.print(n);
```

- A. `0`
- B. `No output`
- C. `Compilation fails`
- D. `5`

---

## OCP25-J02-069

What is the result of compiling and executing the following code? (Select one.)

```java
int n;do{n=3;}while(false);System.out.print(n);
```

- A. `0`
- B. `Compilation fails`
- C. `No output`
- D. `3`

---

## OCP25-J02-070

What is the result of compiling and executing the following code? (Select one.)

```java
int n;boolean b=true;while(true){if(b)break;n=5;break;}System.out.print(n);
```

- A. `Compilation fails`
- B. `5`
- C. `0`
- D. `Infinite loop`

---

## OCP25-J02-071

What is the result of compiling and executing the following code? (Select one.)

```java
final int n;boolean b=false;if(b)n=1;else n=2;System.out.print(n);
```

- A. `Compilation fails`
- B. `2`
- C. `1`
- D. `0`

---

## OCP25-J02-072

What is the result of compiling and executing the following code? (Select one.)

```java
final int n;for(int i=0;i<2;i++){n=i;System.out.print(n);}
```

- A. `0`
- B. `1`
- C. `Compilation fails`
- D. `01`

---

## OCP25-J02-073

What is the result of compiling and executing the following code? (Select one.)

```java
int n;int k=1;switch(k){case 1:n=10;break;default:n=20;}System.out.print(n);
```

- A. `20`
- B. `0`
- C. `Compilation fails`
- D. `10`

---

## OCP25-J02-074

What is the result of compiling and executing the following code? (Select one.)

```java
int n;int k=1;switch(k){case 1:n=10;break;}System.out.print(n);
```

- A. `Compilation fails`
- B. `10`
- C. `0`
- D. `MatchException`

---

## OCP25-J02-075

What is the result of compiling and executing the following code? (Select one.)

```java
long n=1L;switch(n){case 1L->System.out.print("A");default->System.out.print("D");}
```

- A. `No output`
- B. `Compilation fails`
- C. `A`
- D. `D`

---

## OCP25-J02-076

What is the result of compiling and executing the following code? (Select one.)

```java
Object o=1;if(o instanceof int n)System.out.print(n);
```

- A. `No output`
- B. `ClassCastException`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J02-077

What is the result of compiling and executing the following code? (Select one.)

```java
boolean b=true;int x=switch(b){case true->1;case false->0;};System.out.print(x);
```

- A. `1`
- B. `0`
- C. `MatchException`
- D. `Compilation fails`

---

## OCP25-J02-078

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";if(o instanceof String _)System.out.print("Y");
```

- A. `Y`
- B. `No output`
- C. `Compilation fails`
- D. `NullPointerException`

---

## OCP25-J02-079

What is the result of compiling and executing the following code? (Select one.)

```java
Object o="a";if(o instanceof String _)System.out.print(_);
```

- A. `No output`
- B. `Compilation fails`
- C. `a`
- D. `_`

---

## OCP25-J02-080

What is the result of compiling and executing the following code? (Select one.)

```java
record P(int x,int y){}Object o=new P(3,4);if(o instanceof P(int x,_))System.out.print(x);
```

- A. `Compilation fails`
- B. `No output`
- C. `3`
- D. `4`
