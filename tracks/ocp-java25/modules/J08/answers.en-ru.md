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

Try changing `LocalDate.of(2023,1,31)` to `LocalDate.of(2024,1,31)`. Predict the result first.

Keep the month operation fixed and change only the year. February 2024 has 29 days. Day 31 does not fit, so plusMonths uses day 29.

### Пояснение (Русский)
От 31 января отсчитай один календарный месяц. Целевой месяц — февраль 2023 года, где последний день — 28-е. Метод plusMonths выбирает этот день. Ответ C. 31 февраля (A) не существует. Исключение (B) вызвала бы попытка создать такую дату напрямую через LocalDate.of. Лишние дни в март (D) при этой операции не переносятся.

Замени `LocalDate.of(2023,1,31)` на `LocalDate.of(2024,1,31)` и предскажи результат.

Операция та же, изменился год. В феврале 2024 года 29 дней. Числа 31 в этом месяце нет, поэтому plusMonths выбирает последнее допустимое число, 29.

**Verification expectation:** "2023-02-28"; normal completion.

---

## OCP25-J08-003

**Correct answer: C, E — The output is 2024-03-29.; The first plusMonths clamps to February 29.**

**Topic:** LocalDate, LocalTime, LocalDateTime · **Difficulty:** L3 · **Reference:** Java SE 25 LocalDate API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
First addition returns February 29; the second starts from that new date, yielding March 29. C and E follow. A ignores immutability; B overlooks intermediate adjustment; D is the result of one plusMonths(2) call instead.

Try changing `.plusMonths(1).plusMonths(1)` to `.plusMonths(2)`. Predict the result first.

A single addition targets March directly; March has a day 31. The original chain produces February 29 in its first step, and its next step starts from that 29. Write the intermediate date whenever calls are chained.

### Пояснение (Русский)
Выпиши обе промежуточные даты. Первый вызов даёт 29 февраля 2024 года. Второй начинает с этого 29-го числа и даёт 29 марта. Верны C и E. Каждый вызов возвращает новое значение даты (ошибка A). Один вызов plusMonths(2) сразу пришёл бы к 31 марта, поэтому B и D неверны для исходной цепочки.

Замени `.plusMonths(1).plusMonths(1)` на `.plusMonths(2)` и предскажи результат.

Один вызов сразу переходит из января в март, где число 31 существует. В исходной цепочке сначала получается 29 февраля, и второй вызов отсчитывает месяц уже от 29-го числа. Для цепочки полезно выписывать дату после каждого вызова.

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

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
March 9 noon is 17:00 UTC; March 10 noon is 16:00 UTC on the next day. The elapsed interval is 23 hours. A assumes every calendar day is 24 hours; B applies the autumn overlap; C incorrectly rejects the valid dates.

### Пояснение (Русский)
Полдень 9 марта — 17:00 UTC; полдень 10 марта — 16:00 UTC следующего дня. Прошло 23 часа. A считает каждый календарный день равным 24 часам; B применяет осенний overlap; C ошибочно отклоняет допустимые даты.

**Verification expectation:** "23"; normal completion.

---

## OCP25-J08-037

**Correct answer: A — 25**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
November 2 noon at -04:00 is 16:00Z; November 3 noon at -05:00 is 17:00Z next day. Elapsed duration is 25 hours. B assumes a fixed day; C uses spring-forward arithmetic; D treats a valid overlap transition as an error.

### Пояснение (Русский)
Полдень 2 ноября -04:00 — 16:00Z; полдень 3 ноября -05:00 — 17:00Z следующего дня. Длительность 25 часов. B предполагает фиксированный день; C применяет весеннюю арифметику; D считает допустимый переход ошибкой.

**Verification expectation:** "25"; normal completion.

---

## OCP25-J08-038

**Correct answer: B — 15:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
12:00 UTC denotes the same instant as 15:00 at +03:00. withZoneSameInstant keeps timeline position and changes wall-clock representation. A rejects valid offsets; C preserves the local clock instead; D subtracts the offset when it should add it.

### Пояснение (Русский)
12:00 UTC обозначает тот же instant, что 15:00 при +03:00. withZoneSameInstant сохраняет точку шкалы, меняя показания часов. A отклоняет допустимый offset; C сохраняет локальные часы; D вычитает offset вместо прибавления.

**Verification expectation:** "15:00"; normal completion.

---

## OCP25-J08-039

**Correct answer: C — 2024-01-01T09:00:00Z**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZonedDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZonedDateTime.html)

### Explanation (English)
withZoneSameLocal preserves 12:00 as the local clock reading at +03:00, so UTC=12:00-03:00=09:00. A applies the opposite sign; D preserves the instant rather than local time; B assumes conversion fails.

### Пояснение (Русский)
withZoneSameLocal сохраняет локальные 12:00 при +03:00, поэтому UTC=12:00-03:00=09:00. A применяет обратный знак; D сохраняет instant вместо локального времени; B предполагает ошибку преобразования.

**Verification expectation:** "2024-01-01T09:00:00Z"; normal completion.

---

## OCP25-J08-040

**Correct answer: A, C — isEqual returns true.; Both values denote the same instant.**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L4 · **Reference:** Java SE 25 OffsetDateTime API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/OffsetDateTime.html)

### Explanation (English)
a=12:00+02:00 and b=10:00Z both correspond to 10:00 UTC. isEqual compares instants, so A,C are true. equals compares both local date-time and offset; B,E are false. D is false because +02:00 differs from Z.

### Пояснение (Русский)
a=12:00+02:00 и b=10:00Z соответствуют 10:00 UTC. isEqual сравнивает instant, поэтому A,C верны. equals учитывает локальные дату-время и offset; B,E неверны. D неверно: +02:00 отличается от Z.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J08-041

**Correct answer: D — 12:00**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L2 · **Reference:** Java SE 25 Instant API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/Instant.html)

### Explanation (English)
10:00 UTC represented at +02:00 is local 12:00. A ignores the offset; B subtracts it; C assumes that an explicit valid offset cannot be applied to an Instant.

### Пояснение (Русский)
10:00 UTC при +02:00 представляется локальными 12:00. A игнорирует offset; B вычитает его; C предполагает, что допустимый явный offset нельзя применить к Instant.

**Verification expectation:** "12:00"; normal completion.

---

## OCP25-J08-042

**Correct answer: A — true**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L2 · **Reference:** Java SE 25 ZoneId API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZoneId.html)

### Explanation (English)
A literal offset ID +05:00 represents fixed rules, so isFixedOffset returns true. B confuses an offset with a geographical zone that may change; C rejects a valid offset; D overlooks the ZoneRules API.

### Пояснение (Русский)
Литеральный ID +05:00 представляет фиксированные правила, isFixedOffset возвращает true. B путает offset с географической зоной, где возможны переходы; C отклоняет допустимый offset; D игнорирует ZoneRules API.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J08-043

**Correct answer: B — ZoneRulesException**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L2 · **Reference:** Java SE 25 ZoneId API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/ZoneId.html)

### Explanation (English)
The string has a syntactically acceptable region-style ID, but the standard zone-rules provider has no such region. ZoneId.of therefore throws the exact type ZoneRulesException, a DateTimeException subtype. A mistakes argument validation for compilation; C assumes lookup can silently succeed; D names IllegalArgumentException rather than the specified zone-rules failure.

### Пояснение (Русский)
Строка синтаксически похожа на допустимый region ID, но стандартный поставщик правил не знает такой зоны. ZoneId.of выбрасывает точный тип ZoneRulesException, подтип DateTimeException. A путает проверку аргумента с компиляцией; C предполагает молчаливый успех; D называет IllegalArgumentException вместо сбоя поиска правил зоны.

**Verification expectation:** "" then ZoneRulesException.

---

## OCP25-J08-044

**Correct answer: B — 0**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZoneRules API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/zone/ZoneRules.html)

### Explanation (English)
At the spring transition the clock skips from 01:59:59 to 03:00. Local 02:30 has no corresponding instant in that zone, so getValidOffsets returns an empty list. A confuses querying rules with strict construction; C describes ordinary time; D describes an overlap.

### Пояснение (Русский)
При весеннем переходе часы пропускают время с 02:00 до 03:00. Локальные 02:30 не имеют соответствующего instant в зоне, getValidOffsets возвращает пустой список. A путает запрос правил со строгим созданием; C описывает обычное время; D — overlap.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J08-045

**Correct answer: C — 2**

**Topic:** ZonedDateTime, DST and time zones · **Difficulty:** L3 · **Reference:** Java SE 25 ZoneRules API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/zone/ZoneRules.html)

### Explanation (English)
At the autumn overlap local 01:30 occurs first with -04:00 and again with -05:00. The list has two entries. A assumes a normal time; B assumes ambiguity throws; D describes a gap.

### Пояснение (Русский)
При осеннем overlap локальные 01:30 наступают сначала с -04:00, затем с -05:00. В списке две записи. A предполагает обычное время; B считает неоднозначность ошибкой; D описывает gap.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J08-046

**Correct answer: D — 2024/02/03**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 DateTimeFormatter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/DateTimeFormatter.html)

### Explanation (English)
uuuu represents the proleptic year, MM two-digit month, and dd two-digit day. Formatting February 3 gives 2024/02/03. A uses unpadded fields; B swaps field order; C wrongly assumes a valid pattern cannot format LocalDate.

### Пояснение (Русский)
uuuu представляет пролептический год, MM — двузначный месяц, dd — двузначный день. 3 февраля форматируется как 2024/02/03. A использует поля без дополнения нулём; B меняет порядок; C ошибочно считает допустимый шаблон неприменимым к LocalDate.

**Verification expectation:** "2024/02/03"; normal completion.

---

## OCP25-J08-047

**Correct answer: A — 2024-02-03**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 DateTimeFormatter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/DateTimeFormatter.html)

### Explanation (English)
The pattern is day-month-year, so 03 means day and 02 means month. parse returns a LocalDate; print uses its ISO representation, 2024-02-03. B interprets the pattern month-first; C prints the input string instead of the resulting date; D rejects a matching valid date.

### Пояснение (Русский)
Шаблон день-месяц-год: 03 — день, 02 — месяц. parse возвращает LocalDate; print использует ISO-представление 2024-02-03. B читает месяц первым; C печатает входную строку вместо полученной даты; D отклоняет подходящую допустимую дату.

**Verification expectation:** "2024-02-03"; normal completion.

---

## OCP25-J08-048

**Correct answer: A — 2023-02-28**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** Java SE 25 ResolverStyle API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/ResolverStyle.html)

### Explanation (English)
ofPattern uses SMART resolution by default. February 29 is a plausible day-of-month but exceeds the length of February 2023, so SMART resolves it to February 28. B describes LENIENT rollover; C describes STRICT rejection; D retains an impossible LocalDate. Factory of(2023,2,29) would reject it.

### Пояснение (Русский)
ofPattern по умолчанию использует SMART. 29 — допустимый номер дня месяца в общем диапазоне, но больше длины февраля 2023, поэтому SMART корректирует до 28. B описывает LENIENT-перенос; C — STRICT-отказ; D сохраняет невозможный LocalDate. Фабрика of(2023,2,29) отклонила бы дату.

**Verification expectation:** "2023-02-28"; normal completion.

---

## OCP25-J08-049

**Correct answer: B — DateTimeParseException**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** Java SE 25 ResolverStyle API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/ResolverStyle.html)

### Explanation (English)
The uuuu pattern supplies a proleptic year, and STRICT rejects February 29 of a non-leap year. The method call is syntactically legal, so A is false; C is SMART-style correction; D would describe a successful unused return, but parsing fails first.

### Пояснение (Русский)
Шаблон uuuu задаёт пролептический год, STRICT отклоняет 29 февраля невисокосного года. Вызов синтаксически допустим, A неверно; C — SMART-коррекция; D описывал бы успешный вызов с игнорированием результата, но разбор падает раньше.

**Verification expectation:** "" then DateTimeParseException.

---

## OCP25-J08-050

**Correct answer: B, C — DateTimeParseException is thrown.; yyyy represents year-of-era.**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** Java SE 25 IsoChronology API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/chrono/IsoChronology.html)

### Explanation (English)
yyyy parses YEAR_OF_ERA rather than YEAR. The pattern supplies no era and STRICT does not infer one here, leaving the fields insufficient to construct LocalDate. B,C are true; A overlooks the unresolved era; D assumes SMART-like inference; E conflates distinct fields. Using uuuu with STRICT would parse this valid leap date.

### Пояснение (Русский)
yyyy разбирает YEAR_OF_ERA, а не YEAR. Шаблон не задаёт эру, STRICT здесь её не выводит, поэтому полей недостаточно для LocalDate. B,C верны; A игнорирует неразрешённую эру; D предполагает SMART-подобный вывод; E смешивает разные поля. uuuu с STRICT разобрал бы допустимую високосную дату.

**Verification expectation:** "" then DateTimeParseException.

---

## OCP25-J08-051

**Correct answer: D — 02:05 PM**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 DateTimeFormatter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/DateTimeFormatter.html)

### Explanation (English)
hh is the 12-hour clock, mm pads minutes, and a provides the US AM/PM marker. 14:05 becomes 02:05 PM. A uses a 24-hour field; B chooses the wrong half-day; C incorrectly rejects supported fields.

### Пояснение (Русский)
hh — 12-часовой формат, mm дополняет минуты нулём, a даёт US-маркер AM/PM. 14:05 превращается в 02:05 PM. A использует 24-часовое поле; B выбирает неверную половину суток; C ошибочно отклоняет поддерживаемые поля.

**Verification expectation:** "02:05 PM"; normal completion.

---

## OCP25-J08-052

**Correct answer: D — 14:05**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 DateTimeFormatter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/DateTimeFormatter.html)

### Explanation (English)
HH denotes hour-of-day in 24-hour form; mm denotes two-digit minute. The output is 14:05. A uses hh instead; B uses single m; C assumes missing fields despite the LocalTime supplying both.

### Пояснение (Русский)
HH — час суток в 24-часовом формате; mm — двузначная минута. Вывод 14:05. A использует hh; B — одиночное m; C предполагает отсутствие полей, хотя LocalTime содержит оба.

**Verification expectation:** "14:05"; normal completion.

---

## OCP25-J08-053

**Correct answer: A — March**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 DateTimeFormatter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/DateTimeFormatter.html)

### Explanation (English)
MMMM formats a full month name in the explicit US locale; March 4 is in March. B corresponds to an abbreviated MMM; C confuses the day with the month; D wrongly rejects a supported month field.

### Пояснение (Русский)
MMMM форматирует полное название месяца в явно заданной US-локали; 4 марта относится к March. B соответствует сокращённому MMM; C путает день с месяцем; D ошибочно отклоняет поддерживаемое поле месяца.

**Verification expectation:** "March"; normal completion.

---

## OCP25-J08-054

**Correct answer: B — UnsupportedTemporalTypeException**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** Java SE 25 DateTimeFormatter API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/DateTimeFormatter.html)

### Explanation (English)
LocalDate has date fields but no hour-of-day or minute-of-hour. The format call compiles; reading the first required time field fails with UnsupportedTemporalTypeException. A mistakes field support for method lookup; C assumes a default midnight; D assumes the call succeeds despite the ignored return.

### Пояснение (Русский)
LocalDate имеет поля даты, но не час и минуту. Вызов format компилируется; чтение первого нужного временного поля приводит к UnsupportedTemporalTypeException. A путает поддержку поля с поиском метода; C предполагает полночь по умолчанию; D предполагает успех вызова при игнорировании результата.

**Verification expectation:** "" then UnsupportedTemporalTypeException.

---

## OCP25-J08-055

**Correct answer: C — 1,234.5**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 NumberFormat API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/NumberFormat.html)

### Explanation (English)
The standard US number format groups thousands with comma, uses decimal point, and does not force two fractional digits for this value. A uses decimal comma without grouping; B assumes fixed two-decimal ungrouped formatting; D applies German separators. The explicit locale removes dependence on default locale.

### Пояснение (Русский)
Стандартный US number format группирует тысячи запятой, использует десятичную точку и не требует двух дробных знаков для этого числа. A использует десятичную запятую без группировки; B предполагает фиксированные два знака без группировки; D применяет немецкие разделители. Явная локаль исключает зависимость от default locale.

**Verification expectation:** "1,234.5"; normal completion.

---

## OCP25-J08-056

**Correct answer: C — 1.234,5**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 NumberFormat API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/NumberFormat.html)

### Explanation (English)
German grouping is a dot and the decimal separator is comma, yielding 1.234,5 in the standard JDK locale provider. A omits grouping and uses the wrong decimal separator; B uses dots for both separators; D applies US conventions.

### Пояснение (Русский)
Немецкая группировка — точка, десятичный разделитель — запятая, результат стандартного JDK locale provider 1.234,5. A игнорирует группировку и использует неверный десятичный разделитель; B использует точки для обеих функций; D применяет US-правила.

**Verification expectation:** "1.234,5"; normal completion.

---

## OCP25-J08-057

**Correct answer: D — 25%**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 NumberFormat API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/NumberFormat.html)

### Explanation (English)
Percent format represents a fraction as a percentage: 0.25*100=25, then adds the US percent suffix. A forgets scaling; B scales incorrectly; C omits the percent sign.

### Пояснение (Русский)
Percent format представляет долю в процентах: 0.25*100=25, затем добавляет US-суффикс процента. A забывает масштабирование; B неверно масштабирует; C теряет знак процента.

**Verification expectation:** "25%"; normal completion.

---

## OCP25-J08-058

**Correct answer: A — $12.50**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L2 · **Reference:** Java SE 25 NumberFormat API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/NumberFormat.html)

### Explanation (English)
The standard US currency format uses the dollar symbol and two fraction digits for USD. 12.5 becomes $12.50. B omits the required trailing zero; C uses different locale conventions; D uses plain numeric output without currency.

### Пояснение (Русский)
Стандартный US currency format использует знак доллара и два дробных знака для USD. 12.5 превращается в $12.50. B теряет завершающий ноль; C использует другую локаль; D печатает число без валюты.

**Verification expectation:** "$12.50"; normal completion.

---

## OCP25-J08-059

**Correct answer: B — 007.50**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L3 · **Reference:** Java SE 25 DecimalFormat API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/DecimalFormat.html)

### Explanation (English)
The zero placeholders require at least three integer digits and two fractional digits. 7.5 is padded to 007.50 with explicit US decimal symbols. A omits all padding; C omits integer padding; D omits fractional padding. Unlike #, 0 requires a digit in these positions.

### Пояснение (Русский)
Нулевые placeholders требуют минимум три целых и два дробных знака. 7.5 дополняется до 007.50 с явными US-символами. A игнорирует дополнение; C не дополняет целую часть; D не дополняет дробную. В отличие от #, 0 требует цифру в этих позициях.

**Verification expectation:** "007.50"; normal completion.

---

## OCP25-J08-060

**Correct answer: A, C — The output is 12.; A valid numeric prefix can be parsed.**

**Topic:** DateTimeFormatter and NumberFormat · **Difficulty:** L4 · **Reference:** Java SE 25 NumberFormat API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/NumberFormat.html)

### Explanation (English)
parse(String) can consume a numeric prefix without requiring the entire input. It consumes 12, leaves abc and returns a Number; intValue yields 12. A,C true; B,D incorrectly require full consumption; E ignores main's throws Exception declaration. To enforce full parsing, use ParsePosition and compare its index with the input length.

### Пояснение (Русский)
parse(String) может разобрать числовой префикс без требования потребить всю строку. Он читает 12, оставляет abc и возвращает Number; intValue даёт 12. A,C верны; B,D ошибочно требуют полного потребления; E игнорирует throws Exception у main. Для строгого полного разбора используйте ParsePosition и сравнение index с длиной входа.

**Verification expectation:** "12"; normal completion.

---

## OCP25-J08-061

**Correct answer: C — en:US**

**Topic:** Locale and ResourceBundle · **Difficulty:** L2 · **Reference:** Java SE 25 Locale API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Locale.html)

### Explanation (English)
The BCP 47 tag en-US has separate language en and region US. The methods return each component, concatenated with colon. A treats the full tag as language; B reverses components; D uses the wrong canonical casing.

### Пояснение (Русский)
Тег BCP 47 en-US содержит отдельные язык en и регион US. Методы возвращают компоненты, соединённые двоеточием. A считает весь тег языком; B меняет компоненты местами; D использует неверный канонический регистр.

**Verification expectation:** "en:US"; normal completion.

---

## OCP25-J08-062

**Correct answer: D — Hant**

**Topic:** Locale and ResourceBundle · **Difficulty:** L2 · **Reference:** Java SE 25 Locale API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Locale.html)

### Explanation (English)
zh is the language, Hant is the script, TW is the region. getScript returns Hant in title case. A is the language, B the region, C incorrectly uppercases the entire script code.

### Пояснение (Русский)
zh — язык, Hant — письменность, TW — регион. getScript возвращает Hant с заглавной первой буквой. A — язык, B — регион, C ошибочно переводит весь код письменности в верхний регистр.

**Verification expectation:** "Hant"; normal completion.

---

## OCP25-J08-063

**Correct answer: A — en-US**

**Topic:** Locale and ResourceBundle · **Difficulty:** L2 · **Reference:** Java SE 25 Locale.Builder API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Locale.Builder.html)

### Explanation (English)
EN and us satisfy the syntax requirements and are normalized to language en and region US. toLanguageTag joins them with a hyphen. B retains the wrong casing; C uses the Locale.toString-style underscore; D mistakes capitalization for invalid syntax.

### Пояснение (Русский)
EN и us соответствуют синтаксису и нормализуются в язык en и регион US. toLanguageTag соединяет дефисом. B сохраняет неправильный регистр; C использует подчёркивание в стиле Locale.toString; D путает регистр с недопустимым синтаксисом.

**Verification expectation:** "en-US"; normal completion.

---

## OCP25-J08-064

**Correct answer: A — IllformedLocaleException**

**Topic:** Locale and ResourceBundle · **Difficulty:** L2 · **Reference:** Java SE 25 Locale.Builder API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Locale.Builder.html)

### Explanation (English)
setLanguage validates the language subtag immediately; a digits-only string does not satisfy the alphabetic language syntax. The exact exception is IllformedLocaleException. B assumes validation is delayed or skipped; C names the wrong exception; D confuses runtime validation with compilation.

### Пояснение (Русский)
setLanguage сразу проверяет под-тег языка; строка только из цифр не соответствует буквенной форме. Точный тип — IllformedLocaleException. B предполагает отложенную или отсутствующую проверку; C называет другой тип; D путает runtime-проверку с компиляцией.

**Verification expectation:** "" then IllformedLocaleException.

---

## OCP25-J08-065

**Correct answer: B — true**

**Topic:** Locale and ResourceBundle · **Difficulty:** L1 · **Reference:** Java SE 25 Locale API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Locale.html)

### Explanation (English)
ROOT is a locale with empty language, region and variant. getLanguage returns the empty String and isEmpty returns true. A ignores the valid API; C assumes a named language; D assumes a null language rather than an empty string.

### Пояснение (Русский)
ROOT — локаль с пустыми языком, регионом и вариантом. getLanguage возвращает пустой String, isEmpty — true. A игнорирует API; C предполагает заданный язык; D предполагает null вместо пустой строки.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J08-066

**Correct answer: C — English**

**Topic:** Locale and ResourceBundle · **Difficulty:** L2 · **Reference:** Java SE 25 Locale API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Locale.html)

### Explanation (English)
getDisplayLanguage returns the human-readable language name in the supplied display locale, US English. The result is English. A names the region code; B the country display name; D the raw language code from getLanguage.

### Пояснение (Русский)
getDisplayLanguage возвращает человекочитаемое название языка в указанной display-локали, US English. Результат English. A — код региона; B — отображаемое имя страны; D — код языка из getLanguage.

**Verification expectation:** "English"; normal completion.

---

## OCP25-J08-067

**Correct answer: D — value**

**Topic:** Locale and ResourceBundle · **Difficulty:** L2 · **Reference:** Java SE 25 ResourceBundle API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ResourceBundle.html)

### Explanation (English)
ListResourceBundle supplies an object table with key mapped to value. getString looks up key and casts its value to String, then print outputs value. A repeats the key instead of value; B assumes absence; C predicts a missing-resource failure despite the existing key.

### Пояснение (Русский)
ListResourceBundle предоставляет таблицу объектов: key отображается в value. getString ищет key и приводит значение к String, print выводит value. A повторяет ключ вместо значения; B предполагает отсутствие; C предсказывает ошибку отсутствующего ресурса при существующем ключе.

**Verification expectation:** "value"; normal completion.

---

## OCP25-J08-068

**Correct answer: D — MissingResourceException**

**Topic:** Locale and ResourceBundle · **Difficulty:** L2 · **Reference:** Java SE 25 ResourceBundle API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ResourceBundle.html)

### Explanation (English)
getString delegates to resource lookup, which searches the current bundle and any parent chain. The requested missing key exists nowhere in this fixture, so MissingResourceException is thrown. A assumes null return; B assumes silent success; C incorrectly treats an unchecked exception as a required declaration.

### Пояснение (Русский)
getString использует поиск ресурса в текущем bundle и цепочке родителей. Ключ missing нигде не существует в примере, возникает MissingResourceException. A предполагает null; B — молчаливый успех; C ошибочно требует объявления unchecked exception.

**Verification expectation:** "" then MissingResourceException.

---

## OCP25-J08-069

**Correct answer: A — ClassCastException**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** Java SE 25 ResourceBundle API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ResourceBundle.html)

### Explanation (English)
getObject would retrieve the boxed Integer 7. getString instead casts the retrieved object to String, so ClassCastException occurs. B assumes automatic conversion to text; C assumes absence; D mistakes the runtime cast for a compile error.

### Пояснение (Русский)
getObject получил бы boxed Integer 7. getString приводит полученный объект к String, поэтому возникает ClassCastException. B предполагает автоматическое преобразование в текст; C предполагает отсутствие; D путает runtime cast с ошибкой компиляции.

**Verification expectation:** "" then ClassCastException.

---

## OCP25-J08-070

**Correct answer: B, D — The output is CP.; The parent can supply a key absent from the child.**

**Topic:** Locale and ResourceBundle · **Difficulty:** L3 · **Reference:** Java SE 25 ResourceBundle API (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ResourceBundle.html)

### Explanation (English)
The child contains child=C and has parent p with base=P. The first lookup resolves locally; the second searches the parent because base is absent locally. Concatenation yields CP. B,D true; A ignores parent lookup; C assumes immediate failure; E denies the specified inheritance of resource values.

### Пояснение (Русский)
Дочерний bundle содержит child=C и имеет родителя p с base=P. Первый поиск локальный; второй обращается к родителю, поскольку base отсутствует локально. Конкатенация даёт CP. B,D верны; A игнорирует родителя; C предполагает немедленную ошибку; E отрицает предусмотренное наследование значений.

**Verification expectation:** "CP"; normal completion.
