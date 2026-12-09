# J11 — Bilingual answers

## OCP25-J11-001

**Correct answer: A — Output: 7**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
app requires lib, so app reads lib; lib exports p, so public Api and f are accessible. Compilation and launch succeed, printing 7. B ignores both access conditions; C ignores the supplied module path; D changes f's literal return value.

Try changing `exports p;` to `exports p to app;`. Predict the result first.

The qualified export names app, which is the module making the call. app already reads lib, and Api.f is public. Both checks succeed and f returns 7.

### Пояснение (Русский)
Проверь доступ с двух сторон. В app строка requires lib делает модуль lib читаемым. В lib строка exports p делает публичный класс Api в пакете p доступным из app. Публичный метод f() возвращает 7, ответ A. Обе проверки компиляции проходят (B), модуль lib есть на указанном пути запуска (C), а тело метода явно возвращает 7 (D).

Замени `exports p;` на `exports p to app;` и предскажи результат.

Адресный экспорт разрешает доступ именно модулю app. Этот модуль уже читает lib, а класс Api и метод f объявлены public. Вызов разрешён и возвращает 7.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-002

**Correct answer: A, D — Readability and package exports are separate.; Compilation fails.**

**Topic:** JPMS fundamentals · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
requires supplies readability but lib has no exports p. A and D are true: public type visibility alone does not cross the module boundary. B ignores package accessibility; C ignores modular compilation; E falsely treats requires as an export.

Try changing `module lib {}` to `module lib { exports p; }`. Predict the result first.

The added directive makes package p accessible to app at compile time. The existing requires lib establishes readability. Now Main can call the public Api.f and print 7.

### Пояснение (Русский)
В app уже есть requires lib, но в lib отсутствует exports p. Поэтому исходник Main не может обратиться к p.Api. Верны A и D. Одного public у класса недостаточно (B). Компилятор учитывает module-info.java (C). Директиву экспорта задаёт владелец пакета, а requires со стороны потребителя её не создаёт (E).

Замени `module lib {}` на `module lib { exports p; }` и предскажи результат.

Директива exports открывает публичные типы пакета p для обычного обращения из app. Связь чтения уже задаёт requires lib. Теперь Main может вызвать публичный Api.f и напечатать 7.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-003

**Correct answer: C — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L3 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
lib exports p, but app has no requires lib; app cannot read lib. C is correct. A predicts runtime before successful compilation; B assumes classpath semantics despite module-source-path; D confuses an export with a read edge. Add requires lib to app.

Transfer exercise: `src/app/module-info.java: module app {} → module app {requires lib;}`. Predict compilation and execution first.

Readability is required in addition to exports.

### Пояснение (Русский)
lib экспортирует p, но app не объявляет requires lib и не читает lib. C верно. A предсказывает runtime до успешной компиляции; B применяет classpath вопреки module-source-path; D путает экспорт с read edge. Добавьте requires lib в app.

Практика: `src/app/module-info.java: module app {} → module app {requires lib;}`. Сначала предскажи компиляцию и выполнение.

Кроме exports требуется читаемость модуля.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-004

**Correct answer: B, E — The output is java.base.; Named modules implicitly require java.base.**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
Every named module implicitly requires java.base unless explicitly declared. String is in java.lang, implicitly imported into ordinary compilation units. B,E true; A ignores the implicit import; C confuses using a class with defining it; D incorrectly demands an explicit directive.

### Пояснение (Русский)
Каждый named module неявно требует java.base, если зависимость не объявлена явно. String находится в java.lang, неявно импортируемом в обычные compilation units. B,E верны; A игнорирует импорт; C путает использование класса с его определением; D ошибочно требует явную директиву.

**Verification expectation:** javac: zero exit; java: stdout "java.base".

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

## OCP25-J11-006

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
app repeats requires lib in its descriptor. A module name may not occur in multiple requires directives. D is the compile-time failure; A and B assume the invalid descriptor compiles; C treats module-source-path as classpath. Remove one directive.

### Пояснение (Русский)
app повторяет requires lib в descriptor. Имя модуля нельзя указывать в нескольких requires. D — ошибка компиляции; A и B предполагают успешную компиляцию недопустимого descriptor; C трактует module-source-path как classpath. Удалите дубль.

**Verification expectation:** javac: nonzero exit.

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

## OCP25-J11-008

**Correct answer: B — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L3 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
lib requires app and app requires lib, making a requires cycle. javac rejects cyclic dependence; B correct. C and D assume the cycle can be deferred until launch; A ignores module declarations. Extract shared API into a third module to remove a real cycle.

### Пояснение (Русский)
lib требует app, app требует lib — цикл requires. javac отклоняет циклическую зависимость; B верно. C,D предполагают перенос цикла на запуск; A игнорирует объявления модулей. В реальной архитектуре вынесите общий API в третий модуль.

**Verification expectation:** javac: nonzero exit.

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

## OCP25-J11-010

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
app requires missing, which is not observable in the supplied source path or standard modules. Compilation rejects the missing required dependency. D correct; A,B defer resolution too late; C ignores the descriptor. An unused required dependency still must be observable.

### Пояснение (Русский)
app требует missing, который отсутствует в доступном source path и стандартных модулях. Компиляция отклоняет отсутствующую обязательную зависимость. D верно; A,B откладывают resolution слишком поздно; C игнорирует descriptor. Даже неиспользуемая requires-зависимость должна быть наблюдаема.

**Verification expectation:** javac: nonzero exit.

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

## OCP25-J11-012

**Correct answer: B — Output: lib**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
p.Api is defined in lib; calling getModule on its Class object returns that defining module, whose name is lib. A confuses module name with a package name; C ignores valid accessibility; D ignores the provided modules.

### Пояснение (Русский)
p.Api определён в lib; getModule у Class возвращает определяющий модуль с именем lib. A путает имя модуля с именем пакета; C игнорирует допустимый доступ; D игнорирует предоставленные модули.

**Verification expectation:** javac: zero exit; java: stdout "lib".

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

## OCP25-J11-014

**Correct answer: D — Output: true**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
canRead tests the read edge from the receiver module to the argument. app explicitly requires lib, so it returns true. A,B ignore the valid graph; C assumes the reverse direction or absence of a read edge.

### Пояснение (Русский)
canRead проверяет read edge от модуля receiver к аргументу. app явно требует lib, поэтому true. A,B игнорируют корректный граф; C предполагает обратное направление или отсутствие read edge.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-015

**Correct answer: C — Output: false**

**Topic:** JPMS fundamentals · **Difficulty:** L3 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
The tested direction is lib→app, while requires establishes app→lib. Exports p does not create a reverse read edge, so false. A,D assume the valid graph is rejected; B wrongly treats readability as symmetric.

### Пояснение (Русский)
Проверяется направление lib→app, а requires устанавливает app→lib. Exports p не создаёт обратный read edge, поэтому false. A,D считают корректный граф недопустимым; B ошибочно считает readability симметричным.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-016

**Correct answer: B — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L3 · **Reference:** JLS 6.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.1)

### Explanation (English)
Although p is exported and readable, Api lacks public access. The package-private class cannot be referenced from package a. B correct; C,D assume the export replaces Java access modifiers; A ignores module compilation.

Transfer exercise: `src/lib/p/Api.java: package p; class Api → package p; public class Api`. Predict compilation and execution first.

Exporting a package does not make a package-private class public.

### Пояснение (Русский)
Хотя p экспортирован и читаем, Api не public. Package-private класс недоступен из пакета a. B верно; C,D предполагают, что экспорт заменяет Java access modifiers; A игнорирует модульную компиляцию.

Практика: `src/lib/p/Api.java: package p; class Api → package p; public class Api`. Сначала предскажи компиляцию и выполнение.

Экспорт пакета не делает package-private класс публичным.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-017

**Correct answer: A — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L3 · **Reference:** JLS 6.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.1)

### Explanation (English)
Api itself is public and accessible, but f has package access. app's package a is different from p, so the call is rejected. A correct; B,C incorrectly treat a public class as making all members public; D assumes module declarations are ignored.

Transfer exercise: `src/lib/p/Api.java: static int f() → public static int f()`. Predict compilation and execution first.

The member itself must be accessible.

### Пояснение (Русский)
Api public и доступен, но f имеет package access. Пакет a отличается от p, вызов отклоняется. A верно; B,C ошибочно считают все члены public-класса публичными; D предполагает игнорирование descriptor.

Практика: `src/lib/p/Api.java: static int f() → public static int f()`. Сначала предскажи компиляцию и выполнение.

Сам член класса должен быть доступен.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-018

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
The descriptor exports p, not q. Exports are per package and do not include siblings or subpackages. q.Hidden is inaccessible even though public. D correct; A,B assume package visibility is satisfied; C ignores the module boundary.

### Пояснение (Русский)
Descriptor экспортирует p, не q. Exports действует на конкретный пакет, не соседей или подпакеты. q.Hidden недоступен, хотя public. D верно; A,B считают пакет доступным; C игнорирует границу модуля.

**Verification expectation:** javac: nonzero exit.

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

## OCP25-J11-020

**Correct answer: B — Output: app**

**Topic:** JPMS fundamentals · **Difficulty:** L2 · **Reference:** Java SE 25 java.lang.Module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Module.html)

### Explanation (English)
The descriptor belongs to app because Main is defined there. getDescriptor().name() returns app, not the package a. A confuses module name with package name; C,D wrongly reject the valid modular launch.

### Пояснение (Русский)
Descriptor принадлежит app, поскольку Main определён там. getDescriptor().name() возвращает app, не пакет a. A путает имя модуля с пакетом; C,D ошибочно отклоняют допустимый запуск.

**Verification expectation:** javac: zero exit; java: stdout "app".

---

## OCP25-J11-021

**Correct answer: B, E — The export is specifically granted to app.; The output is 7.**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
exports p to app is a qualified export and app requires lib. B,E true. A incorrectly grants every module access; C omits the separate readability condition; D confuses export with package-private visibility. Public Api remains required.

Transfer exercise: `src/lib/module-info.java: exports p to app; → exports p to other;`. Predict compilation and execution first.

Qualified exports must name the actual consumer.

### Пояснение (Русский)
exports p to app — qualified export, app требует lib. B,E верны. A ошибочно открывает доступ всем модулям; C исключает отдельное readability; D путает export с package-private. Public Api по-прежнему необходим.

Практика: `src/lib/module-info.java: exports p to app; → exports p to other;`. Сначала предскажи компиляцию и выполнение.

Квалифицированный exports должен указывать фактического потребителя.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-022

**Correct answer: D — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
lib exports p only to other, not app. The qualified target may be unobservable, but app still cannot access p. D correct; A,B treat qualified exports as unqualified; C assumes classpath semantics. The compiler may warn about other, independently of the access error.

### Пояснение (Русский)
lib экспортирует p только other, не app. Qualified target может быть ненаблюдаемым, но app всё равно не получает доступ к p. D верно; A,B трактуют qualified export как общий; C применяет classpath. Компилятор может предупредить об other отдельно от ошибки доступа.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-023

**Correct answer: C — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
opens p authorizes reflective access, not ordinary source access to p.Api. app reads lib but the package is not exported. C correct; A,D wrongly assume opens suffices for compilation; B ignores the descriptor. Use exports p for ordinary API access.

Transfer exercise: `src/lib/module-info.java: opens p; → exports p;`. Predict compilation and execution first.

opens permits deep reflection, not ordinary compile-time access; exports permits access to public API.

### Пояснение (Русский)
opens p разрешает reflection, не обычный доступ из исходника к p.Api. app читает lib, но пакет не экспортирован. C верно; A,D ошибочно считают opens достаточным для компиляции; B игнорирует descriptor. Для обычного API нужен exports p.

Практика: `src/lib/module-info.java: opens p; → exports p;`. Сначала предскажи компиляцию и выполнение.

opens разрешает глубокую рефлексию, а не обычный доступ при компиляции; exports открывает публичный API.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-024

**Correct answer: B — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
open module lib opens its packages for reflection but does not automatically export them. Ordinary p.Api.f still needs exports p. B correct; C,D conflate open with exported; A ignores modular compilation.

### Пояснение (Русский)
open module lib открывает пакеты для reflection, но не экспортирует автоматически. Обычный p.Api.f требует exports p. B верно; C,D смешивают open и exported; A игнорирует модульную компиляцию.

**Verification expectation:** javac: nonzero exit.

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

## OCP25-J11-026

**Correct answer: B, C, E — trySetAccessible can report failure without throwing for this access restriction.; Deep reflection would require an appropriate opens directive or runtime override.; The output is false.**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4 · **Reference:** Java SE 25 java.lang.reflect.AccessibleObject (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/AccessibleObject.html)

### Explanation (English)
Class.forName locates Api and getDeclaredField finds private n. The module exports p but does not open it to app. trySetAccessible returns false rather than granting private access. B,C,E true; A,D wrongly infer deep reflection from public exports. setAccessible(true) would fail with InaccessibleObjectException here.

Transfer exercise: `src/lib/module-info.java: exports p; → exports p; opens p to app;`. Predict compilation and execution first.

Export alone does not authorize private reflection; a qualified opens does.

### Пояснение (Русский)
Class.forName находит Api, getDeclaredField — private n. Модуль экспортирует p, но не открывает его app. trySetAccessible возвращает false вместо private-доступа. B,C,E верны; A,D ошибочно выводят deep reflection из public exports. setAccessible(true) здесь привёл бы к InaccessibleObjectException.

Практика: `src/lib/module-info.java: exports p; → exports p; opens p to app;`. Сначала предскажи компиляцию и выполнение.

Одного exports недостаточно для доступа к private через рефлексию; qualified opens разрешает его.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-027

**Correct answer: C — Output: true**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** Java SE 25 java.lang.reflect.AccessibleObject (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/reflect/AccessibleObject.html)

### Explanation (English)
app reads lib; Class.forName and getDeclaredField locate the class and field without a direct source reference to p.Api. opens p permits deep reflection, so trySetAccessible returns true. A,D ignore the supplied graph and reflection contract; B incorrectly expects false.

### Пояснение (Русский)
app читает lib; Class.forName и getDeclaredField находят класс и поле без прямой ссылки на p.Api в исходнике. opens p разрешает deep reflection, trySetAccessible=true. A,D игнорируют граф и контракт reflection; B ошибочно ожидает false.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-028

**Correct answer: B — Output: true**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
opens p to app specifically authorizes app to perform deep reflection. The target field is private, but trySetAccessible succeeds under this opening. A incorrectly expects false; C,D confuse ordinary accessibility or module resolution with the reflection setup.

Transfer exercise: `src/lib/module-info.java: opens p to app; → opens p to other;`. Predict compilation and execution first.

The actual reflective caller must be included in qualified opens.

### Пояснение (Русский)
opens p to app разрешает deep reflection именно app. Поле private, но trySetAccessible успешен благодаря opens. A ошибочно ожидает false; C,D путают обычную доступность или resolution с настройкой reflection.

Практика: `src/lib/module-info.java: opens p to app; → opens p to other;`. Сначала предскажи компиляцию и выполнение.

Фактический вызывающий модуль должен быть указан в qualified opens.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-029

**Correct answer: A — Output: false**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
opens p to other does not open p to app. Discovery of a private field is not equivalent to suppressing access checks; trySetAccessible returns false. B,C wrongly reject the valid reflection program or module graph; D incorrectly expects true.

### Пояснение (Русский)
opens p to other не открывает p для app. Обнаружение private-поля не равно подавлению проверок доступа; trySetAccessible=false. B,C отклоняют допустимую reflection-программу или граф; D ошибочно ожидает true.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-030

**Correct answer: D — Output: true**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.2)

### Explanation (English)
An open module opens every package for deep reflection. app obtains the field reflectively and trySetAccessible returns true. A,B confuse source export restrictions with reflection; C incorrectly expects false. This still does not make p.Api ordinarily accessible without exports.

### Пояснение (Русский)
Open module открывает все пакеты для deep reflection. app получает поле через reflection, trySetAccessible=true. A,B путают ограничения обычного exports с reflection; C ошибочно ожидает false. Обычный доступ к p.Api без exports всё равно не разрешён.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-031

**Correct answer: C — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
app reads mid, mid reads lib, but mid's ordinary requires lib is not transitive. app directly names p.Api without readability of lib. C correct; A,D assume readability automatically propagates along any dependency; B cannot repair a compile-time error with runtime access alone.

Transfer exercise: `src/mid/module-info.java: requires lib; → requires transitive lib;`. Predict compilation and execution first.

Transitive readability exposes lib to modules requiring mid, subject to exports.

### Пояснение (Русский)
app читает mid, mid читает lib, но обычный requires lib у mid не transitive. app прямо именует p.Api без readability lib. C верно; A,D считают readability автоматически распространяемым по любой цепочке; B не может исправить compile-time ошибку только runtime-доступом.

Практика: `src/mid/module-info.java: requires lib; → requires transitive lib;`. Сначала предскажи компиляцию и выполнение.

Транзитивная читаемость предоставляет lib модулям, требующим mid, с учётом exports.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-032

**Correct answer: A, D — requires transitive lib propagates readability through mid.; The output is 7.**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
mid requires transitive lib, so app reading mid also reads lib; lib exports p. A,D true. B confuses exporting q with propagating readability; C ignores the modular build; E incorrectly requires an extra direct edge.

Transfer exercise: `src/mid/module-info.java: requires transitive lib; → requires lib;`. Predict compilation and execution first.

An ordinary requires does not propagate readability.

### Пояснение (Русский)
mid требует transitive lib, поэтому app, читающий mid, также читает lib; lib экспортирует p. A,D верны. B путает экспорт q с передачей readability; C игнорирует модульную сборку; E ошибочно требует дополнительный прямой edge.

Практика: `src/mid/module-info.java: requires transitive lib; → requires lib;`. Сначала предскажи компиляцию и выполнение.

Обычный requires не передаёт читаемость дальше.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-033

**Correct answer: A — Output: 7**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L3 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
mid's requires is not transitive, but app explicitly requires both mid and lib. The direct edge and lib's export make p.Api accessible; output 7. B,D ignore the explicit dependency; C changes the method result.

### Пояснение (Русский)
requires у mid не transitive, но app явно требует mid и lib. Прямой edge и экспорт lib делают p.Api доступным; вывод 7. B,D игнорируют явную зависимость; C меняет результат метода.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-034

**Correct answer: D — Output: 7**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4 · **Reference:** JLS 7.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.1)

### Explanation (English)
requires static lib is mandatory at compile time but optional for runtime resolution. The shown launch explicitly adds lib with --add-modules, so lib is resolved, readable and exports p; 7 prints. A ignores compile-time availability; B omits the runtime flag; C changes f's literal.

### Пояснение (Русский)
requires static lib обязательна при компиляции, но опциональна при runtime resolution. Показанный запуск явно добавляет lib через --add-modules, поэтому lib разрешён, читаем и экспортирует p; печатается 7. A игнорирует доступность при компиляции; B пропускает runtime-флаг; C меняет литерал f.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-035

**Correct answer: C — Output: false**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4 · **Reference:** Java SE 25 java.lang.module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/module/package-summary.html)

### Explanation (English)
requires static lib is not enough by itself to resolve lib in the boot layer at runtime. There is no other root/mandatory edge selecting lib in this fixture; findModule returns empty, so isPresent false. A assumes an optional dependency prevents launch; B expects true; D ignores compile-time availability.

### Пояснение (Русский)
requires static lib само по себе не разрешает lib в boot layer при запуске. В примере нет другого root/обязательного edge для lib; findModule пуст, isPresent=false. A считает опциональную зависимость препятствием запуску; B ожидает true; D игнорирует доступность при компиляции.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-036

**Correct answer: B, C, E — The consumer declares uses api.S.; The provider declares provides api.S with impl.Provider.; The output is 7.**

**Topic:** Services and ServiceLoader · **Difficulty:** L4 · **Reference:** Java SE 25 java.util.ServiceLoader (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html)

### Explanation (English)
app reads api and declares uses api.S. provider reads api and declares provides api.S with impl.Provider; service binding discovers it without app requiring provider directly. B,C,E true; A,D falsely demand an exported implementation or direct dependency. The service method returns 7.

Transfer exercise: `src/app/module-info.java: uses api.S; → `. Predict compilation and execution first.

A named consumer must declare uses; ServiceLoader rejects the call at runtime.

### Пояснение (Русский)
app читает api и объявляет uses api.S. provider читает api и объявляет provides api.S with impl.Provider; service binding обнаруживает его без прямого requires provider. B,C,E верны; A,D ошибочно требуют экспорт реализации или прямую зависимость. Метод сервиса возвращает 7.

Практика: `src/app/module-info.java: uses api.S; → `. Сначала предскажи компиляцию и выполнение.

Именованный потребитель обязан объявить uses; ServiceLoader отклоняет вызов во время выполнения.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-037

**Correct answer: A — Output: E**

**Topic:** Services and ServiceLoader · **Difficulty:** L3 · **Reference:** Java SE 25 java.util.ServiceLoader (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html)

### Explanation (English)
The consumer reads api but lacks uses api.S. The source compiles; ServiceLoader.load checks the caller's named module at runtime and throws ServiceConfigurationError, caught to print E. B wrongly makes this a compiler check; C ignores the catch; D incorrectly requires exports impl.

### Пояснение (Русский)
Consumer читает api, но не имеет uses api.S. Исходник компилируется; ServiceLoader.load при запуске проверяет named module вызывающего и выбрасывает ServiceConfigurationError, catch печатает E. B считает это проверкой компилятора; C игнорирует catch; D ошибочно требует exports impl.

**Verification expectation:** javac: zero exit; java: stdout "E".

---

## OCP25-J11-038

**Correct answer: D — Output: true**

**Topic:** Services and ServiceLoader · **Difficulty:** L3 · **Reference:** Java SE 25 java.util.ServiceLoader (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html)

### Explanation (English)
provider has no provides directive; no other provider exists in this isolated module setup. ServiceLoader.findFirst is empty and isEmpty returns true. A rejects a legal descriptor; B incorrectly expects a nonempty result; C confuses service registration with package export.

Transfer exercise: `src/provider/module-info.java: requires api; → requires api; provides api.S with impl.Provider;`. Predict compilation and execution first.

Registration makes the service available; the Optional is no longer empty.

### Пояснение (Русский)
provider не имеет provides; других provider в изолированном примере нет. ServiceLoader.findFirst пуст, isEmpty=true. A отклоняет допустимый descriptor; B ошибочно ожидает непустой результат; C путает регистрацию сервиса с экспортом пакета.

Практика: `src/provider/module-info.java: requires api; → requires api; provides api.S with impl.Provider;`. Сначала предскажи компиляцию и выполнение.

Регистрация делает сервис доступным; Optional перестаёт быть пустым.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-039

**Correct answer: C — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L4 · **Reference:** JLS 7.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.4)

### Explanation (English)
impl.Provider implements S but has only a private constructor and no eligible provider() method. The provides declaration requires a valid public provider constructor or provider method, so C is correct. A,D assume javac repairs or accepts the invalid declaration; B defers the source restriction to runtime.

Transfer exercise: `src/provider/impl/Provider.java: private Provider() → public Provider()`. Predict compilation and execution first.

A constructor-based provider needs a public no-argument constructor.

### Пояснение (Русский)
impl.Provider реализует S, но имеет только private-конструктор без подходящего provider(). Provides требует допустимый public provider constructor или provider method, C верно. A,D предполагают исправление или принятие javac; B откладывает ограничение до runtime.

Практика: `src/provider/impl/Provider.java: private Provider() → public Provider()`. Сначала предскажи компиляцию и выполнение.

Поставщику на основе конструктора нужен public конструктор без аргументов.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-040

**Correct answer: B — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L3 · **Reference:** JLS 7.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.4)

### Explanation (English)
Provider has a public constructor but does not implement S and lacks a provider method returning S. The constructor-based provider cannot satisfy the service type. B correct; A,C defer or ignore the type constraint; D incorrectly assumes ServiceLoader adapts unrelated classes.

### Пояснение (Русский)
Provider имеет public-конструктор, но не реализует S и не имеет provider method, возвращающего S. Constructor-based provider несовместим с сервисным типом. B верно; A,C откладывают или игнорируют проверку типа; D считает ServiceLoader адаптером несвязанных классов.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-041

**Correct answer: A — Output: 8**

**Topic:** Services and ServiceLoader · **Difficulty:** L4 · **Reference:** JLS 7.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.4)

### Explanation (English)
An explicit named module can provide a public static no-arg provider() returning api.S even if the provider class itself does not implement S or expose a public constructor. The returned lambda implements n and yields 8. A correct; B overlooks provider-method rules; C changes the lambda result; D incorrectly requires exports impl.

Transfer exercise: `src/provider/impl/Provider.java: public static api.S provider() → public api.S provider()`. Predict compilation and execution first.

A provider factory must be public static; this class neither implements the service nor has an eligible constructor.

### Пояснение (Русский)
Explicit named module может иметь public static provider() без аргументов, возвращающий api.S, даже если класс provider не реализует S и не имеет public-конструктора. Возвращённая lambda реализует n и даёт 8. A верно; B игнорирует provider method; C меняет результат lambda; D ошибочно требует exports impl.

Практика: `src/provider/impl/Provider.java: public static api.S provider() → public api.S provider()`. Сначала предскажи компиляцию и выполнение.

Фабрика provider должна быть public static; данный класс не реализует сервис и не имеет подходящего конструктора.

**Verification expectation:** javac: zero exit; java: stdout "8".

---

## OCP25-J11-042

**Correct answer: B, D — The provider method return type must be assignable to api.S.; Compilation fails.**

**Topic:** Services and ServiceLoader · **Difficulty:** L4 · **Reference:** JLS 7.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.4)

### Explanation (English)
The method provider() returns String, not a type assignable to api.S. B,D true: javac rejects the provides clause. A invents automatic conversion; C assumes invalid source is accepted; E removes the essential type constraint.

### Пояснение (Русский)
Метод provider() возвращает String, несовместимый с api.S. B,D верны: javac отклоняет provides. A придумывает автоматическое преобразование; C предполагает принятие недопустимого исходника; E убирает ключевое ограничение типа.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-043

**Correct answer: C — Output: 2**

**Topic:** Services and ServiceLoader · **Difficulty:** L3 · **Reference:** Java SE 25 java.util.ServiceLoader (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html)

### Explanation (English)
The descriptor lists two valid providers in one provides directive. ServiceLoader.stream counts provider entries, not method results; count is 2 without relying on order. A assumes no discovery; B requires an unnecessary export; D incorrectly rejects multiple providers in a single directive.

Transfer exercise: `src/provider/module-info.java: impl.Provider, impl.Other → impl.Provider`. Predict compilation and execution first.

Only declared providers are discovered in this named module.

### Пояснение (Русский)
Descriptor перечисляет два допустимых provider в одной provides. ServiceLoader.stream считает записи provider, не результаты методов; count=2 без предположения о порядке. A предполагает отсутствие discovery; B требует лишний экспорт; D отклоняет нескольких provider в одной директиве.

Практика: `src/provider/module-info.java: impl.Provider, impl.Other → impl.Provider`. Сначала предскажи компиляцию и выполнение.

В именованном модуле обнаруживаются только объявленные providers.

**Verification expectation:** javac: zero exit; java: stdout "2".

---

## OCP25-J11-044

**Correct answer: B — Output: Provider**

**Topic:** Services and ServiceLoader · **Difficulty:** L3 · **Reference:** Java SE 25 java.util.ServiceLoader.Provider (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.Provider.html)

### Explanation (English)
stream returns Provider descriptors. In this constructor-based fixture type() is impl.Provider and getSimpleName gives Provider, without needing to instantiate it through get(). A assumes implementation export; C rejects the legal API; D confuses provider metadata with a service result.

### Пояснение (Русский)
stream возвращает Provider descriptors. В данном constructor-based примере type() — impl.Provider, getSimpleName — Provider, без необходимости создания через get(). A предполагает экспорт реализации; C отклоняет API; D путает метаданные provider с результатом сервиса.

**Verification expectation:** javac: zero exit; java: stdout "Provider".

---

## OCP25-J11-045

**Correct answer: A — Output: true**

**Topic:** Services and ServiceLoader · **Difficulty:** L4 · **Reference:** Java SE 25 java.util.ServiceLoader (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html)

### Explanation (English)
Both findFirst calls use the same ServiceLoader instance. Its iterator cache retains the previously instantiated provider, so reference identity is true. B rejects valid API use; C incorrectly assumes separate instances; D requires an unnecessary export. A new loader or reload changes the caching context.

### Пояснение (Русский)
Оба findFirst используют один ServiceLoader. Его кэш итератора сохраняет ранее созданный provider, поэтому равенство ссылок true. B отклоняет API; C предполагает отдельные экземпляры; D требует лишний экспорт. Новый loader или reload меняет контекст кэширования.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-046

**Correct answer: D — Output: false**

**Topic:** Services and ServiceLoader · **Difficulty:** L4 · **Reference:** Java SE 25 java.util.ServiceLoader (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html)

### Explanation (English)
reload clears the loader's cache; the next findFirst instantiates a new constructor-based Provider. The old reference a remains distinct, so == false. A rejects the API; B assumes the old instance is reused; C requires an unnecessary export. This identity result relies on the shown constructor provider, not all factory providers.

### Пояснение (Русский)
reload очищает кэш loader; следующий findFirst создаёт новый constructor-based Provider. Старая ссылка a отличается, == false. A отклоняет API; B предполагает повтор старого экземпляра; C требует лишний экспорт. Равенство ссылок относится к показанному конструктору, не всем factory providers.

**Verification expectation:** javac: zero exit; java: stdout "false".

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

## OCP25-J11-048

**Correct answer: B — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L2 · **Reference:** JLS 7.7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.7.3)

### Explanation (English)
The descriptor repeats uses api.S. Multiple uses directives for the same service are forbidden, so B correct. A,C assume the duplicate is checked only at runtime or accepted; D assumes ServiceLoader normalizes invalid source.

### Пояснение (Русский)
Descriptor повторяет uses api.S. Несколько uses для одного сервиса запрещены, B верно. A,C предполагают runtime-проверку или принятие дубля; D считает ServiceLoader нормализатором недопустимого исходника.

**Verification expectation:** javac: nonzero exit.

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

## OCP25-J11-050

**Correct answer: D — Output: provider**

**Topic:** Services and ServiceLoader · **Difficulty:** L3 · **Reference:** Java SE 25 java.util.ServiceLoader (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html)

### Explanation (English)
The consumer knows the service interface from api, but the concrete instance is defined by module provider. getClass().getModule().getName therefore prints provider. A rejects valid binding; B confuses the interface module with the implementation module; C incorrectly requires exports impl.

### Пояснение (Русский)
Consumer знает сервисный интерфейс из api, но конкретный экземпляр определён модулем provider. getClass().getModule().getName печатает provider. A отклоняет допустимый binding; B путает модуль интерфейса с модулем реализации; C требует лишний exports impl.

**Verification expectation:** javac: zero exit; java: stdout "provider".

---

## OCP25-J11-051

**Correct answer: C — The JAR runs and prints OK.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L2 · **Reference:** Java SE 25 jar (https://docs.oracle.com/en/java/javase/25/docs/specs/man/jar.html)

### Explanation (English)
javac produces Test.class; jar --main-class adds the Main-Class manifest entry. java -jar reads it and invokes Test, printing OK. A incorrectly requires a classpath flag; B denies the normal class archive format; D requires a module descriptor for a classpath-style JAR.

### Пояснение (Русский)
javac создаёт Test.class; jar --main-class добавляет Main-Class в manifest. java -jar читает его и запускает Test, печатает OK. A ошибочно требует classpath; B отрицает обычный архив классов; D требует module descriptor для обычного JAR.

**Verification expectation:** javac: zero exit; jar: zero exit; java: stdout "OK".

---

## OCP25-J11-052

**Correct answer: B — The launch fails because no main manifest attribute is set.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L3 · **Reference:** Java SE 25 java (https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html)

### Explanation (English)
javac compiles the class and jar packages it, but no --main-class or manifest entry is supplied. java -jar cannot identify an entry point. B correct; A incorrectly requires module-info; C assumes automatic main scanning; D confuses javac class compilation with JAR manifest creation. java -cp app.jar Test would work.

### Пояснение (Русский)
javac компилирует класс, jar упаковывает, но --main-class и manifest entry отсутствуют. java -jar не определяет entry point. B верно; A требует module-info; C предполагает автоматический поиск main; D путает javac с созданием manifest JAR. java -cp app.jar Test сработал бы.

**Verification expectation:** javac: zero exit; jar: zero exit; java: nonzero exit.

---

## OCP25-J11-053

**Correct answer: A — Classpath launch prints OK.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L2 · **Reference:** Java SE 25 java (https://docs.oracle.com/en/java/javase/25/docs/specs/man/java.html)

### Explanation (English)
-cp app.jar Test identifies the classpath and main class directly. The Main-Class manifest entry is not needed for this launch. A correct; B incorrectly demands module-info; C falsely makes the manifest prevent classpath launch; D confuses java with jar.

### Пояснение (Русский)
-cp app.jar Test прямо задаёт classpath и main class. Main-Class manifest entry для такого запуска не нужен. A верно; B требует module-info; C считает manifest препятствием classpath; D путает java и jar.

**Verification expectation:** javac: zero exit; jar: zero exit; java: stdout "OK".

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

## OCP25-J11-055

**Correct answer: C — The descriptor reports exports p.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L3 · **Reference:** Java SE 25 jar (https://docs.oracle.com/en/java/javase/25/docs/specs/man/jar.html)

### Explanation (English)
The compiled lib module contains module-info.class; jar packages it into lib.jar. --describe-module reads the descriptor, including exports p. C correct; A denies legal exports metadata; B confuses descriptor with manifest; D mistakes an explicit modular JAR for an unnamed module.

### Пояснение (Русский)
Скомпилированный lib содержит module-info.class; jar упаковывает его в lib.jar. --describe-module читает descriptor, включая exports p. C верно; A отрицает допустимые exports; B путает descriptor с manifest; D считает explicit modular JAR unnamed module.

**Verification expectation:** javac: zero exit; jar: zero exit; jar: contains "exports p".

---

## OCP25-J11-056

**Correct answer: B, E — The same JAR on the classpath belongs to an unnamed module.; The JAR can be an automatic module on the module path.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L3 · **Reference:** Java SE 25 java.lang.module (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/module/package-summary.html)

### Explanation (English)
A nonmodular JAR on the module path can acquire an automatic module descriptor and name; on the classpath its classes belong to an unnamed module. B,E true; A conflates automatic and explicit modules; C confuses launch manifest with module metadata; D wrongly treats describe-module as execution.

Transfer exercise: `add main printing isNamed and isAutomatic; run the same JAR on module path and class path`. Predict compilation and execution first.

Module path gives the automatic named module sample.lib; class path gives the unnamed module.

### Пояснение (Русский)
Nonmodular JAR на module path может получить automatic module descriptor и имя; на classpath классы относятся к unnamed module. B,E верны; A смешивает automatic и explicit modules; C путает manifest запуска с метаданными модуля; D считает describe-module запуском.

Практика: `add main printing isNamed and isAutomatic; run the same JAR on module path and class path`. Сначала предскажи компиляцию и выполнение.

На module path JAR становится automatic named module sample.lib; на class path относится к unnamed module.

**Verification expectation:** javac: zero exit; jar: zero exit; jar: contains "automatic".

---

## OCP25-J11-057

**Correct answer: A — jdeps analyzes class/module dependencies.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L2 · **Reference:** Java SE 25 jdeps (https://docs.oracle.com/en/java/javase/25/docs/specs/man/jdeps.html)

### Explanation (English)
jdeps analyzes dependencies of compiled classes/modules, reporting links such as app to lib. A correct; B describes jlink; C describes java; D describes javac. Analysis does not itself launch application code.

### Пояснение (Русский)
jdeps анализирует зависимости скомпилированных классов/модулей, сообщая связи вроде app→lib. A верно; B описывает jlink; C — java; D — javac. Анализ сам по себе не запускает приложение.

**Verification expectation:** javac: zero exit; jdeps: contains "lib".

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

## OCP25-J11-059

**Correct answer: C — jlink builds an image including the application's resolved dependencies.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L3 · **Reference:** Java SE 25 jlink (https://docs.oracle.com/en/java/javase/25/docs/specs/man/jlink.html)

### Explanation (English)
jlink resolves app and its required modules, including lib and java.base, and constructs a runtime image with its own bin/java. C correct; A excludes the mandatory base module; B incorrectly requires a separate full JDK to run the image; D confuses image with source archive.

### Пояснение (Русский)
jlink разрешает app и обязательные модули, включая lib и java.base, создаёт runtime image с собственным bin/java. C верно; A исключает обязательный base; B ошибочно требует отдельный полный JDK для запуска image; D путает image с архивом исходников.

**Verification expectation:** javac: zero exit; jlink: zero exit; image/bin/java: stdout "7".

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

## OCP25-J11-061

**Correct answer: A — Output: 23000:42**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 SQLException (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/SQLException.html)

### Explanation (English)
Constructing SQLException stores the supplied message, SQLState 23000 and vendor code 42; it does not throw itself. The getters return the two independent fields. A correct; B rejects a valid constructor; C confuses construction with throw; D discards the supplied metadata.

### Пояснение (Русский)
Создание SQLException хранит сообщение, SQLState 23000 и vendor code 42; само по себе не выбрасывает исключение. Getters возвращают два отдельных поля. A верно; B отклоняет конструктор; C путает создание с throw; D теряет метаданные.

**Verification expectation:** javac: zero exit; java: stdout "23000:42".

---

## OCP25-J11-062

**Correct answer: D — Output: B**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 SQLException (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/SQLException.html)

### Explanation (English)
setNextException appends B to the SQL exception chain of A. getNextException returns B and getMessage returns B, not the original message. D correct; A rejects valid methods; B assumes constructing an exception throws; C ignores the newly stored next exception. Cause and next-exception chains are distinct.

### Пояснение (Русский)
setNextException добавляет B в SQL exception chain A. getNextException возвращает B, getMessage — B, не исходное сообщение. D верно; A отклоняет методы; B считает создание выбросом; C игнорирует сохранённое next exception. Cause и next-exception chain различны.

**Verification expectation:** javac: zero exit; java: stdout "B".

---

## OCP25-J11-063

**Correct answer: C — Output: true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L1 · **Reference:** Java SE 25 SQLTimeoutException (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/SQLTimeoutException.html)

### Explanation (English)
SQLTimeoutException extends SQLTransientException. The instanceof test evaluates true without throwing anything. C correct; A mistakes object creation for throw; B wrongly expects false; D ignores compatible types.

### Пояснение (Русский)
SQLTimeoutException наследует SQLTransientException. instanceof=true без выброса исключения. C верно; A путает создание с throw; B ошибочно ожидает false; D игнорирует совместимость типов.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-064

**Correct answer: B — Output: true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L1 · **Reference:** Java SE 25 SQLIntegrityConstraintViolationException (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/SQLIntegrityConstraintViolationException.html)

### Explanation (English)
SQLIntegrityConstraintViolationException extends SQLNonTransientException. The created object satisfies the instanceof test, so true. A expects false; C rejects compatible types; D confuses construction with an actual SQL failure.

### Пояснение (Русский)
SQLIntegrityConstraintViolationException наследует SQLNonTransientException. Созданный объект проходит instanceof, true. A ожидает false; C отклоняет совместимые типы; D путает создание с фактическим SQL-сбоем.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-065

**Correct answer: A — Output: true:true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 Connection (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/Connection.html)

### Explanation (English)
Both Connection and ResultSet are subtypes of AutoCloseable; isAssignableFrom checks that direction and returns true twice. A correct; B rejects valid Class methods; C assumes a database operation despite pure reflection; D wrongly excludes ResultSet.

### Пояснение (Русский)
Connection и ResultSet — подтипы AutoCloseable; isAssignableFrom проверяет это направление и дважды возвращает true. A верно; B отклоняет методы Class; C предполагает операцию БД при чистой reflection; D ошибочно исключает ResultSet.

**Verification expectation:** javac: zero exit; java: stdout "true:true".

---

## OCP25-J11-066

**Correct answer: D — Output: true:true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 PreparedStatement (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/PreparedStatement.html)

### Explanation (English)
PreparedStatement extends Statement; CallableStatement extends PreparedStatement. Both isAssignableFrom calls test supertype receiver versus subtype argument and yield true:true. A rejects valid reflection; B assumes a DB error; C incorrectly reverses one or both relationships.

### Пояснение (Русский)
PreparedStatement наследует Statement; CallableStatement наследует PreparedStatement. Оба isAssignableFrom проверяют receiver-надтип и аргумент-подтип, true:true. A отклоняет reflection; B предполагает сбой БД; C ошибочно обращает одну или обе связи.

**Verification expectation:** javac: zero exit; java: stdout "true:true".

---

## OCP25-J11-067

**Correct answer: C — Output: void**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 Connection (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/Connection.html)

### Explanation (English)
getMethod looks up setAutoCommit(boolean) on the interface without opening a connection. Its return type is void, whose Class name is void. C correct; A assumes the method is invoked against a database; B confuses a void result with an int status; D ignores the valid reflective lookup.

### Пояснение (Русский)
getMethod ищет setAutoCommit(boolean) в интерфейсе без подключения. Тип результата void, имя Class — void. C верно; A предполагает вызов метода против БД; B путает void с int-статусом; D игнорирует допустимый reflection lookup.

**Verification expectation:** javac: zero exit; java: stdout "void".

---

## OCP25-J11-068

**Correct answer: B — Output: ResultSet**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 Statement (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/Statement.html)

### Explanation (English)
Statement.executeQuery(String) has return type ResultSet. Reflection retrieves the declaration rather than executing SQL. B correct; A confuses query results with update count; C rejects the valid method; D assumes SQL was executed.

### Пояснение (Русский)
Statement.executeQuery(String) возвращает ResultSet. Reflection получает объявление, не исполняет SQL. B верно; A путает результат запроса с update count; C отклоняет метод; D предполагает исполнение SQL.

**Verification expectation:** javac: zero exit; java: stdout "ResultSet".

---

## OCP25-J11-069

**Correct answer: A — Output: int**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 Statement (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/Statement.html)

### Explanation (English)
Statement.executeUpdate(String) returns primitive int, and getReturnType().getName() renders int. A correct; B rejects the signature; C assumes SQL execution despite reflection only; D confuses the declared type with a possible numeric update count.

### Пояснение (Русский)
Statement.executeUpdate(String) возвращает primitive int, getReturnType().getName() даёт int. A верно; B отклоняет сигнатуру; C предполагает выполнение SQL при одной reflection; D путает объявленный тип с возможным числовым update count.

**Verification expectation:** javac: zero exit; java: stdout "int".

---

## OCP25-J11-070

**Correct answer: D — Throws SQLException**

**Topic:** JDBC API (no external driver) · **Difficulty:** L2 · **Reference:** Java SE 25 DriverManager (https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/java/sql/DriverManager.html)

### Explanation (English)
In the isolated JDK-only fixture no registered JDBC driver accepts the synthetic URL. DriverManager.getConnection throws SQLException rather than returning null. D correct; A ignores main's throws; B confuses the manager's contract with a driver's connect returning null for an unsupported URL; C assumes a driver and database exist.

### Пояснение (Русский)
В изолированном JDK-only примере ни один JDBC driver не принимает синтетический URL. DriverManager.getConnection выбрасывает SQLException, не возвращает null. D верно; A игнорирует throws у main; B путает контракт менеджера с driver.connect, который может вернуть null для неподдерживаемого URL; C предполагает существование драйвера и БД.

**Verification expectation:** javac: zero exit; java: nonzero exit.
