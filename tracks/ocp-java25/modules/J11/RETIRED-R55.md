# Retired R5.5 — J11

Historical only, baseline a77d013b922da265de4d08a124cb03205547933c.

## OCP25-J11-005

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires java.base; requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: 7`
- B. `Compilation fails`
- C. `Module resolution fails`
- D. `Output: 0`

---

## OCP25-J11-005

**Correct answer: A — Output: 7**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
An explicit plain requires java.base is legal; it is redundant with the implicit dependency. app also requires lib and lib exports p, so the output is 7. B mistakes redundancy for duplication; C ignores the resolvable graph; D ignores f's return.

### Пояснение (Русский)
Явный обычный requires java.base допустим, он избыточен относительно неявной зависимости. app также требует lib, lib экспортирует p, вывод 7. B путает избыточность с дублем; C игнорирует разрешимый граф; D игнорирует return f.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

```json
[
  {
    "id": "OCP25-J11-005",
    "questionId": "OCP25-J11-005",
    "files": {
      "src/lib/module-info.java": "module lib {exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires java.base; requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "--module-path",
          "out",
          "-m",
          "app/a.Main"
        ],
        "stdout": "7",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J11-006

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib; requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-006

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
app repeats requires lib in its descriptor. A module name may not occur in multiple requires directives. D is the compile-time failure; A and B assume the invalid descriptor compiles; C treats module-source-path as classpath. Remove one directive.

### Пояснение (Русский)
app повторяет requires lib в descriptor. Имя модуля нельзя указывать в нескольких requires. D — ошибка компиляции; A и B предполагают успешную компиляцию недопустимого descriptor; C трактует module-source-path как classpath. Удалите дубль.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-006",
    "questionId": "OCP25-J11-006",
    "files": {
      "src/lib/module-info.java": "module lib {exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib; requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-007

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p; exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-007

**Correct answer: C — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
lib contains duplicate exports p directives. The compiler rejects repeated exports of the same package. C is correct; A and D defer or ignore this source-level restriction; B assumes the descriptor is not compiled. One exports p is sufficient.

### Пояснение (Русский)
lib содержит повторные exports p. Компилятор отклоняет повторный экспорт одного пакета. C верно; A и D откладывают или игнорируют ограничение исходника; B считает descriptor некомпилируемым как часть проекта. Достаточно одного exports p.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-007",
    "questionId": "OCP25-J11-007",
    "files": {
      "src/lib/module-info.java": "module lib {exports p; exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-009

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {requires lib; exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `The code throws at runtime`
- D. `The module descriptor is ignored`

---

## OCP25-J11-009

**Correct answer: A — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
lib requires itself, an invalid self-dependency. A is correct; B and C assume the descriptor is valid until runtime; D ignores the named-module compilation. No requires directive is needed for access within the same module.

### Пояснение (Русский)
lib требует сам себя — недопустимая самозависимость. A верно; B,C считают descriptor допустимым до runtime; D игнорирует компиляцию named module. Для доступа внутри собственного модуля requires не нужен.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-009",
    "questionId": "OCP25-J11-009",
    "files": {
      "src/lib/module-info.java": "module lib {requires lib; exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-010

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires missing;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-010

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
app requires missing, which is not observable in the supplied source path or standard modules. Compilation rejects the missing required dependency. D correct; A,B defer resolution too late; C ignores the descriptor. An unused required dependency still must be observable.

### Пояснение (Русский)
app требует missing, который отсутствует в доступном source path и стандартных модулях. Компиляция отклоняет отсутствующую обязательную зависимость. D верно; A,B откладывают resolution слишком поздно; C игнорирует descriptor. Даже неиспользуемая requires-зависимость должна быть наблюдаема.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-010",
    "questionId": "OCP25-J11-010",
    "files": {
      "src/lib/module-info.java": "module lib {exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires missing;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-011

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports absent;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-011

**Correct answer: C — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
lib exports absent, but no such package is declared in lib. C correct: the export is invalid at compile time, even if app never refers to it. A,D incorrectly postpone or ignore checking; B treats module-info as unused text.

### Пояснение (Русский)
lib экспортирует absent, но такого пакета в lib нет. C верно: экспорт недопустим при компиляции, даже если app не обращается к нему. A,D откладывают или игнорируют проверку; B считает module-info неиспользуемым текстом.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-011",
    "questionId": "OCP25-J11-011",
    "files": {
      "src/lib/module-info.java": "module lib {exports absent;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-012

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.class.getModule().getName());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: p`
- B. `Output: lib`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-012

**Correct answer: B — Output: lib**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
p.Api is defined in lib; calling getModule on its Class object returns that defining module, whose name is lib. A confuses module name with a package name; C ignores valid accessibility; D ignores the provided modules.

### Пояснение (Русский)
p.Api определён в lib; getModule у Class возвращает определяющий модуль с именем lib. A путает имя модуля с именем пакета; C игнорирует допустимый доступ; D игнорирует предоставленные модули.

**Verification expectation:** javac: zero exit; java: stdout "lib".

---

```json
[
  {
    "id": "OCP25-J11-012",
    "questionId": "OCP25-J11-012",
    "files": {
      "src/lib/module-info.java": "module lib {exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.class.getModule().getName());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "--module-path",
          "out",
          "-m",
          "app/a.Main"
        ],
        "stdout": "lib",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J11-013

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(Main.class.getModule().isNamed());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: true`
- B. `Compilation fails`
- C. `Module resolution fails`
- D. `Output: false`

---

## OCP25-J11-013

**Correct answer: A — Output: true**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
Main is compiled under app's descriptor and launched via -m app/a.Main, so its module is named. A true; B,C ignore the valid build and launch; D assumes classpath/unnamed semantics.

### Пояснение (Русский)
Main скомпилирован под descriptor app и запущен через -m app/a.Main, поэтому модуль named. A верно; B,C игнорируют корректную сборку и запуск; D предполагает classpath/unnamed-семантику.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

```json
[
  {
    "id": "OCP25-J11-013",
    "questionId": "OCP25-J11-013",
    "files": {
      "src/lib/module-info.java": "module lib {exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(Main.class.getModule().isNamed());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "--module-path",
          "out",
          "-m",
          "app/a.Main"
        ],
        "stdout": "true",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J11-014

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(Main.class.getModule().canRead(p.Api.class.getModule()));}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Module resolution fails`
- C. `Output: false`
- D. `Output: true`

---

## OCP25-J11-014

**Correct answer: D — Output: true**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
canRead tests the read edge from the receiver module to the argument. app explicitly requires lib, so it returns true. A,B ignore the valid graph; C assumes the reverse direction or absence of a read edge.

### Пояснение (Русский)
canRead проверяет read edge от модуля receiver к аргументу. app явно требует lib, поэтому true. A,B игнорируют корректный граф; C предполагает обратное направление или отсутствие read edge.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

```json
[
  {
    "id": "OCP25-J11-014",
    "questionId": "OCP25-J11-014",
    "files": {
      "src/lib/module-info.java": "module lib {exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(Main.class.getModule().canRead(p.Api.class.getModule()));}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "--module-path",
          "out",
          "-m",
          "app/a.Main"
        ],
        "stdout": "true",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J11-019

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p; exports q;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(q.Hidden.f());}}
```

**src/lib/q/Hidden.java**

```java
package q; public class Hidden {public static int f(){return 7;}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Module resolution fails`
- B. `Output: 0`
- C. `Output: 7`
- D. `Compilation fails`

---

## OCP25-J11-019

**Correct answer: C — Output: 7**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
lib exports both p and q and app requires lib. The public q.Hidden.f is accessible and returns 7. A,D ignore the valid graph/access; B changes the actual return value.

### Пояснение (Русский)
lib экспортирует p и q, app требует lib. Public q.Hidden.f доступен и возвращает 7. A,D игнорируют корректный граф и доступ; B меняет фактический return.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

```json
[
  {
    "id": "OCP25-J11-019",
    "questionId": "OCP25-J11-019",
    "files": {
      "src/lib/module-info.java": "module lib {exports p; exports q;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(q.Hidden.f());}}",
      "src/lib/q/Hidden.java": "package q; public class Hidden {public static int f(){return 7;}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "--module-path",
          "out",
          "-m",
          "app/a.Main"
        ],
        "stdout": "7",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J11-020

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(Main.class.getModule().getDescriptor().name());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: a`
- B. `Output: app`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-020

**Correct answer: B — Output: app**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
The descriptor belongs to app because Main is defined there. getDescriptor().name() returns app, not the package a. A confuses module name with package name; C,D wrongly reject the valid modular launch.

### Пояснение (Русский)
Descriptor принадлежит app, поскольку Main определён там. getDescriptor().name() возвращает app, не пакет a. A путает имя модуля с пакетом; C,D ошибочно отклоняют допустимый запуск.

**Verification expectation:** javac: zero exit; java: stdout "app".

---

```json
[
  {
    "id": "OCP25-J11-020",
    "questionId": "OCP25-J11-020",
    "files": {
      "src/lib/module-info.java": "module lib {exports p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(Main.class.getModule().getDescriptor().name());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": false
      },
      {
        "argv": [
          "java",
          "--module-path",
          "out",
          "-m",
          "app/a.Main"
        ],
        "stdout": "app",
        "fail": false
      }
    ]
  }
]
```

## OCP25-J11-025

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
open module lib {opens p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int f(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `The code throws at runtime`
- D. `The module descriptor is ignored`

---

## OCP25-J11-025

**Correct answer: A — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L2 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
The open modifier already opens all packages. An explicit opens directive inside an open module is forbidden. A correct; B,C wrongly assume redundant opens is legal; D ignores the descriptor. Explicit exports remain allowed.

### Пояснение (Русский)
Модификатор open уже открывает все пакеты. Явная opens внутри open module запрещена. A верно; B,C считают повторное opens допустимым; D игнорирует descriptor. Явные exports при этом разрешены.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-025",
    "questionId": "OCP25-J11-025",
    "files": {
      "src/lib/module-info.java": "open module lib {opens p;}",
      "src/lib/p/Api.java": "package p; public class Api {public static int f(){return 7;}}",
      "src/app/module-info.java": "module app {requires lib;}",
      "src/app/a/Main.java": "package a; public class Main {public static void main(String[] args) throws Exception {}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,lib"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-047

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/api/module-info.java**

```java
module api {exports api;}
```

**src/api/api/S.java**

```java
package api; public interface S {int n();}
```

**src/provider/module-info.java**

```java
module provider {requires api; provides api.S with impl.Missing;} 
```

**src/provider/impl/Provider.java**

```java
package impl; public class Provider implements api.S {public Provider(){} public int n(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires api; uses api.S;}
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().orElseThrow().n());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `ServiceLoader always repairs the descriptor`
- B. `Only a runtime error is possible`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-047

**Correct answer: C — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L2 · **Reference:** JLS 7.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.4)

### Explanation (English)
The provides directive names impl.Missing, which is not declared in the supplied provider module. javac cannot resolve the provider type. C correct; A assumes automatic class generation; B,D wrongly postpone the missing source type to runtime.

### Пояснение (Русский)
Provides именует impl.Missing, которого нет в provider-модуле. javac не разрешает тип provider. C верно; A предполагает автоматическую генерацию класса; B,D откладывают отсутствующий тип до runtime.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-047",
    "questionId": "OCP25-J11-047",
    "files": {
      "src/api/module-info.java": "module api {exports api;}",
      "src/api/api/S.java": "package api; public interface S {int n();}",
      "src/provider/module-info.java": "module provider {requires api; provides api.S with impl.Missing;} ",
      "src/provider/impl/Provider.java": "package impl; public class Provider implements api.S {public Provider(){} public int n(){return 7;}}",
      "src/app/module-info.java": "module app {requires api; uses api.S;}",
      "src/app/a/Main.java": "package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().orElseThrow().n());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,api,provider"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-048

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/api/module-info.java**

```java
module api {exports api;}
```

**src/api/api/S.java**

```java
package api; public interface S {int n();}
```

**src/provider/module-info.java**

```java
module provider {requires api; provides api.S with impl.Provider;}
```

**src/provider/impl/Provider.java**

```java
package impl; public class Provider implements api.S {public Provider(){} public int n(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires api; uses api.S; uses api.S;}
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().orElseThrow().n());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Only a runtime error is possible`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `ServiceLoader always repairs the descriptor`

---

## OCP25-J11-048

**Correct answer: B — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L2 · **Reference:** JLS 7.7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.3)

### Explanation (English)
The descriptor repeats uses api.S. Multiple uses directives for the same service are forbidden, so B correct. A,C assume the duplicate is checked only at runtime or accepted; D assumes ServiceLoader normalizes invalid source.

### Пояснение (Русский)
Descriptor повторяет uses api.S. Несколько uses для одного сервиса запрещены, B верно. A,C предполагают runtime-проверку или принятие дубля; D считает ServiceLoader нормализатором недопустимого исходника.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-048",
    "questionId": "OCP25-J11-048",
    "files": {
      "src/api/module-info.java": "module api {exports api;}",
      "src/api/api/S.java": "package api; public interface S {int n();}",
      "src/provider/module-info.java": "module provider {requires api; provides api.S with impl.Provider;}",
      "src/provider/impl/Provider.java": "package impl; public class Provider implements api.S {public Provider(){} public int n(){return 7;}}",
      "src/app/module-info.java": "module app {requires api; uses api.S; uses api.S;}",
      "src/app/a/Main.java": "package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().orElseThrow().n());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,api,provider"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

## OCP25-J11-049

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

**src/api/module-info.java**

```java
module api {exports api;}
```

**src/api/api/S.java**

```java
package api; public interface S {int n();}
```

**src/provider/module-info.java**

```java
module provider {requires api; provides api.S with impl.Provider; provides api.S with impl.Provider;}
```

**src/provider/impl/Provider.java**

```java
package impl; public class Provider implements api.S {public Provider(){} public int n(){return 7;}}
```

**src/app/module-info.java**

```java
module app {requires api; uses api.S;}
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().orElseThrow().n());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `ServiceLoader always repairs the descriptor`
- D. `Only a runtime error is possible`

---

## OCP25-J11-049

**Correct answer: A — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L2 · **Reference:** JLS 7.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.4)

### Explanation (English)
Two separate provides directives name the same service. The descriptor must use one directive with a comma-separated list of distinct provider classes when multiple providers are needed. A correct; B,D assume duplicate directives are valid; C invents automatic repair.

### Пояснение (Русский)
Две отдельные provides именуют один сервис. Для нескольких provider нужна одна директива со списком разных классов через запятую. A верно; B,D считают дубли допустимыми; C придумывает автоматическое исправление.

**Verification expectation:** javac: nonzero exit.

---

```json
[
  {
    "id": "OCP25-J11-049",
    "questionId": "OCP25-J11-049",
    "files": {
      "src/api/module-info.java": "module api {exports api;}",
      "src/api/api/S.java": "package api; public interface S {int n();}",
      "src/provider/module-info.java": "module provider {requires api; provides api.S with impl.Provider; provides api.S with impl.Provider;}",
      "src/provider/impl/Provider.java": "package impl; public class Provider implements api.S {public Provider(){} public int n(){return 7;}}",
      "src/app/module-info.java": "module app {requires api; uses api.S;}",
      "src/app/a/Main.java": "package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().orElseThrow().n());}}"
    },
    "steps": [
      {
        "argv": [
          "javac",
          "--release",
          "25",
          "--module-source-path",
          "src",
          "-d",
          "out",
          "-m",
          "app,api,provider"
        ],
        "stdout": null,
        "fail": true
      }
    ]
  }
]
```

