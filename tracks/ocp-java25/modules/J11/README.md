# J11 — Modules, services, tools and JDBC

70 original questions: 20 JPMS, 15 exports/opens/readability, 15 ServiceLoader, 10 packaging/tools, 10 JDBC API. JDBC scope is provisional; these probes require no database or driver. Transactional behavior and database integration remain open.

## JPMS
EN: Named modules declare dependencies with requires; java.base is implicitly required. Readability and accessibility are distinct. Exports exposes public types in a specific package; it does not expose sibling packages or private members. Cyclic and duplicate directives fail compilation.
RU: Named modules объявляют зависимости requires; java.base требуется неявно. Readability и accessibility различны. Exports открывает public-типы конкретного пакета, не соседние пакеты и private-члены. Циклы и дубли директив не компилируются.

## Exports, opens and transitive
EN: Qualified exports/opens apply to named targets. Opens supports deep reflection, not ordinary compilation. An open module opens every package but does not automatically export it. requires transitive propagates readability; requires static is required at compile time but optional at runtime unless resolved by another mechanism.
RU: Qualified exports/opens действуют для указанных модулей. Opens поддерживает deep reflection, не обычную компиляцию. Open module открывает все пакеты, но не экспортирует автоматически. Requires transitive передаёт readability; requires static требуется при компиляции, но опционален при запуске, если не разрешён другим механизмом.

## Services
EN: Named consumers declare uses; providers declare provides with. Service implementation packages need not be exported. Explicit named modules support constructor-based or provider-method-based providers. ServiceLoader is lazy and caches instances; reload clears cache. Do not assume discovery order.
RU: Named consumer объявляет uses; provider — provides with. Пакеты реализации не обязаны экспортироваться. Explicit named modules поддерживают provider-конструкторы или provider methods. ServiceLoader ленив и кэширует экземпляры; reload очищает кэш. Не предполагайте порядок discovery.

## Tools
EN: javac compiles; java launches; jar packages/describes; jdeps analyzes dependencies; jlink creates custom runtime images. A nonmodular JAR on the module path may become automatic, but on classpath it is unnamed. Module descriptors and manifests have different roles.
RU: Javac компилирует; java запускает; jar упаковывает/описывает; jdeps анализирует зависимости; jlink создаёт runtime image. Nonmodular JAR на module path может стать automatic, на classpath — unnamed. Descriptor и manifest имеют разные роли.

## JDBC
EN: Connection, Statement and ResultSet are AutoCloseable. PreparedStatement extends Statement, CallableStatement extends PreparedStatement. SQLException has SQLState, vendor code, cause and a separate next-exception chain. executeQuery returns ResultSet; executeUpdate returns an update count. No driver accepts the synthetic test URL; real SQL behavior requires a database fixture.
RU: Connection, Statement и ResultSet — AutoCloseable. PreparedStatement наследует Statement, CallableStatement наследует PreparedStatement. SQLException имеет SQLState, vendor code, cause и отдельную next-exception chain. ExecuteQuery возвращает ResultSet; executeUpdate — update count. Синтетический URL не принимает ни один driver; реальная SQL-семантика требует БД.

[Questions](questions.en.md) · [Answers](answers.en-ru.md) · [JLS 7](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) · [ServiceLoader](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ServiceLoader.html) · [Tools](https://docs.oracle.com/en/java/javase/25/docs/specs/man/index.html) · [java.sql](https://docs.oracle.com/en/java/javase/25/docs/api/java.sql/module-summary.html)

Status: AUTHORED; JDK25 CI and independent review pending.

Exam hardening: 8 multiple-answer items per module; question commands do not disclose expected compile/launch success. Successor CI and independent content review pending.
