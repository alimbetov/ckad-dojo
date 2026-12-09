# Retired R5.4 — J08

Historical only; source 335dfcef94c82b7db56a863f88547580d92a5264. Same IDs now refer to revised tasks.

## OCP25-J08-004

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,1,31).plusMonths(2));
}
}
```

- A. `2024-03-29`
- B. `2024-03-30`
- C. `DateTimeException`
- D. `2024-03-31`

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

```json
[
  {
    "id": "OCP25-J08-004",
    "questionId": "OCP25-J08-004",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(LocalDate.of(2024,1,31).plusMonths(2));\n}\n}",
    "stdout": "2024-03-31",
    "exception": null
  }
]
```

## OCP25-J08-005

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var d=LocalDate.of(2024,1,1);d.plusDays(1);System.out.print(d);
}
}
```

- A. `2024-01-01`
- B. `2024-01-02`
- C. `Compilation fails`
- D. `DateTimeException`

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

```json
[
  {
    "id": "OCP25-J08-005",
    "questionId": "OCP25-J08-005",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar d=LocalDate.of(2024,1,1);d.plusDays(1);System.out.print(d);\n}\n}",
    "stdout": "2024-01-01",
    "exception": null
  }
]
```

## OCP25-J08-007

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,13,1));
}
}
```

- A. `2024-12-01`
- B. `Compilation fails`
- C. `DateTimeException`
- D. `2025-01-01`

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

```json
[
  {
    "id": "OCP25-J08-007",
    "questionId": "OCP25-J08-007",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(LocalDate.of(2024,13,1));\n}\n}",
    "stdout": "",
    "exception": "DateTimeException"
  }
]
```

## OCP25-J08-010

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalTime.of(23,30).plusHours(2));
}
}
```

- A. `01:30`
- B. `25:30`
- C. `23:32`
- D. `DateTimeException`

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

```json
[
  {
    "id": "OCP25-J08-010",
    "questionId": "OCP25-J08-010",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(LocalTime.of(23,30).plusHours(2));\n}\n}",
    "stdout": "01:30",
    "exception": null
  }
]
```

## OCP25-J08-011

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalTime.MIDNIGHT.minusMinutes(1));
}
}
```

- A. `DateTimeException`
- B. `23:59`
- C. `00:01`
- D. `-00:01`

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

```json
[
  {
    "id": "OCP25-J08-011",
    "questionId": "OCP25-J08-011",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(LocalTime.MIDNIGHT.minusMinutes(1));\n}\n}",
    "stdout": "23:59",
    "exception": null
  }
]
```

## OCP25-J08-013

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDateTime.of(2024,12,31,23,59).plusMinutes(1));
}
}
```

- A. `2024-12-31T24:00`
- B. `DateTimeException`
- C. `2025-01-01T00:00`
- D. `2024-12-31T00:00`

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

```json
[
  {
    "id": "OCP25-J08-013",
    "questionId": "OCP25-J08-013",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(LocalDateTime.of(2024,12,31,23,59).plusMinutes(1));\n}\n}",
    "stdout": "2025-01-01T00:00",
    "exception": null
  }
]
```

## OCP25-J08-017

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Period.ofMonths(14).getMonths());
}
}
```

- A. `Compilation fails`
- B. `14`
- C. `2`
- D. `12`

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

```json
[
  {
    "id": "OCP25-J08-017",
    "questionId": "OCP25-J08-017",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Period.ofMonths(14).getMonths());\n}\n}",
    "stdout": "14",
    "exception": null
  }
]
```

## OCP25-J08-020

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Duration.ofHours(25).toDays());
}
}
```

- A. `25`
- B. `2`
- C. `Compilation fails`
- D. `1`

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

```json
[
  {
    "id": "OCP25-J08-020",
    "questionId": "OCP25-J08-020",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Duration.ofHours(25).toDays());\n}\n}",
    "stdout": "1",
    "exception": null
  }
]
```

## OCP25-J08-041

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Instant.parse("2024-01-01T10:00:00Z").atOffset(ZoneOffset.ofHours(2)).toLocalTime());
}
}
```

- A. `10:00`
- B. `08:00`
- C. `DateTimeException`
- D. `12:00`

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

```json
[
  {
    "id": "OCP25-J08-041",
    "questionId": "OCP25-J08-041",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(Instant.parse(\"2024-01-01T10:00:00Z\").atOffset(ZoneOffset.ofHours(2)).toLocalTime());\n}\n}",
    "stdout": "12:00",
    "exception": null
  }
]
```

## OCP25-J08-046

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=DateTimeFormatter.ofPattern("uuuu/MM/dd");System.out.print(LocalDate.of(2024,2,3).format(f));
}
}
```

- A. `2024/2/3`
- B. `03/02/2024`
- C. `DateTimeException`
- D. `2024/02/03`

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

```json
[
  {
    "id": "OCP25-J08-046",
    "questionId": "OCP25-J08-046",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nvar f=DateTimeFormatter.ofPattern(\"uuuu/MM/dd\");System.out.print(LocalDate.of(2024,2,3).format(f));\n}\n}",
    "stdout": "2024/02/03",
    "exception": null
  }
]
```

## OCP25-J08-057

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(NumberFormat.getPercentInstance(Locale.US).format(0.25));
}
}
```

- A. `0.25%`
- B. `250%`
- C. `25`
- D. `25%`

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

```json
[
  {
    "id": "OCP25-J08-057",
    "questionId": "OCP25-J08-057",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nSystem.out.print(NumberFormat.getPercentInstance(Locale.US).format(0.25));\n}\n}",
    "stdout": "25%",
    "exception": null
  }
]
```

## OCP25-J08-067

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
ResourceBundle b=new ListResourceBundle(){protected Object[][] getContents(){return new Object[][]{{"key","value"}};}};System.out.print(b.getString("key"));
}
}
```

- A. `key`
- B. `null`
- C. `MissingResourceException`
- D. `value`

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

```json
[
  {
    "id": "OCP25-J08-067",
    "questionId": "OCP25-J08-067",
    "code": "import java.time.*;\nimport java.time.format.*;\nimport java.time.temporal.*;\nimport java.text.*;\nimport java.util.*;\nclass Test {\npublic static void main(String[] args) throws Exception {\nResourceBundle b=new ListResourceBundle(){protected Object[][] getContents(){return new Object[][]{{\"key\",\"value\"}};}};System.out.print(b.getString(\"key\"));\n}\n}",
    "stdout": "value",
    "exception": null
  }
]
```

