# Retired R5.5 — J12

Historical only, baseline 10a9ec46e7abb11e9c5fc076dc32090895c7354e.

## OCP25-J12-003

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
BiFunction<Integer,Integer,Integer> f=(_,b)->b+1;System.out.print(f.apply(3,4));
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

## OCP25-J12-003

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
BiFunction still takes two arguments; unnamed first parameter discards 3, b=4 produces 5. This lambda syntax is final since 22, legal in 25 without preview. C correct; A,D accept standard 21 incorrectly; B denies legal 25.

### Пояснение (Русский)
BiFunction всё ещё принимает два аргумента; unnamed первый игнорирует 3, b=4 даёт 5. Синтаксис стабилен с 22, допустим в 25 без preview. C верно; A,D ошибочно принимают standard 21; B отвергает 25.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "5".

---

```json
[
  {
    "id": "OCP25-J12-003",
    "questionId": "OCP25-J12-003",
    "files": {
      "Test.java": "import java.util.*;\nimport java.util.function.*;\nimport java.util.stream.*;\nimport java.util.concurrent.*;\nimport java.util.concurrent.atomic.*;\nimport java.time.*;\nimport java.io.*;\nimport java.nio.file.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nBiFunction<Integer,Integer,Integer> f=(_,b)->b+1;System.out.print(f.apply(3,4));\n}\n}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "21",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": true
      },
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "5",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-011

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
System.out.print(Stream.of(2,3,4).gather(Gatherers.windowFixed(2)).count());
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

## OCP25-J12-011

**Correct answer: A — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP485 (https://openjdk.org/jeps/485)

### Explanation (English)
The API is missing in release 21, available in 25. windowFixed(2) emits [2,3] and partial [4], so count is 2. A correct; B,C accept 21 incorrectly; D rejects 25. Count is windows, not original elements.

### Пояснение (Русский)
API отсутствует в release 21, доступен в 25. windowFixed(2) выдаёт [2,3] и частичное [4], count=2. A верно; B,C ошибочно принимают 21; D отвергает 25. Считаются окна, не исходные элементы.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "2".

---

```json
[
  {
    "id": "OCP25-J12-011",
    "questionId": "OCP25-J12-011",
    "files": {
      "Test.java": "import java.util.*;\nimport java.util.function.*;\nimport java.util.stream.*;\nimport java.util.concurrent.*;\nimport java.util.concurrent.atomic.*;\nimport java.time.*;\nimport java.io.*;\nimport java.nio.file.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Stream.of(2,3,4).gather(Gatherers.windowFixed(2)).count());\n}\n}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "21",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": true
      },
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "2",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-019

Using JDK 25 javac with --release 21 and --release 25, both without preview, which compilation result is correct? (Select one.)

```java
import module java.base;
class Test {public static void main(String[] a){System.out.print(List.of(4).getFirst());}}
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

## OCP25-J12-019

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** 7.5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5.5)

### Explanation (English)
Single-module import declarations are final in Java 25 (JEP 511), not standard Java 21. In 25 java.base exports java.util, so List is available and getFirst returns 4. C correct; A,D accept 21 syntax; B rejects legal 25. The getFirst API itself already exists in 21.

### Пояснение (Русский)
Single-module import declarations стабильны в Java 25 (JEP 511), не standard 21. В 25 java.base экспортирует java.util, List доступен, getFirst=4. C верно; A,D принимают syntax 21; B отвергает 25. Сам getFirst уже существует в 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "4".

---

```json
[
  {
    "id": "OCP25-J12-019",
    "questionId": "OCP25-J12-019",
    "files": {
      "Test.java": "import module java.base;\nclass Test {public static void main(String[] a){System.out.print(List.of(4).getFirst());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "21",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": true
      },
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "4",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-022

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
int n=3; void main(){System.out.print(n+1);}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 4`
- B. `Compilation fails`
- C. `Output: 3`
- D. `Compilation succeeds; launch fails`

---

## OCP25-J12-022

**Correct answer: A — Output: 4**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
The field n=3 belongs to the implicitly declared class, whose instance is constructed before instance main runs. n+1 prints 4. A correct; B denies fields in compact source; C ignores addition; D wrongly assumes no instance can be constructed.

### Пояснение (Русский)
n=3 принадлежит implicitly declared class, экземпляр создаётся до instance main. n+1 печатает 4. A верно; B запрещает поля compact source; C игнорирует сложение; D считает создание экземпляра невозможным.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4".

---

```json
[
  {
    "id": "OCP25-J12-022",
    "questionId": "OCP25-J12-022",
    "files": {
      "Test.java": "int n=3; void main(){System.out.print(n+1);}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "4",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-023

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
int twice(int x){return x*2;} void main(){System.out.print(twice(3));}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation succeeds; launch fails`
- B. `Output: 6`
- C. `Compilation fails`
- D. `Output: 3`

---

## OCP25-J12-023

**Correct answer: B — Output: 6**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.3)

### Explanation (English)
The compact compilation unit can contain multiple member methods. The candidate main invokes the instance helper twice(3), returning 6. B correct; A rejects valid launch; C bans helpers; D ignores multiplication.

### Пояснение (Русский)
Compact compilation unit может содержать несколько member methods. Candidate main вызывает instance helper twice(3), возвращает 6. B верно; A отклоняет запуск; C запрещает helper; D игнорирует умножение.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "6".

---

```json
[
  {
    "id": "OCP25-J12-023",
    "questionId": "OCP25-J12-023",
    "files": {
      "Test.java": "int twice(int x){return x*2;} void main(){System.out.print(twice(3));}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "6",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-024

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
void main(){IO.println("A");}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: null`
- B. `Compilation succeeds; launch fails`
- C. `Output: A`
- D. `Compilation fails`

---

## OCP25-J12-024

**Correct answer: C — Output: A**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** @IO (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/IO.html)

### Explanation (English)
java.lang.IO is a Java 25 API and java.lang public types are implicitly imported. IO.println writes A followed by a line separator. C correct; A invents null; B denies a candidate instance main; D applies older API availability.

### Пояснение (Русский)
java.lang.IO — API Java 25, public types java.lang импортируются неявно. IO.println пишет A и line separator. C верно; A придумывает null; B отрицает candidate instance main; D применяет старую доступность API.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

```json
[
  {
    "id": "OCP25-J12-024",
    "questionId": "OCP25-J12-024",
    "files": {
      "Test.java": "void main(){IO.println(\"A\");}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "A",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-026

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
void f(){}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation succeeds; launch fails`
- B. `Output: 0`
- C. `Output: null`
- D. `Compilation fails`

---

## OCP25-J12-026

**Correct answer: D — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 8.1.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.8)

### Explanation (English)
The helper f is not named main, so the implicitly declared class has no candidate main. This violates the compact compilation unit requirement. D correct; A applies ordinary-class validity; B,C invent output despite no launchable source.

### Пояснение (Русский)
Helper f не называется main, implicitly declared class не имеет candidate main. Нарушено требование compact compilation unit. D верно; A применяет допустимость обычного класса; B,C придумывают вывод без launchable source.

**Verification expectation:** javac release 25: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J12-026",
    "questionId": "OCP25-J12-026",
    "files": {
      "Test.java": "void f(){}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J12-028

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {protected static void main(){System.out.print("A");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: null`
- B. `Output: A`
- C. `Compilation fails`
- D. `Compilation succeeds; launch fails`

---

## OCP25-J12-028

**Correct answer: B — Output: A**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
Java 25 accepts void main with no parameters and protected, package or public access. Here main is static, so no instance is needed. B prints A; A invents null; C,D apply older public String[] requirements.

### Пояснение (Русский)
Java 25 допускает void main без параметров с protected, package или public access. Здесь main static, экземпляр не нужен. B печатает A; A придумывает null; C,D применяют старое требование public String[].

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

```json
[
  {
    "id": "OCP25-J12-028",
    "questionId": "OCP25-J12-028",
    "files": {
      "Test.java": "class Test {protected static void main(){System.out.print(\"A\");}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "A",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-029

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {void main(String[] args){System.out.print(args.length);}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: null`
- B. `Output: 0`
- C. `Compilation fails`
- D. `Compilation succeeds; launch fails`

---

## OCP25-J12-029

**Correct answer: B — Output: 0**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
The nonprivate instance void main(String[]) is a candidate. Default no-arg constructor creates an instance; the launcher passes an empty argument array when no arguments are given. B=0; A assumes null; C,D reject legal instance launch.

### Пояснение (Русский)
Nonprivate instance void main(String[]) — candidate. Default no-arg constructor создаёт экземпляр; launcher передаёт пустой массив без аргументов. B=0; A предполагает null; C,D отклоняют instance launch.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0".

---

```json
[
  {
    "id": "OCP25-J12-029",
    "questionId": "OCP25-J12-029",
    "files": {
      "Test.java": "class Test {void main(String[] args){System.out.print(args.length);}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "0",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-032

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {private Test(){} static void main(){System.out.print("S");}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: S`
- B. `Compilation fails`
- C. `Compilation succeeds; launch fails`
- D. `Output: 0`

---

## OCP25-J12-032

**Correct answer: A — Output: S**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
Static no-arg void main is a candidate and invokes without creating Test. The private constructor is irrelevant to launch. A S correct; B rejects legal class; C incorrectly requires an instance constructor; D invents default output.

### Пояснение (Русский)
Static no-arg void main — candidate, вызывается без создания Test. Private constructor не влияет на запуск. A S верно; B отвергает класс; C требует instance constructor; D придумывает default output.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "S".

---

```json
[
  {
    "id": "OCP25-J12-032",
    "questionId": "OCP25-J12-032",
    "files": {
      "Test.java": "class Test {private Test(){} static void main(){System.out.print(\"S\");}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "S",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-034

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {int main(){return 1;}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 0`
- B. `Compilation succeeds; launch fails`
- C. `Compilation fails`
- D. `Output: 1`

---

## OCP25-J12-034

**Correct answer: B — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
int main() is a legal ordinary method but does not meet the candidate main void return requirement. Compile succeeds, launch fails. B correct; A,D assume the launcher executes a nonvoid main; C wrongly requires every class to have a candidate.

### Пояснение (Русский)
int main() — допустимый обычный метод, но не удовлетворяет void return candidate main. Компиляция успешна, запуск падает. B верно; A,D считают launcher вызывающим nonvoid main; C требует candidate от каждого класса.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J12-034",
    "questionId": "OCP25-J12-034",
    "files": {
      "Test.java": "class Test {int main(){return 1;}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J12-035

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import module java.base;
class Test {static void main(){System.out.print(Stream.of(1,2).count());}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: 0`
- B. `Compilation succeeds; launch fails`
- C. `Output: 2`
- D. `Compilation fails`

---

## OCP25-J12-035

**Correct answer: C — Output: 2**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 7.5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5.5)

### Explanation (English)
java.base exports java.util.stream, so the module import makes Stream's simple name available. Stream.of(1,2).count=2; static no-arg main is valid in 25. C correct; A ignores input; B denies a launch candidate; D rejects valid module import.

### Пояснение (Русский)
java.base экспортирует java.util.stream, module import открывает simple name Stream. Stream.of(1,2).count=2; static no-arg main допустим в 25. C верно; A игнорирует вход; B отрицает candidate; D отвергает module import.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

```json
[
  {
    "id": "OCP25-J12-035",
    "questionId": "OCP25-J12-035",
    "files": {
      "Test.java": "import module java.base;\nclass Test {static void main(){System.out.print(Stream.of(1,2).count());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "2",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-039

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
import module java.base; import module java.sql;
class Test {static void main(){System.out.print(java.util.Date.class.getModule().getName());}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation succeeds; launch fails`
- B. `Output: java.base`
- C. `Compilation fails`
- D. `Output: java.sql`

---

## OCP25-J12-039

**Correct answer: B — Output: java.base**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 6.5.5.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.5.2)

### Explanation (English)
The fully qualified name java.util.Date identifies the java.base class directly. No simple-name ambiguity needs resolving; static main prints java.base. B correct; A invents launch failure; C applies ambiguity to qualified access; D chooses java.sql.Date.

### Пояснение (Русский)
Полное имя java.util.Date прямо определяет класс java.base. Не нужно разрешать неоднозначность simple name; static main печатает java.base. B верно; A придумывает launch failure; C применяет ambiguity к qualified access; D выбирает java.sql.Date.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.base".

---

```json
[
  {
    "id": "OCP25-J12-039",
    "questionId": "OCP25-J12-039",
    "files": {
      "Test.java": "import module java.base; import module java.sql;\nclass Test {static void main(){System.out.print(java.util.Date.class.getModule().getName());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "java.base",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J12-040

Compile and, only if compilation succeeds, launch with the shown commands. What happens on JDK 25? (Select one.)

```java
class Test {static void main(){System.out.print(List.of(1));}}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Compilation succeeds; launch fails`
- B. `Output: null`
- C. `Compilation fails`
- D. `Output: [1]`

---

## OCP25-J12-040

**Correct answer: C — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.3)

### Explanation (English)
An ordinary compilation unit implicitly imports java.lang public types, not every exported java.base package. List is in java.util and no import or qualification is given. C correct; A,B,D assume compilation succeeds. Add import java.util.List or import module java.base.

### Пояснение (Русский)
Обычная compilation unit неявно импортирует public types java.lang, не все exported packages java.base. List находится в java.util, import или qualification нет. C верно; A,B,D предполагают компиляцию. Добавьте import java.util.List или import module java.base.

**Verification expectation:** javac release 25: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J12-040",
    "questionId": "OCP25-J12-040",
    "files": {
      "Test.java": "class Test {static void main(){System.out.print(List.of(1));}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J12-042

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
Integer a=null;int n=1;System.out.print(n==1||a>0);
}
}
```

```sh
javac --release 25 -encoding UTF-8 -d out Test.java
java -cp out Test
```

- A. `Output: false`
- B. `Throws NullPointerException`
- C. `Compilation fails`
- D. `Output: true`

---

## OCP25-J12-042

**Correct answer: D — Output: true**

**Topic:** Cross-domain combined problems · **Difficulty:** L2

**Reference:** 15.24 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.24)

### Explanation (English)
The left operand n==1 is true, so conditional OR never evaluates a>0. Unboxing null would throw only if that operand were evaluated. D correct; A misreads OR, B ignores short-circuiting, C confuses valid unboxing conversion with runtime failure.

### Пояснение (Русский)
Левая часть n==1 истинна, поэтому || не вычисляет a>0. Распаковка null вызвала бы исключение лишь при вычислении этой части. D верно; A неверно вычисляет OR, B игнорирует short-circuit, C смешивает допустимую конверсию с ошибкой выполнения.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "true".

---

```json
[
  {
    "id": "OCP25-J12-042",
    "questionId": "OCP25-J12-042",
    "files": {
      "Test.java": "import java.util.*;\nimport java.util.function.*;\nimport java.util.stream.*;\nimport java.util.concurrent.*;\nimport java.util.concurrent.atomic.*;\nimport java.time.*;\nimport java.io.*;\nimport java.nio.file.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nInteger a=null;int n=1;System.out.print(n==1||a>0);\n}\n}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "-encoding",
          "UTF-8",
          "-d",
          "out",
          "Test.java"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "-cp",
          "out",
          "Test"
        ],
        "stdout": "true",
        "fail": false
      }
    ]
  }
]
```

