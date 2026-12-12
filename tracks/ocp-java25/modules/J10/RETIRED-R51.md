# R5.1 — Retired J10 practice examples

Supplemental, not canonical. Original question and answer text retained; old cases are historical.

## OCP25-J10-003

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayInputStream(new byte[]{1,2,3});System.out.print(s.skip(2)+":"+s.read());
}
}
```

- A. `2:2`
- B. `3:-1`
- C. `0:1`
- D. `2:3`

---


## OCP25-J10-003

**Correct answer: D — 2:3**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
skip(2) advances past bytes 1 and 2 and reports two skipped bytes. read returns byte 3 as int. A reads the last skipped byte; B skips all three; C assumes skip is ineffective.

### Пояснение (Русский)
skip(2) проходит байты 1 и 2 и сообщает два пропущенных байта. read возвращает 3 как int. A читает последний пропущенный байт; B пропускает все три; C считает skip неэффективным.

**Verification expectation:** "2:3"; normal completion.

---


## OCP25-J10-006

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayOutputStream();s.write(257);System.out.print(s.toByteArray()[0]);
}
}
```

- A. `0`
- B. `1`
- C. `257`
- D. `-1`

---


## OCP25-J10-006

**Correct answer: B — 1**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayOutputStream.html)

### Explanation (English)
write(int) writes only the low eight bits: 257 is 0x101, so byte 0x01 is stored and prints 1. C retains all int bits; D confuses the value with 0xFF; A incorrectly discards the low byte along with the high bits.

### Пояснение (Русский)
write(int) пишет только младшие восемь бит: 257 = 0x101, сохраняется 0x01 и печатается 1. C сохраняет все биты int; D путает значение с 0xFF; A ошибочно отбрасывает младший байт вместе со старшими.

**Verification expectation:** "1"; normal completion.

---


## OCP25-J10-007

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayOutputStream();s.write(65);byte[] b=s.toByteArray();b[0]=66;System.out.print(s.toString(UTF_8));
}
}
```

- A. `65`
- B. `AB`
- C. `A`
- D. `B`

---


## OCP25-J10-007

**Correct answer: C — A**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 ByteArrayOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayOutputStream.html)

### Explanation (English)
toByteArray returns a separate copy. Changing b[0] to 66 cannot modify the internal byte 65. UTF-8 decoding yields A. A prints a numeric representation; B treats the copied array mutation as an additional append; D assumes the returned array aliases the internal buffer.

### Пояснение (Русский)
toByteArray возвращает отдельную копию. Изменение b[0] на 66 не меняет внутренний байт 65. UTF-8 декодирует A. A печатает число; B трактует изменение копии как добавление в буфер; D предполагает общую ссылку на внутренний буфер.

**Verification expectation:** "A"; normal completion.

---


## OCP25-J10-008

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new ByteArrayOutputStream();s.write(65);s.reset();s.write(66);System.out.print(s.toString(UTF_8));
}
}
```

- A. `A`
- B. `IOException`
- C. `B`
- D. `AB`

---


## OCP25-J10-008

**Correct answer: C — B**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayOutputStream.html)

### Explanation (English)
reset clears the accumulated byte count, not the usability of the stream. The following write stores 66, decoded as B. A ignores the second write; B assumes reset closes the stream; D ignores reset.

### Пояснение (Русский)
reset сбрасывает количество накопленных байтов, не пригодность потока. Затем записывается 66, декодируется B. A игнорирует вторую запись; B считает reset закрытием; D игнорирует reset.

**Verification expectation:** "B"; normal completion.

---


## OCP25-J10-009

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new ByteArrayInputStream(new byte[]{1,2,3});var b=new ByteArrayOutputStream();System.out.print(a.transferTo(b)+":"+b.size());
}
}
```

- A. `1:3`
- B. `3:0`
- C. `Compilation fails`
- D. `3:3`

---


## OCP25-J10-009

**Correct answer: D — 3:3**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 InputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/InputStream.html)

### Explanation (English)
transferTo copies all three remaining bytes into b and returns the transferred count as long. b.size is 3, yielding 3:3. A assumes a single-byte transfer; B assumes no data is written; C overlooks the API.

### Пояснение (Русский)
transferTo копирует три оставшихся байта в b и возвращает количество как long. b.size равен 3: итог 3:3. A предполагает перенос одного байта; B предполагает отсутствие записи; C игнорирует API.

**Verification expectation:** "3:3"; normal completion.

---


## OCP25-J10-013

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var w=new StringWriter();w.write(65);w.append("BC");System.out.print(w.toString());
}
}
```

- A. `BC`
- B. `Compilation fails`
- C. `ABC`
- D. `65BC`

---


## OCP25-J10-013

**Correct answer: C — ABC**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 StringWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/StringWriter.html)

### Explanation (English)
write(int) stores the low 16 bits as one char, so 65 is A. append adds BC to the same writer; toString gives ABC. A drops A; B rejects the valid methods; D confuses write with numeric print.

### Пояснение (Русский)
write(int) сохраняет младшие 16 бит как char: 65 — A. append добавляет BC к тому же writer; toString даёт ABC. A теряет A; B отклоняет методы; D путает write с числовым print.

**Verification expectation:** "ABC"; normal completion.

---


## OCP25-J10-014

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var w=new StringWriter();w.append((CharSequence)null);System.out.print(w);
}
}
```

- A. `No output`
- B. `NullPointerException`
- C. `Compilation fails`
- D. `null`

---


## OCP25-J10-014

**Correct answer: D — null**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 Writer API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Writer.html)

### Explanation (English)
The cast selects append(CharSequence); a null argument is represented by four characters n,u,l,l. The StringWriter object itself is nonnull. A assumes no-op; B confuses null content with null receiver; C rejects a valid overload.

### Пояснение (Русский)
Cast выбирает append(CharSequence); null-аргумент представляется четырьмя символами n,u,l,l. Сам StringWriter не null. A предполагает no-op; B путает null-содержимое с null-receiver; C отклоняет допустимую перегрузку.

**Verification expectation:** "null"; normal completion.

---


## OCP25-J10-023

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var w=new OutputStreamWriter(b,UTF_16BE)){w.write("A");}System.out.print(b.size());
}
}
```

- A. `4`
- B. `IOException`
- C. `2`
- D. `1`

---


## OCP25-J10-023

**Correct answer: C — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 OutputStreamWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/OutputStreamWriter.html)

### Explanation (English)
UTF-16BE encodes A as 00 41 without a BOM. The size is 2 after close. A includes a nonexistent BOM; B assumes encoding ASCII in UTF-16BE fails; D treats the encoding as UTF-8.

### Пояснение (Русский)
UTF-16BE кодирует A как 00 41 без BOM. После close размер 2. A включает несуществующий BOM; B предполагает сбой кодирования ASCII; D применяет UTF-8.

**Verification expectation:** "2"; normal completion.

---


## OCP25-J10-024

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var w=new StringWriter();try(var b=new BufferedWriter(w)){b.write("A");b.newLine();}System.out.print(w.toString().equals("A"+System.lineSeparator()));
}
}
```

- A. `The result depends on the platform line separator`
- B. `IOException`
- C. `true`
- D. `false`

---


## OCP25-J10-024

**Correct answer: C — true**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedWriter.html)

### Explanation (English)
newLine writes the platform line separator, and close flushes to StringWriter. The comparison uses that same separator, so it is true even if the separator is not LF. A ignores that both sides use the same separator; B predicts a nonexistent I/O error; D assumes a different terminator.

### Пояснение (Русский)
newLine пишет платформенный разделитель строк, close сбрасывает в StringWriter. Сравнение использует тот же разделитель, поэтому true даже если разделитель не LF. A игнорирует, что обе стороны используют один разделитель; B предсказывает отсутствующий I/O-сбой; D предполагает другой разделитель.

**Verification expectation:** "true"; normal completion.

---


## OCP25-J10-025

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var w=new StringWriter();try(var p=new PrintWriter(w)){p.print(65);}System.out.print(w);
}
}
```

- A. `A`
- B. `No output`
- C. `IOException`
- D. `65`

---


## OCP25-J10-025

**Correct answer: D — 65**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 PrintWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintWriter.html)

### Explanation (English)
print(int) formats the decimal text 65, unlike write(int) which writes a character. Closing completes output and StringWriter.toString exposes it. A uses character semantics; B ignores the written text; C assumes PrintWriter propagates a checked write error here.

### Пояснение (Русский)
print(int) форматирует десятичный текст 65, в отличие от write(int), пишущего символ. Close завершает вывод, StringWriter.toString показывает его. A использует символьную семантику; B игнорирует запись; C предполагает checked-ошибку записи через PrintWriter здесь.

**Verification expectation:** "65"; normal completion.

---

