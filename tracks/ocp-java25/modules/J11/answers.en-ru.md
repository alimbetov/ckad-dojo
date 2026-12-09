# J11 — Bilingual answers

## OCP25-J11-001

**Correct answer: A — Output: 7**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
requires establishes readability and exports permits public API access.

### Пояснение (Русский)
requires устанавливает readability, exports разрешает доступ к public API.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-002

**Correct answer: A, D — Readability and package exports are separate.; Compilation fails.**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
App reads lib but p is not exported. Public access alone cannot cross the unexported module boundary. The compiler rejects the reference.

### Пояснение (Русский)
App читает lib, но p не экспортирован. Одного public недостаточно для доступа через границу неэкспортированного пакета. Компилятор отклоняет ссылку.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-003

**Correct answer: C — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
Export does not add a read edge to app. app needs requires lib.

### Пояснение (Русский)
Export не добавляет read edge для app. Нужен requires lib.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-004

**Correct answer: B, E — The output is java.base.; Named modules implicitly require java.base.**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
java.base is implicitly required, and java.lang.String is implicitly imported. Its defining module is java.base.

### Пояснение (Русский)
java.base требуется неявно, java.lang.String неявно импортирован. Определяющий модуль — java.base.

**Verification expectation:** javac: zero exit; java: stdout "java.base".

---

## OCP25-J11-005

**Correct answer: A — Output: 7**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
Explicit requires java.base is redundant but legal.

### Пояснение (Русский)
Явный requires java.base избыточен, но допустим.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-006

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
Duplicate requires directives for the same module are illegal.

### Пояснение (Русский)
Повторяющиеся requires одного модуля запрещены.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-007

**Correct answer: C — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
A package may not be exported twice in one descriptor.

### Пояснение (Русский)
Пакет нельзя экспортировать дважды в одном descriptor.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-008

**Correct answer: B — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
A requires cycle between named modules is rejected.

### Пояснение (Русский)
Цикл requires между named modules отклоняется.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-009

**Correct answer: A — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
A module cannot require itself.

### Пояснение (Русский)
Модуль не может requires сам себя.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-010

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
A required named module must be observable at compilation.

### Пояснение (Русский)
Требуемый named module должен быть наблюдаем при компиляции.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-011

**Correct answer: C — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
An exports directive must name a package in the declaring module.

### Пояснение (Русский)
Exports должен именовать пакет объявляющего модуля.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-012

**Correct answer: B — Output: lib**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
A class defined by the named library belongs to module lib.

### Пояснение (Русский)
Класс именованной библиотеки принадлежит модулю lib.

**Verification expectation:** javac: zero exit; java: stdout "lib".

---

## OCP25-J11-013

**Correct answer: A — Output: true**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
A class compiled and launched as app belongs to a named module.

### Пояснение (Русский)
Класс, скомпилированный и запущенный как app, принадлежит named module.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-014

**Correct answer: D — Output: true**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
The requires directive creates a read edge from app to lib.

### Пояснение (Русский)
Requires создаёт read edge app → lib.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-015

**Correct answer: C — Output: false**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
Readability is directional, not symmetric.

### Пояснение (Русский)
Readability направлено, не симметрично.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-016

**Correct answer: B — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
An exported package does not make a package-private class public.

### Пояснение (Русский)
Экспорт пакета не делает package-private класс public.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-017

**Correct answer: A — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
The class is public, but the package-private method is inaccessible across packages.

### Пояснение (Русский)
Класс public, но package-private метод недоступен из другого пакета.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-018

**Correct answer: D — Compilation fails**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
Exporting p does not export sibling q.

### Пояснение (Русский)
Экспорт p не экспортирует соседний q.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-019

**Correct answer: C — Output: 7**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
Each exported package is independently accessible with readability.

### Пояснение (Русский)
Каждый экспортированный пакет независимо доступен при readability.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-020

**Correct answer: B — Output: app**

**Topic:** JPMS fundamentals · **Difficulty:** L4

### Explanation (English)
The descriptor names the defining module, not its package or entry class.

### Пояснение (Русский)
Descriptor именует определяющий модуль, не пакет или entry class.

**Verification expectation:** javac: zero exit; java: stdout "app".

---

## OCP25-J11-021

**Correct answer: B, E — The export is specifically granted to app.; The output is 7.**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
Qualified exports p to app authorizes app, and app has requires lib. It does not grant arbitrary modules the same access.

### Пояснение (Русский)
Qualified exports p to app разрешает app доступ, а app имеет requires lib. Произвольные модули того же доступа не получают.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-022

**Correct answer: D — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
Qualified export to other does not expose p to app.

### Пояснение (Русский)
Qualified export для other не открывает p для app.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-023

**Correct answer: C — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
opens enables deep reflection, not ordinary compile-time access.

### Пояснение (Русский)
Opens разрешает deep reflection, не обычный compile-time доступ.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-024

**Correct answer: B — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
An open module opens packages for reflection; it does not implicitly export them.

### Пояснение (Русский)
Open module открывает пакеты для reflection, но не экспортирует неявно.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-025

**Correct answer: A — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
An open module cannot contain explicit opens directives.

### Пояснение (Русский)
Open module не может содержать явные opens directives.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-026

**Correct answer: B, C, E — trySetAccessible can report failure without throwing for this access restriction.; Deep reflection would require an appropriate opens directive or runtime override.; The output is false.**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
The export gives public API access but not deep reflective access to the private field. trySetAccessible returns false because p is not open to app.

### Пояснение (Русский)
Export даёт доступ к public API, но не deep reflection private-поля. trySetAccessible возвращает false, поскольку p не открыт app.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-027

**Correct answer: C — Output: true**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
Open package permits deep reflective access without exporting it.

### Пояснение (Русский)
Открытый пакет разрешает deep reflection без экспорта.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-028

**Correct answer: B — Output: true**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
Qualified opens authorizes deep reflection by app.

### Пояснение (Русский)
Qualified opens разрешает deep reflection из app.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-029

**Correct answer: A — Output: false**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
Opening only to other does not authorize app's private reflection.

### Пояснение (Русский)
Opens только для other не разрешает private reflection из app.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-030

**Correct answer: D — Output: true**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
All packages of an open module are open to reflection.

### Пояснение (Русский)
Все пакеты open module открыты для reflection.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-031

**Correct answer: C — Compilation fails**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
Ordinary requires does not propagate readability to modules that require mid.

### Пояснение (Русский)
Обычный requires не передаёт readability модулям, требующим mid.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-032

**Correct answer: A, D — requires transitive lib propagates readability through mid.; The output is 7.**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
app requires mid, which requires transitive lib. App therefore reads lib and can access its exported p package.

### Пояснение (Русский)
App требует mid, который требует transitive lib. Поэтому app читает lib и может обращаться к экспортированному p.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-033

**Correct answer: A — Output: 7**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
An explicit read edge from app to lib also enables access.

### Пояснение (Русский)
Явный read edge app → lib также разрешает доступ.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-034

**Correct answer: D — Output: 7**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
requires static makes lib readable at compilation. The explicit --add-modules lib resolves it at runtime, so the call succeeds.

### Пояснение (Русский)
Requires static обеспечивает readability при компиляции; при запуске --add-modules явно разрешает lib.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-035

**Correct answer: C — Output: false**

**Topic:** Exports, opens, transitive and static · **Difficulty:** L4

### Explanation (English)
A static dependency is not by itself resolved at runtime; lib is absent from the boot layer here.

### Пояснение (Русский)
Static dependency сама по себе не разрешается при запуске; lib отсутствует в boot layer.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-036

**Correct answer: B, C, E — The consumer declares uses api.S.; The provider declares provides api.S with impl.Provider.; The output is 7.**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
Service binding discovers the declared provider through the service contract. The implementation package need not be exported, and app need not directly require provider.

### Пояснение (Русский)
Service binding обнаруживает объявленный provider через контракт сервиса. Пакет реализации не обязан экспортироваться, app не обязан прямо требовать provider.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-037

**Correct answer: A — Output: E**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
Named consumer must declare uses for ServiceLoader.load; absence is checked at runtime.

### Пояснение (Русский)
Named consumer обязан объявить uses для ServiceLoader.load; отсутствие проверяется при выполнении.

**Verification expectation:** javac: zero exit; java: stdout "E".

---

## OCP25-J11-038

**Correct answer: D — Output: true**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
A named provider must declare provides to participate in this service discovery.

### Пояснение (Русский)
Named provider должен объявить provides для участия в discovery.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-039

**Correct answer: C — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
A provider class must satisfy the provider-constructor or provider-method rule; a private constructor alone does not.

### Пояснение (Русский)
Класс provider должен удовлетворять правилу конструктора или provider method; одного private-конструктора недостаточно.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-040

**Correct answer: B — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
A constructor-based provider must implement the service interface.

### Пояснение (Русский)
Constructor-based provider должен реализовать интерфейс сервиса.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-041

**Correct answer: A — Output: 8**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
Named explicit modules may use a public static no-argument provider() method returning the service type.

### Пояснение (Русский)
Named explicit module может использовать public static provider() без аргументов с результатом типа сервиса.

**Verification expectation:** javac: zero exit; java: stdout "8".

---

## OCP25-J11-042

**Correct answer: B, D — The provider method return type must be assignable to api.S.; Compilation fails.**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
The static provider method must return a type assignable to the service interface. String is unrelated, so the provides declaration is rejected.

### Пояснение (Русский)
Static provider method должен возвращать тип, совместимый с интерфейсом сервиса. String не связан с ним, поэтому provides отклоняется.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-043

**Correct answer: C — Output: 2**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
Both provider classes are declared; counting stream entries does not depend on their order.

### Пояснение (Русский)
Оба класса provider объявлены; подсчёт stream entries не зависит от порядка.

**Verification expectation:** javac: zero exit; java: stdout "2".

---

## OCP25-J11-044

**Correct answer: B — Output: Provider**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
Provider.type exposes the provider type without needing get to create the service instance.

### Пояснение (Русский)
Provider.type предоставляет тип provider без get для создания экземпляра.

**Verification expectation:** javac: zero exit; java: stdout "Provider".

---

## OCP25-J11-045

**Correct answer: A — Output: true**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
A loader caches instantiated providers; repeated iteration of this loader reuses its cached instance.

### Пояснение (Русский)
Loader кэширует созданных providers; повторная итерация этого loader использует кэш.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-046

**Correct answer: D — Output: false**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
reload clears provider cache; the constructor-based provider is instantiated again.

### Пояснение (Русский)
Reload очищает кэш; constructor-based provider создаётся снова.

**Verification expectation:** javac: zero exit; java: stdout "false".

---

## OCP25-J11-047

**Correct answer: C — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
The named provider class must exist at compilation.

### Пояснение (Русский)
Именованный provider class должен существовать при компиляции.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-048

**Correct answer: B — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
Duplicate uses directives naming one service are forbidden.

### Пояснение (Русский)
Дублирующие uses одного сервиса запрещены.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-049

**Correct answer: A — Compilation fails**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
Duplicate provides directives for the same service are rejected.

### Пояснение (Русский)
Дублирующие provides одного сервиса отклоняются.

**Verification expectation:** javac: nonzero exit.

---

## OCP25-J11-050

**Correct answer: D — Output: provider**

**Topic:** Services and ServiceLoader · **Difficulty:** L4

### Explanation (English)
The consumer depends on api, while the instance belongs to provider; no direct requires provider is necessary.

### Пояснение (Русский)
Consumer зависит от api, экземпляр принадлежит provider; прямой requires provider не нужен.

**Verification expectation:** javac: zero exit; java: stdout "provider".

---

## OCP25-J11-051

**Correct answer: C — The JAR runs and prints OK.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
jar --main-class sets the manifest entry; java -jar uses it.

### Пояснение (Русский)
Jar --main-class задаёт manifest entry; java -jar использует его.

**Verification expectation:** javac: zero exit; jar: zero exit; java: stdout "OK".

---

## OCP25-J11-052

**Correct answer: B — The launch fails because no main manifest attribute is set.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
The archive can be valid without a Main-Class; -jar needs an entry in the manifest.

### Пояснение (Русский)
Архив допустим без Main-Class; -jar требует entry в manifest.

**Verification expectation:** javac: zero exit; jar: zero exit; java: nonzero exit.

---

## OCP25-J11-053

**Correct answer: A — Classpath launch prints OK.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
Classpath launch names the class directly, independent of manifest Main-Class.

### Пояснение (Русский)
Classpath launch явно именует класс независимо от Main-Class.

**Verification expectation:** javac: zero exit; jar: zero exit; java: stdout "OK".

---

## OCP25-J11-054

**Correct answer: D — jar --list displays archive entries.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
The jar listing reports entries without launching the application.

### Пояснение (Русский)
Jar listing показывает записи без запуска приложения.

**Verification expectation:** javac: zero exit; jar: zero exit; jar: contains "Test.class".

---

## OCP25-J11-055

**Correct answer: C — The descriptor reports exports p.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
A modular JAR contains module-info.class; describe-module reports its module metadata.

### Пояснение (Русский)
Modular JAR содержит module-info.class; describe-module сообщает метаданные.

**Verification expectation:** javac: zero exit; jar: zero exit; jar: contains "exports p".

---

## OCP25-J11-056

**Correct answer: B, E — The same JAR on the classpath belongs to an unnamed module.; The JAR can be an automatic module on the module path.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
A nonmodular JAR may become an automatic module on the module path. On the classpath its classes belong to the unnamed module; no entry-point manifest is required for automatic module status.

### Пояснение (Русский)
Nonmodular JAR может стать automatic module на module path. На classpath классы принадлежат unnamed module; manifest entry point для automatic module не требуется.

**Verification expectation:** javac: zero exit; jar: zero exit; jar: contains "automatic".

---

## OCP25-J11-057

**Correct answer: A — jdeps analyzes class/module dependencies.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
jdeps reports dependencies; it is distinct from javac, java and jlink.

### Пояснение (Русский)
Jdeps сообщает зависимости; отличается от javac, java и jlink.

**Verification expectation:** javac: zero exit; jdeps: contains "lib".

---

## OCP25-J11-058

**Correct answer: D — The dependency output can inform jlink --add-modules.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
jdeps --print-module-deps emits module dependencies for image construction planning.

### Пояснение (Русский)
Jdeps --print-module-deps выводит зависимости модулей для планирования runtime image.

**Verification expectation:** javac: zero exit; jdeps: contains "lib".

---

## OCP25-J11-059

**Correct answer: C — jlink builds an image including the application's resolved dependencies.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
jlink assembles a runtime image with app, lib and required platform modules; the image has its own launcher.

### Пояснение (Русский)
Jlink собирает runtime image с app, lib и требуемыми platform modules; image имеет собственный launcher.

**Verification expectation:** javac: zero exit; jlink: zero exit; image/bin/java: stdout "7".

---

## OCP25-J11-060

**Correct answer: B — The -m option launches a named module and main class.**

**Topic:** JAR, modular JAR, jlink, jdeps · **Difficulty:** L4

### Explanation (English)
java -m module/class selects the module entry point; --module-path locates modules.

### Пояснение (Русский)
Java -m module/class выбирает entry point; --module-path находит модули.

**Verification expectation:** javac: zero exit; java: stdout "7".

---

## OCP25-J11-061

**Correct answer: A — Output: 23000:42**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
SQLException stores SQLState and vendor code separately.

### Пояснение (Русский)
SQLException хранит SQLState и vendor code отдельно.

**Verification expectation:** javac: zero exit; java: stdout "23000:42".

---

## OCP25-J11-062

**Correct answer: D — Output: B**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
SQLException has a next-exception chain distinct from cause.

### Пояснение (Русский)
SQLException имеет цепочку next exception, отличную от cause.

**Verification expectation:** javac: zero exit; java: stdout "B".

---

## OCP25-J11-063

**Correct answer: C — Output: true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
SQLTimeoutException is a subtype of SQLTransientException.

### Пояснение (Русский)
SQLTimeoutException — подтип SQLTransientException.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-064

**Correct answer: B — Output: true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
Integrity constraint violations belong to the nontransient branch.

### Пояснение (Русский)
Нарушения integrity constraint относятся к nontransient ветви.

**Verification expectation:** javac: zero exit; java: stdout "true".

---

## OCP25-J11-065

**Correct answer: A — Output: true:true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
Both JDBC resource interfaces extend AutoCloseable, supporting try-with-resources.

### Пояснение (Русский)
Оба JDBC resource interface наследуют AutoCloseable, поддерживая try-with-resources.

**Verification expectation:** javac: zero exit; java: stdout "true:true".

---

## OCP25-J11-066

**Correct answer: D — Output: true:true**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
PreparedStatement extends Statement, CallableStatement extends PreparedStatement.

### Пояснение (Русский)
PreparedStatement наследует Statement, CallableStatement наследует PreparedStatement.

**Verification expectation:** javac: zero exit; java: stdout "true:true".

---

## OCP25-J11-067

**Correct answer: C — Output: void**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
setAutoCommit changes transaction mode and has a void return type; it is not commit itself.

### Пояснение (Русский)
SetAutoCommit меняет режим транзакции и возвращает void; это не сам commit.

**Verification expectation:** javac: zero exit; java: stdout "void".

---

## OCP25-J11-068

**Correct answer: B — Output: ResultSet**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
executeQuery returns a ResultSet; executeUpdate returns an update count.

### Пояснение (Русский)
ExecuteQuery возвращает ResultSet; executeUpdate возвращает количество обновлений.

**Verification expectation:** javac: zero exit; java: stdout "ResultSet".

---

## OCP25-J11-069

**Correct answer: A — Output: int**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
executeUpdate returns an int update count (or zero for statements returning no count).

### Пояснение (Русский)
ExecuteUpdate возвращает int update count (или ноль для команд без счётчика).

**Verification expectation:** javac: zero exit; java: stdout "int".

---

## OCP25-J11-070

**Correct answer: D — Throws SQLException**

**Topic:** JDBC API (no external driver) · **Difficulty:** L4

### Explanation (English)
With no registered driver accepting this synthetic URL, DriverManager throws SQLException; it does not return null.

### Пояснение (Русский)
Без зарегистрированного driver для этого синтетического URL DriverManager выбрасывает SQLException, не возвращает null.

**Verification expectation:** javac: zero exit; java: nonzero exit.
