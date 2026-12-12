# J07 — Exceptions and resources

Java SE 25 without preview. 70 original practice questions. Official objective mapping pending.

## Hierarchy
EN: Throwable branches into Exception and Error. RuntimeException and Error subtypes are unchecked. Checked exception analysis is static; a throws declaration matters even when a method does not actually throw. Throw null produces NPE.
RU: Throwable делится на Exception и Error. Подтипы RuntimeException и Error непроверяемые. Анализ checked исключений статический: throws важен даже без фактического выброса. Throw null вызывает NPE.

## Catch and finally
EN: First matching catch wins. Put subtype catches first. Multi-catch alternatives cannot be related by subtyping, and the parameter is implicitly final. Finally normally executes on control transfers; abrupt finally replaces pending return/throw. A return expression is evaluated before finally. A saved mutable reference can observe mutation in finally.
RU: Выбирается первый подходящий catch. Подтипы размещайте раньше. Альтернативы multi-catch не могут быть подтипами друг друга, параметр неявно final. Finally обычно выполняется при переходах; аварийный finally заменяет ожидающие return/throw. Выражение return вычисляется до finally; сохранённая ссылка может видеть изменения объекта.

## Try-with-resources
EN: Initialize left to right, close successfully initialized non-null resources right to left. The first failure is primary; subsequent close failures are suppressed on it. A resource declared in the header is final and scoped to try; an existing resource must be definitely assigned and final/effectively final. Checked close exceptions depend on declared type. Explicit catch/finally run after closing.
RU: Инициализация слева направо, закрытие успешно созданных ненулевых ресурсов справа налево. Первый сбой основной; следующие close-сбои suppressed на нём. Ресурс в заголовке final и виден в try; существующий ресурс должен быть definite assigned и final/effectively final. Checked close зависит от объявленного типа. Явные catch/finally выполняются после закрытия.

## Combined
EN: Cause is independent of suppressed exceptions. Ordinary finally does not automatically attach a displaced exception. Precise rethrow uses the exceptions actually possible from try if the catch parameter is final/effectively final. Suppression can be disabled.
RU: Cause независим от suppressed. Обычный finally не прикрепляет вытесненное исключение автоматически. Precise rethrow учитывает возможные исключения try при final/effectively final catch-параметре. Suppression может быть отключён.

Study: [questions EN](questions.en.md), then [answers EN/RU](answers.en-ru.md). Trace each resource initialization, body, close, catch and finally. Separate primary, cause and suppressed.

References: [JLS 11](https://docs.oracle.com/javase/specs/jls/se25/html/jls-11.html), [JLS 14](https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html), [Throwable](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Throwable.html), [AutoCloseable](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/AutoCloseable.html).

Status: AUTHORED; runtime/independent review pending.

Expanded bank: 62 single-answer and 8 multiple-answer questions; 74 executable cases. Historical runtime evidence is distinct from current revision. Independent review pending.
