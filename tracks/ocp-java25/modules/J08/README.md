# J08 — Date/time, formatting and localization

70 original Java 25 questions. Inputs, locale and time zones are explicit; region-based DST examples use historical 2024 New York rules. No dependence on the current date.

## Local date/time
EN: LocalDate, LocalTime and LocalDateTime are immutable. Date factory validates exact dates; month/year arithmetic adjusts an invalid resulting day. LocalTime wraps without a date. LocalDateTime carries overflow into the date. LocalDate has no hour operations.
RU: LocalDate, LocalTime, LocalDateTime неизменяемы. Фабрика проверяет дату; арифметика месяцев/лет корректирует недопустимый день. LocalTime циклический без даты; LocalDateTime переносит переполнение на дату. LocalDate не имеет часовых операций.

## Duration and Period
EN: Duration is elapsed seconds/nanos; days are fixed 86400 seconds. Period is calendar years/months/days, not automatically normalized. A days-only Period can work with Instant, but months cannot. LocalDate does not support nonzero seconds; LocalTime does not support calendar days. Compare units and supported fields before predicting results.
RU: Duration — прошедшие секунды/наносекунды; день 86400 секунд. Period — календарные годы/месяцы/дни, без автоматической нормализации. Period только с днями может работать с Instant, месяцы — нет. LocalDate не поддерживает ненулевые секунды; LocalTime не поддерживает календарные дни. Проверяйте единицы и поддерживаемые поля.

## Time zones and DST
EN: A gap has no valid offset, an overlap two. Ordinary ZonedDateTime creation moves forward through a gap and selects the earlier offset in an overlap unless a preferred valid offset is used. Date-based additions use the local timeline; time-based additions use the instant timeline. SameInstant preserves the point in time; SameLocal preserves the local representation where possible.
RU: В пропуске нет допустимых offset, в перекрытии два. Обычное создание ZonedDateTime сдвигается вперёд через пропуск и выбирает ранний offset в перекрытии без предпочтительного допустимого offset. Календарная арифметика использует локальную шкалу, временная — instant. SameInstant сохраняет точку времени, SameLocal — локальное представление, когда возможно.

## Formatting
EN: uuuu is proleptic year, yyyy year-of-era. ofPattern defaults to SMART resolver; STRICT rejects invalid dates and may need an era with yyyy. HH vs hh, MM vs mm are distinct. NumberFormat uses locale and may parse a prefix without consuming all input. Specify locale explicitly.
RU: uuuu — пролептический год, yyyy — год эры. ofPattern по умолчанию SMART; STRICT отклоняет недопустимые даты и может требовать эру при yyyy. HH и hh, MM и mm различаются. NumberFormat использует локаль и может разобрать только префикс. Задавайте локаль явно.

## Locale and bundles
EN: Language/region/script are separate; ROOT is neutral. Locale.Builder validates subtags. ResourceBundle searches local entries then parent; missing keys throw MissingResourceException. getString requires a String value. Full bundle-file candidate search and module-path scenarios remain a later review item.
RU: Язык/регион/письменность разделены; ROOT нейтрален. Locale.Builder проверяет под-теги. ResourceBundle ищет локальную запись, затем родителя; отсутствие ключа вызывает MissingResourceException. getString требует String. Полная проверка поиска bundle-файлов и module-path остаётся задачей ревью.

Study: [questions](questions.en.md) then [answers EN/RU](answers.en-ru.md).
References: [java.time](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/package-summary.html), [DateTimeFormatter](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/format/DateTimeFormatter.html), [NumberFormat](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/text/NumberFormat.html), [ResourceBundle](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/ResourceBundle.html).
Status: AUTHORED; CI and independent review pending.

Expanded bank: 62 single-answer and 8 multiple-answer questions; 74 executable cases. Historical runtime evidence is distinct from current revision. Independent review pending.
