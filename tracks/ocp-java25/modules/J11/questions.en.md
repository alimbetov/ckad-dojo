# J11 — 70 English questions

Fresh isolated JDK25 workspace for each question. Read the source files and exact commands. Select one answer.

## OCP25-J11-001

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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

- A. `Output: 7`
- B. `Compilation fails`
- C. `Module resolution fails`
- D. `Output: 0`

---

## OCP25-J11-002

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {}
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
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-003

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
module app {}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
```

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-004

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
module app {}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(String.class.getModule().getName());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: 0`
- B. `Output: java.base`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-005

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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

## OCP25-J11-006

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-007

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
```

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-008

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {requires app; exports p;}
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
```

- A. `The module descriptor is ignored`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `The code throws at runtime`

---

## OCP25-J11-009

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `The code throws at runtime`
- D. `The module descriptor is ignored`

---

## OCP25-J11-010

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-011

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
```

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-012

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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

- A. `Output: 0`
- B. `Output: lib`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-013

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
- D. `Output: 0`

---

## OCP25-J11-014

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
- C. `Output: 0`
- D. `Output: true`

---

## OCP25-J11-015

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.class.getModule().canRead(Main.class.getModule()));}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Module resolution fails`
- B. `Output: 0`
- C. `Output: false`
- D. `Compilation fails`

---

## OCP25-J11-016

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; class Api {public static int f(){return 7;}}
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
```

- A. `The module descriptor is ignored`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `The code throws at runtime`

---

## OCP25-J11-017

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {static int f(){return 7;}}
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
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `The code throws at runtime`
- D. `The module descriptor is ignored`

---

## OCP25-J11-018

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(q.Hidden.f());}}
```

**src/lib/q/Hidden.java**

```java
package q; public class Hidden {public static int f(){return 7;}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-019

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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

## OCP25-J11-020

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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

- A. `Output: 0`
- B. `Output: app`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-021

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p to app;}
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

- A. `Output: 7`
- B. `Compilation fails`
- C. `Module resolution fails`
- D. `Output: 0`

---

## OCP25-J11-022

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p to other;}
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
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-023

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {opens p;}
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
```

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-024

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
open module lib {}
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
```

- A. `The module descriptor is ignored`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `The code throws at runtime`

---

## OCP25-J11-025

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `The code throws at runtime`
- D. `The module descriptor is ignored`

---

## OCP25-J11-026

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {private static int n=7;public static int f(){return n;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var c=Class.forName("p.Api");var f=c.getDeclaredField("n");System.out.print(f.trySetAccessible());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Module resolution fails`
- C. `Output: 0`
- D. `Output: false`

---

## OCP25-J11-027

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {opens p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {private static int n=7;public static int f(){return n;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var c=Class.forName("p.Api");var f=c.getDeclaredField("n");System.out.print(f.trySetAccessible());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Module resolution fails`
- B. `Output: 0`
- C. `Output: true`
- D. `Compilation fails`

---

## OCP25-J11-028

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {opens p to app;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {private static int n=7;public static int f(){return n;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var c=Class.forName("p.Api");var f=c.getDeclaredField("n");System.out.print(f.trySetAccessible());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: 0`
- B. `Output: true`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-029

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
module lib {opens p to other;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {private static int n=7;public static int f(){return n;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var c=Class.forName("p.Api");var f=c.getDeclaredField("n");System.out.print(f.trySetAccessible());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: false`
- B. `Compilation fails`
- C. `Module resolution fails`
- D. `Output: 0`

---

## OCP25-J11-030

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

**src/lib/module-info.java**

```java
open module lib {}
```

**src/lib/p/Api.java**

```java
package p; public class Api {private static int n=7;public static int f(){return n;}}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var c=Class.forName("p.Api");var f=c.getDeclaredField("n");System.out.print(f.trySetAccessible());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Module resolution fails`
- C. `Output: 0`
- D. `Output: true`

---

## OCP25-J11-031

Which statement is correct? (Select one.)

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
module app {requires mid;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

**src/mid/module-info.java**

```java
module mid {requires lib; exports q;}
```

**src/mid/q/Mid.java**

```java
package q; public class Mid {public static int f(){return p.Api.f();}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,mid,lib
```

- A. `Output: 7`
- B. `Runtime access alone fixes the code`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-032

Which statement is correct? (Select one.)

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
module app {requires mid;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

**src/mid/module-info.java**

```java
module mid {requires transitive lib; exports q;}
```

**src/mid/q/Mid.java**

```java
package q; public class Mid {public static int f(){return p.Api.f();}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,mid,lib
java --module-path out -m app/a.Main
```

- A. `Module resolution fails`
- B. `Output: 7`
- C. `Compilation fails`
- D. `Output: 0`

---

## OCP25-J11-033

Which statement is correct? (Select one.)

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
module app {requires mid; requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

**src/mid/module-info.java**

```java
module mid {requires lib; exports q;}
```

**src/mid/q/Mid.java**

```java
package q; public class Mid {public static int f(){return p.Api.f();}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,mid,lib
java --module-path out -m app/a.Main
```

- A. `Output: 7`
- B. `Compilation fails`
- C. `Output: 0`
- D. `Module resolution fails`

---

## OCP25-J11-034

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
module app {requires static lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.f());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out --add-modules lib -m app/a.Main
```

- A. `Compilation fails`
- B. `Module resolution fails`
- C. `Output: 0`
- D. `Output: 7`

---

## OCP25-J11-035

Compile the two named modules with the shown javac command. If compilation succeeds, run app/a.Main when a launch command is shown. What happens? (Select one.)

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
module app {requires static lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(ModuleLayer.boot().findModule("lib").isPresent());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Module resolution fails`
- B. `Output: 0`
- C. `Output: false`
- D. `Compilation fails`

---

## OCP25-J11-036

Which statement is correct? (Select one.)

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

- A. `Provider package must be exported`
- B. `Output: 7`
- C. `Compilation fails`
- D. `Output: 0`

---

## OCP25-J11-037

Which statement is correct? (Select one.)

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
module app {requires api;} 
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){try{ServiceLoader.load(S.class);}catch(java.util.ServiceConfigurationError e){System.out.print("E");}}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Output: E`
- B. `Compilation fails`
- C. `Output: 0`
- D. `Provider package must be exported`

---

## OCP25-J11-038

Which statement is correct? (Select one.)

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
module provider {requires api;}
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
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().isEmpty());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Output: 0`
- C. `Provider package must be exported`
- D. `Output: true`

---

## OCP25-J11-039

Which statement is correct? (Select one.)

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
package impl; public class Provider implements api.S {private Provider(){}public int n(){return 7;}}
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
```

- A. `ServiceLoader always repairs the descriptor`
- B. `Only a runtime error is possible`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-040

Which statement is correct? (Select one.)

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
package impl; public class Provider {public Provider(){}public int n(){return 7;}}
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
```

- A. `Only a runtime error is possible`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `ServiceLoader always repairs the descriptor`

---

## OCP25-J11-041

Which statement is correct? (Select one.)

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
package impl; public class Provider {private Provider(){} public static api.S provider(){return ()->8;}}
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

- A. `Output: 8`
- B. `Compilation fails`
- C. `Output: 0`
- D. `Provider package must be exported`

---

## OCP25-J11-042

Which statement is correct? (Select one.)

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
package impl; public class Provider {public static String provider(){return "x";}}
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
```

- A. `Compilation succeeds`
- B. `ServiceLoader always repairs the descriptor`
- C. `Only a runtime error is possible`
- D. `Compilation fails`

---

## OCP25-J11-043

Which statement is correct? (Select one.)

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
module provider {requires api; provides api.S with impl.Provider, impl.Other;}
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
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).stream().count());}}
```

**src/provider/impl/Other.java**

```java
package impl; public class Other implements api.S {public int n(){return 8;}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Output: 0`
- B. `Provider package must be exported`
- C. `Output: 2`
- D. `Compilation fails`

---

## OCP25-J11-044

Which statement is correct? (Select one.)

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
module app {requires api; uses api.S;}
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).stream().findFirst().orElseThrow().type().getSimpleName());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Provider package must be exported`
- B. `Output: Provider`
- C. `Compilation fails`
- D. `Output: 0`

---

## OCP25-J11-045

Which statement is correct? (Select one.)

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
module app {requires api; uses api.S;}
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){var l=ServiceLoader.load(S.class);System.out.print(l.findFirst().orElseThrow()==l.findFirst().orElseThrow());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Output: true`
- B. `Compilation fails`
- C. `Output: 0`
- D. `Provider package must be exported`

---

## OCP25-J11-046

Which statement is correct? (Select one.)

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
module app {requires api; uses api.S;}
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){var l=ServiceLoader.load(S.class);var a=l.findFirst().orElseThrow();l.reload();System.out.print(a==l.findFirst().orElseThrow());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Output: 0`
- C. `Provider package must be exported`
- D. `Output: false`

---

## OCP25-J11-047

Which statement is correct? (Select one.)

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
```

- A. `ServiceLoader always repairs the descriptor`
- B. `Only a runtime error is possible`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-048

Which statement is correct? (Select one.)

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
```

- A. `Only a runtime error is possible`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `ServiceLoader always repairs the descriptor`

---

## OCP25-J11-049

Which statement is correct? (Select one.)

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
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `ServiceLoader always repairs the descriptor`
- D. `Only a runtime error is possible`

---

## OCP25-J11-050

Which statement is correct? (Select one.)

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
module app {requires api; uses api.S;}
```

**src/app/a/Main.java**

```java
package a; import api.S; import java.util.ServiceLoader; public class Main {public static void main(String[] args){System.out.print(ServiceLoader.load(S.class).findFirst().orElseThrow().getClass().getModule().getName());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,api,provider
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Output: 0`
- C. `Provider package must be exported`
- D. `Output: provider`

---

## OCP25-J11-051

Given the files and commands shown, which statement is correct? (Select one.)

**Test.java**

```java
public class Test {public static void main(String[] args){System.out.print("OK");}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
jar --create --file app.jar --main-class Test -C out .
java -jar app.jar
```

- A. `java -jar requires a classpath argument.`
- B. `The archive cannot contain class files.`
- C. `The JAR runs and prints OK.`
- D. `A module-info.java file is mandatory.`

---

## OCP25-J11-052

Given the files and commands shown, which statement is correct? (Select one.)

**Test.java**

```java
public class Test {public static void main(String[] args){System.out.print("OK");}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
jar --create --file app.jar -C out .
java -jar app.jar
```

- A. `A JAR without module-info cannot be compiled.`
- B. `The launch fails because no main manifest attribute is set.`
- C. `The launch automatically chooses Test.`
- D. `javac creates the main manifest.`

---

## OCP25-J11-053

Given the files and commands shown, which statement is correct? (Select one.)

**Test.java**

```java
public class Test {public static void main(String[] args){System.out.print("OK");}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
jar --create --file app.jar --main-class Test -C out .
java -cp app.jar Test
```

- A. `Classpath launch prints OK.`
- B. `Classpath launch requires module-info.`
- C. `The Main-Class attribute prevents -cp.`
- D. `The command runs jar instead of Test.`

---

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

## OCP25-J11-055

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
jar --create --file lib.jar -C out/lib .
jar --describe-module --file lib.jar
```

- A. `The descriptor cannot contain exports.`
- B. `The JAR tool only displays manifest attributes.`
- C. `The descriptor reports exports p.`
- D. `The JAR is necessarily unnamed.`

---

## OCP25-J11-056

Given the files and commands shown, which statement is correct? (Select one.)

**p/A.java**

```java
package p; public class A {}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out p/A.java
jar --create --file sample-lib-1.0.jar -C out .
jar --describe-module --file sample-lib-1.0.jar
```

- A. `Automatic modules cannot contain classes.`
- B. `Without a descriptor it can be an automatic module on the module path.`
- C. `Every JAR is an explicit module.`
- D. `A manifest Main-Class is required for an automatic module.`

---

## OCP25-J11-057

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
jdeps --module-path out --module app
```

- A. `jdeps analyzes class/module dependencies.`
- B. `jdeps creates a custom runtime image.`
- C. `jdeps launches app/a.Main.`
- D. `jdeps compiles module-info.java.`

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

## OCP25-J11-059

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
jlink --module-path out --add-modules app --output image
image/bin/java -m app/a.Main
```

- A. `jlink never includes java.base.`
- B. `The image requires a separate full JDK to launch the linked app.`
- C. `jlink builds an image including the application's resolved dependencies.`
- D. `jlink only creates a source archive.`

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

## OCP25-J11-061

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {var e=new SQLException("bad","23000",42);System.out.print(e.getSQLState()+":"+e.getErrorCode());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Output: 23000:42`
- B. `Compilation fails`
- C. `Throws SQLException`
- D. `Output: 0`

---

## OCP25-J11-062

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {var e=new SQLException("A");e.setNextException(new SQLException("B"));System.out.print(e.getNextException().getMessage());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Throws SQLException`
- C. `Output: 0`
- D. `Output: B`

---

## OCP25-J11-063

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {System.out.print(new SQLTimeoutException() instanceof SQLTransientException);}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Throws SQLException`
- B. `Output: 0`
- C. `Output: true`
- D. `Compilation fails`

---

## OCP25-J11-064

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {System.out.print(new SQLIntegrityConstraintViolationException() instanceof SQLNonTransientException);}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Output: 0`
- B. `Output: true`
- C. `Compilation fails`
- D. `Throws SQLException`

---

## OCP25-J11-065

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {System.out.print(AutoCloseable.class.isAssignableFrom(Connection.class)+":"+AutoCloseable.class.isAssignableFrom(ResultSet.class));}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Output: true:true`
- B. `Compilation fails`
- C. `Throws SQLException`
- D. `Output: 0`

---

## OCP25-J11-066

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {System.out.print(Statement.class.isAssignableFrom(PreparedStatement.class)+":"+PreparedStatement.class.isAssignableFrom(CallableStatement.class));}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Throws SQLException`
- C. `Output: 0`
- D. `Output: true:true`

---

## OCP25-J11-067

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {System.out.print(Connection.class.getMethod("setAutoCommit",boolean.class).getReturnType().getName());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Throws SQLException`
- B. `Output: 0`
- C. `Output: void`
- D. `Compilation fails`

---

## OCP25-J11-068

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {System.out.print(Statement.class.getMethod("executeQuery",String.class).getReturnType().getSimpleName());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Output: 0`
- B. `Output: ResultSet`
- C. `Compilation fails`
- D. `Throws SQLException`

---

## OCP25-J11-069

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {System.out.print(Statement.class.getMethod("executeUpdate",String.class).getReturnType().getName());}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Output: int`
- B. `Compilation fails`
- C. `Throws SQLException`
- D. `Output: 0`

---

## OCP25-J11-070

Which statement is correct? (Select one.)

**Test.java**

```java
import java.sql.*; import java.util.*; class Test {public static void main(String[] args) throws Exception {DriverManager.getConnection("jdbc:dojo-no-provider:test");}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 -d out Test.java
java -cp out Test
```

- A. `Compilation fails`
- B. `Returns null`
- C. `Returns a live connection`
- D. `Throws SQLException`
