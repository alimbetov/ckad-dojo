# J10 — 70 English questions

Independent complete classes. Each runs in a fresh temporary directory. 62 single-answer and 8 multi-select; follow the individual instructions.

## OCP25-J10-001

Which three statements are correct? (Choose three.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayInputStream(new byte[]{-1,0,127});System.out.print(s.read()+":"+s.read()+":"+s.read()+":"+s.read());
}
}
```

- A. `A byte with value -1 is always EOF.`
- B. `The last read returns -1.`
- C. `read() represents unsigned bytes as int.`
- D. `read() returns byte.`
- E. `The first read returns 255.`

---

## OCP25-J10-002

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayInputStream(new byte[]{1,2});System.out.print(s.read(new byte[5])+":"+s.read());
}
}
```

- A. `2:0`
- B. `1:2`
- C. `2:-1`
- D. `5:-1`

---

## OCP25-J10-003

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;int n=8;transient int t=4;static int s=3;}
public static void main(String[] args) throws Exception {
D d=new D();var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);}D.s=9;try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){D r=(D)i.readObject();System.out.print(r.n+":"+r.t+":"+D.s);}
}
}
```

- A. `8:4:3`
- B. `8:0:9`
- C. `8:0:3`
- D. `0:0:9`

---


## OCP25-J10-004

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayInputStream(new byte[]{1,2});s.read();s.mark(1);s.read();s.reset();System.out.print(s.read());
}
}
```

- A. `1`
- B. `-1`
- C. `IOException`
- D. `2`

---

## OCP25-J10-005

Which two statements are correct? (Choose two.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayInputStream(new byte[]{1,2});s.close();System.out.print(s.read());
}
}
```

- A. `The output is 1.`
- B. `close necessarily invalidates every InputStream.`
- C. `ByteArrayInputStream.close has no effect.`
- D. `The next read must return EOF.`
- E. `The source fails compilation.`

---

## OCP25-J10-006

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {
static class P {int p=2;} static class D extends P implements Serializable {private static final long serialVersionUID=1L;int n=6;}
public static void main(String[] args) throws Exception {
D d=new D();d.p=10;d.n=11;var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){D r=(D)i.readObject();System.out.print(r.p+":"+r.n);}
}
}
```

- A. `10:11`
- B. `2:6`
- C. `2:11`
- D. `0:11`

---


## OCP25-J10-007

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {
static class P {P(int n){}} static class D extends P implements Serializable {private static final long serialVersionUID=1L;D(){super(1);}}
public static void main(String[] args) throws Exception {
D d=new D();var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){i.readObject();}
}
}
```

- A. `Compilation fails`
- B. `NotSerializableException`
- C. `Normal completion`
- D. `InvalidClassException`

---


## OCP25-J10-008

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;Object value=new Object();}
public static void main(String[] args) throws Exception {
D d=new D();var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);}
}
}
```

- A. `NotSerializableException`
- B. `Compilation fails`
- C. `Normal completion`
- D. `ClassNotFoundException`

---


## OCP25-J10-009

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;int n=4;}
public static void main(String[] args) throws Exception {
D d=new D();var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);d.n=9;o.writeObject(d);}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){D x=(D)i.readObject(),y=(D)i.readObject();System.out.print(x.n+":"+y.n+":"+(x==y));}
}
}
```

- A. `4:9:false`
- B. `4:4:true`
- C. `4:9:true`
- D. `9:9:true`

---


## OCP25-J10-010

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
byte[] b="é😀".getBytes(UTF_8);try(var r=new InputStreamReader(new ByteArrayInputStream(b),UTF_8)){int n=0;while(r.read()!=-1)n++;System.out.print(b.length+":"+n+":"+"é😀".codePointCount(0,"é😀".length()));}
}
}
```

- A. `6:2:2`
- B. `3:3:2`
- C. `6:3:2`
- D. `6:3:3`

---

## OCP25-J10-011

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new StringReader("😀");System.out.print(Character.isHighSurrogate((char)s.read())+":"+Character.isLowSurrogate((char)s.read()));
}
}
```

- A. `false:false`
- B. `true:true`
- C. `true:false`
- D. `false:true`

---

## OCP25-J10-012

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new StringReader("A");s.close();s.read();
}
}
```

- A. `NullPointerException`
- B. `IOException`
- C. `-1`
- D. `No output`

---

## OCP25-J10-013

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;int n=4;}
public static void main(String[] args) throws Exception {
D d=new D();var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);d.n=9;o.reset();o.writeObject(d);}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){D x=(D)i.readObject(),y=(D)i.readObject();System.out.print(x.n+":"+y.n+":"+(x==y));}
}
}
```

- A. `4:4:true`
- B. `9:9:true`
- C. `4:9:false`
- D. `4:9:true`

---


## OCP25-J10-014

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=71L;}
public static void main(String[] args) throws Exception {
System.out.print(ObjectStreamClass.lookup(D.class).getSerialVersionUID());
}
}
```

- A. `1`
- B. `0`
- C. `Compilation fails`
- D. `71`

---


## OCP25-J10-015

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayInputStream("é".getBytes(UTF_8));try(var r=new InputStreamReader(s,UTF_8)){System.out.print(r.read()+":"+r.read());}
}
}
```

- A. `233:-1`
- B. `195:169`
- C. `233:0`
- D. `-1:233`

---

## OCP25-J10-016

Which three statements are correct? (Choose three.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var r=new BufferedReader(new StringReader("a\r\nb\nc\r"))){System.out.print(r.readLine()+r.readLine()+r.readLine()+":"+r.readLine());}
}
}
```

- A. `The output is abc:null.`
- B. `CR, LF and CRLF are recognized line separators.`
- C. `EOF with no remaining characters returns null.`
- D. `EOF is represented by an empty string.`
- E. `readLine preserves CRLF in each returned line.`

---

## OCP25-J10-017

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var r=new BufferedReader(new StringReader("a\r\n\nb\r"))){System.out.print(r.readLine()+":"+r.readLine().length()+":"+r.readLine()+":"+r.readLine());}
}
}
```

- A. `a:1:b:null`
- B. `a:0:b:`
- C. `a:0:null:b`
- D. `a:0:b:null`

---

## OCP25-J10-018

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var r=new BufferedReader(new StringReader("a\nb\nc"))){String first=r.readLine();var rest=r.lines().toList();System.out.print(first+":"+rest);}
}
}
```

- A. `a:[b, c]`
- B. `a:[a, b, c]`
- C. `b:[c]`
- D. `a:[]`

---

## OCP25-J10-019

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var r=new BufferedReader(new StringReader("abcdef"),2)){r.read();r.mark(4);int a=r.read();int b=r.read();r.reset();System.out.print(""+(char)a+(char)b+(char)r.read()+(char)r.read());}
}
}
```

- A. `bcde`
- B. `bcbc`
- C. `bcab`
- D. `IOException`

---

## OCP25-J10-020

Which two statements are correct? (Choose two.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var w=new BufferedOutputStream(b,8)){w.write(65);System.out.print(b.size()+":");w.flush();System.out.print(b.size());}
}
}
```

- A. `The output is 0:1.`
- B. `write(65) always bypasses buffering.`
- C. `flush transfers the pending byte to the underlying stream.`
- D. `flush closes the underlying stream.`
- E. `The underlying size must remain zero after flush.`

---

## OCP25-J10-021

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
static byte[] encode(Object x) throws IOException {var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(x);}return b.toByteArray();}
static Object decode(byte[] b) throws Exception {try(var i=new ObjectInputStream(new ByteArrayInputStream(b))){return i.readObject();}}
static class P{int p=5;P(){p++;}}static class D extends P implements Serializable{private static final long serialVersionUID=1L;int n=7;transient int t=9;D(){n++;t++;}}
public static void main(String[] args) throws Exception {
var d=new D();d.p=20;d.n=30;d.t=40;var x=(D)decode(encode(d));System.out.print(x.p+":"+x.n+":"+x.t);
}
}
```

- A. `20:30:40`
- B. `6:8:10`
- C. `6:30:0`
- D. `5:30:9`

---

## OCP25-J10-022

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var w=new OutputStreamWriter(b,UTF_8)){w.write("é");}System.out.print(b.size());
}
}
```

- A. `Compilation fails`
- B. `2`
- C. `1`
- D. `4`

---

## OCP25-J10-023

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {

public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject("A");}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){Integer n=(Integer)i.readObject();System.out.print(n);}
}
}
```

- A. `ClassCastException`
- B. `ClassNotFoundException`
- C. `Compilation fails`
- D. `A`

---


## OCP25-J10-024

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {

public static void main(String[] args) throws Exception {
System.out.print(Console.class.getMethod("readPassword").getReturnType().getSimpleName()+":"+Console.class.getMethod("readLine").getReturnType().getSimpleName());
}
}
```

- A. `String:String`
- B. `char[]:String`
- C. `char[]:char[]`
- D. `Compilation fails`

---


## OCP25-J10-025

What is the result of compiling and executing on JDK 25? (Select one.) All serialized data is created locally by this program.

```java
import java.io.*;
class Test {

public static void main(String[] args) throws Exception {
Console c=null;System.out.print(c==null?"NO":c.readLine());
}
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `NO`
- D. `null`

---


## OCP25-J10-026

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
static class Bad extends Writer{public void write(char[] c,int o,int n)throws IOException{throw new IOException("fail");}public void flush(){}public void close(){}}
public static void main(String[] args) throws Exception {
Writer w=new Bad();try{w.write("x");}catch(IOException e){System.out.print("caught:");}var p=new PrintWriter(w);p.write("x");System.out.print(p.checkError());
}
}
```

- A. `caught:false`
- B. `IOException`
- C. `Compilation fails`
- D. `caught:true`

---

## OCP25-J10-027

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
static class Bad extends Writer{public void write(char[] c,int o,int n)throws IOException{throw new IOException();}public void flush(){}public void close(){}}
public static void main(String[] args) throws Exception {
var p=new PrintWriter(new Bad());p.print("x");System.out.print(p.checkError());
}
}
```

- A. `Compilation fails`
- B. `true`
- C. `false`
- D. `IOException`

---

## OCP25-J10-028

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var d=new DataOutputStream(b)){d.writeInt(42);d.writeBoolean(true);}System.out.print(b.size());
}
}
```

- A. `Compilation fails`
- B. `5`
- C. `2`
- D. `8`

---

## OCP25-J10-029

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var d=new DataOutputStream(b)){d.writeInt(258);}try(var d=new DataInputStream(new ByteArrayInputStream(b.toByteArray()))){System.out.print(d.readUnsignedByte()+":"+d.readUnsignedByte()+":"+d.readUnsignedByte()+":"+d.readUnsignedByte());}
}
}
```

- A. `1:2:0:0`
- B. `EOFException`
- C. `0:0:1:2`
- D. `2:1:0:0`

---

## OCP25-J10-030

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var d=new DataInputStream(new ByteArrayInputStream(new byte[]{1,2}))){d.readInt();}
}
}
```

- A. `-1`
- B. `258`
- C. `No output`
- D. `EOFException`

---

## OCP25-J10-031

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("a","b","c.txt");System.out.print(p.getNameCount()+":"+p.getFileName());
}
}
```

- A. `3:c.txt`
- B. `2:c.txt`
- C. `3:b`
- D. `3:a`

---

## OCP25-J10-032

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("a","b","c");System.out.print(p.getName(1));
}
}
```

- A. `b`
- B. `a`
- C. `c`
- D. `IllegalArgumentException`

---

## OCP25-J10-033

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var a=Path.of("root","x","..","a").normalize();var b=Path.of("root","b","c");var r=a.relativize(b);System.out.print(r+":"+a.resolve(r).normalize().equals(b));
}
}
```

- A. `../b/c:true`
- B. `b/c:true`
- C. `../b/c:false`
- D. `../../b/c:true`

---

## OCP25-J10-034

Which two statements are correct? (Choose two.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Path.of("a","..","b").normalize());
}
}
```

- A. `normalize returns an absolute path.`
- B. `The result is b.`
- C. `normalize verifies that a exists.`
- D. `normalize resolves symbolic links.`
- E. `normalize performs lexical simplification.`

---

## OCP25-J10-035

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var a=Path.of("/x/a");var b=a.resolve("/y/b");var c=b.resolveSibling("c");System.out.print(b+":"+c+":"+a.resolve("b"));
}
}
```

- A. `/x/a/y/b:/x/a/y/c:/x/a/b`
- B. `/y/b:/y/c:/x/a/b`
- C. `/y/b:/y/b/c:/x/a/b`
- D. `/y/b:/y/c:/x/b`

---

## OCP25-J10-036

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("a").toAbsolutePath();var q=Path.of("b").toAbsolutePath();System.out.print(p.resolve(q).equals(q));
}
}
```

- A. `false`
- B. `IOException`
- C. `IllegalArgumentException`
- D. `true`

---

## OCP25-J10-037

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.writeString(Path.of("f"),"X");var p=Path.of("missing","..","f");var q=p.normalize();System.out.print(Files.exists(p)+":"+Files.exists(q)+":"+p.equals(q));
}
}
```

- A. `true:true:true`
- B. `false:false:false`
- C. `false:true:false`
- D. `true:true:false`

---

## OCP25-J10-038

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Path.of("a","b").relativize(Path.of("a","c")).equals(Path.of("..","c")));
}
}
```

- A. `Compilation fails`
- B. `true`
- C. `false`
- D. `IOException`

---

## OCP25-J10-039

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Path.of("a").relativize(Path.of("b").toAbsolutePath());
}
}
```

- A. `IOException`
- B. `Compilation fails`
- C. `IllegalArgumentException`
- D. `No output`

---

## OCP25-J10-040

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("/a","abc","file");System.out.print(p.startsWith("/a/a")+":"+p.startsWith("/a")+":"+p.endsWith("abc/file")+":"+p.endsWith("/abc/file"));
}
}
```

- A. `true:true:true:false`
- B. `false:true:true:true`
- C. `false:false:true:false`
- D. `false:true:true:false`

---

## OCP25-J10-041

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
static class D implements Serializable{private static final long serialVersionUID=1L;int n=1;}
public static void main(String[] args) throws Exception {
var d=new D();var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);d.n=2;o.writeObject(d);o.reset();o.writeObject(d);}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){var x=(D)i.readObject();var y=(D)i.readObject();var z=(D)i.readObject();System.out.print(x.n+":"+y.n+":"+z.n+":"+(x==y)+":"+(y==z));}
}
}
```

- A. `1:1:2:true:false`
- B. `1:2:2:false:false`
- C. `2:2:2:true:true`
- D. `1:1:1:true:true`

---

## OCP25-J10-042

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("a",".","b");System.out.print(p.equals(p.normalize()));
}
}
```

- A. `false`
- B. `true`
- C. `IOException`
- D. `The result depends on whether a/b exists`

---

## OCP25-J10-043

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("missing");System.out.print(Files.exists(p));
}
}
```

- A. `NullPointerException`
- B. `false`
- C. `true`
- D. `NoSuchFileException`

---

## OCP25-J10-044

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"A");Files.writeString(p,"B");System.out.print(Files.readString(p));
}
}
```

- A. `FileAlreadyExistsException`
- B. `B`
- C. `AB`
- D. `A`

---

## OCP25-J10-045

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"A");Files.writeString(p,"B",StandardOpenOption.APPEND);System.out.print(Files.readString(p));
}
}
```

- A. `A`
- B. `IOException`
- C. `AB`
- D. `B`

---

## OCP25-J10-046

Which two statements are correct? (Choose two.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"é",UTF_8);System.out.print(Files.size(p)+":"+Files.readString(p,UTF_8).length());
}
}
```

- A. `Files.size counts Unicode characters.`
- B. `UTF-8 encoding of é occupies two bytes.`
- C. `String.length reports two for this character.`
- D. `The file has zero bytes until another flush.`
- E. `The output is 2:1.`

---

## OCP25-J10-047

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var a=Path.of("a");var b=Path.of("b");Files.writeString(a,"A");Files.writeString(b,"B");try{Files.copy(a,b);}catch(FileAlreadyExistsException e){System.out.print(Files.readString(b)+":");}Files.copy(a,b,StandardCopyOption.REPLACE_EXISTING);Files.writeString(b,"C",StandardOpenOption.APPEND);System.out.print(Files.readString(a)+":"+Files.readString(b));
}
}
```

- A. `B:A:BC`
- B. `B:A:AC`
- C. `A:A:AC`
- D. `B:AC:AC`

---

## OCP25-J10-048

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","sub"));Files.writeString(Path.of("a","sub","f"),"X");Files.copy(Path.of("a"),Path.of("b"));try(var x=Files.walk(Path.of("a"));var y=Files.walk(Path.of("b"))){System.out.print(x.count()+":"+y.count()+":"+Files.isDirectory(Path.of("b")));}
}
}
```

- A. `3:3:true`
- B. `2:0:true`
- C. `3:1:true`
- D. `3:1:false`

---

## OCP25-J10-049

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","sub"));Files.writeString(Path.of("a","f"),"X");Files.writeString(Path.of("a","sub","g"),"Y");try(var x=Files.walk(Path.of("a"),1);var y=Files.find(Path.of("a"),2,(p,attr)->attr.isRegularFile())){System.out.print(x.count()+":"+y.count());}
}
}
```

- A. `2:2`
- B. `4:2`
- C. `3:1`
- D. `3:2`

---

## OCP25-J10-050

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
static byte[] encode(Object x) throws IOException {var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(x);}return b.toByteArray();}
static Object decode(byte[] b) throws Exception {try(var i=new ObjectInputStream(new ByteArrayInputStream(b))){return i.readObject();}}
static class D implements Serializable{private static final long serialVersionUID=1L;transient Object ignored=new Object();Object kept="ok";}
public static void main(String[] args) throws Exception {
var x=(D)decode(encode(new D()));System.out.print((x.ignored==null)+":"+x.kept+":"+(x.kept instanceof Serializable));
}
}
```

- A. `true:ok:true`
- B. `false:ok:true`
- C. `NotSerializableException`
- D. `true:null:false`

---

## OCP25-J10-051

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var a=Path.of("a");var b=Path.of("b");Files.writeString(a,"A");Files.writeString(b,"B");Files.copy(a,b,StandardCopyOption.REPLACE_EXISTING);System.out.print(Files.readString(b));
}
}
```

- A. `B`
- B. `AB`
- C. `FileAlreadyExistsException`
- D. `A`

---

## OCP25-J10-052

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var a=Path.of("a");var b=Path.of("b");Files.writeString(a,"A");Files.move(a,b);System.out.print(Files.exists(a)+":"+Files.readString(b));
}
}
```

- A. `true:A`
- B. `false:B`
- C. `IOException`
- D. `false:A`

---

## OCP25-J10-053

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var a=Files.createDirectory(Path.of("a"));var f=Files.createFile(a.resolve("f"));try{Files.deleteIfExists(a);}catch(DirectoryNotEmptyException e){System.out.print("N:");}System.out.print(Files.deleteIfExists(f)+":"+Files.deleteIfExists(a)+":"+Files.deleteIfExists(a));
}
}
```

- A. `false:true:true:false`
- B. `N:true:true:false`
- C. `N:true:false:false`
- D. `N:false:true:true`

---

## OCP25-J10-054

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.delete(Path.of("missing"));
}
}
```

- A. `Compilation fails`
- B. `NoSuchFileException`
- C. `No output`
- D. `FileAlreadyExistsException`

---

## OCP25-J10-055

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectory(Path.of("a"));Files.createFile(Path.of("a","f"));Files.delete(Path.of("a"));
}
}
```

- A. `NoSuchFileException`
- B. `Compilation fails`
- C. `DirectoryNotEmptyException`
- D. `No output`

---

## OCP25-J10-056

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","b"));Files.createFile(Path.of("a","f"));try(var s=Files.list(Path.of("a"))){System.out.print(s.count());}
}
}
```

- A. `1`
- B. `IOException`
- C. `2`
- D. `3`

---

## OCP25-J10-057

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","b"));Files.createFile(Path.of("a","b","f"));try(var s=Files.walk(Path.of("a"))){System.out.print(s.count());}
}
}
```

- A. `2`
- B. `1`
- C. `IOException`
- D. `3`

---

## OCP25-J10-058

Which three statements are correct? (Choose three.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","b"));Files.createFile(Path.of("a","b","f"));try(var s=Files.walk(Path.of("a"),1)){System.out.print(s.count());}
}
}
```

- A. `maxDepth 1 includes direct children.`
- B. `The starting path is excluded.`
- C. `The output is 2.`
- D. `The deepest file is included.`
- E. `Depth zero denotes the starting path.`

---

## OCP25-J10-059

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","b"));Files.createFile(Path.of("a","b","f"));try(var s=Files.find(Path.of("a"),3,(p,attr)->attr.isRegularFile())){System.out.print(s.count());}
}
}
```

- A. `IOException`
- B. `1`
- C. `2`
- D. `3`

---

## OCP25-J10-060

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"a\n\n");var list=Files.readAllLines(p);try(var s=Files.lines(p)){System.out.print(list.size()+":"+s.filter(String::isEmpty).count()+":");try{s.count();}catch(IllegalStateException e){System.out.print("used");}}
}
}
```

- A. `3:2:used`
- B. `2:1:2`
- C. `2:1:used`
- D. `1:0:used`

---

## OCP25-J10-061

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"a\nb");try(var s=Files.lines(p)){System.out.print(s.map(String::toUpperCase).toList());}
}
}
```

- A. `[AB]`
- B. `IOException`
- C. `[A, B]`
- D. `[a, b]`

---

## OCP25-J10-062

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? Assume successful I/O except for deliberately tested failures; serialized data is created locally. (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"é",UTF_8);long old=Files.readAttributes(p,BasicFileAttributes.class).size();Files.writeString(p,"A",UTF_8,StandardOpenOption.APPEND);var now=Files.readAttributes(p,BasicFileAttributes.class);System.out.print(old+":"+now.size()+":"+Files.readString(p,UTF_8).length());
}
}
```

- A. `3:3:2`
- B. `1:2:2`
- C. `2:3:3`
- D. `2:3:2`

---

## OCP25-J10-063

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.createFile(p);System.out.print(Files.isDirectory(p)+":"+Files.isRegularFile(p));
}
}
```

- A. `false:true`
- B. `true:false`
- C. `true:true`
- D. `false:false`

---

## OCP25-J10-064

Which two statements are correct? (Choose two.) Assume the default Linux file-system provider and a fresh writable directory.

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","b"));Files.copy(Path.of("a"),Path.of("c"));System.out.print(Files.isDirectory(Path.of("c"))+":"+Files.exists(Path.of("c","b")));
}
}
```

- A. `The target c is a regular file.`
- B. `The output is true:false.`
- C. `copy recursively copies all descendants.`
- D. `A copied directory is initially empty in this example.`
- E. `copy must fail for every directory.`

---

## OCP25-J10-065

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"x");System.out.print(Files.isSameFile(p,Path.of(".","f")));
}
}
```

- A. `The result is true only if both Path objects are the same reference`
- B. `true`
- C. `false`
- D. `NoSuchFileException`

---

## OCP25-J10-066

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"x");try(var s=Files.newInputStream(p)){System.out.print((char)s.read());}
}
}
```

- A. `-1`
- B. `IOException`
- C. `x`
- D. `120`

---

## OCP25-J10-067

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");try(var w=Files.newBufferedWriter(p,UTF_8)){w.write("A");}System.out.print(Files.readString(p));
}
}
```

- A. `No output`
- B. `NoSuchFileException`
- C. `FileAlreadyExistsException`
- D. `A`

---

## OCP25-J10-068

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"A");try(var w=Files.newBufferedWriter(p,UTF_8,StandardOpenOption.APPEND)){w.write("B");}System.out.print(Files.readString(p));
}
}
```

- A. `B`
- B. `A`
- C. `IOException`
- D. `AB`

---

## OCP25-J10-069

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"A");try(var s=Files.lines(p)){s.count();s.count();}
}
}
```

- A. `IllegalStateException`
- B. `No output`
- C. `IOException`
- D. `The second count returns zero`

---

## OCP25-J10-070

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectories(Path.of("a","b"));Files.createFile(Path.of("a","b","f"));var n=new int[1];Files.walkFileTree(Path.of("a"),new SimpleFileVisitor<Path>(){public FileVisitResult visitFile(Path p,BasicFileAttributes a){n[0]++;return FileVisitResult.CONTINUE;}});System.out.print(n[0]);
}
}
```

- A. `IOException`
- B. `1`
- C. `2`
- D. `3`
