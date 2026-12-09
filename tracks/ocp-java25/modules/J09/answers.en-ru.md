# J09 — Bilingual answer key

Authored; verification pending.

## OCP25-J09-001

**Correct answer: B — NEW**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L1 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
A newly constructed, unstarted thread is NEW. A requires completed execution, C requires start, D requires a waiting action by a live thread. Constructor alone does not schedule work.

### Пояснение (Русский)
Новый незапущенный поток — NEW. A требует завершения, C — start, D — ожидания живого потока. Конструктор сам не планирует работу.

**Verification expectation:** "NEW"; normal completion.

---

## OCP25-J09-002

**Correct answer: C — TERMINATED**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
start launches the task, and untimed join on this started thread returns after termination. C correct; A,B describe live states; D describes the state before start. A terminated Thread cannot be restarted.

### Пояснение (Русский)
start запускает задачу, join без таймаута для запущенного потока возвращается после завершения. C верно; A,B — состояния живого потока; D — до start. Завершённый Thread не перезапускается.

**Verification expectation:** "TERMINATED"; normal completion.

---

## OCP25-J09-003

**Correct answer: D — IllegalThreadStateException**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The first start is legal; join waits for termination. Thread.start is allowed at most once per Thread object, so the second call throws IllegalThreadStateException. A assumes reuse; B confuses start with interrupted waiting; C mistakes lifecycle validation for compilation.

### Пояснение (Русский)
Первый start допустим; join ждёт завершения. Thread.start разрешён не более одного раза на объект Thread, второй вызов выбрасывает IllegalThreadStateException. A предполагает повторное использование; B путает start с прерыванием ожидания; C считает lifecycle-проверку ошибкой компиляции.

**Verification expectation:** "" then IllegalThreadStateException.

---

## OCP25-J09-004

**Correct answer: B, D — The output is false.; Calling run directly here executes on the caller thread.**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The platform Thread object is named worker, but direct run invokes its Runnable synchronously in the caller (the standard main thread here). currentThread is not t; B,D true. A rejects a valid method; C compares the wrong thread's name; E confuses run with start.

### Пояснение (Русский)
Объект platform Thread назван worker, но прямой run синхронно вызывает Runnable в вызывающем потоке (здесь стандартный main). currentThread не t; B,D верны. A отклоняет метод; C сравнивает имя другого потока; E путает run и start.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-005

**Correct answer: A — worker**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
start executes the task in the newly created worker thread. Its name is worker and join prevents the caller from finishing before it terminates. B describes direct run; C ignores the task output; D rejects a valid constructor.

### Пояснение (Русский)
start выполняет задачу в новом worker. Его имя worker, join ждёт завершения. B описывает прямой run; C игнорирует вывод задачи; D отклоняет конструктор.

**Verification expectation:** "worker"; normal completion.

---

## OCP25-J09-006

**Correct answer: B — RR**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Runnable (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runnable.html)

### Explanation (English)
A Runnable is a task object with an ordinary run method. Each invocation prints R, so two invocations give RR. A rejects valid lambda; C skips a call; D applies Thread.start lifecycle restrictions to Runnable.run.

### Пояснение (Русский)
Runnable — объект задачи с обычным run. Каждый вызов печатает R, два вызова дают RR. A отклоняет lambda; C пропускает вызов; D переносит lifecycle-ограничение Thread.start на Runnable.run.

**Verification expectation:** "RR"; normal completion.

---

## OCP25-J09-007

**Correct answer: C — Compilation fails**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Runnable (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runnable.html)

### Explanation (English)
Runnable's function type returns void. A block lambda returning the value 1 is not void-compatible, so assignment fails at compile time. A,D assume a valid lambda; B incorrectly expects a runtime cast. Use Callable<Integer> for a value-returning block.

### Пояснение (Русский)
Функциональный тип Runnable возвращает void. Блочная lambda с return 1 не void-compatible, присваивание не компилируется. A,D предполагают допустимую lambda; B ожидает runtime cast. Для возвращаемого значения используйте Callable<Integer>.

**Verification expectation:** Compilation failure.

---

## OCP25-J09-008

**Correct answer: C — 7**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Callable (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Callable.html)

### Explanation (English)
Callable<Integer>.call returns the Integer result 7. It is invoked directly in main; no executor or Future is involved. A ignores main's throws declaration; B applies Future.get wrapping to a direct call; D confuses Callable with Runnable submission.

### Пояснение (Русский)
Callable<Integer>.call возвращает Integer 7. Вызов напрямую в main, без executor/Future. A игнорирует throws у main; B применяет обёртку Future.get к прямому вызову; D путает Callable с submit Runnable.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J09-009

**Correct answer: D — Compilation fails**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Java SE 25 Runnable (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Runnable.html)

### Explanation (English)
Runnable.run declares no checked exceptions. Its lambda cannot propagate IOException just because the enclosing main declares Exception; checked-exception compatibility is determined by the target functional interface. D correct; A,C predict execution; B assumes silent completion. Use Callable or handle IOException within the lambda.

### Пояснение (Русский)
Runnable.run не объявляет checked exceptions. Lambda не может выбросить IOException только потому, что main объявляет Exception; совместимость проверяется по target functional interface. D верно; A,C предсказывают выполнение; B предполагает успех. Используйте Callable или обработайте IOException внутри lambda.

**Verification expectation:** Compilation failure.

---

## OCP25-J09-010

**Correct answer: A — IOException**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Callable (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Callable.html)

### Explanation (English)
Callable.call allows checked Exception. main declares Exception and invokes call directly, so the actual IOException escapes without wrapping. B describes Future.get; C ignores throw; D ignores both compatible declaration and caller's throws.

### Пояснение (Русский)
Callable.call допускает checked Exception. main объявляет Exception и вызывает call напрямую, поэтому фактическое IOException выходит без обёртки. B описывает Future.get; C игнорирует throw; D игнорирует совместимость объявления и throws вызывающего.

**Verification expectation:** "" then IOException.

---

## OCP25-J09-011

**Correct answer: B — true**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The public Thread constructor creates a platform thread. Before start, setDaemon(true) is legal and isDaemon returns true. A rejects valid API; C ignores the setter; D applies the restriction on changing a live thread to an unstarted one.

### Пояснение (Русский)
Public Thread-конструктор создаёт platform thread. До start setDaemon(true) допустим, isDaemon=true. A отклоняет API; C игнорирует setter; D переносит ограничение живого потока на незапущенный.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-012

**Correct answer: B — false**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
After start and successful untimed join, t is terminated. isAlive reports whether it has started and not yet terminated; B false is correct. A rejects valid code; C treats ever-started as alive; D assumes querying a completed thread is illegal.

### Пояснение (Русский)
После start и успешного join без таймаута t завершён. isAlive проверяет запущен ли поток и не завершён ли; B false верно. A отклоняет код; C считает любой когда-либо запущенный поток alive; D считает запрос завершённого потока незаконным.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-013

**Correct answer: C — true:false**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
interrupt sets the current thread's flag. The first static Thread.interrupted reads true and clears it. The second reads false. A ignores the set; B assumes interrupt itself throws; D confuses interrupted with isInterrupted.

### Пояснение (Русский)
interrupt выставляет флаг текущего потока. Первый статический Thread.interrupted читает true и очищает. Второй читает false. A игнорирует установку; B считает interrupt выбрасывающим; D путает interrupted с isInterrupted.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J09-014

**Correct answer: D — true:true**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The flag is set once. isInterrupted observes it without clearing it, so both calls return true. A uses static interrupted semantics; B ignores setting; C treats observing the flag as throwing InterruptedException.

### Пояснение (Русский)
Флаг выставлен один раз. isInterrupted наблюдает, не очищая, оба вызова возвращают true. A использует семантику static interrupted; B игнорирует установку; C считает чтение флага выбросом InterruptedException.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J09-015

**Correct answer: A — false**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The thread enters sleep with interrupt status already set. sleep throws InterruptedException and clears the status; catch prints false. B assumes the status remains set; C ignores the catch; D ignores the valid handling. Re-interrupt explicitly if the status must be restored.

### Пояснение (Русский)
Поток входит в sleep с выставленным флагом. sleep выбрасывает InterruptedException и очищает статус; catch печатает false. B предполагает сохранение флага; C игнорирует catch; D игнорирует допустимую обработку. Для восстановления флага явно вызовите interrupt.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-016

**Correct answer: A — 42**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
The expression lambda yields 42, so submit(Callable<Integer>) creates a Future for that result. get waits and returns 42. B describes submit(Runnable); C assumes a failing task; D ignores the callable overload and AutoCloseable executor.

### Пояснение (Русский)
Expression lambda даёт 42, поэтому submit(Callable<Integer>) создаёт Future результата. get ждёт и возвращает 42. B описывает submit(Runnable); C предполагает сбой задачи; D игнорирует Callable-перегрузку и AutoCloseable executor.

**Verification expectation:** "42"; normal completion.

---

## OCP25-J09-017

**Correct answer: B — null**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
The cast forces submit(Runnable). Its successful Future result is null even though a task ran. A rejects the legal overload; C assumes an integer default; D assumes task failure. Runnable success does not imply a nonnull result.

### Пояснение (Русский)
Cast выбирает submit(Runnable). Успешный Future имеет null, хотя задача выполнялась. A отклоняет перегрузку; C предполагает int по умолчанию; D предполагает сбой. Успех Runnable не означает ненулевой результат.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-018

**Correct answer: C — OK**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
The two-argument submit overload takes Runnable and a caller-supplied result. The task completes normally and get returns OK. A ignores the overload; B invents a task failure; D describes the one-argument Runnable overload.

### Пояснение (Русский)
Двухаргументный submit принимает Runnable и заданный вызывающим результат. Задача завершается нормально, get возвращает OK. A игнорирует перегрузку; B придумывает сбой; D описывает одноаргументный submit Runnable.

**Verification expectation:** "OK"; normal completion.

---

## OCP25-J09-019

**Correct answer: B, D, E — The task may throw a checked IOException.; Future.get wraps the failure in ExecutionException.; The printed cause class is IOException.**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
Overload resolution chooses Callable for this throw-only lambda; the task may throw IOException. The executor captures that failure and get throws ExecutionException whose cause is IOException. B,D,E true; A ignores the stored failure; C confuses task exception with Future.get's wrapper.

### Пояснение (Русский)
Выбор перегрузки для lambda с одним throw определяет Callable; задача может выбросить IOException. Executor фиксирует сбой, get выбрасывает ExecutionException с cause IOException. B,D,E верны; A игнорирует сохранённый сбой; C путает исключение задачи с обёрткой Future.get.

**Verification expectation:** "IOException"; normal completion.

---

## OCP25-J09-020

**Correct answer: D — false**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 FutureTask (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/FutureTask.html)

### Explanation (English)
Constructing FutureTask creates a computation container but does not run or cancel it. isDone is false. A conflates creation and completion; B assumes cancellation occurred; C rejects valid construction.

### Пояснение (Русский)
Создание FutureTask создаёт контейнер вычисления, не запускает и не отменяет его. isDone=false. A смешивает создание и завершение; B предполагает отмену; C отклоняет конструктор.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-021

**Correct answer: A — 1**

**Topic:** ExecutorService and Future · **Difficulty:** L3 · **Reference:** Java SE 25 FutureTask (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/FutureTask.html)

### Explanation (English)
The first run completes the one-shot FutureTask with result 1. Subsequent run does not recompute a completed task; get returns the cached result. B wrongly assumes the completed FutureTask executes its Callable again; C applies Thread.start rules; D assumes cancellation.

### Пояснение (Русский)
Первый run завершает одноразовый FutureTask с результатом 1. Повторный run не вычисляет завершённую задачу заново; get возвращает сохранённый результат. B ошибочно предполагает повторный вызов Callable завершённой задачи; C применяет Thread.start; D предполагает отмену.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-022

**Correct answer: B — true:true**

**Topic:** ExecutorService and Future · **Difficulty:** L3 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
The task is unstarted, so cancel(false) succeeds. Cancellation is a terminal state: isDone and isCancelled are both true. A denies cancellation; C treats cancellation as success; D incorrectly considers cancellation unfinished. false controls interruption, not whether cancellation is attempted.

### Пояснение (Русский)
Задача не запущена, cancel(false) успешен. Отмена — терминальное состояние: isDone и isCancelled оба true. A отрицает отмену; C считает отмену успешным вычислением; D считает отмену незавершённой. false управляет прерыванием, не попыткой отмены.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J09-023

**Correct answer: C — CancellationException**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
Successful cancellation places the Future in a cancelled terminal state. get throws CancellationException. A would concern interruption of the waiting thread; B assumes null/normal return; D concerns failure of the computation, not cancellation.

### Пояснение (Русский)
Успешная отмена переводит Future в cancelled terminal state. get выбрасывает CancellationException. A относится к прерыванию ожидающего; B предполагает обычный возврат; D относится к сбою вычисления, не отмене.

**Verification expectation:** "" then CancellationException.

---

## OCP25-J09-024

**Correct answer: B, E — TimeoutException is thrown.; The unstarted FutureTask has no completed result.**

**Topic:** ExecutorService and Future · **Difficulty:** L3 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
The task has never run, so it cannot provide a result. get(0,...) immediately times out; it neither starts nor cancels the task. B,E true; A incorrectly returns null; C invents automatic cancellation; D confuses waiting with scheduling.

### Пояснение (Русский)
Задача не запускалась, результата нет. get(0,...) сразу истекает по таймауту, не запускает и не отменяет задачу. B,E верны; A ошибочно возвращает null; C придумывает автоотмену; D путает ожидание с запуском.

**Verification expectation:** "" then TimeoutException.

---

## OCP25-J09-025

**Correct answer: D — 3**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
run completes successfully with 3. resultNow retrieves a successful result without waiting. A assumes null; B describes a non-successful state; C incorrectly treats the API (standard since Java 19) as unavailable in 25.

### Пояснение (Русский)
run успешно завершает с 3. resultNow получает успешный результат без ожидания. A предполагает null; B описывает состояние без успеха; C считает API (стандарт с Java 19) недоступным в 25.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J09-026

**Correct answer: A — IllegalStateException**

**Topic:** ExecutorService and Future · **Difficulty:** L3 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
resultNow requires an already successfully completed computation. This task is unstarted; it does not wait or run it, so IllegalStateException. B describes timed get; C assumes cancellation; D assumes computation has executed.

### Пояснение (Русский)
resultNow требует уже успешно завершённого вычисления. Задача не запущена; метод не ждёт и не запускает её, возникает IllegalStateException. B описывает timed get; C предполагает отмену; D предполагает выполнение.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J09-027

**Correct answer: B — true**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
shutdown initiates orderly shutdown, and isShutdown reports true as soon as that state is reached. It need not imply isTerminated yet. A rejects the AutoCloseable API; C confuses shutdown with termination; D concerns later submissions, not the query.

### Пояснение (Русский)
shutdown инициирует штатное завершение, isShutdown сообщает true после перехода в это состояние. isTerminated ещё не обязательно true. A отклоняет AutoCloseable API; C путает shutdown и termination; D относится к новым задачам, не запросу.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-028

**Correct answer: B — RejectedExecutionException**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
After shutdown the executor no longer accepts new tasks. submit rejects this task synchronously with RejectedExecutionException, rather than creating a successful Future. A ignores rejection; C assumes a Future was cancelled; D assumes execution started and failed.

### Пояснение (Русский)
После shutdown executor не принимает новые задачи. submit синхронно отклоняет задачу через RejectedExecutionException, не создаёт успешный Future. A игнорирует отказ; C предполагает отмену Future; D предполагает запуск и сбой задачи.

**Verification expectation:** "" then RejectedExecutionException.

---

## OCP25-J09-029

**Correct answer: B, D — The output is 1.; Normal close waits for submitted tasks to terminate.**

**Topic:** ExecutorService and Future · **Difficulty:** L4 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
The executor is AutoCloseable in Java 25. Normal close initiates shutdown and waits for completion; the submitted atomic increment therefore finishes before a.get. B,D true; A uses an outdated API assumption; C describes shutdown rather than close; E ignores waiting.

### Пояснение (Русский)
Executor является AutoCloseable в Java 25. Нормальный close инициирует shutdown и ждёт завершения; отправленный атомарный инкремент заканчивается до a.get. B,D верны; A использует устаревшее предположение; C описывает shutdown, не close; E игнорирует ожидание.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-030

**Correct answer: D — 2:1**

**Topic:** ExecutorService and Future · **Difficulty:** L3 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
invokeAll returns completed Futures in the input iteration order, regardless of execution/completion order. The first callable returns 2, second 1; get calls yield 2:1. A assumes completion/sorted order; B invents a task failure; C rejects valid generic invocation.

### Пояснение (Русский)
invokeAll возвращает завершённые Future в порядке входной коллекции независимо от порядка выполнения. Первый Callable даёт 2, второй 1; get даёт 2:1. A предполагает порядок завершения/сортировку; B придумывает сбой; C отклоняет generic-вызов.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J09-031

**Correct answer: A — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
synchronized(l) acquires the monitor of l before the body. holdsLock checks ownership by the current thread, so true. B assumes another lock; C concerns illegal monitor operations; D rejects valid synchronized syntax.

### Пояснение (Русский)
synchronized(l) захватывает монитор l до тела. holdsLock проверяет владение текущим потоком, поэтому true. B предполагает другой lock; C относится к незаконным monitor-операциям; D отклоняет synchronized.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-032

**Correct answer: A — false**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
Normal exit from synchronized releases the monitor of l. The later holdsLock call runs outside the block and returns false. B assumes the lock lasts until thread termination; C treats observation as illegal unlock; D rejects valid syntax.

### Пояснение (Русский)
Нормальный выход из synchronized освобождает монитор l. Последующий holdsLock вне блока возвращает false. B считает lock удерживаемым до завершения потока; C трактует наблюдение как незаконный unlock; D отклоняет синтаксис.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-033

**Correct answer: B — false**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L3 · **Reference:** JLS14.19 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.19)

### Explanation (English)
The thrown RuntimeException causes abrupt completion of synchronized, which still releases its monitor before the outer catch runs. holdsLock returns false. A rejects legal throw/catch; C wrongly retains the monitor after abrupt exit; D assumes automatic release is illegal.

### Пояснение (Русский)
RuntimeException аварийно завершает synchronized, но монитор всё равно освобождается до внешнего catch. holdsLock=false. A отклоняет допустимый throw/catch; C ошибочно сохраняет монитор; D предполагает незаконность автоматического освобождения.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-034

**Correct answer: C — NullPointerException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** JLS14.19 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.19)

### Explanation (English)
The synchronized expression evaluates to null, so there is no object monitor to acquire; it throws NullPointerException before entering the body. A assumes an empty body skips acquisition; B mistakes a legal reference type for invalid syntax; D names an ownership error instead of a null reference.

### Пояснение (Русский)
Выражение synchronized вычисляется в null, захватывать монитор объекта невозможно; NullPointerException возникает до входа в тело. A считает пустое тело причиной пропуска захвата; B путает допустимый ссылочный тип с ошибкой синтаксиса; D называет нарушение владения вместо null-ссылки.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J09-035

**Correct answer: D — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L3 · **Reference:** JLS17.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.1)

### Explanation (English)
Intrinsic monitors are reentrant: the same thread can acquire l again while owning it. The inner holdsLock returns true; each block exit releases one acquisition. A assumes nested ownership is absent; B treats the monitor as non-reentrant; C rejects legal nesting.

### Пояснение (Русский)
Встроенные мониторы реентерабельны: тот же поток может повторно захватить l. Внутренний holdsLock=true; каждый выход снимает один захват. A предполагает отсутствие владения; B считает монитор нереентерабельным; C отклоняет допустимую вложенность.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-036

**Correct answer: D — IllegalMonitorStateException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 Object (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html)

### Explanation (English)
notify requires ownership of the exact object's monitor. No synchronized(l) is present, so IllegalMonitorStateException. A confuses notify with interruptible wait; B assumes no waiters means no-op even without ownership; C mistakes the runtime ownership rule for compile-time.

### Пояснение (Русский)
notify требует владения монитором именно этого объекта. synchronized(l) отсутствует, IllegalMonitorStateException. A путает notify с прерываемым wait; B предполагает no-op при отсутствии ожидающих даже без владения; C считает runtime-правило ошибкой компиляции.

**Verification expectation:** "" then IllegalMonitorStateException.

---

## OCP25-J09-037

**Correct answer: A — IllegalMonitorStateException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 Object (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Object.html)

### Explanation (English)
wait(1) also requires current ownership of l's monitor. Without it, it throws IllegalMonitorStateException rather than entering timed waiting. B assumes an actual interrupt; C ignores ownership; D ignores main's throws Exception.

### Пояснение (Русский)
wait(1) также требует владения монитором l. Без него IllegalMonitorStateException вместо timed waiting. B предполагает реальное прерывание; C игнорирует владение; D игнорирует throws Exception у main.

**Verification expectation:** "" then IllegalMonitorStateException.

---

## OCP25-J09-038

**Correct answer: B — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
Thread.sleep suspends current execution but does not release owned monitors. The code remains inside synchronized(l), so holdsLock true. A ignores throws; C confuses sleep with Object.wait; D assumes ownership was lost.

### Пояснение (Русский)
Thread.sleep приостанавливает выполнение, но не освобождает мониторы. Код остаётся внутри synchronized(l), holdsLock=true. A игнорирует throws; C путает sleep с Object.wait; D предполагает потерю владения.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-039

**Correct answer: A, C, D — The output is true.; wait releases the target monitor during waiting.; The monitor is reacquired before normal return.**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS17.2.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.2.1)

### Explanation (English)
wait releases l's monitor while waiting and reacquires it before returning normally, including after a timeout or spurious wakeup. A,C,D true; B denies release; E incorrectly applies wait semantics to sleep. Other owned monitors are not released by l.wait.

### Пояснение (Русский)
wait освобождает монитор l во время ожидания и захватывает снова до нормального возврата, включая таймаут или ложное пробуждение. A,C,D верны; B отрицает освобождение; E переносит wait на sleep. Другие удерживаемые мониторы l.wait не освобождает.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-040

**Correct answer: C — 1**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 ReentrantLock (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/ReentrantLock.html)

### Explanation (English)
One successful lock acquisition makes the current thread's hold count 1. getHoldCount is evaluated before finally unlocks. A assumes two acquisitions; B invents ownership failure; D reads the count after unlock instead.

### Пояснение (Русский)
Один успешный lock даёт текущему потоку hold count=1. getHoldCount вычисляется до unlock в finally. A предполагает два захвата; B придумывает ошибку владения; D читает после unlock.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-041

**Correct answer: D — 2**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L3 · **Reference:** Java SE 25 ReentrantLock (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/ReentrantLock.html)

### Explanation (English)
ReentrantLock permits the same owner to lock again. Two acquisitions produce hold count 2; two unlock calls are required to release it fully. A ignores the second acquisition; B reads after release; C treats the lock as non-reentrant.

### Пояснение (Русский)
ReentrantLock разрешает повторный lock тому же владельцу. Два захвата дают hold count=2; для полного освобождения нужны два unlock. A игнорирует второй захват; B читает после освобождения; C считает lock нереентерабельным.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J09-042

**Correct answer: A — IllegalMonitorStateException**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 ReentrantLock (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/ReentrantLock.html)

### Explanation (English)
A newly created lock is not held by this thread. unlock requires ownership, so IllegalMonitorStateException. B assumes release of an unlocked lock is a no-op; C confuses release with interruptible acquisition; D rejects a legal method call.

### Пояснение (Русский)
Новый lock не удерживается текущим потоком. unlock требует владения, IllegalMonitorStateException. B считает освобождение незахваченного lock no-op; C путает release с interruptible acquisition; D отклоняет допустимый вызов.

**Verification expectation:** "" then IllegalMonitorStateException.

---

## OCP25-J09-043

**Correct answer: B — true**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 ReentrantLock (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/locks/ReentrantLock.html)

### Explanation (English)
The uncontended lock is initially free. The no-argument tryLock immediately acquires it and returns true, then finally unlocks. A rejects valid API; C assumes contention; D confuses this noninterruptible overload with timed tryLock.

### Пояснение (Русский)
Свободный lock не имеет конкурентов. tryLock без аргументов сразу захватывает его и возвращает true, затем finally освобождает. A отклоняет API; C предполагает конкуренцию; D путает непрерываемую перегрузку с timed tryLock.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-044

**Correct answer: B — 2:3**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 AtomicInteger (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicInteger.html)

### Explanation (English)
getAndIncrement atomically returns the old 2 and stores 3. The later get reads 3. A swaps return and stored state; C describes incrementAndGet; D ignores the increment.

### Пояснение (Русский)
getAndIncrement атомарно возвращает прежнее 2 и записывает 3. Последующий get читает 3. A меняет return и состояние местами; C описывает incrementAndGet; D игнорирует инкремент.

**Verification expectation:** "2:3"; normal completion.

---

## OCP25-J09-045

**Correct answer: C — 3:3**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 AtomicInteger (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicInteger.html)

### Explanation (English)
incrementAndGet atomically adds one and returns the new 3. The next get also reads 3. A ignores increment; B assumes the stored value remains 2; D describes getAndIncrement.

### Пояснение (Русский)
incrementAndGet атомарно прибавляет один и возвращает новое 3. Следующий get тоже читает 3. A игнорирует инкремент; B считает сохранённым 2; D описывает getAndIncrement.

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
