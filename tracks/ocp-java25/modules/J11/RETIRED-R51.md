# R5.1 — Retired J11 examples

Supplementary only; old cases historical.

## OCP25-J11-054

Given the files and commands shown, which statement is correct? (Select one.)

**Test.java**

```java
public class Test {public static void main(String[] args){System.out.print("OK");}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
jar --create --file app.jar --main-class Test -C out .
jar --list --file app.jar
```

- A. `jar --list executes Test.`
- B. `jar --list resolves JPMS dependencies.`
- C. `jar --list creates a runtime image.`
- D. `jar --list displays archive entries.`

---


## OCP25-J11-054

**Correct answer: D — jar --list displays archive entries.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L1 · **Reference:** Java SE 25 jar (https://docs.oracle.com/en/java/javase/25/docs/specs/man/jar.html)

### Explanation (English)
jar --list enumerates archive contents such as Test.class. It does not load or execute the main method. D correct; A confuses listing with launch; B with dependency analysis; C with runtime linking.

### Пояснение (Русский)
jar --list перечисляет содержимое архива, например Test.class. Main не загружается и не выполняется. D верно; A путает listing с запуском; B — с анализом зависимостей; C — с runtime linking.

**Verification expectation:** javac: zero exit; jar: zero exit; jar: contains "Test.class".

---


## OCP25-J11-058

Given the files and commands shown, which statement is correct? (Select one.)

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
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
jdeps --module-path out --print-module-deps --module app
```

- A. `The command downloads missing dependencies.`
- B. `The command executes app/a.Main.`
- C. `The command produces a JAR containing all classes.`
- D. `The dependency output can inform jlink --add-modules.`

---


## OCP25-J11-058

**Correct answer: D — The dependency output can inform jlink --add-modules.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L3 · **Reference:** Java SE 25 jdeps (https://docs.oracle.com/en/java/javase/25/docs/specs/man/jdeps.html)

### Explanation (English)
--print-module-deps prints the module dependency list; it can help choose roots for jlink, but is not a universal proof of every dynamic dependency. D correct; A assumes a dependency downloader; B assumes execution; C confuses analysis with packaging.

### Пояснение (Русский)
--print-module-deps печатает список зависимостей модулей; он помогает выбрать roots для jlink, но не доказывает все динамические зависимости. D верно; A предполагает загрузку зависимостей; B — выполнение; C путает анализ с упаковкой.

**Verification expectation:** javac: zero exit; jdeps: contains "lib".

---


## OCP25-J11-060

Given the files and commands shown, which statement is correct? (Select one.)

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
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `-m adds an exports directive.`
- B. `The -m option launches a named module and main class.`
- C. `-m extracts a JAR.`
- D. `-m compiles source files.`

---


## OCP25-J11-060

**Correct answer: B — The -m option launches a named module and main class.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L2 · **Reference:** Java SE 25 java (https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html)

### Explanation (English)
java --module-path out -m app/a.Main selects the named module app and its entry class a.Main. B correct; A describes --add-exports; C describes jar extraction; D describes javac or source-file launching, not this modular class launch.

### Пояснение (Русский)
java --module-path out -m app/a.Main выбирает named module app и entry class a.Main. B верно; A описывает --add-exports; C — извлечение jar; D — javac или source-file launch, не этот запуск модульного класса.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

