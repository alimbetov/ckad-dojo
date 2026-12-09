# J08 — Bilingual answer key

Authored; verification pending.

## OCP25-J08-001

**Correct answer: B — 2025-02-28**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
2024 is a leap year; plusYears targets 2025-02-29, which is invalid, and adjusts to the final valid day of February. A assumes rejection rather than adjustment; C assumes overflow into March; D retains an impossible date.

### Пояснение (Русский)
2024 — високосный год; plusYears получает недопустимое 29 февраля 2025 и корректирует его до последнего дня февраля. A предполагает исключение вместо коррекции; C — перенос в март; D сохраняет невозможную дату.

**Verification expectation:** "2025-02-28"; normal completion.

---

## OCP25-J08-002

**Correct answer: C — 2023-02-28**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
Adding a month changes January to February. February 2023 has 28 days, so day 31 is adjusted to 28. A retains the invalid day; B confuses arithmetic with strict factory validation; D uses overflow arithmetic.

### Пояснение (Русский)
Добавление месяца меняет январь на февраль. В феврале 2023 28 дней, поэтому 31 корректируется до 28. A сохраняет недопустимый день; B путает арифметику со строгой фабрикой; D переносит лишние дни в март.

**Verification expectation:** "2023-02-28"; normal completion.

---

## OCP25-J08-003

**Correct answer: C, E — The output is 2024-03-29.; The first plusMonths clamps to February 29.**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
First addition returns February 29; the second starts from that new date, yielding March 29. C and E follow. A ignores immutability; B overlooks intermediate adjustment; D is the result of one plusMonths(2) call instead.

### Пояснение (Русский)
Первое прибавление возвращает 29 февраля; второе начинает с новой даты и получает 29 марта. C и E верны. A игнорирует неизменяемость; B не учитывает промежуточную коррекцию; D — результат одного вызова plusMonths(2).

**Verification expectation:** "2024-03-29"; normal completion.

---

## OCP25-J08-004

**Correct answer: D — 2024-03-31**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
One operation advances directly to March, where day 31 is valid. A incorrectly inserts an intermediate February adjustment; B drops a valid day; C assumes a nonexistent intermediate error.

### Пояснение (Русский)
Одна операция сразу переходит в март, где 31-е допустимо. A ошибочно добавляет промежуточную февральскую коррекцию; B теряет допустимый день; C предполагает несуществующую промежуточную ошибку.

**Verification expectation:** "2024-03-31"; normal completion.

---

## OCP25-J08-005

**Correct answer: A — 2024-01-01**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
plusDays returns a new LocalDate but its result is discarded. d still denotes January 1. B assumes mutation; C wrongly treats ignoring a return value as illegal; D assumes valid date arithmetic fails. Assign d=d.plusDays(1) to retain January 2.

### Пояснение (Русский)
plusDays возвращает новый LocalDate, но результат игнорируется. d всё ещё обозначает 1 января. B предполагает изменение объекта; C считает игнорирование return незаконным; D предполагает ошибку допустимой арифметики. Для сохранения 2 января нужно d=d.plusDays(1).

**Verification expectation:** "2024-01-01"; normal completion.

---

## OCP25-J08-006

**Correct answer: B — DateTimeException**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
The factory of validates the specified date itself. 2023 is not a leap year, so February 29 is rejected at runtime. A confuses runtime argument validation with compilation; C describes a SMART-style correction; D assumes lenient overflow.

### Пояснение (Русский)
Фабрика of проверяет указанную дату. 2023 невисокосный, поэтому 29 февраля отклоняется при выполнении. A путает проверку аргументов с компиляцией; C описывает SMART-коррекцию; D предполагает lenient-перенос.

**Verification expectation:** "" then DateTimeException.

---

## OCP25-J08-007

**Correct answer: C — DateTimeException**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
Month 13 is outside the valid range 1–12. All argument types are legal, so the call compiles and fails at runtime. A clamps to December; B wrongly predicts compile failure; D normalizes to the next year, which of does not do.

### Пояснение (Русский)
Месяц 13 вне диапазона 1–12. Типы аргументов допустимы, вызов компилируется и падает при выполнении. A ограничивает декабрём; B ошибочно предсказывает компиляцию с ошибкой; D нормализует в следующий год, чего of не делает.

**Verification expectation:** "" then DateTimeException.

---

## OCP25-J08-008

**Correct answer: C — 60**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L1 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
January contributes 31 days and February contributes 29 through the selected date: 60. A is one too high; D is February 28 in this leap year; B is impossible because the date is valid.

### Пояснение (Русский)
Январь даёт 31 день, февраль до выбранной даты — 29: итого 60. A на единицу больше; D соответствует 28 февраля этого високосного года; B неверно, поскольку дата допустима.

**Verification expectation:** "60"; normal completion.

---

## OCP25-J08-009

**Correct answer: D — MONDAY**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L1 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
The ISO date 2024-01-01 is Monday; the method returns DayOfWeek.MONDAY and print renders its enum name. A and B name adjacent days, not the selected date; C ignores the existing method. This is a low-value calendar recall item, not an expert trap.

### Пояснение (Русский)
ISO-дата 2024-01-01 — понедельник; метод возвращает DayOfWeek.MONDAY, print выводит имя enum. A и B называют соседние дни; C игнорирует существующий метод. Это простая задача на календарный факт, не экспертная ловушка.

**Verification expectation:** "MONDAY"; normal completion.

---

## OCP25-J08-010

**Correct answer: A — 01:30**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalTime.html)

### Explanation (English)
23:30 plus two hours crosses midnight. LocalTime wraps modulo 24 hours, so the result is 01:30. B retains an invalid hour; C adds minutes instead of hours; D assumes wrapping is forbidden.

### Пояснение (Русский)
23:30 плюс два часа пересекает полночь. LocalTime циклический по 24 часам, поэтому 01:30. B сохраняет недопустимый час; C добавляет минуты вместо часов; D предполагает запрет перехода через полночь.

**Verification expectation:** "01:30"; normal completion.

---

## OCP25-J08-011

**Correct answer: B — 23:59**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalTime.html)

### Explanation (English)
MIDNIGHT is 00:00; subtracting one minute wraps backward to 23:59. A wrongly treats wrap as an error; C adds a minute; D represents a negative duration, not a valid local time.

### Пояснение (Русский)
MIDNIGHT — 00:00; вычитание минуты циклически даёт 23:59. A считает переход ошибкой; C добавляет минуту; D представляет отрицательную длительность, не допустимое локальное время.

**Verification expectation:** "23:59"; normal completion.

---

## OCP25-J08-012

**Correct answer: B — DateTimeException**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalTime.html)

### Explanation (English)
of(24,0) is a factory call, not an arithmetic operation. The hour must be 0–23, so runtime validation throws DateTimeException. A confuses valid int arguments with invalid values; C applies wrapping; D retains invalid time.

### Пояснение (Русский)
of(24,0) — фабричный вызов, не арифметика. Час должен быть 0–23, поэтому проверка при выполнении выбрасывает DateTimeException. A путает допустимые int с недопустимым значением; C применяет циклическую арифметику; D сохраняет недопустимое время.

**Verification expectation:** "" then DateTimeException.

---

## OCP25-J08-013

**Correct answer: C — 2025-01-01T00:00**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDateTime.html)

### Explanation (English)
The minute addition passes midnight and advances the calendar date to January 1, 2025. A uses hour 24; B assumes overflow is invalid; D wraps time without advancing the date, as if the value were LocalTime.

### Пояснение (Русский)
Добавление минуты пересекает полночь и переводит дату на 1 января 2025. A использует час 24; B считает переход недопустимым; D меняет время без даты, словно это LocalTime.

**Verification expectation:** "2025-01-01T00:00"; normal completion.

---

## OCP25-J08-014

**Correct answer: D — 2024-01-01T12:30**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
atTime combines the existing date and supplied time into LocalDateTime, whose ISO text contains T. A discards the supplied time; B discards the date; C ignores the overload atTime(int,int). No time zone is introduced.

### Пояснение (Русский)
atTime объединяет дату и указанное время в LocalDateTime, ISO-текст содержит T. A игнорирует время; B игнорирует дату; C не учитывает перегрузку atTime(int,int). Часовой пояс не добавляется.

**Verification expectation:** "2024-01-01T12:30"; normal completion.

---

## OCP25-J08-015

**Correct answer: A — Compilation fails**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L2 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
Method lookup uses LocalDate, which has no plusHours(long). javac rejects the expression before any temporal-unit check. B assumes conversion to LocalDateTime; C assumes silent ignoring; D would be relevant to a supported method signature with an unsupported unit, e.g. plus(1,HOURS).

### Пояснение (Русский)
Поиск метода выполняется в LocalDate, где нет plusHours(long). javac отклоняет выражение до проверки временной единицы. B предполагает преобразование в LocalDateTime; C — молчаливое игнорирование; D было бы уместно при допустимой сигнатуре с неподдерживаемой единицей, например plus(1,HOURS).

**Verification expectation:** Compilation failure.

---

## OCP25-J08-016

**Correct answer: A — P2Y2M3D**

**Topic:** Duration, Period, Instant · **Difficulty:** L3 · **Reference:** Java SE 25 Period API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Period.html)

### Explanation (English)
The period has 1 year, 14 months and 3 days. Total months=26; normalized splits that into 2 years and 2 months, preserving days. B omits normalization; C loses days; D assumes 14 months is invalid in a Period.

### Пояснение (Русский)
Period содержит 1 год, 14 месяцев и 3 дня. Всего 26 месяцев; normalized делит на 2 года и 2 месяца, сохраняя дни. B игнорирует нормализацию; C теряет дни; D предполагает недопустимость 14 месяцев в Period.

**Verification expectation:** "P2Y2M3D"; normal completion.

---

## OCP25-J08-017

**Correct answer: B — 14**

**Topic:** Duration, Period, Instant · **Difficulty:** L2 · **Reference:** Java SE 25 Period API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Period.html)

### Explanation (English)
ofMonths(14) stores a month component of 14, without automatic conversion to years. getMonths reads the component. C would apply after normalized; D incorrectly caps at 12; A ignores the valid API.

### Пояснение (Русский)
ofMonths(14) хранит компонент месяцев 14 без автоматического преобразования в годы. getMonths читает компонент. C получилось бы после normalized; D ошибочно ограничивает 12; A игнорирует допустимый API.

**Verification expectation:** "14"; normal completion.

---

## OCP25-J08-018

**Correct answer: C — 27**

**Topic:** Duration, Period, Instant · **Difficulty:** L2 · **Reference:** Java SE 25 Period API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Period.html)

### Explanation (English)
The period contains 2 years and 3 months; toTotalMonths computes 2*12+3=27. A adds components without converting years; D drops the 3 months; B incorrectly rejects a valid method.

### Пояснение (Русский)
Period содержит 2 года и 3 месяца; toTotalMonths вычисляет 2*12+3=27. A складывает компоненты без перевода лет; D теряет 3 месяца; B ошибочно отклоняет допустимый метод.

**Verification expectation:** "27"; normal completion.

---

## OCP25-J08-019

**Correct answer: D — P1M2D**

**Topic:** Duration, Period, Instant · **Difficulty:** L3 · **Reference:** Java SE 25 Period API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Period.html)

### Explanation (English)
January 1 to February 1 is one calendar month, then two days to February 3. A uses elapsed-day counting rather than calendar decomposition; B counts the end date inclusively; C wrongly assumes incompatible dates.

### Пояснение (Русский)
С 1 января до 1 февраля — календарный месяц, затем два дня до 3 февраля. A считает прошедшие дни вместо календарных компонентов; B включает конечную дату в подсчёт; C ошибочно предполагает несовместимость дат.

**Verification expectation:** "P1M2D"; normal completion.

---

## OCP25-J08-020

**Correct answer: D — 1**

**Topic:** Duration, Period, Instant · **Difficulty:** L2 · **Reference:** Java SE 25 Duration API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Duration.html)

### Explanation (English)
25 hours equals one complete 24-hour day plus one hour. toDays returns the whole-day quotient, 1. A returns hours; B rounds upward; C wrongly rejects the method.

### Пояснение (Русский)
25 часов — одни полные 24 часа и остаток 1 час. toDays возвращает целое количество дней, 1. A возвращает часы; B округляет вверх; C ошибочно отклоняет метод.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J08-021

**Correct answer: A — 1**

**Topic:** Duration, Period, Instant · **Difficulty:** L2 · **Reference:** Java SE 25 Duration API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Duration.html)

### Explanation (English)
toHoursPart returns the hour remainder after whole days, 25 mod 24=1. B is the result of toHours; C wrongly discards the residual hour; D overlooks the API.

### Пояснение (Русский)
toHoursPart возвращает остаток часов после целых дней, 25 mod 24=1. B — результат toHours; C ошибочно теряет остаток; D игнорирует API.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J08-022

**Correct answer: B — 1:30**

**Topic:** Duration, Period, Instant · **Difficulty:** L3 · **Reference:** Java SE 25 Duration API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Duration.html)

### Explanation (English)
90 seconds has one whole minute and a remaining 30 seconds. toMinutes gives 1 and toSecondsPart gives 30; string concatenation yields 1:30. A rejects valid methods; C uses total seconds for the part; D uses total seconds for the minutes too.

### Пояснение (Русский)
90 секунд — одна полная минута и остаток 30 секунд. toMinutes даёт 1, toSecondsPart — 30; конкатенация даёт 1:30. A отклоняет допустимые методы; C использует все секунды вместо остатка; D использует секунды и вместо минут.

**Verification expectation:** "1:30"; normal completion.

---

## OCP25-J08-023

**Correct answer: C — -22**

**Topic:** Duration, Period, Instant · **Difficulty:** L3 · **Reference:** Java SE 25 Duration API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Duration.html)

### Explanation (English)
between calculates end minus start. LocalTime has no date and the code does not specify crossing midnight: 01:00 minus 23:00 is -22 hours. A reverses direction; D assumes next-day rollover; B rejects a valid signed duration.

### Пояснение (Русский)
between вычисляет конец минус начало. У LocalTime нет даты, переход на следующие сутки не задан: 01:00 минус 23:00 равно -22 часа. A меняет направление; D предполагает переход на следующий день; B отклоняет допустимую отрицательную длительность.

**Verification expectation:** "-22"; normal completion.

---

## OCP25-J08-024

**Correct answer: C — 1970-01-01T01:00:00Z**

**Topic:** Duration, Period, Instant · **Difficulty:** L2 · **Reference:** Java SE 25 Instant API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Instant.html)

### Explanation (English)
EPOCH is 1970-01-01T00:00:00Z; adding 3600 seconds reaches 01:00:00Z. A drops seconds and UTC designator as if a local time; B assumes overflow; D ignores the returned result used by print.

### Пояснение (Русский)
EPOCH — 1970-01-01T00:00:00Z; добавление 3600 секунд даёт 01:00:00Z. A теряет секунды и обозначение UTC, словно это local time; B предполагает переполнение; D игнорирует возвращённый результат, переданный в print.

**Verification expectation:** "1970-01-01T01:00:00Z"; normal completion.

---

## OCP25-J08-025

**Correct answer: D — 1**

**Topic:** Duration, Period, Instant · **Difficulty:** L2 · **Reference:** Java SE 25 Instant API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Instant.html)

### Explanation (English)
1500 milliseconds decomposes into epoch second 1 and 500,000,000 nanoseconds. getEpochSecond returns the seconds component. A uses milliseconds; B rounds to nearest second; C rejects a valid API.

### Пояснение (Русский)
1500 мс разлагаются на epoch second 1 и 500 000 000 наносекунд. getEpochSecond возвращает секунды. A использует миллисекунды; B округляет до ближайшей секунды; C отклоняет допустимый API.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J08-026

**Correct answer: A — -1**

**Topic:** Duration, Period, Instant · **Difficulty:** L3 · **Reference:** Java SE 25 Instant API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Instant.html)

### Explanation (English)
For an instant before the epoch, nanos must be nonnegative: -1ms equals second -1 plus 999,000,000ns. B truncates toward zero and ignores this representation; C misreads the input unit; D rejects a valid negative timestamp.

### Пояснение (Русский)
Для instant до epoch наносекунды неотрицательны: -1 мс = секунда -1 плюс 999 000 000 нс. B усекает к нулю и игнорирует представление; C путает единицы; D отклоняет допустимое отрицательное время.

**Verification expectation:** "-1"; normal completion.

---

## OCP25-J08-027

**Correct answer: A, D — UnsupportedTemporalTypeException is thrown.; The code compiles.**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** Java SE 25 Duration API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Duration.html)

### Explanation (English)
The TemporalAmount overload accepts Duration at compile time. Duration.ofDays(1) stores 86400 seconds and tries to add seconds to LocalDate, which supports date units but not seconds. A,D true; B denies the missing unit; C,E assume automatic conversion to a calendar Period. Period.ofDays(1) would work.

### Пояснение (Русский)
Перегрузка TemporalAmount принимает Duration при компиляции. Duration.ofDays(1) хранит 86400 секунд и пытается добавить секунды к LocalDate, поддерживающему календарные единицы, но не секунды. A,D верны; B игнорирует неподдерживаемую единицу; C,E предполагают автоматическое превращение в Period. Period.ofDays(1) сработал бы.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-028

**Correct answer: B — UnsupportedTemporalTypeException**

**Topic:** Duration, Period, Instant · **Difficulty:** L3 · **Reference:** Java SE 25 Period API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Period.html)

### Explanation (English)
The call compiles via TemporalAmount. Period adds one calendar day through the DAYS unit; LocalTime does not support that unit, so the exact exception is UnsupportedTemporalTypeException. A (ArithmeticException) confuses unsupported units with overflow; C assumes an ignored day; D confuses the API signature with runtime unit support.

### Пояснение (Русский)
Вызов компилируется через TemporalAmount. Period прибавляет календарный день единицей DAYS; LocalTime её не поддерживает, поэтому точное исключение UnsupportedTemporalTypeException. A (ArithmeticException) путает неподдерживаемую единицу с переполнением; C предполагает игнорирование дня; D путает сигнатуру с поддержкой единицы при выполнении.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-029

**Correct answer: C — 1970-01-02T00:00:00Z**

**Topic:** Duration, Period, Instant · **Difficulty:** L4 · **Reference:** Java SE 25 Instant API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Instant.html)

### Explanation (English)
Period.ofDays(1) has zero years and months, so its addition uses DAYS only. Instant supports DAYS as exactly 86400 seconds: next midnight UTC. A treats a day as a second; B rejects the valid overload; D incorrectly assumes every Period is incompatible with Instant.

### Пояснение (Русский)
Period.ofDays(1) имеет ноль лет и месяцев, поэтому добавление использует только DAYS. Instant поддерживает DAYS как ровно 86400 секунд: следующая полночь UTC. A считает день секундой; B отклоняет допустимую перегрузку; D ошибочно считает любой Period несовместимым с Instant.

**Verification expectation:** "1970-01-02T00:00:00Z"; normal completion.

---

## OCP25-J08-030

**Correct answer: D — UnsupportedTemporalTypeException**

**Topic:** Duration, Period, Instant · **Difficulty:** L3 · **Reference:** Java SE 25 Instant API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Instant.html)

### Explanation (English)
A month has no fixed timeline length. Period.ofMonths(1) attempts to add MONTHS, which Instant does not support. A assumes a calendar-aware value; C assumes 30 elapsed days; B wrongly treats the TemporalAmount overload as missing.

### Пояснение (Русский)
Месяц не имеет фиксированной длительности на временной шкале. Period.ofMonths(1) пытается добавить MONTHS, которые Instant не поддерживает. A предполагает календарный тип; C — фиксированные 30 дней; B считает перегрузку TemporalAmount отсутствующей.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-031

**Correct answer: A, B — The output is 03:30.; The supplied local time lies in a DST gap.**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
At New York's historical spring transition, 02:30 is inside the one-hour gap. Ordinary of adjusts it forward to 03:30 at offset -04:00. A,B true; C describes an overlap, not a gap; D confuses ordinary construction with strict validation; E ignores the adjustment.

### Пояснение (Русский)
При историческом весеннем переходе Нью-Йорка 02:30 находится внутри часового пропуска. Обычный of сдвигает его на 03:30 с offset -04:00. A,B верны; C описывает overlap, не gap; D путает обычное создание со строгой проверкой; E игнорирует коррекцию.

**Verification expectation:** "03:30"; normal completion.

---

## OCP25-J08-032

**Correct answer: A — -04:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
01:30 occurs twice during the autumn overlap. With no preferred offset, ordinary of selects the earlier offset, -04:00 (the first occurrence). B names the later occurrence; C assumes UTC; D assumes ambiguity is rejected.

### Пояснение (Русский)
01:30 встречается дважды при осеннем overlap. Без предпочтительного offset обычный of выбирает более ранний offset -04:00 (первое наступление времени). B называет более позднее; C предполагает UTC; D считает неоднозначность ошибкой.

**Verification expectation:** "-04:00"; normal completion.

---

## OCP25-J08-033

**Correct answer: B — -05:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
withLaterOffsetAtOverlap selects the second occurrence of the same local 01:30, offset -05:00. A assumes overlap is invalid; C retains the earlier offset; D discards the zone. The instant moves one hour later.

### Пояснение (Русский)
withLaterOffsetAtOverlap выбирает второе наступление того же локального 01:30, offset -05:00. A считает overlap недопустимым; C сохраняет ранний offset; D отбрасывает зону. Instant сдвигается на час вперёд.

**Verification expectation:** "-05:00"; normal completion.

---

## OCP25-J08-034

**Correct answer: A, B, E — A calendar day and 24 elapsed hours differ here.; plusDays(1) preserves local noon.; plusHours(24) reaches 13:00 local time.**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
Start: March 9 noon at -05:00 = 17:00Z. plusDays reaches March 10 noon at -04:00 = 16:00Z, 23 hours later. plusHours(24) reaches 17:00Z = 13:00 local. A,B,E true; C ignores the DST jump; D ignores the one-hour instant difference.

### Пояснение (Русский)
Старт: 9 марта полдень -05:00 = 17:00Z. plusDays достигает 10 марта полудня -04:00 = 16:00Z, через 23 часа. plusHours(24) достигает 17:00Z = 13:00 локально. A,B,E верны; C игнорирует DST-переход; D игнорирует разницу instant в час.

**Verification expectation:** "12:00:13:00"; normal completion.

---

## OCP25-J08-035

**Correct answer: D — 12:00:11:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
Start November 2 noon at -04:00 = 16:00Z. Period adds a local day to noon at -05:00, 25 elapsed hours. Duration adds 24 elapsed hours, reaching 11:00 local. D is correct; A ignores the offset change; B swaps calendar and elapsed operations; C applies spring-forward reasoning to fall-back.

### Пояснение (Русский)
Старт 2 ноября полдень -04:00 = 16:00Z. Period прибавляет календарный день до полудня -05:00, через 25 часов. Duration прибавляет 24 прошедших часа, достигая 11:00. D верно; A игнорирует смену offset; B меняет операции местами; C применяет весеннюю логику к осеннему переходу.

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
