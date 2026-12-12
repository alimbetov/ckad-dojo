# J06 — Functional interfaces, streams, collectors and gatherers

Java SE 25 standard mode. 110 original questions; no exam dumps. Objective alignment provisional; Gatherers may be enrichment if not in official scope.

## J06.1 Functional interfaces and lambdas
EN: A functional interface has one abstract method after excluding Object-equivalent declarations; default/static methods do not count. A lambda requires a target. Captured local variables must be final/effectively final; captured objects may mutate. A void-compatible expression lambda needs a statement expression; a value-compatible block must not complete normally without a return. Parameter styles cannot be mixed.
RU: Functional interface имеет один абстрактный метод после исключения Object-эквивалентных объявлений; default/static не считаются. Lambda требует цели. Захваченные локальные final/effectively final; захваченные объекты могут изменяться. Void-совместимая expression lambda требует statement expression; value-compatible блок не может завершиться без результата. Стили параметров нельзя смешивать.

## J06.2 Method references
EN: Static, bound instance, unbound instance and constructor references are target typed. A bound receiver is evaluated and null-checked immediately, while a lambda can defer dereference. For unbound references the first functional argument supplies receiver. Virtual dispatch remains active. var alone provides no target.
RU: Static, bound instance, unbound instance и constructor references типизируются по цели. Связанный receiver вычисляется и проверяется на null сразу; lambda может отложить разыменование. Для несвязанной ссылки первый аргумент — receiver. Виртуальная диспетчеризация сохраняется. var не задаёт цель.

## J06.3 Stream pipelines
EN: Intermediate operations are lazy; terminal operations consume a stream. Pipeline order matters; stateful sorted/distinct and short-circuit limit/matches have different effects. Ordered takeWhile/dropWhile operate on prefixes. On empty streams allMatch/noneMatch are true and anyMatch false. findFirst preserves encounter order on ordered sources, findAny need not. Optimizations may elide behavioral-parameter invocation, including peek before count. Do not require a specific thread schedule, set order or implementation-only side effect. Stream.toList is unmodifiable and can include null.
RU: Промежуточные операции ленивы; терминальные потребляют поток. Порядок операций важен; sorted/distinct с состоянием и short-circuit limit/matches различаются. Ordered takeWhile/dropWhile работают с префиксами. На пустом потоке allMatch/noneMatch true, anyMatch false. findFirst сохраняет порядок обхода ordered источника, findAny не обязан. Оптимизация может исключать вызов behavioral parameters, включая peek перед count. Нельзя требовать конкретный график потоков, порядок set или implementation-only эффект. Stream.toList неизменяем и допускает null.

## J06.4 Collectors and reduction
EN: Associative reduction needs a true identity and compatible accumulator/combiner. Mutable reduction uses a supplier and separate containers; parallel does not imply CONCURRENT collector. toMap without merge rejects duplicate keys. groupingBy creates encountered groups; partitioningBy always includes both Boolean keys. Downstream filtering may preserve empty groups, unlike upstream filtering. toCollection selects a concrete factory; Collectors.toList does not promise mutability or implementation type. toUnmodifiableList rejects null.
RU: Ассоциативная редукция требует нейтральный identity и согласованные accumulator/combiner. Mutable reduction использует supplier и отдельные контейнеры; parallel не означает CONCURRENT collector. toMap без merge отклоняет дубли ключей. groupingBy создаёт встретившиеся группы; partitioningBy всегда содержит оба Boolean-ключа. Downstream filtering может оставить пустые группы, в отличие от upstream. toCollection выбирает конкретную фабрику; Collectors.toList не гарантирует изменяемость или тип реализации. toUnmodifiableList отклоняет null.

## J06.5 Optional and primitive streams
EN: Optional.of rejects null, ofNullable converts it to empty. map converts null result to empty, flatMap requires a non-null Optional. orElse evaluates its argument eagerly; orElseGet invokes the supplier only if empty. range excludes upper bound; rangeClosed includes it. IntStream.sum can overflow; widen before reduction.
RU: Optional.of отклоняет null, ofNullable преобразует в empty. map превращает null-результат в empty, flatMap требует ненулевой Optional. orElse вычисляет аргумент заранее; orElseGet вызывает supplier только при пустоте. range исключает верхнюю границу; rangeClosed включает её. IntStream.sum может переполняться; расширяйте до редукции.

## J06.6 Gatherers
EN: Gatherers became final in Java 24 (JEP 485); they are intermediate operations, unlike collectors. windowFixed emits nonoverlapping windows including a partial last window; windowSliding overlaps and emits one short window if the entire nonempty input is smaller. Both emit no windows for empty input, and each window is unmodifiable. scan emits prefixes, fold one final value, mapConcurrent preserves order despite concurrency. Java 21 has no standard Gatherers API.
RU: Gatherers финализированы в Java 24 (JEP 485); это промежуточные операции, не collectors. windowFixed выдаёт неперекрывающиеся окна, включая неполное последнее; windowSliding перекрывается и выдаёт одно короткое окно, если весь непустой вход меньше размера. Оба не дают окон для пустого входа, окна неизменяемы. scan выдаёт префиксы, fold одно итоговое значение, mapConcurrent сохраняет порядок несмотря на конкурентность. В Java 21 стандартного API Gatherers нет.

## Exam English
- "Guaranteed" means a specification guarantee, not a single runtime observation.
- "Effectively final" — фактически неизменяемая локальная переменная.
- "Short-circuiting" — сокращённое выполнение.
- "Encounter order" — порядок обхода; not thread execution order.
- "Associative", "identity", "combiner" — ассоциативный, нейтральный элемент, объединитель.
- "Downstream" vs "upstream" — после/до соответствующей операции.
- "Unmodifiable" — запрещены изменения структуры; not deep immutable.

## Study order
[English bank](questions.en.md) → [bilingual explanations](answers.en-ru.md) → changed variants → fresh independent mocks. For parallel streams use deterministic invariants instead of asserting unspecified output ordering.

## References
[JLS 25 §9](https://docs.oracle.com/javase/specs/jls/se25/html/jls-9.html), [§15](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html), [Stream](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html), [Collector](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collector.html), [Collectors](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html), [Optional](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html), [Gatherers](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Gatherers.html), [JEP 485](https://openjdk.org/jeps/485).
Status: AUTHORED; CI and independent review pending.

Expanded bank: 100 single-answer + 10 multiple-answer. 122 executable cases, including four --release 21 compile-failure comparisons for Gatherers. Runtime probes of implementation behavior do not establish portable contracts. Successor CI required.

## CI regression — target typing and overloaded print
Historical J06 CI on c5c0416: 108/110; Q082/Q083 failed compilation due to ambiguous print and incompatible inference bounds. Keys corrected to Compilation fails; typed-result variants added to preserve both collector and inference learning objectives. [Run 48247999556](https://github.com/alimbetov/ckad-dojo/actions/runs/48247999556). Successor CI pending.
