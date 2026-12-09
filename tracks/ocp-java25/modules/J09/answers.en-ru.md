# J09 — Bilingual answer key

Authored; verification pending.

## OCP25-J09-001

**Correct answer: B — NEW**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
A constructed but unstarted thread is NEW.

### Пояснение (Русский)
Созданный, но не запущенный поток находится в NEW.

**Verification expectation:** "NEW"; normal completion.

---

## OCP25-J09-002

**Correct answer: C — TERMINATED**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
join without timeout returns after termination here; the thread cannot return to NEW.

### Пояснение (Русский)
join без таймаута здесь возвращается после завершения; поток не возвращается в NEW.

**Verification expectation:** "TERMINATED"; normal completion.

---

## OCP25-J09-003

**Correct answer: D — IllegalThreadStateException**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
A Thread instance can be started only once, even after termination.

### Пояснение (Русский)
Экземпляр Thread можно запустить лишь один раз, даже после завершения.

**Verification expectation:** "" then IllegalThreadStateException.

---

## OCP25-J09-004

**Correct answer: B, D — The output is false.; Calling run directly here executes on the caller thread.**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L4 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Direct run of this platform Thread invokes the task in main. The name worker belongs to the unstarted thread object, not the executing caller. start is needed to launch a new thread.

### Пояснение (Русский)
Прямой run этого platform Thread выполняет задачу в main. Имя worker принадлежит незапущенному объекту потока, не вызывающему. Для запуска отдельного потока нужен start.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-005

**Correct answer: A — worker**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
start schedules execution in the newly started thread; join waits for it.

### Пояснение (Русский)
start запускает выполнение в новом потоке; join ожидает его.

**Verification expectation:** "worker"; normal completion.

---

## OCP25-J09-006

**Correct answer: B — RR**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Runnable is a task, not a Thread lifecycle object; calling its method twice is legal.

### Пояснение (Русский)
Runnable — задача, не объект жизненного цикла Thread; метод можно вызвать дважды.

**Verification expectation:** "RR"; normal completion.

---

## OCP25-J09-007

**Correct answer: C — Compilation fails**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Runnable.run returns void; a lambda returning a value is incompatible.

### Пояснение (Русский)
Runnable.run возвращает void; lambda с возвращаемым значением несовместима.

**Verification expectation:** Compilation failure.

---

## OCP25-J09-008

**Correct answer: C — 7**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Callable.call returns its generic result and can be invoked directly.

### Пояснение (Русский)
Callable.call возвращает generic-результат и может вызываться напрямую.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J09-009

**Correct answer: D — Compilation fails**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Runnable.run does not declare checked exceptions; the lambda cannot throw IOException without handling it.

### Пояснение (Русский)
Runnable.run не объявляет checked exceptions; lambda не может выбросить IOException без обработки.

**Verification expectation:** Compilation failure.

---

## OCP25-J09-010

**Correct answer: A — IOException**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Callable.call declares Exception; direct call propagates IOException rather than wrapping it.

### Пояснение (Русский)
Callable.call объявляет Exception; прямой вызов распространяет IOException без обёртки.

**Verification expectation:** "" then IOException.

---

## OCP25-J09-011

**Correct answer: B — true**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Daemon status of a platform thread can be set before start.

### Пояснение (Русский)
Daemon-статус платформенного потока можно задать до start.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-012

**Correct answer: B — false**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
A terminated thread is not alive.

### Пояснение (Русский)
Завершённый поток не является alive.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-013

**Correct answer: C — true:false**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
Static interrupted reads and clears the current thread's interrupt status.

### Пояснение (Русский)
Статический interrupted читает и очищает флаг прерывания текущего потока.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J09-014

**Correct answer: D — true:true**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
isInterrupted observes status without clearing it.

### Пояснение (Русский)
isInterrupted наблюдает флаг, не очищая его.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J09-015

**Correct answer: A — false**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Thread, Runnable, Callable; JLS 17

### Explanation (English)
sleep detects the interrupt and throws; throwing InterruptedException clears the status.

### Пояснение (Русский)
sleep обнаруживает прерывание и выбрасывает исключение; при этом флаг очищается.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-016

**Correct answer: A — 42**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
submit(Callable) stores the result; get waits for successful completion.

### Пояснение (Русский)
submit(Callable) сохраняет результат; get ожидает успешного завершения.

**Verification expectation:** "42"; normal completion.

---

## OCP25-J09-017

**Correct answer: B — null**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
submit(Runnable) returns a Future whose successful result is null.

### Пояснение (Русский)
submit(Runnable) возвращает Future, чей успешный результат null.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-018

**Correct answer: C — OK**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
The Runnable-plus-result overload supplies the specified result on success.

### Пояснение (Русский)
Перегрузка Runnable с результатом возвращает заданное значение при успехе.

**Verification expectation:** "OK"; normal completion.

---

## OCP25-J09-019

**Correct answer: B, D, E — The task may throw a checked IOException.; Future.get wraps the failure in ExecutionException.; The printed cause class is IOException.**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
Overload resolution selects Callable for this throw-only lambda; Callable may throw checked exceptions. Future.get exposes failure via ExecutionException and getCause returns the original IOException.

### Пояснение (Русский)
Для lambda, тело которой только выбрасывает исключение, выбор перегрузки определяет Callable, допускающий checked exceptions. Future.get сообщает сбой через ExecutionException, getCause возвращает исходное IOException.

**Verification expectation:** "IOException"; normal completion.

---

## OCP25-J09-020

**Correct answer: D — false**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
An unrun and uncancelled FutureTask is not done.

### Пояснение (Русский)
Незапущенный и неотменённый FutureTask не завершён.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-021

**Correct answer: A — 1**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
FutureTask is one-shot; a second run does not execute the completed computation again.

### Пояснение (Русский)
FutureTask одноразовый; второй run не повторяет завершённое вычисление.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-022

**Correct answer: B — true:true**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
Successful cancellation is a terminal state, so both predicates are true.

### Пояснение (Русский)
Успешная отмена — терминальное состояние, оба предиката true.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J09-023

**Correct answer: C — CancellationException**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
A cancelled Future throws CancellationException from get.

### Пояснение (Русский)
Отменённый Future выбрасывает CancellationException из get.

**Verification expectation:** "" then CancellationException.

---

## OCP25-J09-024

**Correct answer: B, E — TimeoutException is thrown.; The unstarted FutureTask has no completed result.**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
Timed get waits at most the requested time; no task has been run. Timeout does not imply cancellation, and get does not start a FutureTask.

### Пояснение (Русский)
Timed get ждёт не дольше заданного времени; задача не запущена. Timeout не означает отмену, get не запускает FutureTask.

**Verification expectation:** "" then TimeoutException.

---

## OCP25-J09-025

**Correct answer: D — 3**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
resultNow retrieves an already successful result without waiting (standard since Java 19).

### Пояснение (Русский)
resultNow получает уже успешный результат без ожидания (стандарт с Java 19).

**Verification expectation:** "3"; normal completion.

---

## OCP25-J09-026

**Correct answer: A — IllegalStateException**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
resultNow requires a successful completed task; it does not wait.

### Пояснение (Русский)
resultNow требует успешно завершённую задачу; не ожидает.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J09-027

**Correct answer: B — true**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
shutdown initiates orderly shutdown; isShutdown becomes true without requiring termination yet.

### Пояснение (Русский)
shutdown начинает штатное завершение; isShutdown становится true без обязательного termination.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-028

**Correct answer: B — RejectedExecutionException**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
The executor rejects newly submitted tasks after shutdown.

### Пояснение (Русский)
Executor отклоняет новые задачи после shutdown.

**Verification expectation:** "" then RejectedExecutionException.

---

## OCP25-J09-029

**Correct answer: B, D — The output is 1.; Normal close waits for submitted tasks to terminate.**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
ExecutorService is AutoCloseable; close waits for completion in normal uninterrupted use. Atomic increment completes before the read after close; output 1.

### Пояснение (Русский)
ExecutorService реализует AutoCloseable; close ждёт завершения при нормальном непрерванном выполнении. Атомарный инкремент завершается до чтения после close; вывод 1.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-030

**Correct answer: D — 2:1**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** ExecutorService, Executors, Future, FutureTask

### Explanation (English)
invokeAll returns futures in input iteration order, not completion order.

### Пояснение (Русский)
invokeAll возвращает Future в порядке входной коллекции, не завершения.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J09-031

**Correct answer: A — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
A synchronized block owns the selected object's monitor.

### Пояснение (Русский)
Synchronized-блок владеет монитором выбранного объекта.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-032

**Correct answer: A — false**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
Normal block completion releases the acquired monitor.

### Пояснение (Русский)
Нормальное завершение блока освобождает захваченный монитор.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-033

**Correct answer: B — false**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
Abrupt synchronized block completion releases the monitor as well.

### Пояснение (Русский)
Аварийное завершение synchronized-блока также освобождает монитор.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-034

**Correct answer: C — NullPointerException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
A monitor must belong to an actual non-null object.

### Пояснение (Русский)
Монитор должен принадлежать реальному ненулевому объекту.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J09-035

**Correct answer: D — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
Intrinsic monitors are reentrant for the owning thread.

### Пояснение (Русский)
Встроенные мониторы реентерабельны для владеющего потока.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-036

**Correct answer: D — IllegalMonitorStateException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
notify requires ownership of that object's monitor.

### Пояснение (Русский)
notify требует владения монитором именно этого объекта.

**Verification expectation:** "" then IllegalMonitorStateException.

---

## OCP25-J09-037

**Correct answer: A — IllegalMonitorStateException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
wait requires ownership of that object's monitor even with a timeout.

### Пояснение (Русский)
wait требует владения монитором объекта даже с таймаутом.

**Verification expectation:** "" then IllegalMonitorStateException.

---

## OCP25-J09-038

**Correct answer: B — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
Thread.sleep does not release monitors held by the current thread.

### Пояснение (Русский)
Thread.sleep не освобождает мониторы текущего потока.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-039

**Correct answer: A, C, D — The output is true.; wait releases the target monitor during waiting.; The monitor is reacquired before normal return.**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
wait releases the target monitor and reacquires it before normal return, including a spurious wakeup. sleep does not release monitors. The current thread owns l at print.

### Пояснение (Русский)
wait освобождает целевой монитор и захватывает его перед нормальным возвратом, включая ложное пробуждение. sleep мониторы не освобождает. При print текущий поток владеет l.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-040

**Correct answer: C — 1**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
One successful lock increments the current thread's hold count to one.

### Пояснение (Русский)
Один успешный lock увеличивает счётчик владения текущего потока до одного.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-041

**Correct answer: D — 2**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
ReentrantLock allows repeated acquisition by the same thread, with matching unlocks.

### Пояснение (Русский)
ReentrantLock разрешает повторный захват тем же потоком с соответствующими unlock.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J09-042

**Correct answer: A — IllegalMonitorStateException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
unlock requires that the current thread holds the lock.

### Пояснение (Русский)
unlock требует владения lock текущим потоком.

**Verification expectation:** "" then IllegalMonitorStateException.

---

## OCP25-J09-043

**Correct answer: B — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
An uncontended ReentrantLock can be acquired immediately by tryLock.

### Пояснение (Русский)
Свободный ReentrantLock сразу захватывается tryLock.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-044

**Correct answer: B — 2:3**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
getAndIncrement atomically returns the old value, then increments.

### Пояснение (Русский)
getAndIncrement атомарно возвращает прежнее значение, затем увеличивает.

**Verification expectation:** "2:3"; normal completion.

---

## OCP25-J09-045

**Correct answer: C — 3:3**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
incrementAndGet returns the updated value.

### Пояснение (Русский)
incrementAndGet возвращает обновлённое значение.

**Verification expectation:** "3:3"; normal completion.

---

## OCP25-J09-046

**Correct answer: D — true:5**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
CAS succeeds because expected 2 matches the current value, installing 5.

### Пояснение (Русский)
CAS успешен: ожидаемое 2 совпадает с текущим, записывается 5.

**Verification expectation:** "true:5"; normal completion.

---

## OCP25-J09-047

**Correct answer: A — false:2**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
CAS fails without updating when the expected value does not match.

### Пояснение (Русский)
CAS не обновляет значение при несовпадении ожидаемого.

**Verification expectation:** "false:2"; normal completion.

---

## OCP25-J09-048

**Correct answer: A, C, E — Both joins complete before the final read.; The output is 200.; Each incrementAndGet is atomic.**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
AtomicInteger increments are atomic, so all 200 updates contribute; joins wait and establish visibility. No additional lock is needed for individual increment operations.

### Пояснение (Русский)
Инкременты AtomicInteger атомарны, все 200 обновлений учитываются; join ждёт и устанавливает видимость. Для отдельных инкрементов дополнительный lock не нужен.

**Verification expectation:** "200"; normal completion.

---

## OCP25-J09-049

**Correct answer: B — 200**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
Both calls lock the same class monitor; increments are mutually exclusive, joins publish results.

### Пояснение (Русский)
Оба вызова захватывают монитор одного класса; инкременты взаимно исключены, join публикует результат.

**Verification expectation:** "200"; normal completion.

---

## OCP25-J09-050

**Correct answer: C — 3**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS 17; java.util.concurrent.locks and atomic

### Explanation (English)
With no concurrent updates, sum reflects completed additions. Concurrent sum is not an atomic snapshot.

### Пояснение (Русский)
Без конкурентных обновлений sum отражает завершённые прибавления; конкурентный sum не атомарный снимок.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J09-051

**Correct answer: D — NullPointerException**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
ConcurrentHashMap disallows null values.

### Пояснение (Русский)
ConcurrentHashMap запрещает null-значения.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J09-052

**Correct answer: D — NullPointerException**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
ConcurrentHashMap disallows null keys as well.

### Пояснение (Русский)
ConcurrentHashMap также запрещает null-ключи.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J09-053

**Correct answer: A — null:1:1**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
putIfAbsent inserts once, returns the prior mapping on later calls, and does not overwrite it.

### Пояснение (Русский)
putIfAbsent вставляет один раз, затем возвращает прежнее отображение и не заменяет.

**Verification expectation:** "null:1:1"; normal completion.

---

## OCP25-J09-054

**Correct answer: B — false**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
A null mapping function result means no mapping is recorded.

### Пояснение (Русский)
Null-результат mapping function означает отсутствие записи.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-055

**Correct answer: C — false**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
A null compute result removes the mapping.

### Пояснение (Русский)
Null-результат compute удаляет отображение.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-056

**Correct answer: C — false:1**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
Conditional replace fails because expected value 2 does not match 1.

### Пояснение (Русский)
Условный replace не проходит: ожидаемое 2 не совпадает с 1.

**Verification expectation:** "false:1"; normal completion.

---

## OCP25-J09-057

**Correct answer: A, D — The iterator observes a creation-time snapshot.; The output is [1, 2].**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
CopyOnWriteArrayList iterators use a snapshot and do not reflect later changes. Their mutation operations are unsupported. The source list contains 3 but the iterator does not.

### Пояснение (Русский)
Итераторы CopyOnWriteArrayList используют снимок и не отражают поздние изменения. Их мутации не поддерживаются. Исходный список содержит 3, итератор — нет.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J09-058

**Correct answer: A — UnsupportedOperationException**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
Snapshot iterator mutators are unsupported.

### Пояснение (Русский)
Мутации через snapshot-итератор не поддерживаются.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J09-059

**Correct answer: B — false:1**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
addIfAbsent leaves an equal existing element untouched.

### Пояснение (Русский)
addIfAbsent не изменяет уже существующий равный элемент.

**Verification expectation:** "false:1"; normal completion.

---

## OCP25-J09-060

**Correct answer: B — true:false**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
Nonblocking offer reports false when bounded capacity is exhausted.

### Пояснение (Русский)
Неблокирующий offer возвращает false при исчерпании ёмкости.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J09-061

**Correct answer: C — IllegalStateException**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
Unlike offer, add throws when the bounded queue is full.

### Пояснение (Русский)
В отличие от offer, add выбрасывает исключение при заполненной очереди.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J09-062

**Correct answer: D — null**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
Timed poll returns null if no element is available within the time budget.

### Пояснение (Русский)
Timed poll возвращает null, если элемент не появился за отведённое время.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-063

**Correct answer: A — 1**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
put enqueues an element; take removes it or waits when empty.

### Пояснение (Русский)
put добавляет элемент; take удаляет его или ждёт при пустоте.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-064

**Correct answer: A — 2:1**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
ConcurrentLinkedQueue is FIFO, not a priority queue.

### Пояснение (Русский)
ConcurrentLinkedQueue — FIFO, не приоритетная очередь.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J09-065

**Correct answer: B — 1:2**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** ConcurrentHashMap, CopyOnWriteArrayList, BlockingQueue, ConcurrentLinkedQueue

### Explanation (English)
PriorityBlockingQueue removes by priority (natural order here), not FIFO insertion order.

### Пояснение (Русский)
PriorityBlockingQueue удаляет по приоритету (здесь естественный порядок), не FIFO.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J09-066

**Correct answer: C — true:NEW**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
The virtual-thread builder creates an unstarted virtual thread in NEW state.

### Пояснение (Русский)
Builder создаёт незапущенный виртуальный поток в NEW.

**Verification expectation:** "true:NEW"; normal completion.

---

## OCP25-J09-067

**Correct answer: D — false**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
A platform-thread builder produces a non-virtual thread.

### Пояснение (Русский)
Builder платформенного потока создаёт невиртуальный поток.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-068

**Correct answer: D — true**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
startVirtualThread starts a virtual thread; its task observes that identity.

### Пояснение (Русский)
startVirtualThread запускает виртуальный поток; задача наблюдает его идентичность.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-069

**Correct answer: B, E — The virtual thread is a daemon.; The rule applies even before start.**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
Virtual threads are always daemon, independent of carrier or lifecycle state. setDaemon(false) is prohibited. Platform threads have different rules.

### Пояснение (Русский)
Виртуальные потоки всегда daemon, независимо от carrier и состояния жизненного цикла. setDaemon(false) запрещён. У platform threads другие правила.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-070

**Correct answer: B — IllegalArgumentException**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
Virtual threads cannot be made non-daemon.

### Пояснение (Русский)
Виртуальный поток нельзя сделать non-daemon.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J09-071

**Correct answer: C — 5**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
Virtual-thread priority is fixed at NORM_PRIORITY; setting a valid priority has no effect.

### Пояснение (Русский)
Приоритет виртуального потока фиксирован NORM_PRIORITY; допустимая установка не действует.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J09-072

**Correct answer: C — true**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
This executor uses a new virtual thread for each task.

### Пояснение (Русский)
Этот executor использует новый виртуальный поток для каждой задачи.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-073

**Correct answer: D — false**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
Per-task execution creates distinct virtual Thread objects; carrier reuse does not change identity.

### Пояснение (Русский)
Per-task execution создаёт разные объекты Thread; повторное использование carrier не меняет identity.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-074

**Correct answer: A — v**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
A virtual thread can have an explicit name independent of its carrier.

### Пояснение (Русский)
Виртуальный поток может иметь явное имя независимо от carrier.

**Verification expectation:** "v"; normal completion.

---

## OCP25-J09-075

**Correct answer: B — null**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
Ordinary ThreadLocal is per-thread; a new virtual thread does not inherit the caller's value.

### Пояснение (Русский)
Обычный ThreadLocal принадлежит потоку; новый виртуальный поток не наследует значение вызывающего.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-076

**Correct answer: B — 7**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
Explicit inheritance enables a child's copy of the parent's inheritable thread-local value.

### Пояснение (Русский)
Явное наследование даёт дочернему потоку копию inheritable thread-local родителя.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J09-077

**Correct answer: C — null**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
Builder can disable inheritable thread-local propagation.

### Пояснение (Русский)
Builder может отключить распространение inheritable thread-local.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-078

**Correct answer: D — IllegalThreadStateException**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
The single-start lifecycle rule applies to virtual threads too.

### Пояснение (Русский)
Правило однократного запуска действует и для виртуальных потоков.

**Verification expectation:** "" then IllegalThreadStateException.

---

## OCP25-J09-079

**Correct answer: B, D — The output is A.; The binding is accessible inside the run scope.**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
ScopedValue is standard in Java 25. The binding is available in its dynamic extent and is removed on exit. Java 21 offered it only as preview.

### Пояснение (Русский)
ScopedValue стандартен в Java 25. Привязка доступна в динамической области и снимается при выходе. В Java 21 это только preview.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J09-080

**Correct answer: A — false**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Thread.Builder, Executors, JEP 444/491/506

### Explanation (English)
A scoped binding ends when the run scope exits; outside it the key is unbound.

### Пояснение (Русский)
Scoped binding заканчивается при выходе из run; снаружи ключ не привязан.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-081

**Correct answer: B, E — The worker's actions happen-before successful join return.; The output is 7.**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
The worker's write happens-before successful join return under JLS 17.4.5. With no other writes, the read sees 7. No volatile is necessary for this publication pattern.

### Пояснение (Русский)
Запись worker happens-before успешного возврата join согласно JLS 17.4.5. При отсутствии других записей чтение видит 7. Volatile для такой публикации не требуется.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J09-082

**Correct answer: C — 9**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
Actions before start happen-before actions in the started thread.

### Пояснение (Русский)
Действия до start happen-before действиям запущенного потока.

**Verification expectation:** "9"; normal completion.

---

## OCP25-J09-083

**Correct answer: D — 4**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
Task actions happen-before actions after successful Future.get in another thread.

### Пояснение (Русский)
Действия задачи happen-before действиям после успешного Future.get в другом потоке.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J09-084

**Correct answer: B, D — The output is 6.; The write before countDown is visible after successful await.**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
The latch establishes a happens-before edge for actions before countDown to actions after await; join also provides publication here. await alone need not wait for thread termination.

### Пояснение (Русский)
Latch устанавливает happens-before для действий до countDown и после await; join здесь также публикует результат. Один await не обязан ждать завершения потока.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J09-085

**Correct answer: A — 0**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
A latch count never becomes negative and cannot be reset.

### Пояснение (Русский)
Счётчик latch не становится отрицательным и не сбрасывается.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J09-086

**Correct answer: B — true:false**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
One available permit is acquired first; the second nonblocking attempt fails.

### Пояснение (Русский)
Первый вызов захватывает единственное разрешение; второй неблокирующий вызов не проходит.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J09-087

**Correct answer: C — 1**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
Semaphore release does not require ownership; permits may be released by a different thread.

### Пояснение (Русский)
Semaphore release не требует владения; разрешение может освободить другой поток.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-088

**Correct answer: C — 6**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
thenApply transforms the successful result; join returns the transformed value.

### Пояснение (Русский)
thenApply преобразует успешный результат; join возвращает преобразованное значение.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J09-089

**Correct answer: D — IOException**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
join throws unchecked CompletionException for failed completion; cause is the task failure.

### Пояснение (Русский)
join выбрасывает непроверяемое CompletionException при сбое; cause — исходный сбой.

**Verification expectation:** "IOException"; normal completion.

---

## OCP25-J09-090

**Correct answer: A, C, D — The printed invariant is true.; Lost updates are possible.; A final value of 200 is possible but not guaranteed.**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS 17.4.5; CountDownLatch, CyclicBarrier, Semaphore, CompletableFuture

### Explanation (English)
Each volatile read/write is ordered, but n++ combines a read, addition and write. Interleavings can overwrite increments; sequential execution can produce 200. The test asserts a bound, not a precise racy result.

### Пояснение (Русский)
Отдельные volatile read/write упорядочены, но n++ объединяет чтение, сложение и запись. Чередования могут терять обновления; последовательное выполнение даёт 200. Тест проверяет границу, не точный результат гонки.

**Verification expectation:** "true"; normal completion.
