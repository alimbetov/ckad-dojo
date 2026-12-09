# Первые 24 задачи по Java SE 25

Маршрут охватывает 12 модулей учебного банка. Начать можно с любой темы. Для Java-бэкенда попробуй сначала J05, J06 и J07.

1. Открой задание в колонке «Вопрос». До просмотра вариантов запиши прогноз: скомпилируется ли код, что появится на экране и в какой строке это определяется. Для ошибки компиляции укажи проблемное выражение.
2. Выбери ответ. Затем внеси указанное изменение в исходный пример и отдельно запиши второй прогноз. В J12 рассматривай оба режима без preview.
3. Открой разбор. Если ответ угадан, но причину объяснить трудно, отметь правило для повторения. На следующий день реши задачу ещё раз с закрытыми ответами и придумай своё изменение одной строки.

| Тема | Вопрос | Изменение для самостоятельной проверки | Разбор RU/EN |
|---|---|---|---|
| J01 · Деление и тип результата | [001](modules/J01/questions.en.md#ocp25-j01-001) | `7 / 2` → `(double) (7 / 2)` | [Проверить](modules/J01/answers.en-ru.md#ocp25-j01-001) |
| J01 · Деление и тип результата | [003](modules/J01/questions.en.md#ocp25-j01-003) | `byte b = 100;` → `final byte b = 100;` | [Проверить](modules/J01/answers.en-ru.md#ocp25-j01-003) |
| J02 · Два вида ветвей switch | [001](modules/J02/questions.en.md#ocp25-j02-001) | `case 2:x+=2;` → `case 2:x+=2;break;` | [Проверить](modules/J02/answers.en-ru.md#ocp25-j02-001) |
| J02 · Два вида ветвей switch | [002](modules/J02/questions.en.md#ocp25-j02-002) | `switch(2)` → `switch(7)` | [Проверить](modules/J02/answers.en-ru.md#ocp25-j02-002) |
| J03 · Что выполняется до super() | [071](modules/J03/questions.en.md#ocp25-j03-071) | `super(k);` → `super(n);` | [Проверить](modules/J03/answers.en-ru.md#ocp25-j03-071) |
| J03 · Что выполняется до super() | [072](modules/J03/questions.en.md#ocp25-j03-072) | `new B(-1)` → `new B(0)` | [Проверить](modules/J03/answers.en-ru.md#ocp25-j03-072) |
| J04 · Выбор поля и вызов метода | [001](modules/J04/questions.en.md#ocp25-j04-001) | `A a=new B()` → `B a=new B()` | [Проверить](modules/J04/answers.en-ru.md#ocp25-j04-001) |
| J04 · Выбор поля и вызов метода | [002](modules/J04/questions.en.md#ocp25-j04-002) | `a.f()` → `((A)a).f()` | [Проверить](modules/J04/answers.en-ru.md#ocp25-j04-002) |
| J05 · Что можно положить в список и прочитать из него | [045](modules/J05/questions.en.md#ocp25-j05-045) | `a.add(2.5);` → `a.add(2);System.out.print(a.size());` | [Проверить](modules/J05/answers.en-ru.md#ocp25-j05-045) |
| J05 · Что можно положить в список и прочитать из него | [046](modules/J05/questions.en.md#ocp25-j05-046) | `Integer n=a.get(0);` → `Object n=a.get(0);System.out.print(n);` | [Проверить](modules/J05/answers.en-ru.md#ocp25-j05-046) |
| J06 · Свёртка пустого потока | [065](modules/J06/questions.en.md#ocp25-j06-065) | `Stream.<Integer>empty()` → `Stream.of(0)` | [Проверить](modules/J06/answers.en-ru.md#ocp25-j06-065) |
| J06 · Свёртка пустого потока | [066](modules/J06/questions.en.md#ocp25-j06-066) | `Stream.of(1,2,3)` → `Stream.<Integer>empty()` | [Проверить](modules/J06/answers.en-ru.md#ocp25-j06-066) |
| J07 · Кто обрабатывает исключение при закрытии | [055](modules/J07/questions.en.md#ocp25-j07-055) | `try(S s=new S()){}` → `try(S s=new S()){System.out.print("T");}` | [Проверить](modules/J07/answers.en-ru.md#ocp25-j07-055) |
| J07 · Кто обрабатывает исключение при закрытии | [056](modules/J07/questions.en.md#ocp25-j07-056) | `AutoCloseable s=new S()` → `var s=new S()` | [Проверить](modules/J07/answers.en-ru.md#ocp25-j07-056) |
| J08 · Как меняется дата на границе месяца | [002](modules/J08/questions.en.md#ocp25-j08-002) | `LocalDate.of(2023,1,31)` → `LocalDate.of(2024,1,31)` | [Проверить](modules/J08/answers.en-ru.md#ocp25-j08-002) |
| J08 · Как меняется дата на границе месяца | [003](modules/J08/questions.en.md#ocp25-j08-003) | `.plusMonths(1).plusMonths(1)` → `.plusMonths(2)` | [Проверить](modules/J08/answers.en-ru.md#ocp25-j08-003) |
| J09 · Создание и завершение потока | [001](modules/J09/questions.en.md#ocp25-j09-001) | `Thread t=new Thread(()->{})` → `Thread t=Thread.ofVirtual().unstarted(()->{})` | [Проверить](modules/J09/answers.en-ru.md#ocp25-j09-001) |
| J09 · Создание и завершение потока | [002](modules/J09/questions.en.md#ocp25-j09-002) | `t.join();System.out.print(t.getState());` → `t.join();System.out.print(t.isAlive());` | [Проверить](modules/J09/answers.en-ru.md#ocp25-j09-002) |
| J10 · Что возвращает read() | [001](modules/J10/questions.en.md#ocp25-j10-001) | `new byte[]{-1,0,127}` → `new byte[]{-128,0,127}` | [Проверить](modules/J10/answers.en-ru.md#ocp25-j10-001) |
| J10 · Что возвращает read() | [002](modules/J10/questions.en.md#ocp25-j10-002) | `new byte[5]` → `new byte[1]` | [Проверить](modules/J10/answers.en-ru.md#ocp25-j10-002) |
| J11 · Доступ между модулями | [001](modules/J11/questions.en.md#ocp25-j11-001) | `exports p;` → `exports p to app;` | [Проверить](modules/J11/answers.en-ru.md#ocp25-j11-001) |
| J11 · Доступ между модулями | [002](modules/J11/questions.en.md#ocp25-j11-002) | `module lib {}` → `module lib { exports p; }` | [Проверить](modules/J11/answers.en-ru.md#ocp25-j11-002) |
| J12 · Безымянные переменные в Java 21 и 25 | [001](modules/J12/questions.en.md#ocp25-j12-001) | `System.out.print("D");` → `System.out.print(_);` | [Проверить](modules/J12/answers.en-ru.md#ocp25-j12-001) |
| J12 · Безымянные переменные в Java 21 и 25 | [002](modules/J12/questions.en.md#ocp25-j12-002) | `catch(RuntimeException _)` → `catch(RuntimeException ex)` | [Проверить](modules/J12/answers.en-ru.md#ocp25-j12-002) |

Разбор объясняет исходное задание и изменённый пример. Если на обоих шагах причина понятна, открой другие вопросы этого модуля. Повторные попытки с уже знакомым кодом учитывай как учебную практику.
