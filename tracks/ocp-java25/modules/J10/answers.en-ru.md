# J10 — Bilingual answer key

## OCP25-J10-001

**Correct answer: B, C, E — The last read returns -1.; read() represents unsigned bytes as int.; The first read returns 255.**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
The signed byte -1 stores bits FF; read widens the unsigned value to int 255. The following reads give 0,127, then -1 for EOF. B,C,E true; A confuses stored data with EOF; D incorrectly uses byte as the return type.

Try changing `new byte[]{-1,0,127}` to `new byte[]{-128,0,127}`. Predict the result first.

The first stored byte has bit pattern 10000000. read() widens its unsigned value to the int 128. The next two reads produce 0 and 127. Only the fourth call sees the end and returns −1.

### Пояснение (Русский)
Раздели четыре чтения на три байта данных и одно чтение после конца потока. Биты первого байта — 11111111. Метод read() возвращает их в int как 255. Следом придут 0 и 127, а только потом служебное значение −1. Верны B, C и E. В A смешаны байт из массива и признак конца потока. В D указан неверный тип результата.

Замени `new byte[]{-1,0,127}` на `new byte[]{-128,0,127}` и предскажи результат.

Первый байт имеет биты 10000000. Метод read() возвращает их как беззнаковое значение 128 типа int. Следующие чтения дают 0 и 127. Только четвёртое чтение достигает конца потока и возвращает −1.

**Verification expectation:** "255:0:127:-1"; normal completion.

---

## OCP25-J10-002

**Correct answer: C — 2:-1**

**Topic:** Byte and character streams · **Difficulty:** L2 · **Reference:** Java SE 25 ByteArrayInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ByteArrayInputStream.html)

### Explanation (English)
The array has room for five bytes but only two remain in the source. The bulk read consumes both and returns 2; the next single read returns -1. A assumes zero is EOF; B assumes only one byte is read; D confuses capacity with count.

Try changing `new byte[5]` to `new byte[1]`. Predict the result first.

The buffer now holds one byte. The bulk read consumes the first byte and returns a count of 1. The subsequent single-byte read returns the value of the remaining byte, 2.

### Пояснение (Русский)
В первом вызове аргумент — буфер на пять байтов. В потоке всего два байта, и ByteArrayInputStream копирует оба. Первое напечатанное число 2 означает количество. Второй вызов уже достиг конца и возвращает −1. Ответ C. Ноль (A) мог бы быть значением байта данных. Вариант B пропускает чтение второго байта в буфер. Пять (D) — вместимость, а не число прочитанных байтов.

Замени `new byte[5]` на `new byte[1]` и предскажи результат.

Буфер вмещает один байт. Первое чтение забирает этот байт и возвращает количество прочитанного, 1. Второе чтение без аргументов возвращает значение оставшегося байта, 2.

**Verification expectation:** "2:-1"; normal completion.

---

## OCP25-J10-003

**Correct answer: B — 8:0:9**

**Topic:** Object serialization · **Difficulty:** L4 · **Reference:** Java SE 25 ObjectOutputStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectOutputStream.html)

### Explanation (English)
B: ordinary n is restored; transient t is zero because D's initializer does not run; static s remains 9. A restores transient/static values, C restores static state, D loses ordinary state.

### Пояснение (Русский)
B: обычное n восстанавливается, transient t равно нулю, инициализатор D не выполняется; static s остаётся 9. A восстанавливает transient/static, C восстанавливает static, D теряет обычное поле.

**Verification expectation:** "8:0:9"; normal completion.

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

Try replacing `System.out.print(s.read());` with `System.out.print(s.read()+":"+s.read());`. Predict before running.

Closing ByteArrayInputStream has no effect; both bytes remain readable.

### Пояснение (Русский)
close у ByteArrayInputStream — no-op; данные и позиция доступны. A,C верны. B обобщает поведение файловых потоков; D ошибочно переводит курсор в EOF; E игнорирует допустимые методы и throws.

Замени `System.out.print(s.read());` на `System.out.print(s.read()+":"+s.read());`. Сначала предскажи результат.

Закрытие ByteArrayInputStream ничего не меняет: оба байта доступны.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J10-006

**Correct answer: C — 2:11**

**Topic:** Object serialization · **Difficulty:** L4 · **Reference:** Java SE 25 ObjectInputStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectInputStream.html)

### Explanation (English)
C: the first nonserializable superclass constructor initializes p to 2; n is restored as 11. A serializes p, B reruns D's initializer, D omits P's initialization.

### Пояснение (Русский)
C: конструктор первого несериализуемого предка задаёт p=2, n восстанавливается как 11. A сериализует p, B повторно запускает инициализатор D, D пропускает инициализацию P.

**Verification expectation:** "2:11"; normal completion.

---


## OCP25-J10-007

**Correct answer: D — InvalidClassException**

**Topic:** Object serialization · **Difficulty:** L4 · **Reference:** Java SE 25 ObjectInputStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectInputStream.html)

### Explanation (English)
D: the nonserializable superclass has no accessible no-argument constructor, so deserialization fails. A ignores legal Java source, B confuses writing an invalid graph with reconstruction, C assumes D's constructor is invoked.

### Пояснение (Русский)
D: у несериализуемого предка нет доступного конструктора без аргументов, поэтому чтение завершается InvalidClassException. A ошибочно отвергает исходник, B путает запись графа с восстановлением, C предполагает вызов конструктора D.

**Verification expectation:** ""; InvalidClassException.

---


## OCP25-J10-008

**Correct answer: A — NotSerializableException**

**Topic:** Object serialization · **Difficulty:** L3 · **Reference:** Java SE 25 ObjectOutputStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectOutputStream.html)

### Explanation (English)
A: serializability of the root does not make its ordinary referenced Object serializable. B assumes a compile-time constraint on writeObject(Object), C ignores graph traversal, D concerns class loading during reading.

### Пояснение (Русский)
A: Serializable корня не делает обычный объект по ссылке сериализуемым. B ошибочно требует проверку writeObject(Object) при компиляции, C игнорирует обход графа, D относится к загрузке классов при чтении.

**Verification expectation:** ""; NotSerializableException.

---


## OCP25-J10-009

**Correct answer: B — 4:4:true**

**Topic:** Object serialization · **Difficulty:** L4 · **Reference:** Java SE 25 ObjectOutputStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectOutputStream.html)

### Explanation (English)
B: a repeated write of the same object on one stream writes a handle, not a fresh snapshot. Both reads resolve to one object with the first saved value. A assumes two independent copies, C assumes a later update with same identity, D assumes the later field value replaced the stream data.

### Пояснение (Русский)
B: повторная запись того же объекта в один поток записывает handle, а не новый снимок. Оба чтения дают один объект с первым значением. A предполагает независимые копии, C обновление при общей идентичности, D замену ранее записанного значения.

**Verification expectation:** "4:4:true"; normal completion.

---


## OCP25-J10-010

**Correct answer: C — 6:3:2**

**Topic:** UTF-8 and UTF-16 · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/InputStreamReader.html)

### Explanation (English)
UTF-8 uses two bytes for é and four for 😀. Reader yields three UTF-16 units, but the string contains two code points.

Distractors in order (A = `6:2:2`; B = `3:3:2`; D = `6:3:3`): Counts code points as reads; counts UTF-16 units as bytes; counts surrogate halves as code points.

### Пояснение (Русский)
é занимает два байта UTF-8, 😀 — четыре. Reader возвращает UTF-16 единицы: é и две половины суррогатной пары. Code points всего два.

Правильный ответ — C. Неверные варианты по порядку (A = `6:2:2`; B = `3:3:2`; D = `6:3:3`): Считает code points вместо чтений; путает байты и UTF-16; считает половины пары отдельными code points.

**Verification expectation:** "6:3:2"; normal completion.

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

Try replacing `s.close();s.read();` with `System.out.print(s.read());`. Predict before running.

Without close the reader returns the UTF-16 unit for A.

### Пояснение (Русский)
В отличие от ByteArrayInputStream, StringReader после close непригоден для чтения. read проверяет закрытое состояние и выбрасывает IOException. A называет другой тип; C путает закрытие с EOF; D предполагает, что игнорирование результата отменяет вызов.

Замени `s.close();s.read();` на `System.out.print(s.read());`. Сначала предскажи результат.

Без close reader возвращает кодовую единицу UTF-16 буквы A.

**Verification expectation:** "" then IOException.

---

## OCP25-J10-013

**Correct answer: C — 4:9:false**

**Topic:** Object serialization · **Difficulty:** L4 · **Reference:** Java SE 25 ObjectOutputStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectOutputStream.html)

### Explanation (English)
C: reset clears the stream's object handles; the next write captures a new snapshot and the reader resets its handles too. A ignores reset, B rewrites the first value, D incorrectly shares identity.

### Пояснение (Русский)
C: reset очищает таблицу handle, следующая запись создаёт новый снимок, а reader также сбрасывает handle. A игнорирует reset, B изменяет первое значение, D ошибочно сохраняет общую идентичность.

**Verification expectation:** "4:9:false"; normal completion.

---


## OCP25-J10-014

**Correct answer: D — 71**

**Topic:** Object serialization · **Difficulty:** L3 · **Reference:** Java SE 25 ObjectStreamClass (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectStreamClass.html)

### Explanation (English)
D: the explicit private static final long serialVersionUID defines the version. A/B invent a default; C rejects a legal declaration. A version mismatch on reading a stream normally yields InvalidClassException; this probe checks the declared UID, not a cross-version read.

### Пояснение (Русский)
D: явный private static final long serialVersionUID задаёт версию. A/B выдумывают значение по умолчанию, C отвергает допустимое объявление. Несовпадение версии при чтении обычно вызывает InvalidClassException; здесь проверяется объявленный UID, не чтение другой версии.

**Verification expectation:** "71"; normal completion.

---


## OCP25-J10-015

**Correct answer: A — 233:-1**

**Topic:** Byte and character streams · **Difficulty:** L3 · **Reference:** Java SE 25 InputStreamReader API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/InputStreamReader.html)

### Explanation (English)
UTF-8 encodes é as bytes C3 A9. InputStreamReader decodes those two bytes into one UTF-16 unit U+00E9=233. The second read is EOF. B reads raw bytes instead; C uses zero as EOF; D reverses the data read and EOF order.

Try replacing `r.read()+":"+r.read()` with `(int)'é'+":"+"é".getBytes(UTF_8).length`. Predict before running.

One UTF-16 unit can occupy two UTF-8 bytes.

### Пояснение (Русский)
UTF-8 кодирует é байтами C3 A9. InputStreamReader декодирует два байта в одну единицу U+00E9=233. Второе чтение — EOF. B читает сырые байты; C использует ноль как EOF; D меняет местами чтение данных и EOF.

Замени `r.read()+":"+r.read()` на `(int)'é'+":"+"é".getBytes(UTF_8).length`. Сначала предскажи результат.

Одна кодовая единица UTF-16 может занимать два байта UTF-8.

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

**Correct answer: D — a:0:b:null**

**Topic:** Line boundaries and EOF · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
CRLF is one terminator. The following LF ends an empty line. The trailing CR terminates b without adding another line.

Distractors in order (A = `a:1:b:null`; B = `a:0:b:`; C = `a:0:null:b`): Counts a separator as content; invents a final empty line; misorders reads.

### Пояснение (Русский)
CRLF — один разделитель. Следующий LF завершает пустую строку длиной 0. Последний CR завершает b, не создавая ещё одну строку. При EOF возвращается null.

Правильный ответ — D. Неверные варианты по порядку (A = `a:1:b:null`; B = `a:0:b:`; C = `a:0:null:b`): Включает разделитель в содержимое; выдумывает последнюю пустую строку; нарушает порядок чтения.

**Verification expectation:** "a:0:b:null"; normal completion.

---

## OCP25-J10-018

**Correct answer: A — a:[b, c]**

**Topic:** Reader and terminal stream consumption · **Difficulty:** L3 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
The first readLine consumes a. The stream starts at the remaining reader position and toList drains b and c. No assumption about post-stream reader position is needed.

Distractors in order (B = `a:[a, b, c]`; C = `b:[c]`; D = `a:[]`): Restarts the reader; misstates the first read; treats lazy creation as an empty terminal result.

### Пояснение (Русский)
readLine потребляет a. Поток lines начинает с оставшейся позиции, toList собирает b и c. Положение Reader после завершения потока здесь не проверяется.

Правильный ответ — A. Неверные варианты по порядку (B = `a:[a, b, c]`; C = `b:[c]`; D = `a:[]`): Начинает чтение заново; неверно определяет первую строку; путает ленивое создание потока с пустым результатом.

**Verification expectation:** "a:[b, c]"; normal completion.

---

## OCP25-J10-019

**Correct answer: B — bcbc**

**Topic:** BufferedReader mark/reset · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedReader.html)

### Explanation (English)
Mark is after a; two reads stay within the limit of four. Reset returns to b even though the original buffer is smaller.

Distractors in order (A = `bcde`; C = `bcab`; D = `IOException`): Ignores reset; resets to start; confuses buffer size and mark limit.

### Пояснение (Русский)
После чтения a mark сохраняет позицию перед b. Два чтения не превышают readAheadLimit=4. reset возвращает к b, даже если исходный буфер меньше лимита.

Правильный ответ — B. Неверные варианты по порядку (A = `bcde`; C = `bcab`; D = `IOException`): Игнорирует reset; возвращает к началу; путает размер буфера и лимит mark.

**Verification expectation:** "bcbc"; normal completion.

---

## OCP25-J10-020

**Correct answer: A, C — The output is 0:1.; flush transfers the pending byte to the underlying stream.**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 BufferedOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedOutputStream.html)

### Explanation (English)
One byte fits in the eight-byte buffer. Before flush, b.size is 0; afterward it is 1. A,C true; B assumes every write bypasses the buffer; D confuses flush and close; E denies successful flushing.

Try replacing `w.flush();` with `w.close();`. Predict before running.

Closing flushes the pending byte; the underlying byte array remains inspectable.

### Пояснение (Русский)
Один байт помещается в восьмибайтовый буфер. До flush b.size=0, после — 1. A,C верны; B считает, что любая запись обходит буфер; D путает flush с close; E отрицает успешный flush.

Замени `w.flush();` на `w.close();`. Сначала предскажи результат.

close сбрасывает ожидающий байт; содержимое ByteArrayOutputStream остаётся доступным.

**Verification expectation:** "0:1"; normal completion.

---

## OCP25-J10-021

**Correct answer: C — 6:30:0**

**Topic:** Deserialization constructors and transient initialization · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Serializable.html)

### Explanation (English)
The nonserializable superclass constructor initializes p to 6. D's constructor and initializers do not run. n is restored and transient t is zero.

Distractors in order (A = `20:30:40`; B = `6:8:10`; D = `5:30:9`): Serializes all fields; runs D's constructor; misapplies both classes' initialization.

### Пояснение (Русский)
При десериализации вызывается конструктор первого несериализуемого предка P: p=6. Конструктор и инициализаторы D не исполняются. n восстанавливается из потока, transient t получает 0.

Правильный ответ — C. Неверные варианты по порядку (A = `20:30:40`; B = `6:8:10`; D = `5:30:9`): Сериализует все поля; запускает конструктор D; неверно применяет инициализацию обоих классов.

**Verification expectation:** "6:30:0"; normal completion.

---

## OCP25-J10-022

**Correct answer: B — 2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L2 · **Reference:** Java SE 25 OutputStreamWriter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/OutputStreamWriter.html)

### Explanation (English)
The writer encodes é in UTF-8 as C3 A9; closing ensures pending output reaches b. The byte count is two. A rejects a valid charset constructor; C counts UTF-16 units instead; D assumes four bytes for this code point.

Try replacing `w.write("é")` with `w.write("😀")`. Predict before running.

The supplementary code point occupies four UTF-8 bytes.

### Пояснение (Русский)
Writer кодирует é в UTF-8 как C3 A9; close передаёт остаток в b. Количество байтов 2. A отклоняет конструктор с charset; C считает единицы UTF-16; D предполагает четыре байта для этого code point.

Замени `w.write("é")` на `w.write("😀")`. Сначала предскажи результат.

Дополнительная кодовая точка занимает четыре байта UTF-8.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-023

**Correct answer: A — ClassCastException**

**Topic:** Object serialization · **Difficulty:** L3 · **Reference:** Java SE 25 ObjectInputStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectInputStream.html)

### Explanation (English)
A: readObject returns Object and restores String; the explicit cast compiles but fails at runtime. B assumes a missing class, C ignores the Object return type, D overlooks the cast.

### Пояснение (Русский)
A: readObject возвращает Object и восстанавливает String; явное приведение компилируется, но падает при выполнении. B предполагает отсутствующий класс, C игнорирует тип Object, D пропускает cast.

**Verification expectation:** ""; ClassCastException.

---


## OCP25-J10-024

**Correct answer: B — char[]:String**

**Topic:** Console I/O · **Difficulty:** L3 · **Reference:** Java SE 25 Console (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Console.html)

### Explanation (English)
B: readPassword returns char[] (can be cleared), readLine returns String. A confuses password with line, C gives the wrong line type, D rejects legal reflection. No interactive console is required for this probe.

### Пояснение (Русский)
B: readPassword возвращает char[] (можно очистить), readLine — String. A путает пароль со строкой, C ошибается в типе строки, D отвергает допустимую рефлексию. Для проверки не нужна интерактивная консоль.

**Verification expectation:** "char[]:String"; normal completion.

---


## OCP25-J10-025

**Correct answer: C — NO**

**Topic:** Console I/O · **Difficulty:** L3 · **Reference:** Java SE 25 Console (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Console.html)

### Explanation (English)
C: the conditional operator evaluates only its chosen branch; the null receiver is never dereferenced. A assumes eager evaluation, B assumes readLine declares a checked exception, D confuses the literal with a null result. System.console may return null; the explicit fixture avoids environment dependence.

### Пояснение (Русский)
C: тернарный оператор вычисляет только выбранную ветвь; null receiver не разыменовывается. A предполагает вычисление обеих ветвей, B ошибочно требует checked exception от readLine, D путает литерал с null. System.console может вернуть null; явный fixture исключает зависимость от среды.

**Verification expectation:** "NO"; normal completion.

---


## OCP25-J10-026

**Correct answer: D — caught:true**

**Topic:** PrintWriter and checked I/O errors · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/PrintWriter.html)

### Explanation (English)
Direct Writer.write propagates IOException. PrintWriter records the failure instead of propagating it; checkError returns true.

Distractors in order (A = `caught:false`; B = `IOException`; C = `Compilation fails`): Ignores error flag; assumes PrintWriter propagates; rejects legal checked exception handling.

### Пояснение (Русский)
Прямой вызов Writer.write выбрасывает IOException, которую ловит catch. PrintWriter перехватывает её внутри и устанавливает флаг ошибки. checkError возвращает true.

Правильный ответ — D. Неверные варианты по порядку (A = `caught:false`; B = `IOException`; C = `Compilation fails`): Игнорирует флаг; предполагает проброс IOException из PrintWriter; отвергает корректный catch.

**Verification expectation:** "caught:true"; normal completion.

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

Additional related object serialization labs (not a mutation of the original question): see [Serialization labs](SERIALIZATION-LABS.md#028). Default serialization preserves ordinary instance fields; transient fields are omitted and restored to default values. An explicit serialVersionUID identifies the class serialization version; it is not a serialized instance field. Static state belongs to the class and is not restored by ordinary object deserialization.

### Пояснение (Русский)
writeInt сохраняет четыре байта, writeBoolean — один; размер пять. C считает значения вместо байтов; D считает оба значения четырёхбайтовыми; A отклоняет методы.

Связанные практические задачи по сериализации (не изменение исходного вопроса): [лабораторные примеры](SERIALIZATION-LABS.md#028). Обычное поле экземпляра сохраняется, transient не записывается и после чтения получает значение по умолчанию. Явный serialVersionUID задаёт версию сериализуемого класса, а не поле состояния экземпляра. Статическое состояние принадлежит классу и не восстанавливается при обычной десериализации.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J10-029

**Correct answer: C — 0:0:1:2**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 DataOutputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/DataOutputStream.html)

### Explanation (English)
258 equals 0x00000102. writeInt emits four bytes most-significant first; readUnsignedByte returns 0,0,1,2. A incorrectly places the nonzero bytes first; D uses little-endian order; B assumes the complete four-byte source is truncated.

Additional related object serialization labs (not a mutation of the original question): see [Serialization labs](SERIALIZATION-LABS.md#029). The nonserializable superclass constructor initializes p; the serializable subclass field n is restored from the stream. A serializable root does not make its nontransient referenced objects serializable. Marking the nonserializable reference transient excludes it from default serialization.

### Пояснение (Русский)
258 = 0x00000102. writeInt выдаёт четыре байта начиная со старшего; readUnsignedByte возвращает 0,0,1,2. A неверно ставит ненулевые байты первыми; D использует little-endian; B считает полный четырёхбайтовый источник обрезанным.

Связанные практические задачи по сериализации (не изменение исходного вопроса): [лабораторные примеры](SERIALIZATION-LABS.md#029). Конструктор несериализуемого предка инициализирует p, поле сериализуемого потомка n восстанавливается из потока. Serializable у корня не делает сериализуемыми объекты, на которые ссылаются его обычные поля. transient исключает несериализуемую ссылку из стандартной сериализации.

**Verification expectation:** "0:0:1:2"; normal completion.

---

## OCP25-J10-030

**Correct answer: D — EOFException**

**Topic:** Buffered streams, readers and writers · **Difficulty:** L3 · **Reference:** Java SE 25 DataInputStream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/DataInputStream.html)

### Explanation (English)
readInt requires four bytes; only two are available. It throws EOFException rather than returning a sentinel or partial value. A applies InputStream.read EOF convention; B decodes a short; C assumes ignoring the return value suppresses the exception.

Try replacing `new byte[]{1,2}` with `new byte[]{1,2,3,4}`. Predict before running.

readInt needs four bytes; with four it completes normally even if its result is discarded.

Additional related object serialization labs (not a mutation of the original question): see [Serialization labs](SERIALIZATION-LABS.md#030). Without handling or declaring checked IOException and ClassNotFoundException this code cannot compile. ObjectInputStream reads a serialization header during construction; an empty stream cannot supply it.

### Пояснение (Русский)
readInt требует четыре байта, доступны только два. Возникает EOFException, не маркер или частичное значение. A применяет EOF от InputStream.read; B декодирует short; C считает игнорирование return подавлением исключения.

Замени `new byte[]{1,2}` на `new byte[]{1,2,3,4}`. Сначала предскажи результат.

readInt требует четыре байта; при наличии четырёх завершается нормально, даже если результат игнорируется.

Связанные практические задачи по сериализации (не изменение исходного вопроса): [лабораторные примеры](SERIALIZATION-LABS.md#030). Без обработки или объявления checked IOException и ClassNotFoundException код не компилируется. ObjectInputStream читает заголовок уже в конструкторе; пустой поток не содержит его.

**Verification expectation:** "" then EOFException.

---

## OCP25-J10-031

**Correct answer: A — 3:c.txt**

**Topic:** Path and Files · **Difficulty:** L1 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
The relative path has three name elements a,b,c.txt. getFileName returns the last element. B drops one component; C selects the parent component; D selects the first element instead of the last.

### Пояснение (Русский)
Относительный путь имеет три компонента a,b,c.txt. getFileName возвращает последний. B теряет компонент; C выбирает родительский компонент; D выбирает первый компонент вместо последнего.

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

**Correct answer: A — ../b/c:true**

**Topic:** Normalize and relativize composition · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
Normalize produces root/a. Relativize ascends once to root and descends into b/c. Resolve and normalize reconstruct b.

Distractors in order (B = `b/c:true`; C = `../b/c:false`; D = `../../b/c:true`): Skips the ascent; ignores normalization; ascends twice.

### Пояснение (Русский)
normalize превращает root/x/../a в root/a. Для перехода к root/b/c нужно подняться один раз и войти в b/c. resolve и normalize восстанавливают b.

Правильный ответ — A. Неверные варианты по порядку (B = `b/c:true`; C = `../b/c:false`; D = `../../b/c:true`): Пропускает подъём; игнорирует normalize; поднимается дважды.

**Verification expectation:** "../b/c:true"; normal completion.

---

## OCP25-J10-034

**Correct answer: B, E — The result is b.; normalize performs lexical simplification.**

**Topic:** Path and Files · **Difficulty:** L3 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
normalize removes the lexical pair a/.., leaving relative b. B,E true; A confuses normalization with toAbsolutePath; C,D confuse lexical transformation with filesystem lookup or toRealPath. Symlinks can make normalized paths refer to different objects.

Try replacing `Path.of("a","..","b").normalize()` with `Path.of("a","..","b").normalize().isAbsolute()`. Predict before running.

Lexical simplification does not make a relative path absolute.

### Пояснение (Русский)
normalize удаляет лексическую пару a/.., оставляя относительный b. B,E верны; A путает normalize с toAbsolutePath; C,D путают лексическое преобразование с файловым поиском или toRealPath. Symlink может привести к различным объектам после нормализации.

Замени `Path.of("a","..","b").normalize()` на `Path.of("a","..","b").normalize().isAbsolute()`. Сначала предскажи результат.

Лексическое упрощение не делает относительный путь абсолютным.

**Verification expectation:** "b"; normal completion.

---

## OCP25-J10-035

**Correct answer: B — /y/b:/y/c:/x/a/b**

**Topic:** Absolute resolve and sibling · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
An absolute operand replaces the base. Sibling uses the parent. Relative resolve appends to the base.

Distractors in order (A = `/x/a/y/b:/x/a/y/c:/x/a/b`; C = `/y/b:/y/b/c:/x/a/b`; D = `/y/b:/y/c:/x/b`): Appends an absolute path; treats sibling as child; confuses resolve and sibling.

### Пояснение (Русский)
Абсолютный аргумент resolve заменяет базу. resolveSibling берёт родителя /y и добавляет c. Относительный resolve добавляет b к /x/a.

Правильный ответ — B. Неверные варианты по порядку (A = `/x/a/y/b:/x/a/y/c:/x/a/b`; C = `/y/b:/y/b/c:/x/a/b`; D = `/y/b:/y/c:/x/b`): Присоединяет абсолютный путь; делает sibling дочерним; путает resolve и resolveSibling.

**Verification expectation:** "/y/b:/y/c:/x/a/b"; normal completion.

---

## OCP25-J10-036

**Correct answer: D — true**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
Both paths become absolute. resolve(q) returns q directly when q is absolute, rather than appending it to p. A assumes concatenation; B assumes disk access; C incorrectly rejects an absolute argument.

Try replacing `p.resolve(q).equals(q)` with `p.resolve(Path.of("b")).equals(q)`. Predict before running.

A relative argument is appended to p rather than replacing it.

### Пояснение (Русский)
Оба пути становятся абсолютными. resolve(q) при абсолютном q возвращает непосредственно q, не добавляя его к p. A предполагает конкатенацию; B — обращение к диску; C ошибочно отклоняет абсолютный аргумент.

Замени `p.resolve(q).equals(q)` на `p.resolve(Path.of("b")).equals(q)`. Сначала предскажи результат.

Относительный аргумент добавляется к p, а не заменяет его.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-037

**Correct answer: C — false:true:false**

**Topic:** Lexical normalization and actual existence · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
On Linux actual traversal needs the missing directory. Normalize is lexical and yields f. Path.equals does not normalize implicitly.

Distractors in order (A = `true:true:true`; B = `false:false:false`; D = `true:true:false`): Normalizes implicitly; requires existing parents for normalize; skips a missing component during traversal.

### Пояснение (Русский)
В Linux для прохода missing/../f нужен существующий каталог missing. Его нет. normalize работает лексически и получает существующий f. equals не нормализует автоматически.

Правильный ответ — C. Неверные варианты по порядку (A = `true:true:true`; B = `false:false:false`; D = `true:true:false`): Предполагает неявную нормализацию; требует существования для normalize; игнорирует отсутствующий компонент при обращении к ФС.

**Verification expectation:** "false:true:false"; normal completion.

---

## OCP25-J10-038

**Correct answer: B — true**

**Topic:** Path and Files · **Difficulty:** L3 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
From a/b to a/c, first go up from b to a, then down to c. Thus relativize yields ../c. A rejects valid types; C miscomputes the relative route; D assumes filesystem lookup. Both paths are relative and use the same provider.

Try replacing `Path.of("..","c")` with `Path.of("c")`. Predict before running.

The relative route must ascend from a/b before descending to c.

### Пояснение (Русский)
Из a/b в a/c сначала поднимаемся от b к a, затем спускаемся в c. relativize даёт ../c. A отклоняет допустимые типы; C неверно вычисляет относительный маршрут; D предполагает файловый поиск. Оба пути относительные и одного provider.

Замени `Path.of("..","c")` на `Path.of("c")`. Сначала предскажи результат.

От a/b нужно сначала подняться на уровень выше, затем перейти к c.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-039

**Correct answer: C — IllegalArgumentException**

**Topic:** Path and Files · **Difficulty:** L3 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
The receiver is relative and the argument absolute. The default Linux provider cannot construct a relative path between these incompatible forms and throws IllegalArgumentException. A predicts checked I/O failure; B confuses runtime validation with method lookup; D assumes silent success.

Try replacing `Path.of("a").relativize(Path.of("b").toAbsolutePath());` with `System.out.print(Path.of("a").relativize(Path.of("b")).equals(Path.of("..","b")));`. Predict before running.

Two relative paths on the default Linux provider are compatible.

### Пояснение (Русский)
Receiver относительный, аргумент абсолютный. Стандартный Linux provider не строит относительный путь между этими несовместимыми формами и выбрасывает IllegalArgumentException. A предполагает checked I/O-сбой; B путает runtime-проверку с поиском метода; D предполагает успех.

Замени `Path.of("a").relativize(Path.of("b").toAbsolutePath());` на `System.out.print(Path.of("a").relativize(Path.of("b")).equals(Path.of("..","b")));`. Сначала предскажи результат.

Два относительных пути совместимы в стандартном Linux provider.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J10-040

**Correct answer: D — false:true:true:false**

**Topic:** Component matching versus string prefix · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
Path compares components, not character prefixes. A relative suffix can match trailing components; an absolute suffix must match the complete path.

Distractors in order (A = `true:true:true:false`; B = `false:true:true:true`; C = `false:false:true:false`): Uses String prefix; drops the root constraint; rejects a valid prefix.

### Пояснение (Русский)
Path сравнивает компоненты, не символы. /a/a не совпадает с /a/abc; /a совпадает. Относительный суффикс abc/file подходит. Абсолютный /abc/file не равен полному пути.

Правильный ответ — D. Неверные варианты по порядку (A = `true:true:true:false`; B = `false:true:true:true`; C = `false:false:true:false`): Использует String.startsWith; игнорирует корень; отвергает допустимый префикс.

**Verification expectation:** "false:true:true:false"; normal completion.

---

## OCP25-J10-041

**Correct answer: A — 1:1:2:true:false**

**Topic:** Serialization object handles and reset · **Difficulty:** L5 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/ObjectOutputStream.html)

### Explanation (English)
The second write reuses the first handle. Reset discards handles; the third write captures n=2 as a distinct restored object.

Distractors in order (B = `1:2:2:false:false`; C = `2:2:2:true:true`; D = `1:1:1:true:true`): Assumes fresh snapshots every time; makes mutation retroactive; ignores reset.

### Пояснение (Русский)
Первый writeObject записывает n=1 и handle. Второй записывает ссылку на этот handle, а не n=2. reset очищает таблицу ссылок, третий вызов фиксирует n=2. При чтении x==y, но y!=z.

Правильный ответ — A. Неверные варианты по порядку (B = `1:2:2:false:false`; C = `2:2:2:true:true`; D = `1:1:1:true:true`): Предполагает новый снимок каждый раз; меняет записанное состояние задним числом; игнорирует reset.

**Verification expectation:** "1:1:2:true:false"; normal completion.

---

## OCP25-J10-042

**Correct answer: A — false**

**Topic:** Path and Files · **Difficulty:** L3 · **Reference:** Java SE 25 Path API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Path.html)

### Explanation (English)
The original default Linux path retains the explicit dot component. normalize removes it, giving a/b; Path.equals compares the path representation, not file identity. B confuses equals with normalized equality or isSameFile; C assumes I/O; D wrongly makes lexical equality depend on file existence.

### Пояснение (Русский)
Исходный путь стандартного Linux сохраняет явный компонент точки. normalize удаляет его, давая a/b; Path.equals сравнивает представление пути, не идентичность файла. B путает equals с равенством нормализованных путей или isSameFile; C предполагает I/O; D ошибочно связывает лексическое равенство с существованием файла.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J10-043

**Correct answer: B — false**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
In the specified fresh directory the entry missing does not exist. Files.exists returns false, rather than throwing for an absent path. A confuses a missing entry with a null Path; C assumes Path.of creates a file; D confuses exists with an operation such as readAttributes. A false result in general does not prove absence if existence cannot be determined.

Try replacing `System.out.print(Files.exists(p));` with `p.toRealPath();`. Predict before running.

Unlike exists or normalize, toRealPath requires an existing path; on the stated Linux filesystem the missing entry fails.

### Пояснение (Русский)
В заданной новой директории запись missing отсутствует. Files.exists возвращает false, а не исключение для отсутствующего пути. A путает отсутствующую запись с null Path; C считает Path.of созданием файла; D путает exists с операцией вроде readAttributes. В общем случае false также возможен, если существование невозможно определить.

Замени `System.out.print(Files.exists(p));` на `p.toRealPath();`. Сначала предскажи результат.

В отличие от exists или normalize, toRealPath требует существующий путь; в заданной Linux-среде отсутствующая запись вызывает исключение.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J10-044

**Correct answer: B — B**

**Topic:** Path and Files · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Without explicit options writeString opens for writing with CREATE and TRUNCATE_EXISTING. First write creates f containing A; second truncates and writes B. A assumes CREATE_NEW; C assumes APPEND; D ignores the second write.

### Пояснение (Русский)
Без явных опций writeString открывает для записи с CREATE и TRUNCATE_EXISTING. Первый вызов создаёт f с A; второй усекает и пишет B. A предполагает CREATE_NEW; C предполагает APPEND; D игнорирует вторую запись.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J10-045

**Correct answer: C — AB**

**Topic:** Path and Files · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The first write creates f with A. The second explicitly uses APPEND, preserving existing bytes and adding B at the end. A ignores the append; B predicts an error despite the existing writable file; D assumes truncation.

Try replacing `Files.writeString(p,"B",StandardOpenOption.APPEND)` with `Files.writeString(p,"B")`. Predict before running.

Default writeString truncates an existing file rather than appending.

### Пояснение (Русский)
Первая запись создаёт f с A. Вторая явно использует APPEND, сохраняет байты и добавляет B в конец. A игнорирует добавление; B предсказывает ошибку при существующем доступном файле; D предполагает усечение.

Замени `Files.writeString(p,"B",StandardOpenOption.APPEND)` на `Files.writeString(p,"B")`. Сначала предскажи результат.

writeString по умолчанию обрезает существующий файл, а не дописывает.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J10-046

**Correct answer: B, E — UTF-8 encoding of é occupies two bytes.; The output is 2:1.**

**Topic:** Path and Files · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The Unicode character é occupies two UTF-8 bytes but one UTF-16 code unit. Files.size returns 2, String.length returns 1, and writeString has completed. B,E true; A confuses bytes and characters; C confuses UTF-8 byte count with String length; D invents a required external flush.

### Пояснение (Русский)
Символ é занимает два байта UTF-8, но одну единицу UTF-16. Files.size=2, String.length=1, writeString завершился. B,E верны; A путает байты и символы; C путает длину UTF-8 с длиной String; D придумывает обязательный внешний flush.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J10-047

**Correct answer: B — B:A:AC**

**Topic:** Copy collision, replace and append · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The first copy fails and retains B. Replacement copies A; append adds C only to b.

Distractors in order (A = `B:A:BC`; C = `A:A:AC`; D = `B:AC:AC`): Fails to replace; assumes the first copy overwrites; aliases two distinct files.

### Пояснение (Русский)
Без REPLACE_EXISTING copy не перезаписывает b: catch читает B. Затем замена записывает A в b. APPEND дописывает C только в b; исходник остаётся A.

Правильный ответ — B. Неверные варианты по порядку (A = `B:A:BC`; C = `A:A:AC`; D = `B:AC:AC`): Не выполняет замену; предполагает перезапись при первом copy; считает два файла одним.

**Verification expectation:** "B:A:AC"; normal completion.

---

## OCP25-J10-048

**Correct answer: C — 3:1:true**

**Topic:** Shallow directory copy and walk · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Directory copy is shallow, producing an empty directory. walk includes its starting path.

Distractors in order (A = `3:3:true`; B = `2:0:true`; D = `3:1:false`): Assumes recursive copy; excludes roots; treats copied directory as file.

### Пояснение (Русский)
Копирование каталога создаёт пустой b без потомков. walk включает стартовый путь: a, sub, f — три; b — один.

Правильный ответ — C. Неверные варианты по порядку (A = `3:3:true`; B = `2:0:true`; D = `3:1:false`): Предполагает рекурсивное копирование; исключает корни; считает b обычным файлом.

**Verification expectation:** "3:1:true"; normal completion.

---

## OCP25-J10-049

**Correct answer: D — 3:2**

**Topic:** Walk depth and find filtering · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Depth one includes a, sub and f. find at depth two reaches both regular files.

Distractors in order (A = `2:2`; B = `4:2`; C = `3:1`): Excludes root; exceeds maxDepth; excludes a file at maxDepth.

### Пояснение (Русский)
На глубине 1 walk видит a, sub и f. find с глубиной 2 видит f и g, фильтр выбирает обычные файлы. Граничная глубина включена.

Правильный ответ — D. Неверные варианты по порядку (A = `2:2`; B = `4:2`; C = `3:1`): Исключает корень; превышает глубину; исключает файл на граничной глубине.

**Verification expectation:** "3:2"; normal completion.

---

## OCP25-J10-050

**Correct answer: A — true:ok:true**

**Topic:** Serialization graph and transient fields · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/Serializable.html)

### Explanation (English)
Transient ignored is skipped and defaults to null. kept is declared Object but holds a serializable String.

Distractors in order (B = `false:ok:true`; C = `NotSerializableException`; D = `true:null:false`): Runs the initializer on read; judges declared type or transient value; drops a serializable nontransient field.

### Пояснение (Русский)
ignored помечено transient, поэтому значение не записывается; при чтении null. kept объявлено Object, но фактически содержит сериализуемый String, который восстанавливается.

Правильный ответ — A. Неверные варианты по порядку (B = `false:ok:true`; C = `NotSerializableException`; D = `true:null:false`): Запускает инициализатор при чтении; оценивает объявленный тип или transient-значение; теряет обычное сериализуемое поле.

**Verification expectation:** "true:ok:true"; normal completion.

---

## OCP25-J10-051

**Correct answer: D — A**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
REPLACE_EXISTING allows the existing b to be replaced by a copy of a. The content is A. A leaves the old target unchanged; B treats copy as append; C ignores the explicit replacement option.

Try replacing `Files.copy(a,b,StandardCopyOption.REPLACE_EXISTING)` with `Files.copy(a,b)`. Predict before running.

Without replacement the existing target causes failure on the specified provider.

### Пояснение (Русский)
REPLACE_EXISTING позволяет заменить существующий b копией a. Содержимое A. A оставляет прежнюю цель; B трактует copy как append; C игнорирует явную опцию замены.

Замени `Files.copy(a,b,StandardCopyOption.REPLACE_EXISTING)` на `Files.copy(a,b)`. Сначала предскажи результат.

Без разрешения замены существующая цель вызывает ошибку в заданном provider.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-052

**Correct answer: D — false:A**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The same-filesystem move renames the source entry a to b in this fixture. After successful move a no longer exists and b contains A. A applies copy semantics; B invents content based on the target name; C assumes an error despite the stated setup.

Try replacing `Files.move(a,b)` with `Files.copy(a,b)`. Predict before running.

Copy preserves the source; move removes its original directory entry in this example.

### Пояснение (Русский)
move внутри одной файловой системы в примере переименовывает запись a в b. После успеха a отсутствует, b содержит A. A применяет семантику copy; B придумывает содержимое по имени цели; C предполагает сбой при заданных условиях.

Замени `Files.move(a,b)` на `Files.copy(a,b)`. Сначала предскажи результат.

copy сохраняет источник; move в данном примере удаляет исходную запись.

**Verification expectation:** "false:A"; normal completion.

---

## OCP25-J10-053

**Correct answer: B — N:true:true:false**

**Topic:** Deletion and nonempty directories · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
deleteIfExists suppresses absence, not a nonempty directory failure. Remove f, then a; a repeated deletion returns false.

Distractors in order (A = `false:true:true:false`; C = `N:true:false:false`; D = `N:false:true:true`): Treats nonempty as missing; disallows removal of empty directory; misstates booleans.

### Пояснение (Русский)
deleteIfExists не подавляет ошибку непустого каталога; catch печатает N. После удаления f каталог пуст, его можно удалить. Повторная попытка для отсутствующего a возвращает false.

Правильный ответ — B. Неверные варианты по порядку (A = `false:true:true:false`; C = `N:true:false:false`; D = `N:false:true:true`): Приравнивает непустой каталог к отсутствующему; запрещает удалять пустой каталог; путает результаты удаления.

**Verification expectation:** "N:true:true:false"; normal completion.

---

## OCP25-J10-054

**Correct answer: B — NoSuchFileException**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
delete requires the target to exist. The default Linux provider reports NoSuchFileException for the absent entry. A confuses checked exceptions with a missing declaration; C assumes silent absence handling; D describes a collision, not absence.

Try replacing `Files.delete(Path.of("missing"));` with `System.out.print(Files.deleteIfExists(Path.of("missing")));`. Predict before running.

deleteIfExists returns false for an absent entry instead of throwing the missing-file exception.

### Пояснение (Русский)
delete требует существования цели. Стандартный Linux provider сообщает NoSuchFileException для отсутствующей записи. A путает checked exception с отсутствующим объявлением; C предполагает молчаливую обработку отсутствия; D описывает коллизию, не отсутствие.

Замени `Files.delete(Path.of("missing"));` на `System.out.print(Files.deleteIfExists(Path.of("missing")));`. Сначала предскажи результат.

deleteIfExists возвращает false для отсутствующей записи вместо исключения.

**Verification expectation:** "" then NoSuchFileException.

---

## OCP25-J10-055

**Correct answer: C — DirectoryNotEmptyException**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
a contains f when delete(a) is called. Files.delete does not recursively remove children; the default Linux provider throws DirectoryNotEmptyException. A assumes a is absent; B ignores throws; D assumes recursive deletion or successful empty-directory deletion.

Try replacing `Files.delete(Path.of("a"));` with `Files.delete(Path.of("a","f"));Files.delete(Path.of("a"));System.out.print(Files.exists(Path.of("a")));`. Predict before running.

Removing the child first allows deletion of the empty directory.

### Пояснение (Русский)
a содержит f при вызове delete(a). Files.delete не удаляет детей рекурсивно; стандартный Linux provider выбрасывает DirectoryNotEmptyException. A предполагает отсутствие a; B игнорирует throws; D предполагает рекурсивное удаление или успешное удаление пустого каталога.

Замени `Files.delete(Path.of("a"));` на `Files.delete(Path.of("a","f"));Files.delete(Path.of("a"));System.out.print(Files.exists(Path.of("a")));`. Сначала предскажи результат.

Удаление дочернего файла сначала позволяет удалить пустой каталог.

**Verification expectation:** "" then DirectoryNotEmptyException.

---

## OCP25-J10-056

**Correct answer: C — 2**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Files.list returns only immediate entries of a: directory b and file f. It excludes a itself. Count=2. A counts only one kind of entry; D adds the root; B assumes an I/O error. The stream is closed by try-with-resources.

Try replacing `Files.list(Path.of("a"))` with `Files.walk(Path.of("a"))`. Predict before running.

walk includes the root as well as its two direct children.

### Пояснение (Русский)
Files.list возвращает только непосредственные записи a: каталог b и файл f. Сам a исключён. Count=2. A учитывает только один вид записи; D добавляет root; B предполагает I/O-сбой. Поток закрывается try-with-resources.

Замени `Files.list(Path.of("a"))` на `Files.walk(Path.of("a"))`. Сначала предскажи результат.

walk включает корень и двух непосредственных потомков.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-057

**Correct answer: D — 3**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Files.walk includes its starting path and descendants. The tree contains a, a/b, a/b/f: three entries. A omits the root; B counts only files or one level; C assumes a failure. Traversal order is irrelevant to count.

Try replacing `Files.walk(Path.of("a"))` with `Files.list(Path.of("a"))`. Predict before running.

list excludes the root and does not descend into b.

### Пояснение (Русский)
Files.walk включает начальный путь и потомков. Дерево содержит a, a/b, a/b/f: три записи. A исключает root; B считает только файлы или один уровень; C предполагает сбой. Порядок обхода не влияет на count.

Замени `Files.walk(Path.of("a"))` на `Files.list(Path.of("a"))`. Сначала предскажи результат.

list исключает корень и не спускается внутрь b.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J10-058

**Correct answer: A, C, E — maxDepth 1 includes direct children.; The output is 2.; Depth zero denotes the starting path.**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Depth is measured from start: a=0,b=1,f=2. maxDepth=1 includes a and b only, count=2. A,C,E true; B wrongly excludes start; D includes a deeper file.

Try replacing `Files.walk(Path.of("a"),1)` with `Files.walk(Path.of("a"),0)`. Predict before running.

Depth zero includes only the starting path.

### Пояснение (Русский)
Глубина отсчитывается от start: a=0,b=1,f=2. maxDepth=1 включает только a и b, count=2. A,C,E верны; B ошибочно исключает start; D включает более глубокий файл.

Замени `Files.walk(Path.of("a"),1)` на `Files.walk(Path.of("a"),0)`. Сначала предскажи результат.

Глубина ноль включает только начальный путь.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J10-059

**Correct answer: B — 1**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The depth limit permits all three paths, but find emits only those satisfying the BasicFileAttributes predicate. Only f is a regular file. C counts two entries despite the filter; D counts everything; A assumes an I/O error. The stream must be closed.

Try replacing `attr.isRegularFile()` with `attr.isDirectory()`. Predict before running.

The predicate now selects a and a/b instead of the regular file.

### Пояснение (Русский)
Лимит глубины допускает все три пути, но find выдаёт только удовлетворяющие предикату BasicFileAttributes. Лишь f — regular file. C считает две записи вопреки фильтру; D считает всё; A предполагает I/O-сбой. Поток нужно закрыть.

Замени `attr.isRegularFile()` на `attr.isDirectory()`. Сначала предскажи результат.

Предикат теперь выбирает a и a/b вместо обычного файла.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J10-060

**Correct answer: C — 2:1:used**

**Topic:** Line boundaries and stream lifecycle · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Two lines exist: a and empty. The final separator does not create a third line. The stream has been linked and consumed, so reuse fails.

Distractors in order (A = `3:2:used`; B = `2:1:2`; D = `1:0:used`): Invents an extra line; reuses a consumed stream; drops a genuine empty line.

### Пояснение (Русский)
Строки две: a и пустая. Последний перевод строки не создаёт третью строку. После filter и терминального count исходный Stream уже использован; повторный count приводит к IllegalStateException.

Правильный ответ — C. Неверные варианты по порядку (A = `3:2:used`; B = `2:1:2`; D = `1:0:used`): Добавляет лишнюю строку; повторно использует Stream; теряет реальную пустую строку.

**Verification expectation:** "2:1:used"; normal completion.

---

## OCP25-J10-061

**Correct answer: C — [A, B]**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Files.lines emits a and b separately. map transforms each to uppercase; toList preserves encounter order and print renders [A, B]. A merges the elements; D omits map; B assumes an I/O error. The stream is closed by the surrounding try.

### Пояснение (Русский)
Files.lines выдаёт a и b отдельно. map преобразует каждый в верхний регистр; toList сохраняет encounter order, print выводит [A, B]. A объединяет элементы; D игнорирует map; B предполагает I/O-сбой. Поток закрывает окружающий try.

**Verification expectation:** "[A, B]"; normal completion.

---

## OCP25-J10-062

**Correct answer: D — 2:3:2**

**Topic:** File attributes and encoded byte length · **Difficulty:** L4 · **Reference:** Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
UTF-8 encodes é in two bytes and A in one. The primitive old was saved before append; the new attributes report three bytes. String.length counts UTF-16 units.

Distractors in order (A = `3:3:2`; B = `1:2:2`; C = `2:3:3`): Changes an already stored primitive; equates bytes with chars; uses file size as string length.

### Пояснение (Русский)
UTF-8 кодирует é двумя байтами, A одним. Примитив old сохранён до APPEND; новые атрибуты показывают три байта. Строка содержит две UTF-16 единицы.

Правильный ответ — D. Неверные варианты по порядку (A = `3:3:2`; B = `1:2:2`; C = `2:3:3`): Меняет уже сохранённый примитив; приравнивает байты к символам; использует размер файла вместо String.length.

**Verification expectation:** "2:3:2"; normal completion.

---

## OCP25-J10-063

**Correct answer: A — false:true**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L1 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
createFile creates an ordinary empty regular file, not a directory. isDirectory is false, isRegularFile true. B reverses the tests; C treats both mutually exclusive classifications as true; D assumes neither applies.

### Пояснение (Русский)
createFile создаёт обычный пустой regular file, не каталог. isDirectory=false, isRegularFile=true. B меняет проверки местами; C считает обе взаимоисключающие классификации истинными; D считает обе ложными.

**Verification expectation:** "false:true"; normal completion.

---

## OCP25-J10-064

**Correct answer: B, D — The output is true:false.; A copied directory is initially empty in this example.**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Copying a directory creates a new empty directory entry; Files.copy is not a recursive tree-copy operation. c is a directory but c/b does not exist. B,D true; A calls it a regular file; C assumes recursive copy; E assumes directories cannot be copied at all.

Try replacing `Files.copy(Path.of("a"),Path.of("c"));` with `Files.copy(Path.of("a"),Path.of("c"));Files.createDirectory(Path.of("c","b"));`. Predict before running.

The child exists only because it was explicitly created after the nonrecursive copy.

### Пояснение (Русский)
Копирование каталога создаёт новую пустую запись каталога; Files.copy не копирует дерево рекурсивно. c — каталог, но c/b отсутствует. B,D верны; A считает его regular file; C предполагает рекурсию; E считает копирование каталога невозможным.

Замени `Files.copy(Path.of("a"),Path.of("c"));` на `Files.copy(Path.of("a"),Path.of("c"));Files.createDirectory(Path.of("c","b"));`. Сначала предскажи результат.

Дочерний каталог существует только потому, что создан явно после нерекурсивного копирования.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J10-065

**Correct answer: B — true**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
Files.isSameFile tests whether paths locate the same file; f and ./f do so in this fixture. It may use filesystem access, unlike Path.equals. A confuses file identity with Java reference identity; C confuses lexical inequality with file identity; D ignores the existing file.

Try replacing `Files.isSameFile(p,Path.of(".","f"))` with `p.equals(Path.of(".","f"))`. Predict before running.

Path.equals compares path representation, not filesystem identity.

### Пояснение (Русский)
Files.isSameFile проверяет, обозначают ли пути один файл; в примере f и ./f обозначают его. Возможен файловый доступ, в отличие от Path.equals. A путает идентичность файла с идентичностью Java-ссылки; C путает лексическое неравенство с идентичностью файла; D игнорирует существующий файл.

Замени `Files.isSameFile(p,Path.of(".","f"))` на `p.equals(Path.of(".","f"))`. Сначала предскажи результат.

Path.equals сравнивает представление пути, а не идентичность объекта файловой системы.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J10-066

**Correct answer: C — x**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
The UTF-8 byte for x is 120. read returns that int; casting to char before print selects character output x. A assumes EOF before reading available data; B assumes an I/O failure; D ignores the cast and prints the numeric code.

### Пояснение (Русский)
UTF-8 байт x равен 120. read возвращает int; cast к char перед print выбирает символьный вывод x. A предполагает EOF до чтения данных; B предполагает I/O-сбой; D игнорирует cast и печатает число.

**Verification expectation:** "x"; normal completion.

---

## OCP25-J10-067

**Correct answer: D — A**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
newBufferedWriter with no open options creates or truncates the target and uses the supplied UTF-8 charset. write stores A; close flushes it before readString. A ignores close-time flush; B ignores CREATE; C confuses default CREATE with CREATE_NEW.

Try replacing `Files.newBufferedWriter(p,UTF_8)` with `Files.newBufferedWriter(p,UTF_8,StandardOpenOption.WRITE)`. Predict before running.

Explicit WRITE alone does not create an absent file.

### Пояснение (Русский)
newBufferedWriter без опций создаёт или усекает цель и использует указанный UTF-8. write сохраняет A; close сбрасывает буфер до readString. A игнорирует flush при close; B игнорирует CREATE; C путает CREATE по умолчанию с CREATE_NEW.

Замени `Files.newBufferedWriter(p,UTF_8)` на `Files.newBufferedWriter(p,UTF_8,StandardOpenOption.WRITE)`. Сначала предскажи результат.

Явный WRITE без CREATE не создаёт отсутствующий файл.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J10-068

**Correct answer: D — AB**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L2 · **Reference:** Java SE 25 Files API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
f already contains A. The writer opens with APPEND, adds B, and close flushes before reading. A assumes truncation; B ignores the appended data; C assumes an error despite the existing writable target.

### Пояснение (Русский)
f уже содержит A. Writer открывается с APPEND, добавляет B, close сбрасывает буфер до чтения. A предполагает усечение; B игнорирует добавление; C предполагает сбой при существующей доступной цели.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J10-069

**Correct answer: A — IllegalStateException**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 Stream API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
The first count is a terminal operation consuming the stream. The second attempts to reuse it; the stated JDK detects reuse and throws IllegalStateException. B assumes streams are repeatable; C confuses stream lifecycle with an I/O error; D assumes an exhausted stream can be consumed again. The API forbids reuse even when detection is not guaranteed in every implementation.

Try replacing `s.count();s.count();` with `System.out.print(s.count());`. Predict before running.

One terminal operation consumes the stream legally; a second requires a new stream.

### Пояснение (Русский)
Первый count — терминальная операция, потребляющая поток. Второй пытается использовать его повторно; заданный JDK обнаруживает повтор и выбрасывает IllegalStateException. B считает stream повторно используемым; C путает жизненный цикл с I/O-сбоем; D предполагает возможность повторного потребления исчерпанного stream. API запрещает повтор, даже когда обнаружение не гарантируется любой реализацией.

Замени `s.count();s.count();` на `System.out.print(s.count());`. Сначала предскажи результат.

Одна терминальная операция законно потребляет stream; для второй нужен новый stream.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J10-070

**Correct answer: B — 1**

**Topic:** File traversal, attributes and resource management · **Difficulty:** L3 · **Reference:** Java SE 25 FileVisitor API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/FileVisitor.html)

### Explanation (English)
walkFileTree calls preVisitDirectory/postVisitDirectory for a and b, and visitFile for f. Only visitFile is overridden to increment n[0], so one increment occurs. C counts directories incorrectly; D counts all entries; A assumes a traversal failure. Mutating an array element is permitted despite the captured reference being effectively final.

### Пояснение (Русский)
walkFileTree вызывает preVisitDirectory/postVisitDirectory для a и b, visitFile для f. Только visitFile переопределён для увеличения n[0], поэтому один инкремент. C неверно считает каталоги; D считает все записи; A предполагает сбой обхода. Изменять элемент массива допустимо, хотя захваченная ссылка effectively final.

**Verification expectation:** "1"; normal completion.
