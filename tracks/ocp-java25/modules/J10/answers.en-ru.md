# J10 — Bilingual answer key

## OCP25-J10-001

**Correct answer: B, C, E — The last read returns -1.; read() represents unsigned bytes as int.; The first read returns 255.**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
The signed byte -1 stores bits FF; read widens the unsigned value to int 255. The following reads give 0,127, then -1 for EOF. B,C,E true; A confuses stored data with EOF; D incorrectly uses byte as the return type.

### Пояснение (Русский)
Signed byte -1 хранит биты FF; read возвращает unsigned-значение 255 как int. Затем 0,127 и -1 на EOF. B,C,E верны; A путает данные с EOF; D ошибочно считает результат типом byte.

**Verification expectation:** "255:0:127:-1"; normal completion.

---

## OCP25-J10-002

**Correct answer: C — 2:-1**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
The array has room for five bytes but only two remain in the source. The bulk read consumes both and returns 2; the next single read returns -1. A assumes zero is EOF; B assumes only one byte is read; D confuses capacity with count.

### Пояснение (Русский)
Массив вмещает пять байтов, но в источнике осталось два. Блочное чтение потребляет оба и возвращает 2; следующее чтение даёт -1. A считает EOF нулём; B предполагает чтение только байта; D путает ёмкость с количеством.

**Verification expectation:** "2:-1"; normal completion.

---

## OCP25-J10-003

**Correct answer: D — 2:3**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
skip(2) advances past bytes 1 and 2 and reports two skipped bytes. read returns byte 3 as int. A reads the last skipped byte; B skips all three; C assumes skip is ineffective.

### Пояснение (Русский)
skip(2) проходит байты 1 и 2 и сообщает два пропущенных байта. read возвращает 3 как int. A читает последний пропущенный байт; B пропускает все три; C считает skip неэффективным.

**Verification expectation:** "2:3"; normal completion.

---

## OCP25-J10-004

**Correct answer: D — 2**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
After reading 1, position is 1. mark records that position; the next read consumes 2. reset restores position 1, so read again gives 2. A resets to the initial position instead; B ignores reset; C assumes the mark is invalid. This stream does not use readAheadLimit to invalidate a mark.

### Пояснение (Русский)
После чтения 1 позиция равна 1. mark сохраняет её; следующее чтение потребляет 2. reset восстанавливает позицию 1, поэтому снова читается 2. A сбрасывает к началу; B игнорирует reset; C предполагает недействительную отметку. Этот поток не использует readAheadLimit для аннулирования mark.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-005

**Correct answer: A, C — The output is 1.; ByteArrayInputStream.close has no effect.**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
close is a no-op for ByteArrayInputStream; its data and cursor remain usable. A,C true. B generalizes file-stream behavior; D incorrectly moves the cursor to EOF; E ignores the legal methods and declared throws.

### Пояснение (Русский)
close у ByteArrayInputStream — no-op; данные и позиция доступны. A,C верны. B обобщает поведение файловых потоков; D ошибочно переводит курсор в EOF; E игнорирует допустимые методы и throws.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J10-006

**Correct answer: B — 1**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayOutputStream.html)

### Explanation (English)
write(int) writes only the low eight bits: 257 is 0x101, so byte 0x01 is stored and prints 1. C retains all int bits; D confuses the value with 0xFF; A assumes a memory-backed write fails.

### Пояснение (Русский)
write(int) пишет только младшие восемь бит: 257 = 0x101, сохраняется 0x01 и печатается 1. C сохраняет все биты int; D путает значение с 0xFF; A предполагает сбой записи в память.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J10-007

**Correct answer: C — A**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 ByteArrayOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayOutputStream.html)

### Explanation (English)
toByteArray returns a separate copy. Changing b[0] to 66 cannot modify the internal byte 65. UTF-8 decoding yields A. A prints a numeric representation; B rejects valid calls; D assumes the returned array aliases the internal buffer.

### Пояснение (Русский)
toByteArray возвращает отдельную копию. Изменение b[0] на 66 не меняет внутренний байт 65. UTF-8 декодирует A. A печатает число; B отклоняет допустимые вызовы; D предполагает общую ссылку на внутренний буфер.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-008

**Correct answer: C — B**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayOutputStream.html)

### Explanation (English)
reset clears the accumulated byte count, not the usability of the stream. The following write stores 66, decoded as B. A ignores the second write; B assumes reset closes the stream; D ignores reset.

### Пояснение (Русский)
reset сбрасывает количество накопленных байтов, не пригодность потока. Затем записывается 66, декодируется B. A игнорирует вторую запись; B считает reset закрытием; D игнорирует reset.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J10-009

**Correct answer: D — 3:3**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 InputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/InputStream.html)

### Explanation (English)
transferTo copies all three remaining bytes into b and returns the transferred count as long. b.size is 3, yielding 3:3. A assumes a single-byte transfer; B assumes no data is written; C overlooks the API.

### Пояснение (Русский)
transferTo копирует три оставшихся байта в b и возвращает количество как long. b.size равен 3: итог 3:3. A предполагает перенос одного байта; B предполагает отсутствие записи; C игнорирует API.

**Verification expectation:** "3:3"; normal completion.

---

## OCP25-J10-010

**Correct answer: A — 65:66:-1**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 StringReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/StringReader.html)

### Explanation (English)
Reader.read returns an int representing a UTF-16 code unit, not char. A and B have values 65 and 66; the exhausted reader returns -1. B assumes character formatting; C uses the wrong EOF sentinel; D rejects legal calls.

### Пояснение (Русский)
Reader.read возвращает int с кодовой единицей UTF-16, не char. A и B имеют значения 65 и 66; исчерпанный reader возвращает -1. B предполагает вывод символов; C использует неверный EOF; D отклоняет допустимые вызовы.

**Verification expectation:** "65:66:-1"; normal completion.

---

## OCP25-J10-011

**Correct answer: B — true:true**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 Reader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Reader.html)

### Explanation (English)
The supplementary character U+1F600 occupies two UTF-16 code units, D83D and DE00. Each read consumes one unit; high then low surrogate tests both succeed. A assumes neither is a surrogate; C,D recognize only one half.

### Пояснение (Русский)
Символ U+1F600 занимает две единицы UTF-16: D83D и DE00. Каждый read потребляет одну; проверки high, затем low surrogate обе успешны. A предполагает отсутствие суррогатов; C,D распознают только одну половину.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J10-012

**Correct answer: B — IOException**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 StringReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/StringReader.html)

### Explanation (English)
Unlike ByteArrayInputStream, StringReader becomes unusable after close. read checks the closed state and throws IOException. A names the wrong exception; C confuses closed state with EOF; D assumes the unused result prevents execution.

### Пояснение (Русский)
В отличие от ByteArrayInputStream, StringReader после close непригоден для чтения. read проверяет закрытое состояние и выбрасывает IOException. A называет другой тип; C путает закрытие с EOF; D предполагает, что игнорирование результата отменяет вызов.

**Verification expectation:** "" then IOException.

---

## OCP25-J10-013

**Correct answer: C — ABC**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 StringWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/StringWriter.html)

### Explanation (English)
write(int) stores the low 16 bits as one char, so 65 is A. append adds BC to the same writer; toString gives ABC. A drops A; B rejects the valid methods; D confuses write with numeric print.

### Пояснение (Русский)
write(int) сохраняет младшие 16 бит как char: 65 — A. append добавляет BC к тому же writer; toString даёт ABC. A теряет A; B отклоняет методы; D путает write с числовым print.

**Verification expectation:** "ABC"; normal completion.

---

## OCP25-J10-014

**Correct answer: D — null**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 Writer API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Writer.html)

### Explanation (English)
The cast selects append(CharSequence); a null argument is represented by four characters n,u,l,l. The StringWriter object itself is nonnull. A assumes no-op; B confuses null content with null receiver; C rejects a valid overload.

### Пояснение (Русский)
Cast выбирает append(CharSequence); null-аргумент представляется четырьмя символами n,u,l,l. Сам StringWriter не null. A предполагает no-op; B путает null-содержимое с null-receiver; C отклоняет допустимую перегрузку.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J10-015

**Correct answer: A — 233:-1**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 InputStreamReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/InputStreamReader.html)

### Explanation (English)
UTF-8 encodes é as bytes C3 A9. InputStreamReader decodes those two bytes into one UTF-16 unit U+00E9=233. The second read is EOF. B reads raw bytes instead; C uses zero as EOF; D ignores the charset constructor.

### Пояснение (Русский)
UTF-8 кодирует é байтами C3 A9. InputStreamReader декодирует два байта в одну единицу U+00E9=233. Второе чтение — EOF. B читает сырые байты; C использует ноль как EOF; D игнорирует конструктор с charset.

**Verification expectation:** "233:-1"; normal completion.

---

## OCP25-J10-016

**Correct answer: A, B, C — The output is abc:null.; CR, LF and CRLF are recognized line separators.; EOF with no remaining characters returns null.**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 BufferedReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
readLine recognizes CRLF as one delimiter, then LF and CR. It returns a,b,c without terminators, then null. A,B,C true; D confuses EOF with an empty line; E incorrectly retains delimiters.

### Пояснение (Русский)
readLine распознаёт CRLF как один разделитель, затем LF и CR. Возвращает a,b,c без разделителей, затем null. A,B,C верны; D путает EOF с пустой строкой; E ошибочно сохраняет разделители.

**Verification expectation:** "abc:null"; normal completion.

---

## OCP25-J10-017

**Correct answer: B — 0:null**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
The leading newline terminates a zero-character line, so length is 0. The next read sees EOF and returns null; concatenation renders 0:null. A incorrectly treats the first result as null; C includes the delimiter in length; D uses the byte-read EOF sentinel.

### Пояснение (Русский)
Начальный newline завершает строку без символов, length=0. Следующий read видит EOF и возвращает null; конкатенация даёт 0:null. A ошибочно считает первый результат null; C включает разделитель в длину; D использует EOF от байтового read.

**Verification expectation:** "0:null"; normal completion.

---

## OCP25-J10-018

**Correct answer: C — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
lines emits a and b; the final unterminated line still counts. A invents an additional empty line; B rejects a valid source; D drops b because it lacks a final newline.

### Пояснение (Русский)
lines выдаёт a и b; последняя строка без разделителя тоже учитывается. A добавляет лишнюю пустую строку; B отклоняет допустимый источник; D теряет b без завершающего newline.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-019

**Correct answer: D — a**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
mark(4) records the initial position with a four-character read-ahead limit. One read does not exceed it; reset returns to the initial position and the cast to char prints a. A ignores reset; B advances twice; C assumes the limit was exceeded.

### Пояснение (Русский)
mark(4) сохраняет начальную позицию с лимитом четырёх символов. Одно чтение не превышает лимит; reset возвращает начало, cast в char печатает a. A игнорирует reset; B проходит два символа; C считает лимит превышенным.

**Verification expectation:** "a"; normal completion.

---

## OCP25-J10-020

**Correct answer: A, C — The output is 0:1.; flush transfers the pending byte to the underlying stream.**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 BufferedOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedOutputStream.html)

### Explanation (English)
One byte fits in the eight-byte buffer. Before flush, b.size is 0; afterward it is 1. A,C true; B assumes every write bypasses the buffer; D confuses flush and close; E denies successful flushing.

### Пояснение (Русский)
Один байт помещается в восьмибайтовый буфер. До flush b.size=0, после — 1. A,C верны; B считает, что любая запись обходит буфер; D путает flush с close; E отрицает успешный flush.

**Verification expectation:** "0:1"; normal completion.

---

## OCP25-J10-021

**Correct answer: A — A**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedOutputStream.html)

### Explanation (English)
Closing the buffered wrapper flushes its pending byte 65 before completing cleanup. The underlying ByteArrayOutputStream can still be inspected; UTF-8 yields A. B ignores close-time flush; C prints the numeric byte; D assumes close invalidates the memory buffer.

### Пояснение (Русский)
Закрытие buffered wrapper сбрасывает ожидающий байт 65 до завершения очистки. Нижележащий ByteArrayOutputStream можно прочитать; UTF-8 даёт A. B игнорирует flush при close; C печатает число; D считает, что close делает буфер памяти недоступным.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-022

**Correct answer: B — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 OutputStreamWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/OutputStreamWriter.html)

### Explanation (English)
The writer encodes é in UTF-8 as C3 A9; closing ensures pending output reaches b. The byte count is two. A rejects a valid charset constructor; C counts UTF-16 units instead; D assumes four bytes for this code point.

### Пояснение (Русский)
Writer кодирует é в UTF-8 как C3 A9; close передаёт остаток в b. Количество байтов 2. A отклоняет конструктор с charset; C считает единицы UTF-16; D предполагает четыре байта для этого code point.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-023

**Correct answer: C — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 OutputStreamWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/OutputStreamWriter.html)

### Explanation (English)
UTF-16BE encodes A as 00 41 without a BOM. The size is 2 after close. A includes a nonexistent BOM; B assumes encoding ASCII in UTF-16BE fails; D treats the encoding as UTF-8.

### Пояснение (Русский)
UTF-16BE кодирует A как 00 41 без BOM. После close размер 2. A включает несуществующий BOM; B предполагает сбой кодирования ASCII; D применяет UTF-8.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-024

**Correct answer: C — true**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 BufferedWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedWriter.html)

### Explanation (English)
newLine writes the platform line separator, and close flushes to StringWriter. The comparison uses that same separator, so it is true even if the separator is not LF. A rejects valid code; B predicts a nonexistent I/O error; D assumes a different terminator.

### Пояснение (Русский)
newLine пишет платформенный разделитель строк, close сбрасывает в StringWriter. Сравнение использует тот же разделитель, поэтому true даже если разделитель не LF. A отклоняет код; B предсказывает отсутствующий I/O-сбой; D предполагает другой разделитель.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-025

**Correct answer: D — 65**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 PrintWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintWriter.html)

### Explanation (English)
print(int) formats the decimal text 65, unlike write(int) which writes a character. Closing completes output and StringWriter.toString exposes it. A uses character semantics; B ignores the written text; C assumes PrintWriter propagates a checked write error here.

### Пояснение (Русский)
print(int) форматирует десятичный текст 65, в отличие от write(int), пишущего символ. Close завершает вывод, StringWriter.toString показывает его. A использует символьную семантику; B игнорирует запись; C предполагает checked-ошибку записи через PrintWriter здесь.

**Verification expectation:** "65"; normal completion.

---

## OCP25-J10-026

**Correct answer: A — 1.50**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 PrintWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintWriter.html)

### Explanation (English)
The explicit US locale uses decimal point. %.2f formats two fractional digits, giving 1.50. B uses decimal comma; C omits required trailing zero; D rejects the locale-aware varargs overload.

### Пояснение (Русский)
Явная US-локаль использует точку. %.2f форматирует два дробных знака: 1.50. B использует запятую; C теряет завершающий ноль; D отклоняет locale-aware varargs-перегрузку.

**Verification expectation:** "1.50"; normal completion.

---

## OCP25-J10-027

**Correct answer: B — true**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 PrintWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintWriter.html)

### Explanation (English)
Bad.write throws IOException, but PrintWriter records I/O trouble instead of propagating that checked exception from print. checkError reports true. A assumes the caller must catch IOException; C ignores the internal error state; D assumes the wrapped exception escapes directly.

### Пояснение (Русский)
Bad.write выбрасывает IOException, но PrintWriter фиксирует I/O-ошибку вместо распространения checked exception из print. checkError возвращает true. A предполагает обязательный catch; C игнорирует внутреннее состояние ошибки; D предполагает прямой выброс обёрнутого исключения.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-028

**Correct answer: B — 5**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 DataOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/DataOutputStream.html)

### Explanation (English)
writeInt stores four bytes and writeBoolean one byte; the resulting size is five. C counts values rather than bytes; D incorrectly assumes both values occupy four bytes; A rejects legal methods.

### Пояснение (Русский)
writeInt сохраняет четыре байта, writeBoolean — один; размер пять. C считает значения вместо байтов; D считает оба значения четырёхбайтовыми; A отклоняет методы.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J10-029

**Correct answer: C — 0:0:1:2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 DataOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/DataOutputStream.html)

### Explanation (English)
258 equals 0x00000102. writeInt emits four bytes most-significant first; readUnsignedByte returns 0,0,1,2. A incorrectly places the nonzero bytes first; D uses little-endian order; B assumes the complete four-byte source is truncated.

### Пояснение (Русский)
258 = 0x00000102. writeInt выдаёт четыре байта начиная со старшего; readUnsignedByte возвращает 0,0,1,2. A неверно ставит ненулевые байты первыми; D использует little-endian; B считает полный четырёхбайтовый источник обрезанным.

**Verification expectation:** "0:0:1:2"; normal completion.

---

## OCP25-J10-030

**Correct answer: D — EOFException**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 DataInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/DataInputStream.html)

### Explanation (English)
readInt requires four bytes; only two are available. It throws EOFException rather than returning a sentinel or partial value. A applies InputStream.read EOF convention; B decodes a short; C assumes ignoring the return value suppresses the exception.

### Пояснение (Русский)
readInt требует четыре байта, доступны только два. Возникает EOFException, не маркер или частичное значение. A применяет EOF от InputStream.read; B декодирует short; C считает игнорирование return подавлением исключения.

**Verification expectation:** "" then EOFException.

---

## OCP25-J10-031

**Correct answer: A — 3:c.txt**

**Topic:** Path and Files · **Difficulty:** L1 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
The relative path has three name elements a,b,c.txt. getFileName returns the last element. B drops one component; C selects the parent component; D rejects legal Path methods.

### Пояснение (Русский)
Относительный путь имеет три компонента a,b,c.txt. getFileName возвращает последний. B теряет компонент; C выбирает родительский компонент; D отклоняет методы Path.

**Verification expectation:** "3:c.txt"; normal completion.

---

## OCP25-J10-032

**Correct answer: A — b**

**Topic:** Path and Files · **Difficulty:** L1 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
getName uses zero-based indices: a=0,b=1,c=2. B selects index 0; C selects index 2; D assumes the valid index is outside the range.

### Пояснение (Русский)
getName использует индексы от нуля: a=0,b=1,c=2. B выбирает 0; C выбирает 2; D считает допустимый индекс выходящим за диапазон.

**Verification expectation:** "b"; normal completion.

---

## OCP25-J10-033

**Correct answer: B — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
subpath includes begin index 0 and excludes end index 2, yielding a/b. The constructed comparison path is identical on the specified provider. A rejects the API; C assumes an inclusive end; D assumes a valid range is invalid.

### Пояснение (Русский)
subpath включает индекс 0, исключает конечный 2, получаем a/b. Путь сравнения идентичен у заданного provider. A отклоняет API; C включает конечный индекс; D считает допустимый диапазон недопустимым.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-034

**Correct answer: B, E — The result is b.; normalize performs lexical simplification.**

**Topic:** Path and Files · **Difficulty:** L3 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
normalize removes the lexical pair a/.., leaving relative b. B,E true; A confuses normalization with toAbsolutePath; C,D confuse lexical transformation with filesystem lookup or toRealPath. Symlinks can make normalized paths refer to different objects.

### Пояснение (Русский)
normalize удаляет лексическую пару a/.., оставляя относительный b. B,E верны; A путает normalize с toAbsolutePath; C,D путают лексическое преобразование с файловым поиском или toRealPath. Symlink может привести к различным объектам после нормализации.

**Verification expectation:** "b"; normal completion.

---

## OCP25-J10-035

**Correct answer: D — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
resolve(String) converts b into a relative path and appends it to a, yielding a/b. D true; A assumes replacement instead of joining; B assumes filesystem access; C overlooks the String overload.

### Пояснение (Русский)
resolve(String) превращает b в относительный путь и добавляет к a, получаем a/b. D верно; A предполагает замену вместо объединения; B предполагает файловый доступ; C игнорирует перегрузку String.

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
