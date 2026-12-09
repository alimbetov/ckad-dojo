# J08 — 70 English questions

Java 25 standard mode; 62 single-answer and 8 multi-select; follow each instruction. Output means stdout. Uncaught exception answers identify the actual exception type.

## OCP25-J08-001

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,2,29).plusYears(1));
}
}
```

- A. `DateTimeException`
- B. `2025-02-28`
- C. `2025-03-01`
- D. `2025-02-29`

---

## OCP25-J08-002

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2023,1,31).plusMonths(1));
}
}
```

- A. `2023-02-31`
- B. `DateTimeException`
- C. `2023-02-28`
- D. `2023-03-03`

---

## OCP25-J08-003

Which two statements are correct about the code? (Choose two.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,1,31).plusMonths(1).plusMonths(1));
}
}
```

- A. `LocalDate mutates in place.`
- B. `Chained and single two-month additions always agree.`
- C. `The output is 2024-03-29.`
- D. `The output is 2024-03-31.`
- E. `The first plusMonths clamps to February 29.`

---

## OCP25-J08-004

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var d=LocalDate.of(2024,1,31);var a=d.plusMonths(1).plusDays(1);var b=d.plusDays(1).plusMonths(1);System.out.print(a+":"+b+":"+d);
}
}
```

- A. `2024-03-01:2024-03-01:2024-03-01`
- B. `2024-03-01:2024-03-01:2024-01-31`
- C. `2024-02-29:2024-03-01:2024-01-31`
- D. `2024-03-02:2024-03-01:2024-01-31`

---

## OCP25-J08-005

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,3,9,12,0,0,0,ZoneId.of("America/New_York"));var p=z.plus(Period.ofDays(1));var d=z.plus(Duration.ofDays(1));System.out.print(Duration.between(p,d).toHours()+":"+p.getHour()+":"+d.getHour());
}
}
```

- A. `0:12:12`
- B. `-1:13:12`
- C. `1:12:13`
- D. `1:13:12`

---

## OCP25-J08-006

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2023,2,29));
}
}
```

- A. `Compilation fails`
- B. `DateTimeException`
- C. `2023-02-28`
- D. `2023-03-01`

---

## OCP25-J08-007

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var a=DateTimeFormatter.ofPattern("yyyy-MM-dd",Locale.ROOT).withResolverStyle(ResolverStyle.STRICT);var b=DateTimeFormatter.ofPattern("uuuu-MM-dd",Locale.ROOT).withResolverStyle(ResolverStyle.STRICT);try{System.out.print(LocalDate.parse("2024-02-29",a));}catch(DateTimeParseException e){System.out.print("X");}System.out.print(":"+LocalDate.parse("2024-02-29",b));
}
}
```

- A. `2024-02-29:2024-02-29`
- B. `X:X`
- C. `2024-02-29:X`
- D. `X:2024-02-29`

---

## OCP25-J08-008

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,2,29).getDayOfYear());
}
}
```

- A. `61`
- B. `DateTimeException`
- C. `60`
- D. `59`

---

## OCP25-J08-009

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,1,1).getDayOfWeek());
}
}
```

- A. `SUNDAY`
- B. `TUESDAY`
- C. `Compilation fails`
- D. `MONDAY`

---

## OCP25-J08-010

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var a=ZonedDateTime.of(2024,11,3,1,30,0,0,ZoneId.of("America/New_York"));var b=a.withLaterOffsetAtOverlap();System.out.print(a.toLocalDateTime().equals(b.toLocalDateTime())+":"+a.isEqual(b)+":"+Duration.between(a,b).toHours());
}
}
```

- A. `true:false:1`
- B. `true:true:0`
- C. `false:false:1`
- D. `true:false:-1`

---

## OCP25-J08-011

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var a=ZonedDateTime.of(2024,1,1,23,0,0,0,ZoneOffset.UTC);var b=a.withZoneSameInstant(ZoneOffset.ofHours(2));var c=a.withZoneSameLocal(ZoneOffset.ofHours(2));System.out.print(b.getDayOfMonth()+":"+c.getDayOfMonth()+":"+Duration.between(c,a).toHours());
}
}
```

- A. `1:2:2`
- B. `2:1:2`
- C. `2:1:-2`
- D. `2:2:0`

---

## OCP25-J08-012

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalTime.of(24,0));
}
}
```

- A. `Compilation fails`
- B. `DateTimeException`
- C. `00:00`
- D. `24:00`

---

## OCP25-J08-013

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=DateTimeFormatter.ofPattern("uuuu-MM-dd",Locale.ROOT);var a=LocalDate.parse("2023-02-30",f.withResolverStyle(ResolverStyle.SMART));var b=LocalDate.parse("2023-02-30",f.withResolverStyle(ResolverStyle.LENIENT));System.out.print(a+":"+b);
}
}
```

- A. `2023-03-02:2023-02-28`
- B. `2023-02-28:2023-02-28`
- C. `2023-02-28:2023-03-02`
- D. `DateTimeParseException`

---

## OCP25-J08-014

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,1,1).atTime(12,30));
}
}
```

- A. `2024-01-01`
- B. `12:30`
- C. `Compilation fails`
- D. `2024-01-01T12:30`

---

## OCP25-J08-015

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,1,1).plusHours(1));
}
}
```

- A. `Compilation fails`
- B. `2024-01-01T01:00`
- C. `2024-01-01`
- D. `UnsupportedTemporalTypeException`

---

## OCP25-J08-016

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Period.of(1,14,3).normalized());
}
}
```

- A. `P2Y2M3D`
- B. `P1Y14M3D`
- C. `P2Y2M`
- D. `DateTimeException`

---

## OCP25-J08-017

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var p=Period.of(1,14,0);var d=LocalDate.of(2024,1,31);System.out.print(p.normalized()+":"+d.plus(p)+":"+d.plusYears(1).plusMonths(14));
}
}
```

- A. `P1Y14M:2026-03-31:2026-03-31`
- B. `P2Y2M:2026-03-28:2026-03-31`
- C. `P2Y2M:2026-03-31:2026-03-28`
- D. `P2Y2M:2026-03-31:2026-03-31`

---

## OCP25-J08-018

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Period.ofYears(2).plusMonths(3).toTotalMonths());
}
}
```

- A. `5`
- B. `Compilation fails`
- C. `27`
- D. `24`

---

## OCP25-J08-019

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Period.between(LocalDate.of(2024,1,1),LocalDate.of(2024,2,3)));
}
}
```

- A. `P33D`
- B. `P1M3D`
- C. `DateTimeException`
- D. `P1M2D`

---

## OCP25-J08-020

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var d=Duration.ofMillis(-1500);System.out.print(d.getSeconds()+":"+d.getNano()+":"+d.toMillis()+":"+d.plusMillis(500).getSeconds());
}
}
```

- A. `-2:500000000:-1500:-1`
- B. `-1:-500000000:-1500:-1`
- C. `-1:500000000:-500:-1`
- D. `-2:500000000:-1500:-2`

---

## OCP25-J08-021

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Duration.ofHours(25).toHoursPart());
}
}
```

- A. `1`
- B. `25`
- C. `0`
- D. `Compilation fails`

---

## OCP25-J08-022

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Duration.ofSeconds(90).toMinutes()+":"+Duration.ofSeconds(90).toSecondsPart());
}
}
```

- A. `Compilation fails`
- B. `1:30`
- C. `1:90`
- D. `90:30`

---

## OCP25-J08-023

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Duration.between(LocalTime.of(23,0),LocalTime.of(1,0)).toHours());
}
}
```

- A. `22`
- B. `DateTimeException`
- C. `-22`
- D. `2`

---

## OCP25-J08-024

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Instant.EPOCH.plusSeconds(3600));
}
}
```

- A. `1970-01-01T01:00`
- B. `DateTimeException`
- C. `1970-01-01T01:00:00Z`
- D. `1970-01-01T00:00:00Z`

---

## OCP25-J08-025

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Instant.ofEpochMilli(1500).getEpochSecond());
}
}
```

- A. `1500`
- B. `2`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J08-026

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Instant.ofEpochMilli(-1).getEpochSecond());
}
}
```

- A. `-1`
- B. `0`
- C. `-1000`
- D. `Compilation fails`

---

## OCP25-J08-027

Which two statements are correct about the code? (Choose two.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,1,1).plus(Duration.ofDays(1)));
}
}
```

- A. `UnsupportedTemporalTypeException is thrown.`
- B. `LocalDate supports seconds.`
- C. `The result is 2024-01-02.`
- D. `The code compiles.`
- E. `Duration is converted to Period automatically.`

---

## OCP25-J08-028

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalTime.NOON.plus(Period.ofDays(1)));
}
}
```

- A. `ArithmeticException`
- B. `UnsupportedTemporalTypeException`
- C. `12:00`
- D. `Compilation fails`

---

## OCP25-J08-029

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Instant.EPOCH.plus(Period.ofDays(1)));
}
}
```

- A. `1970-01-01T00:00:01Z`
- B. `Compilation fails`
- C. `1970-01-02T00:00:00Z`
- D. `UnsupportedTemporalTypeException`

---

## OCP25-J08-030

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Instant.EPOCH.plus(Period.ofMonths(1)));
}
}
```

- A. `1970-02-01T00:00:00Z`
- B. `Compilation fails`
- C. `1970-01-31T00:00:00Z`
- D. `UnsupportedTemporalTypeException`

---

## OCP25-J08-031

Which two statements are correct about the code? (Choose two.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,3,10,2,30,0,0,ZoneId.of("America/New_York"));System.out.print(z.toLocalTime());
}
}
```

- A. `The output is 03:30.`
- B. `The supplied local time lies in a DST gap.`
- C. `Two offsets are valid at 02:30.`
- D. `Construction always rejects nonexistent local times.`
- E. `The local time remains 02:30.`

---

## OCP25-J08-032

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,11,3,1,30,0,0,ZoneId.of("America/New_York"));System.out.print(z.getOffset());
}
}
```

- A. `-04:00`
- B. `-05:00`
- C. `Z`
- D. `DateTimeException`

---

## OCP25-J08-033

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,11,3,1,30,0,0,ZoneId.of("America/New_York"));System.out.print(z.withLaterOffsetAtOverlap().getOffset());
}
}
```

- A. `DateTimeException`
- B. `-05:00`
- C. `-04:00`
- D. `Z`

---

## OCP25-J08-034

Which three statements are correct about the code? (Choose three.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,3,9,12,0,0,0,ZoneId.of("America/New_York"));System.out.print(z.plusDays(1).toLocalTime()+":"+z.plusHours(24).toLocalTime());
}
}
```

- A. `A calendar day and 24 elapsed hours differ here.`
- B. `plusDays(1) preserves local noon.`
- C. `plusHours(24) also preserves local noon.`
- D. `The two resulting instants are equal.`
- E. `plusHours(24) reaches 13:00 local time.`

---

## OCP25-J08-035

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,11,2,12,0,0,0,ZoneId.of("America/New_York"));System.out.print(z.plus(Period.ofDays(1)).toLocalTime()+":"+z.plus(Duration.ofDays(1)).toLocalTime());
}
}
```

- A. `12:00:12:00`
- B. `11:00:12:00`
- C. `13:00:12:00`
- D. `12:00:11:00`

---

## OCP25-J08-036

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,3,9,12,0,0,0,ZoneId.of("America/New_York"));System.out.print(Duration.between(z,z.plusDays(1)).toHours());
}
}
```

- A. `24`
- B. `25`
- C. `DateTimeException`
- D. `23`

---

## OCP25-J08-037

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,11,2,12,0,0,0,ZoneId.of("America/New_York"));System.out.print(Duration.between(z,z.plusDays(1)).toHours());
}
}
```

- A. `25`
- B. `24`
- C. `23`
- D. `DateTimeException`

---

## OCP25-J08-038

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,1,1,12,0,0,0,ZoneOffset.UTC);System.out.print(z.withZoneSameInstant(ZoneOffset.ofHours(3)).toLocalTime());
}
}
```

- A. `DateTimeException`
- B. `15:00`
- C. `12:00`
- D. `09:00`

---

## OCP25-J08-039

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var z=ZonedDateTime.of(2024,1,1,12,0,0,0,ZoneOffset.UTC);System.out.print(z.withZoneSameLocal(ZoneOffset.ofHours(3)).toInstant());
}
}
```

- A. `2024-01-01T15:00:00Z`
- B. `DateTimeException`
- C. `2024-01-01T09:00:00Z`
- D. `2024-01-01T12:00:00Z`

---

## OCP25-J08-040

Which two statements are correct about the code? (Choose two.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var a=OffsetDateTime.parse("2024-01-01T12:00+02:00");var b=OffsetDateTime.parse("2024-01-01T10:00Z");System.out.print(a.isEqual(b)+":"+a.equals(b));
}
}
```

- A. `isEqual returns true.`
- B. `equals returns true.`
- C. `Both values denote the same instant.`
- D. `The offsets are identical.`
- E. `OffsetDateTime.equals compares only timeline position.`

---

## OCP25-J08-041

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var a=OffsetDateTime.parse("2024-01-01T12:00+02:00");var b=OffsetDateTime.parse("2024-01-01T10:00Z");System.out.print(a.isEqual(b)+":"+a.equals(b)+":"+(a.compareTo(b)>0));
}
}
```

- A. `true:true:false`
- B. `true:false:true`
- C. `false:false:true`
- D. `true:false:false`

---

## OCP25-J08-042

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(ZoneId.of("+05:00").getRules().isFixedOffset());
}
}
```

- A. `true`
- B. `false`
- C. `DateTimeException`
- D. `Compilation fails`

---

## OCP25-J08-043

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
ZoneId.of("Not/A_Real_Zone");
}
}
```

- A. `Compilation fails`
- B. `ZoneRulesException`
- C. `No output`
- D. `IllegalArgumentException`

---

## OCP25-J08-044

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var d=LocalDateTime.of(2024,3,10,2,30);System.out.print(ZoneId.of("America/New_York").getRules().getValidOffsets(d).size());
}
}
```

- A. `DateTimeException`
- B. `0`
- C. `1`
- D. `2`

---

## OCP25-J08-045

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var d=LocalDateTime.of(2024,11,3,1,30);System.out.print(ZoneId.of("America/New_York").getRules().getValidOffsets(d).size());
}
}
```

- A. `1`
- B. `DateTimeException`
- C. `2`
- D. `0`

---

## OCP25-J08-046

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=NumberFormat.getNumberInstance(Locale.GERMANY);var p=new ParsePosition(0);var n=f.parse("1.234,5x",p);System.out.print(n.doubleValue()+":"+p.getIndex()+":"+p.getErrorIndex());
}
}
```

- A. `1.234:5:-1`
- B. `1234.5:8:-1`
- C. `1234.5:7:-1`
- D. `1234.5:7:7`

---

## OCP25-J08-047

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=DateTimeFormatter.ofPattern("dd-MM-uuuu");System.out.print(LocalDate.parse("03-02-2024",f));
}
}
```

- A. `2024-02-03`
- B. `2024-03-02`
- C. `03-02-2024`
- D. `DateTimeParseException`

---

## OCP25-J08-048

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=DateTimeFormatter.ofPattern("uuuu-MM-dd");System.out.print(LocalDate.parse("2023-02-29",f));
}
}
```

- A. `2023-02-28`
- B. `2023-03-01`
- C. `DateTimeParseException`
- D. `2023-02-29`

---

## OCP25-J08-049

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=DateTimeFormatter.ofPattern("uuuu-MM-dd").withResolverStyle(ResolverStyle.STRICT);LocalDate.parse("2023-02-29",f);
}
}
```

- A. `Compilation fails`
- B. `DateTimeParseException`
- C. `2023-02-28`
- D. `No output`

---

## OCP25-J08-050

Which two statements are correct about the code? (Choose two.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=DateTimeFormatter.ofPattern("yyyy-MM-dd").withResolverStyle(ResolverStyle.STRICT);LocalDate.parse("2024-02-29",f);
}
}
```

- A. `The parsed result is 2024-02-29.`
- B. `DateTimeParseException is thrown.`
- C. `yyyy represents year-of-era.`
- D. `STRICT always supplies an era automatically.`
- E. `uuuu is identical to yyyy in every resolver style.`

---

## OCP25-J08-051

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalTime.of(14,5).format(DateTimeFormatter.ofPattern("hh:mm a",Locale.US)));
}
}
```

- A. `14:05 PM`
- B. `02:05 AM`
- C. `DateTimeException`
- D. `02:05 PM`

---

## OCP25-J08-052

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalTime.of(14,5).format(DateTimeFormatter.ofPattern("HH:mm")));
}
}
```

- A. `02:05`
- B. `14:5`
- C. `DateTimeException`
- D. `14:05`

---

## OCP25-J08-053

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(LocalDate.of(2024,3,4).format(DateTimeFormatter.ofPattern("MMMM",Locale.US)));
}
}
```

- A. `March`
- B. `Mar`
- C. `04`
- D. `DateTimeException`

---

## OCP25-J08-054

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
LocalDate.of(2024,1,1).format(DateTimeFormatter.ofPattern("HH:mm"));
}
}
```

- A. `Compilation fails`
- B. `UnsupportedTemporalTypeException`
- C. `00:00`
- D. `No output`

---

## OCP25-J08-055

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=NumberFormat.getNumberInstance(Locale.US);System.out.print(f.format(1234.5));
}
}
```

- A. `1234,5`
- B. `1234.50`
- C. `1,234.5`
- D. `1.234,5`

---

## OCP25-J08-056

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=NumberFormat.getNumberInstance(Locale.GERMANY);System.out.print(f.format(1234.5));
}
}
```

- A. `1234.5`
- B. `1.234.50`
- C. `1.234,5`
- D. `1,234.5`

---

## OCP25-J08-057

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=new MessageFormat("'{0}' {1} ''{0}'' {1}",Locale.US);System.out.print(f.format(new Object[]{"A","B"}));
}
}
```

- A. `A B 'A' B`
- B. `{0} B ''A'' B`
- C. `{0} A 'B' A`
- D. `{0} B 'A' B`

---

## OCP25-J08-058

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(NumberFormat.getCurrencyInstance(Locale.US).format(12.5));
}
}
```

- A. `$12.50`
- B. `$12.5`
- C. `12,50 $`
- D. `12.5`

---

## OCP25-J08-059

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=new DecimalFormat("000.00",DecimalFormatSymbols.getInstance(Locale.US));System.out.print(f.format(7.5));
}
}
```

- A. `7.5`
- B. `007.50`
- C. `7.50`
- D. `007.5`

---

## OCP25-J08-060

Which two statements are correct about the code? (Choose two.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var f=NumberFormat.getNumberInstance(Locale.US);System.out.print(f.parse("12abc").intValue());
}
}
```

- A. `The output is 12.`
- B. `parse(String) must consume all characters.`
- C. `A valid numeric prefix can be parsed.`
- D. `Trailing letters always force ParseException.`
- E. `The code fails compilation because parse is checked.`

---

## OCP25-J08-061

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var l=Locale.forLanguageTag("en-US");System.out.print(l.getLanguage()+":"+l.getCountry());
}
}
```

- A. `en-US:`
- B. `US:en`
- C. `en:US`
- D. `EN:us`

---

## OCP25-J08-062

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Locale.forLanguageTag("zh-Hant-TW").getScript());
}
}
```

- A. `zh`
- B. `TW`
- C. `HANT`
- D. `Hant`

---

## OCP25-J08-063

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(new Locale.Builder().setLanguage("EN").setRegion("us").build().toLanguageTag());
}
}
```

- A. `en-US`
- B. `EN-us`
- C. `en_US`
- D. `IllformedLocaleException`

---

## OCP25-J08-064

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
new Locale.Builder().setLanguage("123");
}
}
```

- A. `IllformedLocaleException`
- B. `No output`
- C. `IllegalStateException`
- D. `Compilation fails`

---

## OCP25-J08-065

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
System.out.print(Locale.ROOT.getLanguage().isEmpty());
}
}
```

- A. `Compilation fails`
- B. `true`
- C. `false`
- D. `NullPointerException`

---

## OCP25-J08-066

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
var l=Locale.forLanguageTag("en-US");System.out.print(l.getDisplayLanguage(Locale.US));
}
}
```

- A. `US`
- B. `United States`
- C. `English`
- D. `en`

---

## OCP25-J08-067

What is the result of compiling and running on standard JDK 25? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.text.*;
import java.util.*;
class Test {
static class Child extends ListResourceBundle{Child(ResourceBundle p){setParent(p);}protected Object[][] getContents(){return new Object[][]{{"name","child"}};}}
public static void main(String[] args) throws Exception {
ResourceBundle p=new ListResourceBundle(){protected Object[][] getContents(){return new Object[][]{{"base","P"}};}};ResourceBundle c=new Child(p);System.out.print(c.getString("name")+":"+c.getString("base")+":"+c.containsKey("base")+":"+p.containsKey("name"));
}
}
```

- A. `child:P:true:false`
- B. `child:P:false:false`
- C. `child:P:true:true`
- D. `MissingResourceException`

---

## OCP25-J08-068

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
ResourceBundle b=new ListResourceBundle(){protected Object[][] getContents(){return new Object[][]{{"key","value"}};}};b.getString("missing");
}
}
```

- A. `null`
- B. `No output`
- C. `Compilation fails`
- D. `MissingResourceException`

---

## OCP25-J08-069

What is the result of compiling and executing the following complete class? (Select one.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
public static void main(String[] args) throws Exception {
ResourceBundle b=new ListResourceBundle(){protected Object[][] getContents(){return new Object[][]{{"n",7}};}};b.getString("n");
}
}
```

- A. `ClassCastException`
- B. `7`
- C. `null`
- D. `Compilation fails`

---

## OCP25-J08-070

Which two statements are correct about the code? (Choose two.)

```java
import java.time.*;
import java.time.format.*;
import java.time.temporal.*;
import java.text.*;
import java.util.*;
class Test {
static class B extends ListResourceBundle{B(ResourceBundle p){setParent(p);}protected Object[][] getContents(){return new Object[][]{{"child","C"}};}}
public static void main(String[] args) throws Exception {
ResourceBundle p=new ListResourceBundle(){protected Object[][] getContents(){return new Object[][]{{"base","P"}};}};var b=new B(p);System.out.print(b.getString("child")+b.getString("base"));
}
}
```

- A. `The parent bundle is ignored.`
- B. `The output is CP.`
- C. `A missing local key always throws immediately.`
- D. `The parent can supply a key absent from the child.`
- E. `The child inherits only the parent's locale, not its values.`
