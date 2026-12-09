# J11 — 70 English questions

Fresh isolated JDK25 workspace for each question. Read the source files and exact commands. 62 single-answer and 8 multi-select; follow the individual instructions.

## OCP25-J11-001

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

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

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
java --module-path out -m app/a.Main
```

- A. `Readability and package exports are separate.`
- B. `The JVM grants ordinary access because Api is public.`
- C. `The descriptor is ignored.`
- D. `Compilation fails.`
- E. `requires lib automatically exports p.`

---

## OCP25-J11-003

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
module app {}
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

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-004

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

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

- A. `The code cannot use String without an import.`
- B. `The output is java.base.`
- C. `String belongs to module app.`
- D. `Every named module must explicitly declare requires java.base.`
- E. `Named modules implicitly require java.base.`

---

## OCP25-J11-005

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p to app;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/mid/module-info.java**

```java
module mid {requires transitive lib; exports q;}
```

**src/mid/q/Marker.java**

```java
package q; public class Marker {public static int value(){return 2;}}
```

**src/app/module-info.java**

```java
module app {requires mid;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.value()+q.Marker.value());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,mid,lib
java --module-path out -m app/a.Main
```

- A. `Output: 9`
- B. `Compilation fails`
- C. `Module resolution fails`
- D. `Output: 7`

---

## OCP25-J11-006

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p to mid;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/mid/module-info.java**

```java
module mid {requires transitive lib; exports q;}
```

**src/mid/q/Marker.java**

```java
package q; public class Marker {public static int value(){return 2;}}
```

**src/app/module-info.java**

```java
module app {requires mid;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.value());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,mid,lib
```

- A. `Output: 7`
- B. `Compilation fails`
- C. `Module resolution fails at launch`
- D. `Output: 0`

---

## OCP25-J11-007

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/mid/module-info.java**

```java
module mid {requires lib; exports q;}
```

**src/mid/q/Marker.java**

```java
package q; public class Marker {public static int value(){return 2;}}
```

**src/app/module-info.java**

```java
module app {requires mid;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.value());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,mid,lib --add-reads app=lib
java --module-path out --add-reads app=lib -m app/a.Main
```

- A. `Compilation fails`
- B. `Launch fails for unreadable lib`
- C. `Output: 7`
- D. `Output: 0`

---

## OCP25-J11-008

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
java --module-path out -m app/a.Main
```

- A. `The module descriptor is ignored`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `The code throws at runtime`

---

## OCP25-J11-009

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {opens p to app;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var c=Class.forName("p.Api");var f=c.getDeclaredField("secret");f.setAccessible(true);System.out.print(f.getInt(null));}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `InaccessibleObjectException`
- C. `Output: 7`
- D. `Output: 9`

---

## OCP25-J11-010

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.value()+":");try{var f=p.Api.class.getDeclaredField("secret");f.setAccessible(true);}catch(java.lang.reflect.InaccessibleObjectException e){System.out.print("X");}}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: 7:X`
- B. `Output: 7:`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-011

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/app/module-info.java**

```java
module app {requires static lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(ModuleLayer.boot().findModule("lib").isPresent());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out/app -m app/a.Main
```

- A. `Output: true`
- B. `Output: false`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-012

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/app/module-info.java**

```java
module app {requires static lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(ModuleLayer.boot().findModule("lib").isPresent()+":"+p.Api.value());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out --add-modules lib -m app/a.Main
```

- A. `Output: false:7`
- B. `NoClassDefFoundError`
- C. `Output: true:7`
- D. `Compilation fails`

---

## OCP25-J11-013

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print("start");}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out/app -m app/a.Main
```

- A. `Output: start`
- B. `Compilation fails`
- C. `NoClassDefFoundError after start`
- D. `Module resolution fails`

---

## OCP25-J11-014

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {}
```

**src/lib/p/Api.java**

```java
package p; public class Api {public static int value(){return 7;} private static int secret=9;}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.value());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib --add-exports lib/p=app
java --module-path out --add-exports lib/p=app -m app/a.Main
```

- A. `Output: 7`
- B. `Compilation fails`
- C. `IllegalAccessError`
- D. `Output: 0`

---

## OCP25-J11-015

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
package a; public class Main {public static void main(String[] args) throws Exception {System.out.print(p.Api.class.getModule().canRead(Main.class.getModule()));}}
```

Commands (fresh Linux JDK 25 workspace):

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Module resolution fails`
- B. `Output: true`
- C. `Output: false`
- D. `Compilation fails`

---

## OCP25-J11-016

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
java --module-path out -m app/a.Main
```

- A. `The module descriptor is ignored`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `The code throws at runtime`

---

## OCP25-J11-017

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Compilation succeeds`
- C. `The code throws at runtime`
- D. `The module descriptor is ignored`

---

## OCP25-J11-018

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

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-019

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Base.java**

```java
package p; public class Base {protected int n=7;}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main extends p.Base {int f(Main x){return x.n;} public static void main(String[] a){System.out.print(new Main().f(new Main()));}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `Output: 7`
- C. `IllegalAccessError`
- D. `Output: 0`

---

## OCP25-J11-020

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
module lib {exports p;}
```

**src/lib/p/Base.java**

```java
package p; public class Base {protected int n=7;}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main extends p.Base {int f(p.Base x){return x.n;} public static void main(String[] a){System.out.print(new Main().f(new Main()));}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
```

- A. `Output: 7`
- B. `IllegalAccessError at launch`
- C. `Compilation fails`
- D. `Output: 0`

---

## OCP25-J11-021

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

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

- A. `A qualified export exposes p to every named module.`
- B. `The export is specifically granted to app.`
- C. `The app module need not read lib.`
- D. `The class Api must become package-private.`
- E. `The output is 7.`

---

## OCP25-J11-022

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
java --module-path out -m app/a.Main
```

- A. `Compilation succeeds`
- B. `The code throws at runtime`
- C. `The module descriptor is ignored`
- D. `Compilation fails`

---

## OCP25-J11-023

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
java --module-path out -m app/a.Main
```

- A. `The code throws at runtime`
- B. `The module descriptor is ignored`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-024

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
java --module-path out -m app/a.Main
```

- A. `The module descriptor is ignored`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `The code throws at runtime`

---

## OCP25-J11-025

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/lib/module-info.java**

```java
open module lib {}
```

**src/lib/p/Api.java**

```java
package p; public class Api {private static int secret=9;}
```

**src/app/module-info.java**

```java
module app {requires lib;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var f=Class.forName("p.Api").getDeclaredField("secret");System.out.print(f.trySetAccessible()+":"+f.getInt(null));}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,lib
java --module-path out -m app/a.Main
```

- A. `Output: false:9`
- B. `Compilation fails`
- C. `IllegalAccessException`
- D. `Output: true:9`

---

## OCP25-J11-026

Which three statements are correct? (Choose three.) Compile first; launch only if compilation succeeds, where applicable.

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

- A. `exports p authorizes every private reflective access.`
- B. `trySetAccessible can report failure without throwing for this access restriction.`
- C. `Deep reflection would require an appropriate opens directive or runtime override.`
- D. `Public Api automatically exposes its private field.`
- E. `The output is false.`

---

## OCP25-J11-027

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
- B. `Output: false`
- C. `Output: true`
- D. `Compilation fails`

---

## OCP25-J11-028

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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

- A. `Output: false`
- B. `Output: true`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-029

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
- D. `Output: true`

---

## OCP25-J11-030

Compile the supplied modules, then launch only if compilation succeeds. Which result is correct? (Select one.)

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
- C. `Output: false`
- D. `Output: true`

---

## OCP25-J11-031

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
java --module-path out -m app/a.Main
```

- A. `Output: 7`
- B. `Runtime access alone fixes the code`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-032

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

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

- A. `requires transitive lib propagates readability through mid.`
- B. `exports q alone is sufficient to expose lib.`
- C. `The code only succeeds on the classpath.`
- D. `The output is 7.`
- E. `app must explicitly require lib in all cases.`

---

## OCP25-J11-033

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
- B. `Output: true`
- C. `Output: false`
- D. `Compilation fails`

---

## OCP25-J11-036

Which three statements are correct? (Choose three.) Compile first; launch only if compilation succeeds, where applicable.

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

- A. `Provider package impl must be exported.`
- B. `The consumer declares uses api.S.`
- C. `The provider declares provides api.S with impl.Provider.`
- D. `App must directly require provider.`
- E. `The output is 7.`

---

## OCP25-J11-037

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
- B. `Output: false`
- C. `Provider package must be exported`
- D. `Output: true`

---

## OCP25-J11-039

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
java --module-path out -m app/a.Main
```

- A. `ServiceLoader always repairs the descriptor`
- B. `Only a runtime error is possible`
- C. `Compilation fails`
- D. `Compilation succeeds`

---

## OCP25-J11-040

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
java --module-path out -m app/a.Main
```

- A. `Only a runtime error is possible`
- B. `Compilation fails`
- C. `Compilation succeeds`
- D. `ServiceLoader always repairs the descriptor`

---

## OCP25-J11-041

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

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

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
java --module-path out -m app/a.Main
```

- A. `ServiceLoader automatically converts String to api.S.`
- B. `The provider method return type must be assignable to api.S.`
- C. `The invalid provider is silently accepted at compilation.`
- D. `Compilation fails.`
- E. `The provider method may return any unrelated type.`

---

## OCP25-J11-043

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
- D. `Output: S`

---

## OCP25-J11-045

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
- C. `Output: false`
- D. `Provider package must be exported`

---

## OCP25-J11-046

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
- B. `Output: true`
- C. `Provider package must be exported`
- D. `Output: false`

---

## OCP25-J11-047

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/spi/module-info.java**

```java
module spi {exports s;}
```

**src/spi/s/S.java**

```java
package s; public interface S {String name();}
```

**src/provider/module-info.java**

```java
module provider {requires spi; provides s.S with impl.P;}
```

**src/provider/impl/P.java**

```java
package impl; public class P implements s.S {public P(){} public String name(){return "P";}}
```

**src/app/module-info.java**

```java
module app {requires spi; uses s.S;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var s=java.util.ServiceLoader.load(s.S.class).findFirst().orElseThrow();System.out.print(s.name());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,spi,provider
java --module-path out -m app/a.Main
```

- A. `Output: P`
- B. `Compilation fails`
- C. `ServiceConfigurationError`
- D. `NoSuchElementException`

---

## OCP25-J11-048

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/spi/module-info.java**

```java
module spi {exports s;}
```

**src/spi/s/S.java**

```java
package s; public interface S {String name();}
```

**src/provider/module-info.java**

```java
module provider {requires spi; provides s.S with impl.P;}
```

**src/provider/impl/P.java**

```java
package impl; public class P implements s.S {public P(){} public String name(){return "P";}}
```

**src/app/module-info.java**

```java
module app {requires spi; }
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {try{java.util.ServiceLoader.load(s.S.class);}catch(java.util.ServiceConfigurationError e){System.out.print("X");}}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,spi,provider
java --module-path out --add-modules provider -m app/a.Main
```

- A. `No output`
- B. `Output: X`
- C. `Compilation fails`
- D. `Module resolution fails`

---

## OCP25-J11-049

In a fresh isolated JDK 25 workspace, execute the shown commands in order, stopping if compilation fails. Which result is correct? (Select one.)

**src/spi/module-info.java**

```java
module spi {exports s;}
```

**src/spi/s/S.java**

```java
package s; public interface S {String name();}
```

**src/provider/module-info.java**

```java
module provider {requires spi; provides s.S with impl.P;}
```

**src/provider/impl/P.java**

```java
package impl; public class P {private P(){} public static s.S provider(){return ()->"F";}}
```

**src/app/module-info.java**

```java
module app {requires spi; uses s.S;}
```

**src/app/a/Main.java**

```java
package a; public class Main {public static void main(String[] args) throws Exception {var s=java.util.ServiceLoader.load(s.S.class).findFirst().orElseThrow();System.out.print(s.name());}}
```

Commands:

```sh
javac --release 25 --module-source-path src -d out -m app,spi,provider
java --module-path out -m app/a.Main
```

- A. `Compilation fails`
- B. `ServiceConfigurationError`
- C. `Output: F`
- D. `NoSuchElementException`

---

## OCP25-J11-050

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
- B. `Output: api`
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

Given the files and command in a fresh Linux JDK 25 workspace with no precompiled classes, which statement is correct? (Select one.)

**Main.java**

```java
class Main {public static void main(String[] args){System.out.print(Helper.value());}}
```

**Helper.java**

```java
class Helper {static int value(){return 8;}}
```

Commands:

```sh
java Main.java
```

- A. `The launcher prints 8 without a prior javac command.`
- B. `The launcher requires Helper.class to exist first.`
- C. `The launcher compiles Main.java but does not resolve Helper.java.`
- D. `The launcher creates a runnable JAR.`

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

Which two statements are correct? (Choose two.) Compile first; launch only if compilation succeeds, where applicable.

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

- A. `Every JAR automatically becomes an explicit named module.`
- B. `The same JAR on the classpath belongs to an unnamed module.`
- C. `A Main-Class attribute is necessary for an automatic module.`
- D. `jar --describe-module executes its classes.`
- E. `The JAR can be an automatic module on the module path.`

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

Given the files and command in a fresh Linux JDK 25 workspace with no precompiled classes, which statement is correct? (Select one.)

**app/Main.java**

```java
package app; public class Main {public static void main(String[] args){System.out.print(util.Helper.value()+":"+args[0]);}}
```

**util/Helper.java**

```java
package util; public class Helper {public static int value(){return 9;}}
```

Commands:

```sh
java app/Main.java X
```

- A. `The source launcher cannot resolve classes in other packages.`
- B. `The program prints 9:X.`
- C. `The argument X is interpreted as a source filename.`
- D. `A module descriptor is required.`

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

Given these files in a fresh Linux JDK 25 workspace with no precompiled classes, which statement is correct? (Select one.)

**Main.java**

```java
class Main {public static void main(String[] args){System.out.print(Helper.value());}}
```

**Helper.java**

```java
class Helper {static int value(){int _=1;return 8;}}
```

```sh
java --source 21 Main.java
```

- A. `The program prints 8 because the runtime is Java 25.`
- B. `The launcher ignores --source for dependent source files.`
- C. `Compilation during source launch fails because unnamed variables are not standard in source level 21.`
- D. `The program prints 21.`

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
- D. `Output: null:0`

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
- C. `Output: A`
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
- B. `Output: false`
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

- A. `Output: false`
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
- D. `Output: true:false`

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
- C. `Output: false:false`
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
- B. `Output: int`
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

- A. `Output: int`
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
