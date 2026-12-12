# J10 — I/O and NIO.2

70 original questions; standard Java 25. CI executes each example in a fresh temporary directory on Linux. Provider-dependent behavior is not a universal guarantee.

## Byte and character streams
EN: InputStream.read returns 0–255 or -1; Reader.read returns a UTF-16 unit or -1. A byte array is not a character sequence. Explicit charset avoids default-charset assumptions. ByteArrayInputStream and StringReader differ after close. Mark/reset support depends on the implementation.
RU: InputStream.read возвращает 0–255 или -1; Reader.read — единицу UTF-16 или -1. Байты не равны символам. Явная кодировка устраняет зависимость от default charset. ByteArrayInputStream и StringReader различаются после close. Mark/reset зависит от реализации.

## Buffered I/O
EN: Buffering separates writes from underlying output until flush/close. readLine strips line separators and returns null at EOF, not an empty string. PrintWriter formats values and records errors. Data streams encode primitive values in binary, not text.
RU: Буферизация отделяет запись от нижележащего потока до flush/close. readLine убирает разделители и возвращает null на EOF, не пустую строку. PrintWriter форматирует и фиксирует ошибки. Data streams кодируют примитивы в binary, не text.

## NIO.2
EN: Path is lexical; normalize does not check disk. resolve absolute returns the argument; relativize requires compatible roots. Files.exists is not a guarantee of subsequent access. writeString defaults to create/truncate; copy/move/delete have explicit contracts and may be provider-dependent. Directory copy/delete are not recursive by default.
RU: Path лексический; normalize не проверяет диск. resolve абсолютного пути возвращает аргумент; relativize требует совместимых корней. Files.exists не гарантирует последующий доступ. writeString по умолчанию create/truncate; copy/move/delete имеют явные контракты и могут зависеть от provider. Копирование/удаление каталога по умолчанию не рекурсивны.

## Traversal and resource management
EN: list returns direct children, walk includes root and descendants; find filters using attributes. Close streams returned by Files.list/walk/find/lines. BasicFileAttributes.size is bytes. Use try-with-resources and avoid assuming stable traversal order.
RU: list возвращает непосредственных детей, walk включает root и потомков; find фильтрует по атрибутам. Закрывайте потоки Files.list/walk/find/lines. BasicFileAttributes.size — байты. Используйте try-with-resources и не предполагайте фиксированный порядок обхода.

[Questions](questions.en.md) · [Answers EN/RU](answers.en-ru.md) · [java.io](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/package-summary.html) · [Files](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html) · [Path](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

Status: AUTHORED; runtime and independent review pending. Serialization and provider-specific edge cases require objective reconciliation.

Exam hardening: 8 multiple-answer items per module; question commands do not disclose expected compile/launch success. Successor CI and independent content review pending.
