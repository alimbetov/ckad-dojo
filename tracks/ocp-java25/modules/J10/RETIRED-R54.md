# Retired R5.4 — J10

Historical only; source 28d0cd94ce2092070b1d8c44c81078f498439879. Same IDs now refer to revised tasks.

## OCP25-J10-010

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new StringReader("AB");System.out.print(s.read()+":"+s.read()+":"+s.read());
}
}
```

- A. `65:66:-1`
- B. `A:B:-1`
- C. `65:66:0`
- D. `Compilation fails`

---

## OCP25-J10-010

**Correct answer: A — 65:66:-1**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 StringReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/StringReader.html)

### Explanation (English)
Reader.read returns an int representing a UTF-16 code unit, not char. A and B have values 65 and 66; the exhausted reader returns -1. B assumes character formatting; C uses the wrong EOF sentinel; D rejects legal calls.

### Пояснение (Русский)
Reader.read возвращает int с кодовой единицей UTF-16, не char. A и B имеют значения 65 и 66; исчерпанный reader возвращает -1. B предполагает вывод символов; C использует неверный EOF; D отклоняет допустимые вызовы.

**Verification expectation:** "65:66:-1"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-010",
    "questionId": "OCP25-J10-010",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar s=new StringReader(\"AB\");System.out.print(s.read()+\":\"+s.read()+\":\"+s.read());\n}\n}",
    "stdout": "65:66:-1",
    "exception": null
  }
]
```

## OCP25-J10-017

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var r=new BufferedReader(new StringReader("\n"))){System.out.print(r.readLine().length()+":"+r.readLine());}
}
}
```

- A. `NullPointerException`
- B. `0:null`
- C. `1:null`
- D. `0:-1`

---

## OCP25-J10-017

**Correct answer: B — 0:null**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
The leading newline terminates a zero-character line, so length is 0. The next read sees EOF and returns null; concatenation renders 0:null. A incorrectly treats the first result as null; C includes the delimiter in length; D uses the byte-read EOF sentinel.

### Пояснение (Русский)
Начальный newline завершает строку без символов, length=0. Следующий read видит EOF и возвращает null; конкатенация даёт 0:null. A ошибочно считает первый результат null; C включает разделитель в длину; D использует EOF от байтового read.

**Verification expectation:** "0:null"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-017",
    "questionId": "OCP25-J10-017",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\ntry(var r=new BufferedReader(new StringReader(\"\\n\"))){System.out.print(r.readLine().length()+\":\"+r.readLine());}\n}\n}",
    "stdout": "0:null",
    "exception": null
  }
]
```

## OCP25-J10-018

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var r=new BufferedReader(new StringReader("a\nb"))){System.out.print(r.lines().count());}
}
}
```

- A. `3`
- B. `IOException`
- C. `2`
- D. `1`

---

## OCP25-J10-018

**Correct answer: C — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
lines emits a and b; the final unterminated line still counts. A invents an additional empty line; B rejects a valid source; D drops b because it lacks a final newline.

### Пояснение (Русский)
lines выдаёт a и b; последняя строка без разделителя тоже учитывается. A добавляет лишнюю пустую строку; B отклоняет допустимый источник; D теряет b без завершающего newline.

**Verification expectation:** "2"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-018",
    "questionId": "OCP25-J10-018",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\ntry(var r=new BufferedReader(new StringReader(\"a\\nb\"))){System.out.print(r.lines().count());}\n}\n}",
    "stdout": "2",
    "exception": null
  }
]
```

## OCP25-J10-019

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
try(var r=new BufferedReader(new StringReader("abc"))){r.mark(4);r.read();r.reset();System.out.print((char)r.read());}
}
}
```

- A. `b`
- B. `c`
- C. `IOException`
- D. `a`

---

## OCP25-J10-019

**Correct answer: D — a**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
mark(4) records the initial position with a four-character read-ahead limit. One read does not exceed it; reset returns to the initial position and the cast to char prints a. A ignores reset; B advances twice; C assumes the limit was exceeded.

### Пояснение (Русский)
mark(4) сохраняет начальную позицию с лимитом четырёх символов. Одно чтение не превышает лимит; reset возвращает начало, cast в char печатает a. A игнорирует reset; B проходит два символа; C считает лимит превышенным.

**Verification expectation:** "a"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-019",
    "questionId": "OCP25-J10-019",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\ntry(var r=new BufferedReader(new StringReader(\"abc\"))){r.mark(4);r.read();r.reset();System.out.print((char)r.read());}\n}\n}",
    "stdout": "a",
    "exception": null
  }
]
```

## OCP25-J10-021

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var w=new BufferedOutputStream(b,8)){w.write(65);}System.out.print(b.toString(UTF_8));
}
}
```

- A. `A`
- B. `No output`
- C. `65`
- D. `IOException`

---

## OCP25-J10-021

**Correct answer: A — A**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedOutputStream.html)

### Explanation (English)
Closing the buffered wrapper flushes its pending byte 65 before completing cleanup. The underlying ByteArrayOutputStream can still be inspected; UTF-8 yields A. B ignores close-time flush; C prints the numeric byte; D assumes close invalidates the memory buffer.

### Пояснение (Русский)
Закрытие buffered wrapper сбрасывает ожидающий байт 65 до завершения очистки. Нижележащий ByteArrayOutputStream можно прочитать; UTF-8 даёт A. B игнорирует flush при close; C печатает число; D считает, что close делает буфер памяти недоступным.

**Verification expectation:** "A"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-021",
    "questionId": "OCP25-J10-021",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar b=new ByteArrayOutputStream();try(var w=new BufferedOutputStream(b,8)){w.write(65);}System.out.print(b.toString(UTF_8));\n}\n}",
    "stdout": "A",
    "exception": null
  }
]
```

## OCP25-J10-026

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var w=new StringWriter();try(var p=new PrintWriter(w)){p.printf(Locale.US,"%.2f",1.5);}System.out.print(w);
}
}
```

- A. `1.50`
- B. `1,50`
- C. `1.5`
- D. `Compilation fails`

---

## OCP25-J10-026

**Correct answer: A — 1.50**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 PrintWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintWriter.html)

### Explanation (English)
The explicit US locale uses decimal point. %.2f formats two fractional digits, giving 1.50. B uses decimal comma; C omits required trailing zero; D rejects the locale-aware varargs overload.

### Пояснение (Русский)
Явная US-локаль использует точку. %.2f форматирует два дробных знака: 1.50. B использует запятую; C теряет завершающий ноль; D отклоняет locale-aware varargs-перегрузку.

**Verification expectation:** "1.50"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-026",
    "questionId": "OCP25-J10-026",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar w=new StringWriter();try(var p=new PrintWriter(w)){p.printf(Locale.US,\"%.2f\",1.5);}System.out.print(w);\n}\n}",
    "stdout": "1.50",
    "exception": null
  }
]
```

## OCP25-J10-033

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Path.of("a","b","c").subpath(0,2).equals(Path.of("a","b")));
}
}
```

- A. `The result depends on whether a/b exists`
- B. `true`
- C. `false`
- D. `IllegalArgumentException`

---

## OCP25-J10-033

**Correct answer: B — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
subpath includes begin index 0 and excludes end index 2, yielding a/b. The constructed comparison path is identical on the specified provider. A wrongly requires the paths to exist; C assumes an inclusive end; D assumes a valid range is invalid.

### Пояснение (Русский)
subpath включает индекс 0, исключает конечный 2, получаем a/b. Путь сравнения идентичен у заданного provider. A ошибочно требует существования путей; C включает конечный индекс; D считает допустимый диапазон недопустимым.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-033",
    "questionId": "OCP25-J10-033",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Path.of(\"a\",\"b\",\"c\").subpath(0,2).equals(Path.of(\"a\",\"b\")));\n}\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J10-035

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Path.of("a").resolve("b").equals(Path.of("a","b")));
}
}
```

- A. `false`
- B. `IOException`
- C. `The result depends on whether b exists`
- D. `true`

---

## OCP25-J10-035

**Correct answer: D — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
resolve(String) converts b into a relative path and appends it to a, yielding a/b. D true; A assumes replacement instead of joining; B assumes filesystem access; C incorrectly makes lexical resolution depend on existence.

### Пояснение (Русский)
resolve(String) превращает b в относительный путь и добавляет к a, получаем a/b. D верно; A предполагает замену вместо объединения; B предполагает файловый доступ; C ошибочно связывает лексическое разрешение с существованием файла.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-035",
    "questionId": "OCP25-J10-035",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Path.of(\"a\").resolve(\"b\").equals(Path.of(\"a\",\"b\")));\n}\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J10-037

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Path.of("a","b").resolveSibling("c").equals(Path.of("a","c")));
}
}
```

- A. `true`
- B. `false`
- C. `IOException`
- D. `The result depends on whether a/c exists`

---

## OCP25-J10-037

**Correct answer: A — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
resolveSibling uses the parent of a/b, namely a, then resolves c against it. The result is a/c. B assumes a/b/c; C assumes the paths must exist; D wrongly requires an existing sibling.

### Пояснение (Русский)
resolveSibling использует родителя a/b — a, затем разрешает c относительно него. Результат a/c. B предполагает a/b/c; C требует существования путей; D ошибочно требует существующего sibling.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-037",
    "questionId": "OCP25-J10-037",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Path.of(\"a\",\"b\").resolveSibling(\"c\").equals(Path.of(\"a\",\"c\")));\n}\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J10-040

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Path.of("abc").startsWith("a"));
}
}
```

- A. `The result depends on whether abc is a directory`
- B. `IOException`
- C. `false`
- D. `true`

---

## OCP25-J10-040

**Correct answer: C — false**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
Path.startsWith compares path components, not character prefixes. The one-component path abc does not start with a component a. A incorrectly depends on file attributes; B assumes disk access; D applies String.startsWith semantics.

### Пояснение (Русский)
Path.startsWith сравнивает компоненты пути, а не префиксы символов. Однокомпонентный путь abc не начинается компонентом a. A ошибочно зависит от атрибутов файла; B предполагает обращение к диску; D применяет семантику String.startsWith.

**Verification expectation:** "false"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-040",
    "questionId": "OCP25-J10-040",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Path.of(\"abc\").startsWith(\"a\"));\n}\n}",
    "stdout": "false",
    "exception": null
  }
]
```

## OCP25-J10-041

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Path.of("a","b").endsWith("b"));
}
}
```

- A. `false`
- B. `The result depends on whether b exists`
- C. `IOException`
- D. `true`

---

## OCP25-J10-041

**Correct answer: D — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
The final name component of a/b is b, so endsWith on the relative path b succeeds. A incorrectly requires whole-path equality; B incorrectly requires existence; C assumes filesystem access.

### Пояснение (Русский)
Последний компонент a/b — b, поэтому endsWith для относительного b успешен. A ошибочно требует равенства полных путей; B ошибочно требует существования; C предполагает файловый доступ.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-041",
    "questionId": "OCP25-J10-041",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Path.of(\"a\",\"b\").endsWith(\"b\"));\n}\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J10-047

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.createFile(p);Files.createFile(p);
}
}
```

- A. `FileAlreadyExistsException`
- B. `No output`
- C. `NoSuchFileException`
- D. `Compilation fails`

---

## OCP25-J10-047

**Correct answer: A — FileAlreadyExistsException**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The first createFile atomically creates a new empty file. The second attempts exclusive creation at the same path; it fails with FileAlreadyExistsException under the stated Linux provider. B assumes idempotent creation; C assumes absence; D ignores main's throws clause.

### Пояснение (Русский)
Первый createFile атомарно создаёт новый пустой файл. Второй пытается эксклюзивно создать файл по тому же пути; стандартный Linux provider выбрасывает FileAlreadyExistsException. B предполагает идемпотентность; C — отсутствие; D игнорирует throws у main.

**Verification expectation:** "" then FileAlreadyExistsException.

---

```json
[
  {
    "id": "OCP25-J10-047",
    "questionId": "OCP25-J10-047",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar p=Path.of(\"f\");Files.createFile(p);Files.createFile(p);\n}\n}",
    "stdout": "",
    "exception": "FileAlreadyExistsException"
  }
]
```

## OCP25-J10-048

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("a","b");Files.createDirectories(p);Files.createDirectories(p);System.out.print(Files.isDirectory(p));
}
}
```

- A. `true`
- B. `false`
- C. `FileAlreadyExistsException`
- D. `DirectoryNotEmptyException`

---

## OCP25-J10-048

**Correct answer: A — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
createDirectories creates both a and b as needed, and permits a target that already exists as a directory. Repeating succeeds; isDirectory returns true. B denies the successful creation; C confuses createDirectories with createDirectory; D confuses repeated creation with deleting a nonempty directory.

### Пояснение (Русский)
createDirectories создаёт a и b при необходимости и допускает уже существующий каталог назначения. Повтор успешен; isDirectory возвращает true. B отрицает создание; C путает createDirectories с createDirectory; D путает повторное создание с удалением непустого каталога.

**Verification expectation:** "true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-048",
    "questionId": "OCP25-J10-048",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar p=Path.of(\"a\",\"b\");Files.createDirectories(p);Files.createDirectories(p);System.out.print(Files.isDirectory(p));\n}\n}",
    "stdout": "true",
    "exception": null
  }
]
```

## OCP25-J10-049

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
Files.createDirectory(Path.of("a","b"));
}
}
```

- A. `Compilation fails`
- B. `NoSuchFileException`
- C. `No output`
- D. `FileAlreadyExistsException`

---

## OCP25-J10-049

**Correct answer: B — NoSuchFileException**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
createDirectory creates only the final directory and requires its parent to exist. In the fresh workspace a is missing, so the Linux provider throws NoSuchFileException. A ignores main's throws; C assumes automatic parent creation; D assumes the target already exists.

### Пояснение (Русский)
createDirectory создаёт только конечный каталог и требует существования родителя. В новой директории a отсутствует, Linux provider выбрасывает NoSuchFileException. A игнорирует throws у main; C предполагает автоматическое создание родителей; D считает цель существующей.

**Verification expectation:** "" then NoSuchFileException.

---

```json
[
  {
    "id": "OCP25-J10-049",
    "questionId": "OCP25-J10-049",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nFiles.createDirectory(Path.of(\"a\",\"b\"));\n}\n}",
    "stdout": "",
    "exception": "NoSuchFileException"
  }
]
```

## OCP25-J10-050

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"A");Files.copy(p,Path.of("g"));System.out.print(Files.readString(Path.of("g"))+":"+Files.exists(p));
}
}
```

- A. `NoSuchFileException`
- B. `Compilation fails`
- C. `A:true`
- D. `A:false`

---

## OCP25-J10-050

**Correct answer: C — A:true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
copy creates g containing A while leaving source f intact. Reading g returns A and exists(f) is true. A assumes a missing source/target despite successful operations; B rejects valid APIs; D confuses copy with move.

### Пояснение (Русский)
copy создаёт g с A и оставляет источник f. Чтение g даёт A, exists(f)=true. A предполагает отсутствие файла после успешных операций; B отклоняет API; D путает copy с move.

**Verification expectation:** "A:true"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-050",
    "questionId": "OCP25-J10-050",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar p=Path.of(\"f\");Files.writeString(p,\"A\");Files.copy(p,Path.of(\"g\"));System.out.print(Files.readString(Path.of(\"g\"))+\":\"+Files.exists(p));\n}\n}",
    "stdout": "A:true",
    "exception": null
  }
]
```

## OCP25-J10-053

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Files.deleteIfExists(Path.of("missing")));
}
}
```

- A. `false`
- B. `true`
- C. `NoSuchFileException`
- D. `NullPointerException`

---

## OCP25-J10-053

**Correct answer: A — false**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
deleteIfExists returns false when the target is absent. B would mean a deletion occurred; C describes delete rather than deleteIfExists in this fixture; D confuses a missing entry with a null path.

### Пояснение (Русский)
deleteIfExists возвращает false при отсутствии цели. B означало бы удаление; C описывает delete, а не deleteIfExists в данном примере; D путает отсутствующую запись с null-путём.

**Verification expectation:** "false"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-053",
    "questionId": "OCP25-J10-053",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Files.deleteIfExists(Path.of(\"missing\")));\n}\n}",
    "stdout": "false",
    "exception": null
  }
]
```

## OCP25-J10-060

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"a\nb\n");System.out.print(Files.readAllLines(p).size());
}
}
```

- A. `IOException`
- B. `2`
- C. `3`
- D. `1`

---

## OCP25-J10-060

**Correct answer: B — 2**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The contents have two terminated lines a and b. A final line separator does not itself produce a third empty line. B is correct; C counts a phantom trailing line; D merges the lines; A predicts a missing/error file despite successful write.

### Пояснение (Русский)
Содержимое имеет две завершённые строки a и b. Конечный разделитель сам по себе не создаёт третью пустую строку. B верно; C считает мнимую третью строку; D объединяет строки; A предполагает отсутствие/ошибку файла после записи.

**Verification expectation:** "2"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-060",
    "questionId": "OCP25-J10-060",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar p=Path.of(\"f\");Files.writeString(p,\"a\\nb\\n\");System.out.print(Files.readAllLines(p).size());\n}\n}",
    "stdout": "2",
    "exception": null
  }
]
```

## OCP25-J10-062

What is the result on JDK 25 with the default Linux file-system provider, in a fresh writable working directory? (Select one.)

```java
import java.io.*;
import java.nio.file.*;
import java.nio.file.attribute.*;
import java.util.*;
import static java.nio.charset.StandardCharsets.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Path.of("f");Files.writeString(p,"abc");var a=Files.readAttributes(p,BasicFileAttributes.class);System.out.print(a.isRegularFile()+":"+a.size());
}
}
```

- A. `false:3`
- B. `true:0`
- C. `IOException`
- D. `true:3`

---

## OCP25-J10-062

**Correct answer: D — true:3**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 BasicFileAttributes API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/attribute/BasicFileAttributes.html)

### Explanation (English)
The written f is a regular file containing three ASCII/UTF-8 bytes. The attributes return true and size 3. A misclassifies f; B ignores written bytes; C assumes an I/O failure despite the setup.

### Пояснение (Русский)
Записанный f — regular file с тремя байтами ASCII/UTF-8. Атрибуты дают true и size=3. A неверно классифицирует f; B игнорирует записанные байты; C предполагает I/O-сбой вопреки условиям.

**Verification expectation:** "true:3"; normal completion.

---

```json
[
  {
    "id": "OCP25-J10-062",
    "questionId": "OCP25-J10-062",
    "code": "import java.io.*;\nimport java.nio.file.*;\nimport java.nio.file.attribute.*;\nimport java.util.*;\nimport static java.nio.charset.StandardCharsets.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar p=Path.of(\"f\");Files.writeString(p,\"abc\");var a=Files.readAttributes(p,BasicFileAttributes.class);System.out.print(a.isRegularFile()+\":\"+a.size());\n}\n}",
    "stdout": "true:3",
    "exception": null
  }
]
```

