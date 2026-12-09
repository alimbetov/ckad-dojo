# J07 — Bilingual answer key

Authored; verification pending.

## OCP25-J07-001

**Correct answer: B — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
IOException is checked and main neither catches nor declares it.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
IOException проверяемое; main не перехватывает и не объявляет его.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-002

**Correct answer: C — IllegalArgumentException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
RuntimeException subtypes need no throws declaration.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Подтипы RuntimeException не требуют throws.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J07-003

**Correct answer: D — AssertionError**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Error is unchecked, distinct from Exception.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Error непроверяемое и не является Exception.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then AssertionError.

---

## OCP25-J07-004

**Correct answer: D — true**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
IOException derives from Exception.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
IOException наследуется от Exception.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J07-005

**Correct answer: A — true**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
ArithmeticException is unchecked because it extends RuntimeException.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
ArithmeticException непроверяемое, поскольку наследует RuntimeException.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J07-006

**Correct answer: B — false**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Error and Exception are different branches under Throwable.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Error и Exception — разные ветви Throwable.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J07-007

**Correct answer: C — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
The thrown expression has checked static type Exception; no handler is present.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Выбрасываемое выражение имеет проверяемый статический тип Exception; обработчика нет.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-008

**Correct answer: C — IllegalStateException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
The actual exception class is IllegalStateException even through a RuntimeException reference.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Фактический класс исключения IllegalStateException даже через ссылку RuntimeException.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J07-009

**Correct answer: D — NullPointerException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Throwing null produces a NullPointerException instead of throwing a null object.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
throw null приводит к NullPointerException, а не к выбросу null-объекта.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J07-010

**Correct answer: A — ArithmeticException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Integer division by zero throws ArithmeticException.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Целочисленное деление на ноль вызывает ArithmeticException.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then ArithmeticException.

---

## OCP25-J07-011

**Correct answer: B — Infinity**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Floating point division by zero produces infinity here, not ArithmeticException.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Вещественное деление на ноль здесь даёт бесконечность, не ArithmeticException.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "Infinity"; normal completion.

---

## OCP25-J07-012

**Correct answer: B — NullPointerException**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Dereferencing null throws before print executes.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Разыменование null вызывает исключение до print.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J07-013

**Correct answer: C — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Checked exception analysis uses the declared throws clause, even if the method body is empty.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Анализ checked exceptions использует объявленный throws, даже если тело пустое.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-014

**Correct answer: D — D**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
Declaring an unchecked exception does not require the caller to handle it; the method returns normally.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Объявление unchecked exception не требует обработки вызывающим кодом; метод завершается нормально.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J07-015

**Correct answer: A — Compilation fails**

**Topic:** Hierarchy, checked and unchecked · **Difficulty:** L3 · **Reference:** JLS 11.1,11.2

### Explanation (English)
A throws type must be a subtype of Throwable; String is not.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Тип throws должен наследовать Throwable; String не наследует.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-016

**Correct answer: A — R**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
The superclass catch matches the thrown subtype.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Catch надтипа сопоставляется с выброшенным подтипом.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "R"; normal completion.

---

## OCP25-J07-017

**Correct answer: A, D — The first catch covers RuntimeException.; The source fails compilation.**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Exception covers RuntimeException; the later handler is unreachable. No runtime outcome is possible. Subtype catches must precede supertype catches.

### Пояснение (Русский)
Exception покрывает RuntimeException; следующий обработчик недостижим. Runtime-результата нет. Catch подтипа должен предшествовать catch надтипа.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-018

**Correct answer: C — I**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
The first matching catch handles the exception; later catches do not run.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Первый подходящий catch обрабатывает исключение; следующие не выполняются.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-019

**Correct answer: D — Compilation fails**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
The try cannot throw a checked IOException; this specific checked catch is rejected.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Try не может выбросить проверяемое IOException; такой catch запрещён.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-020

**Correct answer: D — T**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Unchecked catches may be present even if no unchecked exception occurs.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Unchecked catch допустим даже без фактического исключения.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-021

**Correct answer: A — T**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
A catch for Exception is permitted even when no checked exception is thrown.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Catch Exception допустим даже без checked exception.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-022

**Correct answer: B — M**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Unrelated alternatives can share one multi-catch handler.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Несвязанные альтернативы могут использовать общий multi-catch.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "M"; normal completion.

---

## OCP25-J07-023

**Correct answer: A, C — IOException is a subtype of Exception.; The source fails compilation.**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Multi-catch alternatives cannot be related by subtyping. IOException is covered by Exception; unrelated checked and unchecked alternatives can coexist. This is a compile-time error.

### Пояснение (Русский)
Альтернативы multi-catch не могут быть подтипами друг друга. IOException покрыто Exception; несвязанные checked и unchecked альтернативы допустимы. Это ошибка компиляции.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-024

**Correct answer: C — Compilation fails**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
A multi-catch parameter is implicitly final.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Параметр multi-catch неявно final.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-025

**Correct answer: D — B**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
A single-catch parameter is not implicitly final and can be reassigned.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Параметр одиночного catch не неявно final; его можно переназначить.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "B"; normal completion.

---

## OCP25-J07-026

**Correct answer: A — TF**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Finally executes after normal completion of try.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Finally выполняется после нормального завершения try.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TF"; normal completion.

---

## OCP25-J07-027

**Correct answer: B — F followed by IllegalStateException**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Finally prints F, then the original abrupt completion propagates.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Finally печатает F, затем распространяется исходное исключение.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "F" then IllegalStateException.

---

## OCP25-J07-028

**Correct answer: B — CF**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Catch handles the exception before finally executes.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Catch обрабатывает исключение до finally.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "CF"; normal completion.

---

## OCP25-J07-029

**Correct answer: C, D — The method returns 2.; Abrupt completion of finally replaces the earlier return.**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
The try evaluates return 1; finally completes abruptly with return 2, replacing it. A return in finally is legal but bad practice.

### Пояснение (Русский)
Try вычисляет return 1; finally аварийно завершается return 2, заменяя его. Return в finally допустим, но является плохой практикой.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J07-030

**Correct answer: D — 1**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
The return expression is evaluated before finally; changing a primitive local later cannot change that value.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Выражение return вычисляется до finally; изменение примитивной локальной не меняет результат.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J07-031

**Correct answer: A — AB**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Return saves the reference; finally mutates the same object before it is observed.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Return сохраняет ссылку; finally меняет тот же объект до наблюдения.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J07-032

**Correct answer: A — IllegalArgumentException**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Abrupt finally replaces the try exception; ordinary finally does not automatically suppress it.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Аварийный finally заменяет исключение try; обычный finally не добавляет его автоматически в suppressed.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J07-033

**Correct answer: B — 3**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Finally return discards the pending exception; dangerous but legal.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Return в finally отбрасывает ожидающее исключение; опасно, но допустимо.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J07-034

**Correct answer: C — 01**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
Finally runs before each continue transfers control to the loop update.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Finally выполняется перед каждым continue к update цикла.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "01"; normal completion.

---

## OCP25-J07-035

**Correct answer: D — Compilation fails**

**Topic:** Try, catch, finally, multi-catch · **Difficulty:** L4 · **Reference:** JLS 14.20,11.2.3

### Explanation (English)
A variable declared inside try is not in scope in its catch block.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Переменная внутри try вне области видимости catch.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-036

**Correct answer: D — TA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The body executes before automatic closing of the resource.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Тело выполняется до автоматического закрытия ресурса.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TA"; normal completion.

---

## OCP25-J07-037

**Correct answer: A — TBA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Resources close in reverse declaration order.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Ресурсы закрываются в обратном порядке объявления.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TBA"; normal completion.

---

## OCP25-J07-038

**Correct answer: B — TAA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The body succeeds; close prints A and its exception becomes the primary caught exception.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Тело успешно; close печатает A, его исключение становится основным.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TAA"; normal completion.

---

## OCP25-J07-039

**Correct answer: B, D, E — The output is AT:A.; T is the primary exception.; A is suppressed on the primary exception.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The body throws T. Closing prints A and throws a separate exception A. T remains primary, A is attached as suppressed, not as cause.

### Пояснение (Русский)
Тело выбрасывает T. Close печатает A и выбрасывает отдельное A. T остаётся основным, A прикрепляется как suppressed, не cause.

**Verification expectation:** "AT:A"; normal completion.

---

## OCP25-J07-040

**Correct answer: B, C, E — The resources close B then A.; The primary exception is T.; The suppressed list is ordered B then A.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Resources initialize left to right and close right to left. The body failure T is primary. B then A are suppressed in that order, so the output is BAT:BA.

### Пояснение (Русский)
Ресурсы создаются слева направо и закрываются справа налево. Сбой тела T основной. B, затем A добавляются в suppressed именно в этом порядке; вывод BAT:BA.

**Verification expectation:** "BAT:BA"; normal completion.

---

## OCP25-J07-041

**Correct answer: D — BAB:A**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
With no body failure, B is primary and A is suppressed.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Без сбоя тела B основное, A подавленное.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "BAB:A"; normal completion.

---

## OCP25-J07-042

**Correct answer: A — BAB:0**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
B fails first; A closes normally, adding no suppressed exception.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
B падает первым; A закрывается нормально, suppressed нет.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "BAB:0"; normal completion.

---

## OCP25-J07-043

**Correct answer: B — T**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A null resource is skipped on closing; the body still executes.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Null-ресурс пропускается при закрытии; тело выполняется.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-044

**Correct answer: B — TA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
An already declared effectively final resource may be used directly.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Ранее объявленный effectively final ресурс можно использовать напрямую.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "TA"; normal completion.

---

## OCP25-J07-045

**Correct answer: C — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A reused resource variable must be final or effectively final; reassignment breaks the rule.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Повторно используемая переменная ресурса должна быть final/effectively final; переприсваивание нарушает правило.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-046

**Correct answer: D — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A resource declared in the resource specification is implicitly final.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Ресурс, объявленный в спецификации ресурсов, неявно final.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-047

**Correct answer: A — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The declared resource is scoped to the resource specification and try block, not afterward.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Объявленный ресурс видим в спецификации и try, не после него.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-048

**Correct answer: A — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The resource declaration is not visible in catch.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Объявленный ресурс не видим в catch.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-049

**Correct answer: B — AF**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Implicit close runs before the explicit finally.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Неявный close выполняется до явного finally.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AF"; normal completion.

---

## OCP25-J07-050

**Correct answer: C — ACF**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Close occurs first, then catch handles it, then finally runs.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Сначала close, затем catch, затем finally.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "ACF"; normal completion.

---

## OCP25-J07-051

**Correct answer: D — AX**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
If later initialization fails, previously initialized resources still close; the failed resource does not.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Если поздняя инициализация падает, ранее созданные ресурсы закрываются; несозданный ресурс нет.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AX"; normal completion.

---

## OCP25-J07-052

**Correct answer: B, D, E — A's close failure is suppressed.; The primary failure is X.; Previously initialized A is closed.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The second initializer throws X, so B never becomes an established resource and the body is skipped. A closes and its failure is suppressed on X; output AX:A.

### Пояснение (Русский)
Второй инициализатор выбрасывает X, B не создан, тело пропущено. A закрывается, его сбой подавлен на X; вывод AX:A.

**Verification expectation:** "AX:A"; normal completion.

---

## OCP25-J07-053

**Correct answer: A — X**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
First initialization fails, so B is never initialized and no close occurs.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Первая инициализация падает, B не создаётся, close отсутствует.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "X"; normal completion.

---

## OCP25-J07-054

**Correct answer: B — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The statically declared close method throws checked IOException; it must be caught or declared.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Статически объявленный close выбрасывает checked IOException; требуется catch или throws.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-055

**Correct answer: C — I**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
A checked close exception is caught by the surrounding handler.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Проверяемое исключение close перехватывается окружающим catch.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-056

**Correct answer: B, E — The declared AutoCloseable.close may throw Exception.; The source fails compilation.**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
AutoCloseable.close declares Exception. The method neither catches nor declares it, even though S.close has no throws. Checked exception analysis uses the declared resource type.

### Пояснение (Русский)
AutoCloseable.close объявляет Exception. Метод не ловит и не объявляет его, хотя S.close без throws. Анализ checked exception использует объявленный тип ресурса.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-057

**Correct answer: D — Compilation fails**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
The resource type must implement AutoCloseable; String does not.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Тип ресурса должен реализовывать AutoCloseable; String не реализует.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-058

**Correct answer: A — AA**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Both resource entries designate the same object and each is closed; AutoCloseable does not require idempotent close.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Обе записи ресурса обозначают один объект; обе закрываются. AutoCloseable не требует идемпотентности.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AA"; normal completion.

---

## OCP25-J07-059

**Correct answer: B — A0**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Null B is skipped; A is the only failure, with no suppressed exceptions.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Null B пропускается; A единственный сбой без suppressed.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "A0"; normal completion.

---

## OCP25-J07-060

**Correct answer: B — A1**

**Topic:** Try-with-resources, suppressed exceptions · **Difficulty:** L4 · **Reference:** JLS 14.20.3; AutoCloseable, Throwable API

### Explanation (English)
Resource closing precedes transfer of the saved return value.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Закрытие ресурса предшествует передаче сохранённого результата return.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "A1"; normal completion.

---

## OCP25-J07-061

**Correct answer: C — A2**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Close failure interrupts the pending return; catch returns 2 instead.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Сбой close прерывает ожидающий return; catch возвращает 2.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "A2"; normal completion.

---

## OCP25-J07-062

**Correct answer: D — true**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Suppressed exceptions and cause are independent; adding suppressed does not set cause.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Suppressed и cause независимы; добавление suppressed не устанавливает cause.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J07-063

**Correct answer: A — IllegalArgumentException**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Self-suppression is prohibited by Throwable.addSuppressed.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Самоподавление запрещено Throwable.addSuppressed.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J07-064

**Correct answer: A — NullPointerException**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
A suppressed exception must be non-null.
The exception interrupts normal completion; distinguish the actual thrown type from the declared type.

### Пояснение (Русский)
Подавленное исключение должно быть ненулевым.
Исключение прерывает нормальное завершение; различайте фактический и объявленный тип.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J07-065

**Correct answer: B — 0:I**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
A cause is not an automatically suppressed exception.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Cause не является автоматически suppressed-исключением.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "0:I"; normal completion.

---

## OCP25-J07-066

**Correct answer: C — 0**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Suppression disabled in the Throwable constructor makes valid addSuppressed calls no-ops.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Отключённое suppression в конструкторе Throwable превращает допустимые addSuppressed в no-op.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J07-067

**Correct answer: B, E — Precise rethrow permits the IOException declaration here.; The source compiles.**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
The catch parameter is effectively final and try can throw IOException. Precise rethrow narrows checked exception analysis to this type; explicit final is unnecessary.

### Пояснение (Русский)
Параметр catch effectively final, try может выбросить IOException. Precise rethrow сужает анализ checked exceptions до этого типа; явный final не нужен.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J07-068

**Correct answer: D — Compilation fails**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Reassigning the catch parameter prevents precise rethrow; thrown static type Exception exceeds declared IOException.
Runtime alternatives cannot occur because the source is rejected.

### Пояснение (Русский)
Переприсваивание catch-параметра исключает precise rethrow; статический Exception шире объявленного IOException.
Варианты выполнения невозможны: исходник отклонён.

**Verification expectation:** Compilation failure.

---

## OCP25-J07-069

**Correct answer: A — T**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
Error is not an Exception; Throwable catches both branches.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
Error не Exception; Throwable перехватывает обе ветви.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "T"; normal completion.

---

## OCP25-J07-070

**Correct answer: B — AF:0**

**Topic:** Combined traps · **Difficulty:** L5 · **Reference:** JLS 11.2,14.20.3; Throwable API

### Explanation (English)
TWR first suppresses A on T, then explicit finally replaces T with F. F has no suppressed exceptions.
Trace the selected handler, normal/abrupt completion and any close/finally actions before selecting an output.

### Пояснение (Русский)
TWR сначала подавляет A на T, затем явный finally заменяет T на F. У F нет suppressed.
Проследите выбранный обработчик, нормальное/аварийное завершение и действия close/finally до выбора вывода.

**Verification expectation:** "AF:0"; normal completion.
