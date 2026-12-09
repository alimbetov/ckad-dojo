# J08 — Bilingual answer key

Authored; verification pending.

## OCP25-J08-001

**Correct answer: B — 2025-02-28**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
plusYears resolves an invalid resulting day to the last valid day of February.

### Пояснение (Русский)
plusYears корректирует недопустимый день до последнего дня февраля.

**Verification expectation:** "2025-02-28"; normal completion.

---

## OCP25-J08-002

**Correct answer: C — 2023-02-28**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
Month addition adjusts the day to the last valid day of the target month.

### Пояснение (Русский)
При добавлении месяца день корректируется до последнего допустимого дня.

**Verification expectation:** "2023-02-28"; normal completion.

---

## OCP25-J08-003

**Correct answer: C, E — The output is 2024-03-29.; The first plusMonths clamps to February 29.**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L4 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
January 31 plus one month clamps to February 29. The next addition starts from day 29; a single two-month addition reaches March 31. LocalDate is immutable.

### Пояснение (Русский)
31 января плюс месяц корректируется до 29 февраля. Следующее прибавление начинает с 29; один вызов с двумя месяцами достигает 31 марта. LocalDate неизменяем.

**Verification expectation:** "2024-03-29"; normal completion.

---

## OCP25-J08-004

**Correct answer: D — 2024-03-31**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
A single two-month addition reaches March directly; March 31 is valid.

### Пояснение (Русский)
Одно прибавление двух месяцев сразу достигает марта; 31 марта допустимо.

**Verification expectation:** "2024-03-31"; normal completion.

---

## OCP25-J08-005

**Correct answer: A — 2024-01-01**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
LocalDate is immutable; ignoring the returned date leaves d unchanged.

### Пояснение (Русский)
LocalDate неизменяем; игнорирование результата оставляет d прежним.

**Verification expectation:** "2024-01-01"; normal completion.

---

## OCP25-J08-006

**Correct answer: B — DateTimeException**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
The factory validates the exact day; 2023 is not a leap year.

### Пояснение (Русский)
Фабрика проверяет точный день; 2023 не високосный.

**Verification expectation:** "" then DateTimeException.

---

## OCP25-J08-007

**Correct answer: C — DateTimeException**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
The factory rejects a month outside 1–12, rather than normalizing it.

### Пояснение (Русский)
Фабрика отклоняет месяц вне 1–12, а не нормализует.

**Verification expectation:** "" then DateTimeException.

---

## OCP25-J08-008

**Correct answer: C — 60**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
January has 31 days; February 29 is day 60 of leap year 2024.

### Пояснение (Русский)
Январь имеет 31 день; 29 февраля — 60-й день високосного года.

**Verification expectation:** "60"; normal completion.

---

## OCP25-J08-009

**Correct answer: D — MONDAY**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
The date is Monday in ISO chronology; getDayOfWeek returns an enum.

### Пояснение (Русский)
Дата — понедельник в ISO-хронологии; getDayOfWeek возвращает enum.

**Verification expectation:** "MONDAY"; normal completion.

---

## OCP25-J08-010

**Correct answer: A — 01:30**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
LocalTime wraps around midnight with no date component.

### Пояснение (Русский)
LocalTime переходит через полночь без компонента даты.

**Verification expectation:** "01:30"; normal completion.

---

## OCP25-J08-011

**Correct answer: B — 23:59**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
Subtraction wraps within the 24-hour clock.

### Пояснение (Русский)
Вычитание циклическое в пределах 24 часов.

**Verification expectation:** "23:59"; normal completion.

---

## OCP25-J08-012

**Correct answer: B — DateTimeException**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
Hour 24 is not a valid LocalTime.of hour.

### Пояснение (Русский)
Час 24 недопустим для LocalTime.of.

**Verification expectation:** "" then DateTimeException.

---

## OCP25-J08-013

**Correct answer: C — 2025-01-01T00:00**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
LocalDateTime carries the midnight overflow into the next date.

### Пояснение (Русский)
LocalDateTime переносит переход через полночь на следующую дату.

**Verification expectation:** "2025-01-01T00:00"; normal completion.

---

## OCP25-J08-014

**Correct answer: D — 2024-01-01T12:30**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
atTime combines the date and local time without a zone.

### Пояснение (Русский)
atTime объединяет дату и локальное время без зоны.

**Verification expectation:** "2024-01-01T12:30"; normal completion.

---

## OCP25-J08-015

**Correct answer: A — Compilation fails**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** java.time LocalDate, LocalTime, LocalDateTime

### Explanation (English)
LocalDate has no plusHours method; it represents a date only.

### Пояснение (Русский)
LocalDate не имеет plusHours; он представляет только дату.

**Verification expectation:** Compilation failure.

---

## OCP25-J08-016

**Correct answer: A — P2Y2M3D**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Normalization converts total months to years/months; days are unchanged.

### Пояснение (Русский)
Нормализация переводит суммарные месяцы в годы/месяцы; дни неизменны.

**Verification expectation:** "P2Y2M3D"; normal completion.

---

## OCP25-J08-017

**Correct answer: B — 14**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Period does not normalize automatically; getMonths returns its month component.

### Пояснение (Русский)
Period не нормализуется автоматически; getMonths возвращает компонент месяцев.

**Verification expectation:** "14"; normal completion.

---

## OCP25-J08-018

**Correct answer: C — 27**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Total months is years*12 plus months; days are not included.

### Пояснение (Русский)
Суммарные месяцы — годы*12 плюс месяцы; дни не включаются.

**Verification expectation:** "27"; normal completion.

---

## OCP25-J08-019

**Correct answer: D — P1M2D**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Period expresses calendar months plus residual days, not an exact seconds count.

### Пояснение (Русский)
Period выражает календарные месяцы и остаток дней, не точное число секунд.

**Verification expectation:** "P1M2D"; normal completion.

---

## OCP25-J08-020

**Correct answer: D — 1**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
toDays divides total seconds by 86400, truncating the remainder.

### Пояснение (Русский)
toDays делит секунды на 86400, отбрасывая остаток.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J08-021

**Correct answer: A — 1**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
toHoursPart gives the residual hours after whole days.

### Пояснение (Русский)
toHoursPart возвращает остаток часов после целых дней.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J08-022

**Correct answer: B — 1:30**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Total minutes truncates to one; seconds part is 30.

### Пояснение (Русский)
Суммарные минуты усекаются до одной; компонент секунд 30.

**Verification expectation:** "1:30"; normal completion.

---

## OCP25-J08-023

**Correct answer: C — -22**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
LocalTime has no date rollover assumption; 01:00 minus 23:00 equals -22 hours.

### Пояснение (Русский)
LocalTime не предполагает переход даты; 01:00 минус 23:00 — -22 часа.

**Verification expectation:** "-22"; normal completion.

---

## OCP25-J08-024

**Correct answer: C — 1970-01-01T01:00:00Z**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Instant is a point on the timeline; epoch plus 3600 seconds is 01:00 UTC.

### Пояснение (Русский)
Instant — точка временной шкалы; epoch плюс 3600 секунд — 01:00 UTC.

**Verification expectation:** "1970-01-01T01:00:00Z"; normal completion.

---

## OCP25-J08-025

**Correct answer: D — 1**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
1500 milliseconds corresponds to second 1 and 500 million nanoseconds.

### Пояснение (Русский)
1500 миллисекунд соответствуют секунде 1 и 500 миллионам наносекунд.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J08-026

**Correct answer: A — -1**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Instant uses floor-based seconds and a nonnegative nanos fraction; -1ms is second -1 plus 999ms.

### Пояснение (Русский)
Instant использует секунды с округлением вниз и неотрицательную долю; -1ms — секунда -1 плюс 999ms.

**Verification expectation:** "-1"; normal completion.

---

## OCP25-J08-027

**Correct answer: A, D — UnsupportedTemporalTypeException is thrown.; The code compiles.**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Duration adds seconds and nanos, which LocalDate cannot represent. The TemporalAmount overload compiles but fails at runtime. No automatic conversion to calendar days occurs.

### Пояснение (Русский)
Duration прибавляет секунды и наносекунды, которых нет у LocalDate. Перегрузка TemporalAmount компилируется, но падает при выполнении. Автоматического преобразования в календарные дни нет.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-028

**Correct answer: B — UnsupportedTemporalTypeException**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Period adds calendar days; LocalTime has no date component.

### Пояснение (Русский)
Period прибавляет календарные дни; LocalTime не имеет даты.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-029

**Correct answer: C — 1970-01-02T00:00:00Z**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
A days-only Period adds DAYS; Instant supports DAYS as 86400 seconds, unlike months/years.

### Пояснение (Русский)
Period только с днями добавляет DAYS; Instant поддерживает DAYS как 86400 секунд, в отличие от месяцев/лет.

**Verification expectation:** "1970-01-02T00:00:00Z"; normal completion.

---

## OCP25-J08-030

**Correct answer: D — UnsupportedTemporalTypeException**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** java.time Duration, Period, Instant

### Explanation (English)
Instant has no calendar-month semantics, so MONTHS is unsupported.

### Пояснение (Русский)
Instant не имеет календарной семантики месяцев, поэтому MONTHS не поддерживается.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-031

**Correct answer: A, B — The output is 03:30.; The supplied local time lies in a DST gap.**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
The historical spring gap in New York is one hour; ordinary ZonedDateTime construction shifts the input forward to 03:30. There are zero valid offsets for the original local time.

### Пояснение (Русский)
Исторический весенний пропуск Нью-Йорка равен часу; обычный ZonedDateTime сдвигает вход до 03:30. У исходного локального времени ноль допустимых offset.

**Verification expectation:** "03:30"; normal completion.

---

## OCP25-J08-032

**Correct answer: A — -04:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
In an overlap without preferred offset, the earlier offset is selected, typically summer offset.

### Пояснение (Русский)
При перекрытии без предпочтительного offset выбирается ранний offset, обычно летний.

**Verification expectation:** "-04:00"; normal completion.

---

## OCP25-J08-033

**Correct answer: B — -05:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
withLaterOffsetAtOverlap selects the later of the two valid offsets.

### Пояснение (Русский)
withLaterOffsetAtOverlap выбирает поздний из двух допустимых offset.

**Verification expectation:** "-05:00"; normal completion.

---

## OCP25-J08-034

**Correct answer: A, B, E — A calendar day and 24 elapsed hours differ here.; plusDays(1) preserves local noon.; plusHours(24) reaches 13:00 local time.**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
A spring-forward day is 23 elapsed hours between these local noons. Date-based addition keeps noon; 24 elapsed hours reaches 13:00. The resulting instants differ by one hour.

### Пояснение (Русский)
Весенний переход даёт 23 прошедших часа между этими полуднями. Календарное прибавление сохраняет полдень; 24 часа достигают 13:00. Instant различаются на час.

**Verification expectation:** "12:00:13:00"; normal completion.

---

## OCP25-J08-035

**Correct answer: D — 12:00:11:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
Fall overlap makes the local calendar day 25 elapsed hours; duration adds exactly 24.

### Пояснение (Русский)
Осеннее перекрытие даёт календарному дню 25 часов; duration прибавляет ровно 24.

**Verification expectation:** "12:00:11:00"; normal completion.

---

## OCP25-J08-036

**Correct answer: D — 23**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
The spring-forward day spans 23 elapsed hours between these local noon times.

### Пояснение (Русский)
День весеннего перехода охватывает 23 прошедших часа между локальными полуднями.

**Verification expectation:** "23"; normal completion.

---

## OCP25-J08-037

**Correct answer: A — 25**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
The fall-back day spans 25 elapsed hours between local noon times.

### Пояснение (Русский)
День осеннего перехода охватывает 25 прошедших часов между локальными полуднями.

**Verification expectation:** "25"; normal completion.

---

## OCP25-J08-038

**Correct answer: B — 15:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
Same instant changes local representation to UTC+03:00 without changing timeline position.

### Пояснение (Русский)
Same instant меняет локальное представление на UTC+03:00 без изменения точки шкалы.

**Verification expectation:** "15:00"; normal completion.

---

## OCP25-J08-039

**Correct answer: C — 2024-01-01T09:00:00Z**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
Same local keeps 12:00 in the new offset, which represents 09:00 UTC.

### Пояснение (Русский)
Same local сохраняет 12:00 в новом offset, что соответствует 09:00 UTC.

**Verification expectation:** "2024-01-01T09:00:00Z"; normal completion.

---

## OCP25-J08-040

**Correct answer: A, C — isEqual returns true.; Both values denote the same instant.**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
12:00+02:00 and 10:00Z denote the same instant. isEqual compares that instant; equals also considers local date-time and offset, which differ.

### Пояснение (Русский)
12:00+02:00 и 10:00Z обозначают один instant. isEqual сравнивает instant; equals также учитывает локальные дату-время и offset, которые различаются.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J08-041

**Correct answer: D — 12:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
An instant at +02:00 is represented two hours ahead of UTC.

### Пояснение (Русский)
Instant при +02:00 представляется на два часа вперёд от UTC.

**Verification expectation:** "12:00"; normal completion.

---

## OCP25-J08-042

**Correct answer: A — true**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
A literal offset zone has fixed rules; it is not a region with seasonal changes.

### Пояснение (Русский)
Литеральная offset-зона имеет фиксированные правила, не регион с сезонными изменениями.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J08-043

**Correct answer: B — ZoneRulesException**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
An unknown syntactically valid region ID is rejected by the zone rules provider.

### Пояснение (Русский)
Неизвестный синтаксически допустимый ID региона отклоняется поставщиком правил зоны.

**Verification expectation:** "" then ZoneRulesException.

---

## OCP25-J08-044

**Correct answer: B — 0**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
A local time in a DST gap has no valid offsets.

### Пояснение (Русский)
Локальное время в DST-пропуске не имеет допустимых offset.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J08-045

**Correct answer: C — 2**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** java.time ZonedDateTime, ZoneRules

### Explanation (English)
A local time in an overlap has two valid offsets.

### Пояснение (Русский)
Локальное время в перекрытии имеет два допустимых offset.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J08-046

**Correct answer: D — 2024/02/03**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** java.time.format, java.text

### Explanation (English)
Pattern field widths pad month and day to two digits.

### Пояснение (Русский)
Ширина полей шаблона дополняет месяц и день до двух цифр.

**Verification expectation:** "2024/02/03"; normal completion.

---

## OCP25-J08-047

**Correct answer: A — 2024-02-03**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** java.time.format, java.text

### Explanation (English)
The supplied pattern reads day first, then month and year; toString is ISO.

### Пояснение (Русский)
Заданный шаблон читает день, месяц, год; toString — ISO.

**Verification expectation:** "2024-02-03"; normal completion.

---

## OCP25-J08-048

**Correct answer: A — 2023-02-28**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** java.time.format, java.text

### Explanation (English)
ofPattern defaults to SMART resolution; invalid February day 29 adjusts to last valid day.

### Пояснение (Русский)
ofPattern по умолчанию SMART; недопустимое 29 февраля корректируется до последнего дня.

**Verification expectation:** "2023-02-28"; normal completion.

---

## OCP25-J08-049

**Correct answer: B — DateTimeParseException**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** java.time.format, java.text

### Explanation (English)
STRICT rejects the invalid calendar date; uuuu supplies the proleptic year.

### Пояснение (Русский)
STRICT отклоняет недопустимую календарную дату; uuuu задаёт пролептический год.

**Verification expectation:** "" then DateTimeParseException.

---

## OCP25-J08-050

**Correct answer: B, C — DateTimeParseException is thrown.; yyyy represents year-of-era.**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** java.time.format, java.text

### Explanation (English)
yyyy supplies a year-of-era but no era. STRICT cannot resolve this to LocalDate here. uuuu supplies the proleptic year and resolves the valid leap date.

### Пояснение (Русский)
yyyy задаёт год эры без эры. STRICT здесь не разрешает LocalDate. uuuu задаёт пролептический год и разрешает допустимую високосную дату.

**Verification expectation:** "" then DateTimeParseException.

---

## OCP25-J08-051

**Correct answer: D — 02:05 PM**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
hh is 12-hour clock; a supplies AM/PM in the chosen locale.

### Пояснение (Русский)
hh — 12-часовой формат; a даёт AM/PM в заданной локали.

**Verification expectation:** "02:05 PM"; normal completion.

---

## OCP25-J08-052

**Correct answer: D — 14:05**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
HH is 24-hour hour; mm is zero-padded minute.

### Пояснение (Русский)
HH — 24-часовой час; mm — минуты с нулём.

**Verification expectation:** "14:05"; normal completion.

---

## OCP25-J08-053

**Correct answer: A — March**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
Four M letters request the full localized month name.

### Пояснение (Русский)
Четыре M запрашивают полное локализованное название месяца.

**Verification expectation:** "March"; normal completion.

---

## OCP25-J08-054

**Correct answer: B — UnsupportedTemporalTypeException**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
A date has no hour/minute fields; formatting fails on unsupported field access.

### Пояснение (Русский)
Дата не содержит часа/минуты; форматирование падает на неподдерживаемом поле.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-055

**Correct answer: C — 1,234.5**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
US numeric formatting uses comma grouping and decimal point.

### Пояснение (Русский)
US-формат использует запятую группировки и десятичную точку.

**Verification expectation:** "1,234.5"; normal completion.

---

## OCP25-J08-056

**Correct answer: C — 1.234,5**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
German numeric formatting uses dot grouping and decimal comma.

### Пояснение (Русский)
Немецкий формат использует точку группировки и десятичную запятую.

**Verification expectation:** "1.234,5"; normal completion.

---

## OCP25-J08-057

**Correct answer: D — 25%**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
Percent formatting multiplies by 100 and appends localized percent sign.

### Пояснение (Русский)
Процентное форматирование умножает на 100 и добавляет знак процента.

**Verification expectation:** "25%"; normal completion.

---

## OCP25-J08-058

**Correct answer: A — $12.50**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
US currency uses dollar sign and two fraction digits by default.

### Пояснение (Русский)
US-валюта использует доллар и два дробных знака по умолчанию.

**Verification expectation:** "$12.50"; normal completion.

---

## OCP25-J08-059

**Correct answer: B — 007.50**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** java.time.format, java.text

### Explanation (English)
Zero pattern digits force minimum integer/fraction widths.

### Пояснение (Русский)
Нули шаблона задают минимальную ширину целой и дробной частей.

**Verification expectation:** "007.50"; normal completion.

---

## OCP25-J08-060

**Correct answer: A, C — The output is 12.; A valid numeric prefix can be parsed.**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** java.time.format, java.text

### Explanation (English)
NumberFormat.parse(String) may stop after a valid prefix. main declares Exception, so checked parsing failures are covered. Use ParsePosition to verify full input consumption.

### Пояснение (Русский)
NumberFormat.parse(String) может остановиться после допустимого префикса. main объявляет Exception и покрывает checked ошибки. Для полного потребления проверяйте ParsePosition.

**Verification expectation:** "12"; normal completion.

---

## OCP25-J08-061

**Correct answer: C — en:US**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
Language is normalized lowercase; region uppercase.

### Пояснение (Русский)
Язык нормализуется в нижний регистр; регион — верхний.

**Verification expectation:** "en:US"; normal completion.

---

## OCP25-J08-062

**Correct answer: D — Hant**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
The language tag includes script Hant, distinct from language and region.

### Пояснение (Русский)
Языковой тег содержит письменность Hant, отличную от языка и региона.

**Verification expectation:** "Hant"; normal completion.

---

## OCP25-J08-063

**Correct answer: A — en-US**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
Builder normalizes a valid language and region, and toLanguageTag uses hyphens.

### Пояснение (Русский)
Builder нормализует допустимый язык и регион, toLanguageTag использует дефисы.

**Verification expectation:** "en-US"; normal completion.

---

## OCP25-J08-064

**Correct answer: A — IllformedLocaleException**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
Builder validates well-formed language subtags; digits alone are invalid.

### Пояснение (Русский)
Builder проверяет корректность языкового под-тега; одни цифры недопустимы.

**Verification expectation:** "" then IllformedLocaleException.

---

## OCP25-J08-065

**Correct answer: B — true**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
ROOT is language-neutral with empty language, country and variant.

### Пояснение (Русский)
ROOT нейтрален к языку, имеет пустые language, country и variant.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J08-066

**Correct answer: C — English**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
getDisplayLanguage returns a localized display name, not the language code.

### Пояснение (Русский)
getDisplayLanguage возвращает локализованное название языка, не код.

**Verification expectation:** "English"; normal completion.

---

## OCP25-J08-067

**Correct answer: D — value**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
getString resolves the key and returns its String value.

### Пояснение (Русский)
getString разрешает ключ и возвращает строковое значение.

**Verification expectation:** "value"; normal completion.

---

## OCP25-J08-068

**Correct answer: D — MissingResourceException**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
Missing keys are searched through parents; if absent, getString throws.

### Пояснение (Русский)
Отсутствующие ключи ищутся у родителей; при отсутствии getString выбрасывает исключение.

**Verification expectation:** "" then MissingResourceException.

---

## OCP25-J08-069

**Correct answer: A — ClassCastException**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
getString casts the stored object to String; an Integer value causes ClassCastException.

### Пояснение (Русский)
getString приводит сохранённый объект к String; Integer вызывает ClassCastException.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J08-070

**Correct answer: B, D — The output is CP.; The parent can supply a key absent from the child.**

**Topic:** Locale and ResourceBundle · **Difficulty:** L4 · **Reference:** java.util Locale, ResourceBundle

### Explanation (English)
The child resolves child=C locally; base is absent locally and resolves to P via the parent. MissingResourceException occurs only if the key is absent throughout the lookup chain.

### Пояснение (Русский)
Дочерний bundle разрешает child=C локально; base отсутствует локально и берётся из родителя как P. MissingResourceException возникает, только если ключ отсутствует во всей цепочке.

**Verification expectation:** "CP"; normal completion.
