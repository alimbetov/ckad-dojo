# J10 — Bilingual answer key

## OCP25-J10-001

**Correct answer: B, C, E — The last read returns -1.; read() represents unsigned bytes as int.; The first read returns 255.**

**Topic:** Byte and character streams · **Difficulty:** L4

### Explanation (English)
InputStream.read returns an int, with 0–255 for data and -1 for EOF. The signed stored byte -1 becomes 255 when read. This distinguishes data from the EOF sentinel.

### Пояснение (Русский)
InputStream.read возвращает int: 0–255 для данных, -1 для EOF. Хранимый signed byte -1 читается как 255. Поэтому данные отличимы от маркера конца.

**Verification expectation:** "255:0:127:-1"; normal completion.

---

## OCP25-J10-002

**Correct answer: C — 2:-1**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
A bulk read may return fewer bytes than requested; after both bytes EOF is -1.

### Пояснение (Русский)
Блочное чтение может вернуть меньше запрошенного; после двух байтов EOF равен -1.

**Verification expectation:** "2:-1"; normal completion.

---

## OCP25-J10-003

**Correct answer: D — 2:3**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
skip advances by two bytes; read obtains the third.

### Пояснение (Русский)
skip перемещается на два байта; read получает третий.

**Verification expectation:** "2:3"; normal completion.

---

## OCP25-J10-004

**Correct answer: D — 2**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
reset restores the marked position, not necessarily the beginning.

### Пояснение (Русский)
reset восстанавливает отмеченную позицию, не обязательно начало.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-005

**Correct answer: A, C — The output is 1.; ByteArrayInputStream.close has no effect.**

**Topic:** Byte and character streams · **Difficulty:** L4

### Explanation (English)
ByteArrayInputStream documents a no-op close. Its first unread byte remains 1. Other stream implementations may release resources on close.

### Пояснение (Русский)
ByteArrayInputStream документирует no-op close. Первый непрочитанный байт остаётся 1. Другие реализации могут освобождать ресурсы при close.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J10-006

**Correct answer: B — 1**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
write(int) writes only the low eight bits; 257 becomes 1.

### Пояснение (Русский)
write(int) записывает младшие восемь бит; 257 становится 1.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J10-007

**Correct answer: C — A**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
toByteArray returns a copy; modifying it does not modify the buffer.

### Пояснение (Русский)
toByteArray возвращает копию; её изменение не меняет буфер.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-008

**Correct answer: C — B**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
reset discards accumulated bytes without closing the stream.

### Пояснение (Русский)
reset удаляет накопленные байты без закрытия потока.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J10-009

**Correct answer: D — 3:3**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
transferTo transfers remaining bytes and returns their count.

### Пояснение (Русский)
transferTo переносит оставшиеся байты и возвращает их количество.

**Verification expectation:** "3:3"; normal completion.

---

## OCP25-J10-010

**Correct answer: A — 65:66:-1**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
Reader.read returns a UTF-16 code unit as int, with -1 for EOF.

### Пояснение (Русский)
Reader.read возвращает кодовую единицу UTF-16 как int, EOF — -1.

**Verification expectation:** "65:66:-1"; normal completion.

---

## OCP25-J10-011

**Correct answer: B — true:true**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
A supplementary character is two UTF-16 code units, not one Reader.read call.

### Пояснение (Русский)
Дополнительный символ состоит из двух кодовых единиц UTF-16, не одного read.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J10-012

**Correct answer: B — IOException**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
StringReader is closed after close; subsequent read throws IOException.

### Пояснение (Русский)
StringReader после close закрыт; последующий read вызывает IOException.

**Verification expectation:** "" then IOException.

---

## OCP25-J10-013

**Correct answer: C — ABC**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
Writer.write(int) writes a character, not its decimal representation.

### Пояснение (Русский)
Writer.write(int) записывает символ, а не десятичное представление.

**Verification expectation:** "ABC"; normal completion.

---

## OCP25-J10-014

**Correct answer: D — null**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
Writer.append(CharSequence) appends the four characters null for a null sequence.

### Пояснение (Русский)
Writer.append(CharSequence) добавляет четыре символа null при null-последовательности.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J10-015

**Correct answer: A — 233:-1**

**Topic:** Byte and character streams · **Difficulty:** L3

### Explanation (English)
InputStreamReader decodes two UTF-8 bytes into one UTF-16 unit U+00E9.

### Пояснение (Русский)
InputStreamReader декодирует два байта UTF-8 в одну UTF-16 единицу U+00E9.

**Verification expectation:** "233:-1"; normal completion.

---

## OCP25-J10-016

**Correct answer: A, B, C — The output is abc:null.; CR, LF and CRLF are recognized line separators.; EOF with no remaining characters returns null.**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L4

### Explanation (English)
readLine removes the terminating separators and returns a, b, c, then null. An empty line is an empty string; EOF is different.

### Пояснение (Русский)
readLine удаляет разделители и возвращает a, b, c, затем null. Пустая строка — пустой String, EOF — другое состояние.

**Verification expectation:** "abc:null"; normal completion.

---

## OCP25-J10-017

**Correct answer: B — 0:null**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
An empty line is an empty string, distinct from EOF null.

### Пояснение (Русский)
Пустая строка — пустой String, в отличие от EOF null.

**Verification expectation:** "0:null"; normal completion.

---

## OCP25-J10-018

**Correct answer: C — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
lines emits one element per line, including the last line without a terminator.

### Пояснение (Русский)
lines выдаёт элемент на строку, включая последнюю без разделителя.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-019

**Correct answer: D — a**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
A mark within the read-ahead limit can be reset.

### Пояснение (Русский)
Mark в пределах read-ahead limit допускает reset.

**Verification expectation:** "a"; normal completion.

---

## OCP25-J10-020

**Correct answer: A, C — The output is 0:1.; flush transfers the pending byte to the underlying stream.**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L4

### Explanation (English)
With an eight-byte buffer, this one-byte write stays buffered until flush. flush transfers it but does not close the stream.

### Пояснение (Русский)
При восьмибайтовом буфере запись одного байта остаётся в буфере до flush. Flush переносит байт, но не закрывает поток.

**Verification expectation:** "0:1"; normal completion.

---

## OCP25-J10-021

**Correct answer: A — A**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
Closing the buffered stream flushes pending output.

### Пояснение (Русский)
Закрытие buffered stream сбрасывает накопленный вывод.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-022

**Correct answer: B — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
U+00E9 requires two bytes in UTF-8.

### Пояснение (Русский)
U+00E9 требует два байта UTF-8.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-023

**Correct answer: C — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
UTF-16BE writes the two-byte code unit without a BOM.

### Пояснение (Русский)
UTF-16BE записывает двухбайтовую кодовую единицу без BOM.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-024

**Correct answer: C — true**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
newLine writes the platform line separator, not necessarily LF alone.

### Пояснение (Русский)
newLine записывает платформенный разделитель строк, не обязательно только LF.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-025

**Correct answer: D — 65**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
PrintWriter.print(int) formats the integer, unlike Writer.write(int).

### Пояснение (Русский)
PrintWriter.print(int) форматирует число, в отличие от Writer.write(int).

**Verification expectation:** "65"; normal completion.

---

## OCP25-J10-026

**Correct answer: A — 1.50**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
printf uses the explicit locale and two fraction digits.

### Пояснение (Русский)
printf использует явную локаль и два дробных знака.

**Verification expectation:** "1.50"; normal completion.

---

## OCP25-J10-027

**Correct answer: B — true**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
PrintWriter records underlying IOExceptions rather than propagating them from print; checkError reports trouble.

### Пояснение (Русский)
PrintWriter фиксирует IOException вместо выброса из print; checkError сообщает ошибку.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-028

**Correct answer: B — 5**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
writeInt writes four bytes and writeBoolean one byte.

### Пояснение (Русский)
writeInt записывает четыре байта, writeBoolean — один.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J10-029

**Correct answer: C — 0:0:1:2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
DataOutputStream writes an int in big-endian order.

### Пояснение (Русский)
DataOutputStream записывает int в big-endian порядке.

**Verification expectation:** "0:0:1:2"; normal completion.

---

## OCP25-J10-030

**Correct answer: D — EOFException**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3

### Explanation (English)
readInt requires four bytes; premature EOF throws EOFException.

### Пояснение (Русский)
readInt требует четыре байта; преждевременный EOF вызывает EOFException.

**Verification expectation:** "" then EOFException.

---

## OCP25-J10-031

**Correct answer: A — 3:c.txt**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
Name count excludes the root, and file name is the final name element.

### Пояснение (Русский)
Количество имён не включает root; file name — последний компонент.

**Verification expectation:** "3:c.txt"; normal completion.

---

## OCP25-J10-032

**Correct answer: A — b**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
Path name indices start at zero.

### Пояснение (Русский)
Индексы компонентов Path начинаются с нуля.

**Verification expectation:** "b"; normal completion.

---

## OCP25-J10-033

**Correct answer: B — true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
subpath end index is exclusive.

### Пояснение (Русский)
Конечный индекс subpath исключён.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-034

**Correct answer: B, E — The result is b.; normalize performs lexical simplification.**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
The redundant a/.. pair is removed lexically. No existence or symlink check occurs, and a relative path remains relative.

### Пояснение (Русский)
Избыточная пара a/.. удаляется лексически. Проверок существования и symlink нет, относительный путь остаётся относительным.

**Verification expectation:** "b"; normal completion.

---

## OCP25-J10-035

**Correct answer: D — true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
Resolving a relative path appends it to the base.

### Пояснение (Русский)
resolve относительного пути добавляет его к основе.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-036

**Correct answer: D — true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
resolve returns the argument when it is absolute.

### Пояснение (Русский)
resolve возвращает аргумент, если тот абсолютный.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-037

**Correct answer: A — true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
resolveSibling resolves against the parent, not against the complete path.

### Пояснение (Русский)
resolveSibling разрешает путь относительно родителя, не полного пути.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-038

**Correct answer: B — true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
Go up from b to common a, then down to c.

### Пояснение (Русский)
От b поднимаемся к общему a, затем к c.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-039

**Correct answer: C — IllegalArgumentException**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
A relative path and an absolute path cannot be relativized against each other.

### Пояснение (Русский)
Относительный и абсолютный пути нельзя relativize друг относительно друга.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J10-040

**Correct answer: C — false**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
startsWith compares path elements, not arbitrary string prefixes.

### Пояснение (Русский)
startsWith сравнивает компоненты пути, не произвольные префиксы строки.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J10-041

**Correct answer: D — true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
The final component b matches the relative path b.

### Пояснение (Русский)
Последний компонент b совпадает с относительным путём b.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-042

**Correct answer: A — false**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
Path equality is not automatic normalization; the redundant dot remains in p.

### Пояснение (Русский)
Равенство Path не выполняет автоматическую нормализацию; точка остаётся в p.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J10-043

**Correct answer: B — false**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
The isolated working directory has no missing file; exists returns false rather than throwing for absence.

### Пояснение (Русский)
В изолированной рабочей директории файла missing нет; exists возвращает false, не исключение.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J10-044

**Correct answer: B — B**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
Default writeString creates or truncates an existing file.

### Пояснение (Русский)
writeString по умолчанию создаёт или усекает существующий файл.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J10-045

**Correct answer: C — AB**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
APPEND adds bytes at the end of an existing file.

### Пояснение (Русский)
APPEND добавляет байты в конец существующего файла.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J10-046

**Correct answer: B, E — UTF-8 encoding of é occupies two bytes.; The output is 2:1.**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
The character U+00E9 is two bytes in UTF-8 but one UTF-16 code unit. writeString completes its write before returning.

### Пояснение (Русский)
Символ U+00E9 занимает два байта UTF-8, но одну единицу UTF-16. writeString завершает запись до возврата.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J10-047

**Correct answer: A — FileAlreadyExistsException**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
createFile fails if the target already exists; it does not truncate.

### Пояснение (Русский)
createFile падает при существующем целевом файле; не усекает.

**Verification expectation:** "" then FileAlreadyExistsException.

---

## OCP25-J10-048

**Correct answer: A — true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
createDirectories creates missing parents and accepts existing directories.

### Пояснение (Русский)
createDirectories создаёт отсутствующих родителей и принимает существующие директории.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-049

**Correct answer: B — NoSuchFileException**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
createDirectory does not create missing parent a; this probe uses the default Linux provider.

### Пояснение (Русский)
createDirectory не создаёт отсутствующего родителя a; проверка использует Linux provider.

**Verification expectation:** "" then NoSuchFileException.

---

## OCP25-J10-050

**Correct answer: C — A:true**

**Topic:** Path and Files · **Difficulty:** L4

### Explanation (English)
copy leaves the source in place and copies its content.

### Пояснение (Русский)
copy сохраняет источник и копирует содержимое.

**Verification expectation:** "A:true"; normal completion.

---

## OCP25-J10-051

**Correct answer: D — A**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
REPLACE_EXISTING permits replacing the target, not appending.

### Пояснение (Русский)
REPLACE_EXISTING разрешает замену цели, не добавление.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-052

**Correct answer: D — false:A**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
Successful move removes the original directory entry and leaves content at target.

### Пояснение (Русский)
Успешный move удаляет исходную запись и оставляет содержимое в цели.

**Verification expectation:** "false:A"; normal completion.

---

## OCP25-J10-053

**Correct answer: A — false**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
deleteIfExists returns false for a missing file.

### Пояснение (Русский)
deleteIfExists возвращает false для отсутствующего файла.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J10-054

**Correct answer: B — NoSuchFileException**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
delete reports absence; this probe uses the default Linux provider.

### Пояснение (Русский)
delete сообщает об отсутствии; проверка использует Linux provider.

**Verification expectation:** "" then NoSuchFileException.

---

## OCP25-J10-055

**Correct answer: C — DirectoryNotEmptyException**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
delete is not recursive; a nonempty directory cannot be removed this way.

### Пояснение (Русский)
delete не рекурсивен; непустой каталог так не удаляется.

**Verification expectation:** "" then DirectoryNotEmptyException.

---

## OCP25-J10-056

**Correct answer: C — 2**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
list yields immediate children only and excludes the starting directory.

### Пояснение (Русский)
list выдаёт только непосредственных детей, не исходный каталог.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-057

**Correct answer: D — 3**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
walk includes the starting path and all descendants.

### Пояснение (Русский)
walk включает исходный путь и всех потомков.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J10-058

**Correct answer: A, C, E — maxDepth 1 includes direct children.; The output is 2.; Depth zero denotes the starting path.**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
The root a is at depth 0 and b at depth 1. The nested file f is depth 2 and excluded. Counting gives 2.

### Пояснение (Русский)
Корень a на глубине 0, b на глубине 1. Вложенный f на глубине 2 исключается. Количество — 2.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-059

**Correct answer: B — 1**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
The predicate selects the regular file, not directories.

### Пояснение (Русский)
Предикат выбирает обычный файл, не каталоги.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J10-060

**Correct answer: B — 2**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
A terminal line separator does not create an additional empty line.

### Пояснение (Русский)
Конечный разделитель не создаёт дополнительную пустую строку.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-061

**Correct answer: C — [A, B]**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
Files.lines returns a lazy line stream; map applies uppercase and try-with-resources closes it.

### Пояснение (Русский)
Files.lines возвращает ленивый поток строк; map применяет uppercase, try-with-resources закрывает поток.

**Verification expectation:** "[A, B]"; normal completion.

---

## OCP25-J10-062

**Correct answer: D — true:3**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
Basic attributes report regular file status and byte size.

### Пояснение (Русский)
Basic attributes сообщают обычный файл и размер в байтах.

**Verification expectation:** "true:3"; normal completion.

---

## OCP25-J10-063

**Correct answer: A — false:true**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
A newly created ordinary file is regular, not a directory.

### Пояснение (Русский)
Созданный обычный файл regular, не директория.

**Verification expectation:** "false:true"; normal completion.

---

## OCP25-J10-064

**Correct answer: B, D — The output is true:false.; A copied directory is initially empty in this example.**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
Files.copy on a directory creates the target directory, not a recursive tree. Child b is absent from c.

### Пояснение (Русский)
Files.copy каталога создаёт целевой каталог, не рекурсивное дерево. Дочерний b отсутствует в c.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J10-065

**Correct answer: B — true**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
isSameFile checks file identity rather than lexical Path equality.

### Пояснение (Русский)
isSameFile проверяет идентичность файла, а не лексическое равенство Path.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-066

**Correct answer: C — x**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
newInputStream reads the file bytes; casting the ASCII byte to char yields x.

### Пояснение (Русский)
newInputStream читает байты; cast ASCII-байта в char даёт x.

**Verification expectation:** "x"; normal completion.

---

## OCP25-J10-067

**Correct answer: D — A**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
Default writer creates/truncates and flushes on close.

### Пояснение (Русский)
Writer по умолчанию создаёт/усекает и сбрасывает буфер при закрытии.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-068

**Correct answer: D — AB**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
Opening the writer with APPEND retains existing content.

### Пояснение (Русский)
Открытие writer с APPEND сохраняет исходное содержимое.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J10-069

**Correct answer: A — IllegalStateException**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
The stream is consumed by the first terminal operation; the JDK detects reuse in this probe.

### Пояснение (Русский)
Поток потреблён первой терминальной операцией; JDK обнаруживает повторное использование в этой проверке.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J10-070

**Correct answer: B — 1**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L4

### Explanation (English)
visitFile is invoked for the regular file, while directory visits have separate callbacks.

### Пояснение (Русский)
visitFile вызывается для обычного файла; каталоги имеют отдельные callbacks.

**Verification expectation:** "1"; normal completion.
