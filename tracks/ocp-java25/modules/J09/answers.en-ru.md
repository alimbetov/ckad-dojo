# J09 — Bilingual answer key

Authored; verification pending.

## OCP25-J09-001

**Correct answer: B — NEW**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L1 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
A newly constructed, unstarted thread is NEW. A requires completed execution, C requires start, D requires a waiting action by a live thread. Constructor alone does not schedule work.

Try changing `Thread t=new Thread(()->{})` to `Thread t=Thread.ofVirtual().unstarted(()->{})`. Predict the result first.

The factory builds a virtual thread and leaves it unstarted. getState() asks about its lifecycle. Both the original platform thread and this virtual thread are NEW at this point.

### Пояснение (Русский)
Нашёлся конструктор Thread, а вызова start() нет. Поток создан и находится в состоянии NEW, ответ B. Для TERMINATED (A) он должен был успеть завершиться, для RUNNABLE (C) — хотя бы запуститься, а для WAITING (D) — начать выполнение и перейти к ожиданию.

Замени `Thread t=new Thread(()->{})` на `Thread t=Thread.ofVirtual().unstarted(()->{})` и предскажи результат.

Фабрика создала виртуальный поток, но запуск ещё не запрошен. getState() показывает этап жизни потока. Сразу после создания и обычный, и этот виртуальный поток находятся в NEW.

**Verification expectation:** "NEW"; normal completion.

---

## OCP25-J09-002

**Correct answer: C — TERMINATED**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
start launches the task, and untimed join on this started thread returns after termination. C correct; A,B describe live states; D describes the state before start. A terminated Thread cannot be restarted.

Try changing `t.join();System.out.print(t.getState());` to `t.join();System.out.print(t.isAlive());`. Predict the result first.

The no-timeout join returns normally after t has finished. The state at that point is TERMINATED and isAlive() returns false. The call to join is what makes this observation reliable.

### Пояснение (Русский)
Сначала start() запускает t. Затем основной поток вызывает t.join() без тайм-аута и ждёт завершения t. Только после нормального возврата из join() читается состояние. Оно равно TERMINATED, ответ C. RUNNABLE (A) и WAITING (B) относятся к живому потоку. NEW (D) было до start().

Замени `t.join();System.out.print(t.getState());` на `t.join();System.out.print(t.isAlive());` и предскажи результат.

После нормального возврата из join() без тайм-аута поток t уже завершился. Его состояние TERMINATED, а isAlive() возвращает false. Именно ожидание в join() позволяет дать однозначный ответ.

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

Try replacing `Thread.interrupted()+":"+Thread.interrupted()` with `Thread.currentThread().isInterrupted()+":"+Thread.currentThread().isInterrupted()`. Predict before running.

isInterrupted reads without clearing; both observations are true.

### Пояснение (Русский)
interrupt выставляет флаг текущего потока. Первый статический Thread.interrupted читает true и очищает. Второй читает false. A игнорирует установку; B считает interrupt выбрасывающим; D путает interrupted с isInterrupted.

Замени `Thread.interrupted()+":"+Thread.interrupted()` на `Thread.currentThread().isInterrupted()+":"+Thread.currentThread().isInterrupted()`. Сначала предскажи результат.

isInterrupted читает флаг без сброса, поэтому оба значения true.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J09-014

**Correct answer: D — true:true**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The flag is set once. isInterrupted observes it without clearing it, so both calls return true. A uses static interrupted semantics; B ignores setting; C treats observing the flag as throwing InterruptedException.

Try replacing `Thread.currentThread().isInterrupted()+":"+Thread.currentThread().isInterrupted()` with `Thread.interrupted()+":"+Thread.interrupted()`. Predict before running.

The first static call clears the flag; the second reads false.

### Пояснение (Русский)
Флаг выставлен один раз. isInterrupted наблюдает, не очищая, оба вызова возвращают true. A использует семантику static interrupted; B игнорирует установку; C считает чтение флага выбросом InterruptedException.

Замени `Thread.currentThread().isInterrupted()+":"+Thread.currentThread().isInterrupted()` на `Thread.interrupted()+":"+Thread.interrupted()`. Сначала предскажи результат.

Первый статический вызов сбрасывает флаг, второй читает false.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J09-015

**Correct answer: A — false**

**Topic:** Thread lifecycle, Runnable, Callable · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The thread enters sleep with interrupt status already set. sleep throws InterruptedException and clears the status; catch prints false. B assumes the status remains set; C ignores the catch; D ignores the valid handling. Re-interrupt explicitly if the status must be restored.

Try replacing `catch(InterruptedException e){System.out.print` with `catch(InterruptedException e){Thread.currentThread().interrupt();System.out.print`. Predict before running.

sleep clears the flag when it throws; the explicit interrupt in catch restores it.

### Пояснение (Русский)
Поток входит в sleep с выставленным флагом. sleep выбрасывает InterruptedException и очищает статус; catch печатает false. B предполагает сохранение флага; C игнорирует catch; D игнорирует допустимую обработку. Для восстановления флага явно вызовите interrupt.

Замени `catch(InterruptedException e){System.out.print` на `catch(InterruptedException e){Thread.currentThread().interrupt();System.out.print`. Сначала предскажи результат.

sleep сбрасывает флаг при исключении; явный interrupt в catch восстанавливает его.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-016

**Correct answer: A — 42**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
The expression lambda yields 42, so submit(Callable<Integer>) creates a Future for that result. get waits and returns 42. B describes submit(Runnable); C assumes a failing task; D ignores the callable overload and AutoCloseable executor.

Try replacing `Future<Integer> f=e.submit(()->42)` with `Future<?> f=e.submit((Runnable)()->{})`. Predict before running.

The Runnable overload returns a Future whose successful result is null, unlike Callable.

### Пояснение (Русский)
Expression lambda даёт 42, поэтому submit(Callable<Integer>) создаёт Future результата. get ждёт и возвращает 42. B описывает submit(Runnable); C предполагает сбой задачи; D игнорирует Callable-перегрузку и AutoCloseable executor.

Замени `Future<Integer> f=e.submit(()->42)` на `Future<?> f=e.submit((Runnable)()->{})`. Сначала предскажи результат.

Перегрузка Runnable возвращает Future со значением null при успехе, в отличие от Callable.

**Verification expectation:** "42"; normal completion.

---

## OCP25-J09-017

**Correct answer: B — null**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
The cast forces submit(Runnable). Its successful Future result is null even though a task ran. A rejects the legal overload; C assumes an integer default; D assumes task failure. Runnable success does not imply a nonnull result.

Try replacing `e.submit((Runnable)()->{})` with `e.submit(()->{},"OK")`. Predict before running.

The two-argument overload returns the supplied value after successful execution.

### Пояснение (Русский)
Cast выбирает submit(Runnable). Успешный Future имеет null, хотя задача выполнялась. A отклоняет перегрузку; C предполагает int по умолчанию; D предполагает сбой. Успех Runnable не означает ненулевой результат.

Замени `e.submit((Runnable)()->{})` на `e.submit(()->{},"OK")`. Сначала предскажи результат.

Перегрузка с двумя аргументами возвращает переданное значение после успешного выполнения.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-018

**Correct answer: C — OK**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 ExecutorService (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html)

### Explanation (English)
The two-argument submit overload takes Runnable and a caller-supplied result. The task completes normally and get returns OK. A ignores the overload; B invents a task failure; D describes the one-argument Runnable overload.

Try replacing `e.submit(()->{},"OK")` with `e.submit(()->"VALUE")`. Predict before running.

The Callable computes its own result instead of receiving a fixed result argument.

### Пояснение (Русский)
Двухаргументный submit принимает Runnable и заданный вызывающим результат. Задача завершается нормально, get возвращает OK. A игнорирует перегрузку; B придумывает сбой; D описывает одноаргументный submit Runnable.

Замени `e.submit(()->{},"OK")` на `e.submit(()->"VALUE")`. Сначала предскажи результат.

Callable вычисляет результат самостоятельно, а не получает фиксированное значение аргументом.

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

Try replacing `System.out.print(f.isDone());` with `f.run();System.out.print(f.isDone());`. Predict before running.

run completes this computation synchronously before isDone is evaluated.

### Пояснение (Русский)
Создание FutureTask создаёт контейнер вычисления, не запускает и не отменяет его. isDone=false. A смешивает создание и завершение; B предполагает отмену; C отклоняет конструктор.

Замени `System.out.print(f.isDone());` на `f.run();System.out.print(f.isDone());`. Сначала предскажи результат.

run синхронно завершает это вычисление до проверки isDone.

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

Try replacing `f.cancel(false);` with `f.run();f.cancel(false);`. Predict before running.

The successful computation is already terminal; cancellation cannot change it.

### Пояснение (Русский)
Задача не запущена, cancel(false) успешен. Отмена — терминальное состояние: isDone и isCancelled оба true. A отрицает отмену; C считает отмену успешным вычислением; D считает отмену незавершённой. false управляет прерыванием, не попыткой отмены.

Замени `f.cancel(false);` на `f.run();f.cancel(false);`. Сначала предскажи результат.

Успешное вычисление уже завершено; отмена не может изменить его состояние.

**Verification expectation:** "true:true"; normal completion.

---

## OCP25-J09-023

**Correct answer: C — CancellationException**

**Topic:** ExecutorService and Future · **Difficulty:** L2 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
Successful cancellation places the Future in a cancelled terminal state. get throws CancellationException. A would concern interruption of the waiting thread; B assumes null/normal return; D concerns failure of the computation, not cancellation.

Try replacing `f.cancel(false);f.get();` with `f.run();System.out.print(f.get());`. Predict before running.

The completed computation returns its value; no cancellation took place.

### Пояснение (Русский)
Успешная отмена переводит Future в cancelled terminal state. get выбрасывает CancellationException. A относится к прерыванию ожидающего; B предполагает обычный возврат; D относится к сбою вычисления, не отмене.

Замени `f.cancel(false);f.get();` на `f.run();System.out.print(f.get());`. Сначала предскажи результат.

Завершённое вычисление возвращает значение; отмены не было.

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

Try replacing `f.run();System.out.print(f.resultNow());` with `System.out.print(f.resultNow());`. Predict before running.

resultNow neither starts nor waits for an unfinished task.

### Пояснение (Русский)
run успешно завершает с 3. resultNow получает успешный результат без ожидания. A предполагает null; B описывает состояние без успеха; C считает API (стандарт с Java 19) недоступным в 25.

Замени `f.run();System.out.print(f.resultNow());` на `System.out.print(f.resultNow());`. Сначала предскажи результат.

resultNow не запускает незавершённую задачу и не ожидает её.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J09-026

**Correct answer: A — IllegalStateException**

**Topic:** ExecutorService and Future · **Difficulty:** L3 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
resultNow requires an already successfully completed computation. This task is unstarted; it does not wait or run it, so IllegalStateException. B describes timed get; C assumes cancellation; D assumes computation has executed.

Try replacing `f.resultNow();` with `f.run();System.out.print(f.resultNow());`. Predict before running.

After run completes successfully, resultNow can retrieve the value without waiting.

### Пояснение (Русский)
resultNow требует уже успешно завершённого вычисления. Задача не запущена; метод не ждёт и не запускает её, возникает IllegalStateException. B описывает timed get; C предполагает отмену; D предполагает выполнение.

Замени `f.resultNow();` на `f.run();System.out.print(f.resultNow());`. Сначала предскажи результат.

После успешного run метод resultNow получает значение без ожидания.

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

Try replacing `e.shutdown();e.submit(()->1);` with `System.out.print(e.submit(()->1).get());`. Predict before running.

Before shutdown the executor accepts the task and get observes its successful result.

### Пояснение (Русский)
После shutdown executor не принимает новые задачи. submit синхронно отклоняет задачу через RejectedExecutionException, не создаёт успешный Future. A игнорирует отказ; C предполагает отмену Future; D предполагает запуск и сбой задачи.

Замени `e.shutdown();e.submit(()->1);` на `System.out.print(e.submit(()->1).get());`. Сначала предскажи результат.

До shutdown исполнитель принимает задачу, get получает её успешный результат.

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

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 AtomicInteger (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicInteger.html)

### Explanation (English)
The current value 2 matches expected 2, so compareAndSet atomically stores 5 and returns true. A assumes failed comparison; B assumes success without update; C assumes failure with update. The subsequent get observes 5.

### Пояснение (Русский)
Текущее 2 совпадает с ожидаемым 2, compareAndSet атомарно записывает 5 и возвращает true. A предполагает неудачное сравнение; B — успех без записи; C — неудачу с записью. Последующий get наблюдает 5.

**Verification expectation:** "true:5"; normal completion.

---

## OCP25-J09-047

**Correct answer: A — false:2**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 AtomicInteger (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicInteger.html)

### Explanation (English)
Expected 3 does not match current 2. compareAndSet returns false and performs no update, so get returns 2. B ignores the mismatch; C assumes a failed CAS still writes; D assumes successful comparison without writing.

### Пояснение (Русский)
Ожидаемое 3 не совпадает с текущим 2. compareAndSet возвращает false без записи, get=2. B игнорирует несовпадение; C предполагает запись при неуспешном CAS; D предполагает успех без записи.

**Verification expectation:** "false:2"; normal completion.

---

## OCP25-J09-048

**Correct answer: A, C, E — Both joins complete before the final read.; The output is 200.; Each incrementAndGet is atomic.**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** Java SE 25 AtomicInteger (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicInteger.html)

### Explanation (English)
Two threads perform 100 atomic incrementAndGet calls each on the same object. Every call contributes one update; both joins finish before the final read. A,C,E true. B invents an extra lock requirement for individual atomic increments; D applies a non-atomic read-modify-write race to an atomic operation. Scheduling changes order, not the final sum.

### Пояснение (Русский)
Два потока выполняют по 100 атомарных incrementAndGet одного объекта. Каждый вызов добавляет одно обновление; оба join завершаются до финального чтения. A,C,E верны. B придумывает дополнительное требование lock для отдельных инкрементов; D переносит гонку неатомарного read-modify-write на атомарную операцию. Планирование меняет порядок, не итоговую сумму.

**Verification expectation:** "200"; normal completion.

---

## OCP25-J09-049

**Correct answer: B — 200**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L4 · **Reference:** JLS17.4.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.4.5)

### Explanation (English)
inc is static synchronized, so both callers acquire the same Test.class monitor. The n++ operations are mutually exclusive; 200 increments complete, and join publishes them to main. A wrongly demands volatile despite monitor mutual exclusion and join publication; C,D assume lost updates despite common locking. Synchronizing different objects would not give this protection.

### Пояснение (Русский)
inc — static synchronized, оба вызывающих захватывают один монитор Test.class. Операции n++ взаимно исключены; 200 инкрементов завершаются, join публикует их main. A ошибочно требует volatile вопреки monitor mutual exclusion и публикации join; C,D предполагают потерю обновлений вопреки общему lock. Синхронизация разных объектов не дала бы такой защиты.

**Verification expectation:** "200"; normal completion.

---

## OCP25-J09-050

**Correct answer: C — 3**

**Topic:** Synchronization, Locks and Atomic Types · **Difficulty:** L2 · **Reference:** Java SE 25 LongAdder (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/LongAdder.html)

### Explanation (English)
The add(2) and increment calls complete before sum is evaluated in the same thread; the total is 3. A omits add; D omits increment; B rejects valid methods. Under concurrent updates sum is not a linearizable snapshot, but no concurrent updates occur here.

### Пояснение (Русский)
add(2) и increment завершаются до sum в том же потоке; итог 3. A пропускает add; D — increment; B отклоняет методы. При конкурентных обновлениях sum не линеаризуемый снимок, но здесь их нет.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J09-051

**Correct answer: D — NullPointerException**

**Topic:** Concurrent collections · **Difficulty:** L2 · **Reference:** Java SE 25 ConcurrentHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### Explanation (English)
ConcurrentHashMap forbids null values. The type system allows the null reference as an Integer argument, but put rejects it at runtime with NullPointerException. A applies HashMap behavior; B names the wrong exception; C confuses direct put with computeIfAbsent returning null.

### Пояснение (Русский)
ConcurrentHashMap запрещает null-значения. Типизация допускает null как аргумент Integer, но put отклоняет его при выполнении через NullPointerException. A применяет поведение HashMap; B называет другой тип; C путает прямой put с computeIfAbsent, возвращающим null.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J09-052

**Correct answer: D — NullPointerException**

**Topic:** Concurrent collections · **Difficulty:** L2 · **Reference:** Java SE 25 ConcurrentHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### Explanation (English)
The map also forbids null keys, even though null is assignment-compatible with String. put throws NullPointerException. A assumes HashMap-like null-key support; B names the wrong exception; C invents an exception to the null-key prohibition.

### Пояснение (Русский)
Map также запрещает null-ключи, хотя null совместим с String по присваиванию. put выбрасывает NullPointerException. A предполагает поддержку null как в HashMap; B называет другой тип; C придумывает исключение из запрета null-ключей.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J09-053

**Correct answer: A — null:1:1**

**Topic:** Concurrent collections · **Difficulty:** L3 · **Reference:** Java SE 25 ConcurrentHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### Explanation (English)
First putIfAbsent installs x=1 and returns null because no prior mapping exists. The second returns existing 1 without replacing it; get reads 1. B assumes replacement; C returns new rather than previous values; D confuses a null absence sentinel with inserting a null value.

### Пояснение (Русский)
Первый putIfAbsent устанавливает x=1 и возвращает null, поскольку прежнего отображения нет. Второй возвращает существующее 1 без замены; get читает 1. B предполагает замену; C возвращает новые значения вместо прежних; D путает null-маркер отсутствия с записью null.

**Verification expectation:** "null:1:1"; normal completion.

---

## OCP25-J09-054

**Correct answer: B — false**

**Topic:** Concurrent collections · **Difficulty:** L3 · **Reference:** Java SE 25 ConcurrentHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### Explanation (English)
For absent x the mapping function returns null. computeIfAbsent interprets this as no mapping to install, so containsKey is false. A rejects a compatible lambda; C assumes a null mapping is stored; D applies direct put(null value) behavior to the compute contract.

### Пояснение (Русский)
Для отсутствующего x mapping function возвращает null. computeIfAbsent трактует это как отсутствие отображения для установки, containsKey=false. A отклоняет совместимую lambda; C предполагает хранение null; D переносит поведение прямого put(null value) на контракт compute.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-055

**Correct answer: C — false**

**Topic:** Concurrent collections · **Difficulty:** L3 · **Reference:** Java SE 25 ConcurrentHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### Explanation (English)
x initially maps to 1. compute passes the existing value to the remapping function; a null result removes the mapping. containsKey is false. A assumes direct put semantics; B rejects the compatible BiFunction; D assumes no change or a stored null value.

### Пояснение (Русский)
x первоначально отображён в 1. compute передаёт существующее значение remapping function; null-результат удаляет отображение. containsKey=false. A предполагает семантику прямого put; B отклоняет BiFunction; D предполагает отсутствие изменений или запись null.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-056

**Correct answer: C — false:1**

**Topic:** Concurrent collections · **Difficulty:** L3 · **Reference:** Java SE 25 ConcurrentHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### Explanation (English)
The conditional replace(key,old,new) checks current value 1 against expected 2. The mismatch prevents update and returns false; get still reads 1. A writes despite failed comparison; B reports success without a matching old value; D ignores the mismatch entirely.

### Пояснение (Русский)
Условный replace(key,old,new) сравнивает текущее 1 с ожидаемым 2. Несовпадение запрещает запись, возвращается false, get=1. A пишет при неуспехе; B сообщает успех без совпадения; D полностью игнорирует несовпадение.

**Verification expectation:** "false:1"; normal completion.

---

## OCP25-J09-057

**Correct answer: A, D — The iterator observes a creation-time snapshot.; The output is [1, 2].**

**Topic:** Concurrent collections · **Difficulty:** L4 · **Reference:** Java SE 25 CopyOnWriteArrayList (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CopyOnWriteArrayList.html)

### Explanation (English)
The iterator is created while the backing array contains [1,2]. add(3) publishes a new array for the list, while the iterator keeps its original snapshot; forEachRemaining copies only 1,2. A,D true; B assumes fail-fast behavior; C incorrectly allows iterator removal; E assumes live-view semantics.

### Пояснение (Русский)
Итератор создан при массиве [1,2]. add(3) публикует новый массив для списка, итератор сохраняет прежний snapshot; forEachRemaining копирует только 1,2. A,D верны; B предполагает fail-fast; C ошибочно допускает iterator removal; E предполагает live view.

**Verification expectation:** "[1, 2]"; normal completion.

---

## OCP25-J09-058

**Correct answer: A — UnsupportedOperationException**

**Topic:** Concurrent collections · **Difficulty:** L3 · **Reference:** Java SE 25 CopyOnWriteArrayList (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CopyOnWriteArrayList.html)

### Explanation (English)
Even after a successful next, this snapshot iterator does not support remove. It throws UnsupportedOperationException. B assumes ordinary mutable iterator semantics; C expects fail-fast without a concurrent modification; D confuses the unsupported operation with a missing prior next.

### Пояснение (Русский)
Даже после успешного next snapshot-итератор не поддерживает remove. Возникает UnsupportedOperationException. B предполагает обычный mutable iterator; C ожидает fail-fast без изменения; D путает неподдерживаемую операцию с отсутствием предшествующего next.

**Verification expectation:** "" then UnsupportedOperationException.

---

## OCP25-J09-059

**Correct answer: B — false:1**

**Topic:** Concurrent collections · **Difficulty:** L2 · **Reference:** Java SE 25 CopyOnWriteArrayList (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CopyOnWriteArrayList.html)

### Explanation (English)
addIfAbsent checks equality against existing elements. Integer 1 is already present, so it does not append and returns false; size stays 1. A reports success despite no addition; C adds a duplicate; D grows the list while reporting failure.

### Пояснение (Русский)
addIfAbsent проверяет равенство существующим элементам. Integer 1 уже есть, добавления нет, возвращается false, size=1. A сообщает успех без добавления; C добавляет дубль; D увеличивает список при сообщении неуспеха.

**Verification expectation:** "false:1"; normal completion.

---

## OCP25-J09-060

**Correct answer: B — true:false**

**Topic:** Concurrent collections · **Difficulty:** L3 · **Reference:** Java SE 25 ArrayBlockingQueue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ArrayBlockingQueue.html)

### Explanation (English)
Capacity is one. The first offer inserts 1 and returns true. The second sees full capacity and returns false without blocking. A describes add on a full queue; C ignores the capacity; D assumes even the empty queue rejects insertion.

### Пояснение (Русский)
Ёмкость один. Первый offer добавляет 1 и возвращает true. Второй видит заполнение и возвращает false без блокировки. A описывает add при заполнении; C игнорирует ёмкость; D считает, что даже пустая очередь отклоняет вставку.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J09-061

**Correct answer: C — IllegalStateException**

**Topic:** Concurrent collections · **Difficulty:** L2 · **Reference:** Java SE 25 ArrayBlockingQueue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ArrayBlockingQueue.html)

### Explanation (English)
The first add fills the only slot. Unlike offer, add reports full capacity by throwing IllegalStateException; it does not wait. A describes interruptible put; B rejects legal calls; D assumes silent rejection.

### Пояснение (Русский)
Первый add заполняет единственное место. В отличие от offer, add сообщает о заполнении через IllegalStateException, не ждёт. A описывает interruptible put; B отклоняет допустимые вызовы; D предполагает молчаливый отказ.

**Verification expectation:** "" then IllegalStateException.

---

## OCP25-J09-062

**Correct answer: D — null**

**Topic:** Concurrent collections · **Difficulty:** L3 · **Reference:** Java SE 25 BlockingQueue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/BlockingQueue.html)

### Explanation (English)
The empty queue has no element. Timed poll with zero timeout returns null if unavailable; it does not throw TimeoutException. A confuses zero-timeout poll with blocking take; B transfers Future.get timeout behavior to poll; C assumes an external interrupt contrary to the premise.

### Пояснение (Русский)
В пустой очереди нет элемента. Timed poll с нулевым таймаутом возвращает null, не выбрасывает TimeoutException. A путает poll с нулевым таймаутом и блокирующий take; B переносит таймаут Future.get на poll; C предполагает внешнее прерывание вопреки условиям.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-063

**Correct answer: A — 1**

**Topic:** Concurrent collections · **Difficulty:** L2 · **Reference:** Java SE 25 LinkedBlockingQueue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/LinkedBlockingQueue.html)

### Explanation (English)
put inserts 1 into the available queue. take removes and returns that element without needing another producer. B confuses take with empty poll; C assumes an interrupt contrary to the premise; D ignores the declared throws Exception.

### Пояснение (Русский)
put вставляет 1 в доступную очередь. take извлекает этот элемент без другого producer. B путает take с empty poll; C предполагает прерывание вопреки условиям; D игнорирует throws Exception.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-064

**Correct answer: A — 2:1**

**Topic:** Concurrent collections · **Difficulty:** L2 · **Reference:** Java SE 25 ConcurrentLinkedQueue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentLinkedQueue.html)

### Explanation (English)
This queue is FIFO: 2 is offered first, then 1. Each poll removes the head, so outputs are 2 and 1. B applies priority ordering; C treats poll as peek; D invents an empty result despite the completed offers.

### Пояснение (Русский)
Очередь FIFO: сначала offer(2), затем offer(1). Каждый poll удаляет голову, результаты 2 и 1. B применяет приоритетный порядок; C трактует poll как peek; D придумывает пустой результат после завершённых offer.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J09-065

**Correct answer: B — 1:2**

**Topic:** Concurrent collections · **Difficulty:** L2 · **Reference:** Java SE 25 PriorityBlockingQueue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/PriorityBlockingQueue.html)

### Explanation (English)
Without a comparator, natural ordering of Integer controls priority. The least element 1 is taken first, then 2. C applies FIFO insertion order; D assumes take does not remove; A ignores the valid API and throws declaration.

### Пояснение (Русский)
Без comparator естественный порядок Integer задаёт приоритет. Сначала извлекается наименьший 1, затем 2. C применяет FIFO; D считает take не удаляющим; A игнорирует API и throws.

**Verification expectation:** "1:2"; normal completion.

---

## OCP25-J09-066

**Correct answer: C — true:NEW**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
ofVirtual().unstarted creates a virtual Thread but does not schedule it. isVirtual=true and state=NEW. A confuses platform and virtual builders; B assumes Java 25 lacks the API; D confuses unstarted with start.

### Пояснение (Русский)
ofVirtual().unstarted создаёт virtual Thread без запуска. isVirtual=true, state=NEW. A путает platform и virtual builder; B считает API отсутствующим в Java 25; D путает unstarted со start.

**Verification expectation:** "true:NEW"; normal completion.

---

## OCP25-J09-067

**Correct answer: D — false**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L1 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
ofPlatform explicitly constructs a platform-thread builder; its unstarted result is not virtual. A ignores the selected builder; B conflates the builder-selected thread kind with carrier identity; C invents an unsupported-operation failure.

### Пояснение (Русский)
ofPlatform явно выбирает builder platform thread; его unstarted-результат не virtual. A игнорирует выбор builder; B путает выбранный builder тип потока с carrier identity; C придумывает UnsupportedOperationException.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-068

**Correct answer: D — true**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
startVirtualThread starts a virtual thread for the task. Inside the lambda, currentThread identifies the virtual thread, not its platform carrier; join waits for completion. D true; A confuses carrier and virtual identity; B ignores the completed task; C assumes preview is required.

### Пояснение (Русский)
startVirtualThread запускает virtual thread для задачи. Внутри lambda currentThread обозначает virtual thread, не его platform carrier; join ждёт. D true; A путает carrier и identity; B игнорирует выполненную задачу; C предполагает preview.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-069

**Correct answer: B, E — The virtual thread is a daemon.; The rule applies even before start.**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
Virtual threads are always daemon, even before start. B,E true; A ignores the stable API; C wrongly transfers platform-thread setDaemon flexibility to virtual threads; D incorrectly makes daemon status depend on carriers.

### Пояснение (Русский)
Virtual threads всегда daemon, даже до start. B,E верны; A игнорирует стабильный API; C переносит гибкость setDaemon platform thread на virtual thread; D ошибочно связывает daemon-статус с carrier.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-070

**Correct answer: B — IllegalArgumentException**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
Virtual thread daemon status cannot become false. setDaemon(false) throws the specified IllegalArgumentException even before start. A names the wrong exception; C assumes ignored setter; D applies the live-platform-thread lifecycle restriction rather than the virtual-thread rule.

### Пояснение (Русский)
Daemon-статус virtual thread не может стать false. setDaemon(false) выбрасывает указанный IllegalArgumentException даже до start. A называет другой тип; C предполагает игнорирование setter; D применяет lifecycle-ограничение живого platform thread вместо правила virtual thread.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J09-071

**Correct answer: C — 5**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
Virtual-thread priority is fixed at Thread.NORM_PRIORITY=5. MAX_PRIORITY is a valid argument but changing priority has no effect. A expects minimum; B assumes a valid value is rejected; D applies platform-thread priority changes.

### Пояснение (Русский)
Приоритет virtual thread фиксирован Thread.NORM_PRIORITY=5. MAX_PRIORITY — допустимый аргумент, но изменение не действует. A ожидает минимум; B считает допустимое значение отклонённым; D применяет изменение приоритета platform thread.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J09-072

**Correct answer: C — true**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L2 · **Reference:** Java SE 25 Executors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Executors.html)

### Explanation (English)
newVirtualThreadPerTaskExecutor starts a virtual thread for each submitted task. The Callable observes currentThread.isVirtual=true; get retrieves that value. A assumes API unavailable; B assumes shutdown despite a fresh executor; D confuses virtual task with carrier.

### Пояснение (Русский)
newVirtualThreadPerTaskExecutor запускает virtual thread для каждой задачи. Callable наблюдает currentThread.isVirtual=true, get получает значение. A считает API отсутствующим; B предполагает shutdown свежего executor; D путает virtual task и carrier.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J09-073

**Correct answer: D — false**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L3 · **Reference:** Java SE 25 Executors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Executors.html)

### Explanation (English)
The per-task executor creates distinct virtual Thread objects for the two submissions. The futures retain those references; == is false even if a platform carrier is reused. A assumes pooling of virtual Thread objects; B incorrectly makes virtual Thread identity depend on carrier reuse; C invents task failure.

### Пояснение (Русский)
Per-task executor создаёт разные объекты virtual Thread для двух задач. Future сохраняют ссылки; == false даже при повторном использовании carrier. A предполагает пул объектов virtual Thread; B ошибочно связывает identity virtual Thread с повторным использованием carrier; C придумывает сбой задачи.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-074

**Correct answer: A — v**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The builder sets the virtual thread's name to v and start runs the task in that thread. currentThread().getName returns v; join waits. B would describe caller execution; C ignores the task; D assumes virtual threads cannot be named.

### Пояснение (Русский)
Builder устанавливает имя virtual thread v, start выполняет задачу в нём. currentThread().getName возвращает v, join ждёт. B описывает выполнение вызывающим; C игнорирует задачу; D считает virtual thread безымянным по необходимости.

**Verification expectation:** "v"; normal completion.

---

## OCP25-J09-075

**Correct answer: B — null**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L3 · **Reference:** Java SE 25 ThreadLocal (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ThreadLocal.html)

### Explanation (English)
ThreadLocal.set stores 7 for main only. A newly started virtual thread has its own ThreadLocal mapping; the default initialValue is null. The Integer result is printed as an object, so the text is null. A assumes unboxing, but print(Object) is selected before unboxing is considered; C assumes inheritance; D assumes primitive default zero.

### Пояснение (Русский)
ThreadLocal.set хранит 7 только для main. Новый virtual thread имеет собственное отображение ThreadLocal; initialValue по умолчанию null. Integer печатается как объект, текст null. A предполагает unboxing, но print(Object) выбирается до рассмотрения распаковки; C предполагает наследование; D предполагает primitive default zero.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-076

**Correct answer: B — 7**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L3 · **Reference:** Java SE 25 InheritableThreadLocal (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/InheritableThreadLocal.html)

### Explanation (English)
The main thread stores 7 in an InheritableThreadLocal. The builder explicitly enables inheritance when creating the child; the default childValue passes the parent value, so get returns 7. A assumes null or unboxing despite the inherited Integer value; C ignores inheritance; D assumes primitive zero. Inheritable does not mean a live shared mapping.

### Пояснение (Русский)
Main хранит 7 в InheritableThreadLocal. Builder явно включает наследование при создании child; childValue по умолчанию передаёт значение родителя, get=7. A предполагает null или распаковку вопреки унаследованному Integer; C игнорирует наследование; D предполагает primitive zero. Inheritable не означает общее живое отображение.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J09-077

**Correct answer: C — null**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L3 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The builder disables inheritance of inheritable thread-local values. The child has no inherited mapping; the default initialValue is null, printed as text. A assumes primitive zero; B assumes unboxing rather than the earlier-applicable print(Object) overload; D ignores disabled inheritance.

### Пояснение (Русский)
Builder отключает наследование inheritable thread-local. У child нет унаследованного отображения; initialValue по умолчанию null, печатается текст. A предполагает primitive zero; B предполагает unboxing вместо раньше применимой print(Object); D игнорирует отключение наследования.

**Verification expectation:** "null"; normal completion.

---

## OCP25-J09-078

**Correct answer: D — IllegalThreadStateException**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L2 · **Reference:** Java SE 25 Thread (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html)

### Explanation (English)
The one-start rule also applies to virtual threads. After start and join, t is terminated; starting the same object again throws IllegalThreadStateException. A assumes reuse; B names the wrong failure; C mistakes lifecycle checking for compilation.

### Пояснение (Русский)
Правило одного start действует и для virtual threads. После start и join t завершён; повторный start того же объекта выбрасывает IllegalThreadStateException. A предполагает повторное использование; B называет другой тип; C путает lifecycle-проверку с компиляцией.

**Verification expectation:** "" then IllegalThreadStateException.

---

## OCP25-J09-079

**Correct answer: B, D — The output is A.; The binding is accessible inside the run scope.**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L4 · **Reference:** Java SE 25 ScopedValue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ScopedValue.html)

### Explanation (English)
where binds KEY to A for the dynamic extent of run. Inside the lambda KEY.get returns A. B,D true. A incorrectly requires preview in 25; C incorrectly treats Java 21 preview as final; E incorrectly extends the binding beyond scope exit. ScopedValue is final in Java 25, JEP 506.

### Пояснение (Русский)
where связывает KEY с A на динамическую область run. Внутри lambda KEY.get возвращает A. B,D верны. A ошибочно требует preview в 25; C считает preview Java 21 стабильным; E ошибочно продлевает привязку после выхода. ScopedValue стабилен в Java 25, JEP 506.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J09-080

**Correct answer: A — false**

**Topic:** Virtual threads and Java 21–25 · **Difficulty:** L3 · **Reference:** Java SE 25 ScopedValue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ScopedValue.html)

### Explanation (English)
The run scope completes; its binding is removed, and there is no outer binding for KEY in this fixture. isBound returns false. B assumes persistent assignment; C treats a final Java 25 API as unavailable; D confuses isBound with get on an unbound key.

### Пояснение (Русский)
Область run завершается; привязка снимается, внешней привязки KEY в примере нет. isBound=false. B предполагает постоянное присваивание; C считает стабильный Java 25 API недоступным; D путает isBound с get для несвязанного ключа.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J09-081

**Correct answer: B, E — The worker's actions happen-before successful join return.; The output is 7.**

**Topic:** Expert concurrency traps · **Difficulty:** L4 · **Reference:** JLS17.4.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.4.5)

### Explanation (English)
The worker writes x=7. Successful join establishes a happens-before edge from all its actions to main's subsequent read; with no competing writes main sees 7. B,E true; A demands unnecessary volatile; C confuses visibility with atomic increment; D denies join's publication guarantee.

### Пояснение (Русский)
Worker пишет x=7. Успешный join устанавливает happens-before от всех его действий к последующему чтению main; без конкурирующих записей main видит 7. B,E верны; A требует лишний volatile; C путает видимость с атомарным инкрементом; D отрицает гарантию публикации join.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J09-082

**Correct answer: C — 9**

**Topic:** Expert concurrency traps · **Difficulty:** L4 · **Reference:** JLS17.4.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.4.5)

### Explanation (English)
main writes x=9 before t.start. A call to start happens-before every action in the started thread, and program order connects the write to start. Thus worker reads 9. A,D ignore safe publication; B wrongly rejects access to the static field. No volatile is needed for this one-way publication.

### Пояснение (Русский)
Main пишет x=9 до t.start. Вызов start happens-before всех действий запущенного потока, program order соединяет запись со start. Worker читает 9. A,D игнорируют безопасную публикацию; B отклоняет доступ к static field. Volatile для этой односторонней публикации не нужен.

**Verification expectation:** "9"; normal completion.

---

## OCP25-J09-083

**Correct answer: D — 4**

**Topic:** Expert concurrency traps · **Difficulty:** L4 · **Reference:** Java SE 25 Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
The task writes x=4 before it completes. Future.get returning successfully establishes a memory-consistency edge from task actions to subsequent caller actions. main therefore reads 4. A,B ignore that edge; C rejects a legal Runnable block and declared checked exceptions. This is not a guarantee for a read performed before get.

### Пояснение (Русский)
Задача пишет x=4 до завершения. Успешный Future.get устанавливает memory-consistency edge от действий задачи к последующим действиям вызывающего. Main читает 4. A,B игнорируют edge; C отклоняет допустимый Runnable-блок и throws. Для чтения до get такой гарантии нет.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J09-084

**Correct answer: B, D — The output is 6.; The write before countDown is visible after successful await.**

**Topic:** Expert concurrency traps · **Difficulty:** L4 · **Reference:** Java SE 25 CountDownLatch (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CountDownLatch.html)

### Explanation (English)
Worker writes x=6 then countDown. Actions before countDown happen-before actions after successful await; join also publishes termination here. B,D true. A demands unnecessary volatile; C confuses latch release with full thread termination; E wrongly treats a one-shot latch as resettable. Removing join here would still publish x through await.

### Пояснение (Русский)
Worker пишет x=6, затем countDown. Действия до countDown happen-before действий после успешного await; join здесь дополнительно публикует завершение. B,D верны. A требует лишний volatile; C путает освобождение latch с завершением потока; E считает одноразовый latch сбрасываемым. Без join x всё равно публиковался бы через await.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J09-085

**Correct answer: A — 0**

**Topic:** Expert concurrency traps · **Difficulty:** L2 · **Reference:** Java SE 25 CountDownLatch (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CountDownLatch.html)

### Explanation (English)
Count starts at 1. The first countDown reduces it to zero; subsequent calls have no effect. A correct; B assumes negative count; C ignores the first decrement; D assumes extra countDown is prohibited. A CountDownLatch cannot be reset.

### Пояснение (Русский)
Счётчик начинается с 1. Первый countDown уменьшает до нуля; дальнейшие вызовы не действуют. A верно; B предполагает отрицательный счётчик; C игнорирует первое уменьшение; D считает лишний countDown запрещённым. CountDownLatch не сбрасывается.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J09-086

**Correct answer: B — true:false**

**Topic:** Expert concurrency traps · **Difficulty:** L3 · **Reference:** Java SE 25 Semaphore (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Semaphore.html)

### Explanation (English)
One permit is available. The first tryAcquire succeeds and consumes it; the second immediately fails. The later release restores one permit but does not affect the already printed true:false. A assumes lock-ownership checks; C assumes unlimited acquisition; D ignores the available first permit.

Try replacing `new Semaphore(1)` with `new Semaphore(2)`. Predict before running.

Both nonblocking acquisitions succeed with two permits; release adds one permit.

### Пояснение (Русский)
Доступно одно разрешение. Первый tryAcquire успешен и потребляет его; второй сразу неуспешен. Последующий release восстанавливает разрешение, но не меняет уже выведенное true:false. A предполагает ownership-проверку; C считает захват неограниченным; D игнорирует первое разрешение.

Замени `new Semaphore(1)` на `new Semaphore(2)`. Сначала предскажи результат.

При двух разрешениях оба неблокирующих захвата успешны; release добавляет одно разрешение.

**Verification expectation:** "true:false"; normal completion.

---

## OCP25-J09-087

**Correct answer: C — 1**

**Topic:** Expert concurrency traps · **Difficulty:** L3 · **Reference:** Java SE 25 Semaphore (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Semaphore.html)

### Explanation (English)
Unlike ReentrantLock, Semaphore permits are not owned by particular threads. release increases the permit count even without a matching acquire in the caller. C=1; A applies monitor ownership rules; B assumes unmatched release is forbidden; D ignores the increment. Applications must maintain their own permit-balance discipline.

### Пояснение (Русский)
В отличие от ReentrantLock, разрешения Semaphore не принадлежат конкретным потокам. release увеличивает счётчик даже без соответствующего acquire у вызывающего. C=1; A применяет monitor ownership; B считает unmatched release запрещённым; D игнорирует увеличение. Приложение само соблюдает баланс разрешений.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J09-088

**Correct answer: C — 6**

**Topic:** Expert concurrency traps · **Difficulty:** L2 · **Reference:** Java SE 25 CompletableFuture (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html)

### Explanation (English)
completedFuture supplies 2. thenApply transforms successful completion into 2*3=6, producing another future. join returns 6. A confuses join with checked get failure; B rejects a valid lambda; D ignores the transformation.

Try replacing `thenApply(x->x*3)` with `thenCompose(x->CompletableFuture.completedFuture(x*4))`. Predict before running.

thenCompose flattens the returned stage, so join returns the Integer 8 rather than a nested future.

### Пояснение (Русский)
completedFuture предоставляет 2. thenApply преобразует успешное завершение в 2*3=6, создавая другой future. join возвращает 6. A путает join с checked-сбоем get; B отклоняет lambda; D игнорирует преобразование.

Замени `thenApply(x->x*3)` на `thenCompose(x->CompletableFuture.completedFuture(x*4))`. Сначала предскажи результат.

thenCompose разворачивает возвращённый этап, поэтому join возвращает Integer 8, а не вложенный Future.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J09-089

**Correct answer: D — IOException**

**Topic:** Expert concurrency traps · **Difficulty:** L3 · **Reference:** Java SE 25 CompletableFuture (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html)

### Explanation (English)
failedFuture records IOException as the exceptional completion. join throws CompletionException; catch handles that wrapper and prints its cause's simple name IOException. A describes get's wrapper; B prints the caught wrapper instead of its cause; C rejects a valid generic static call.

Try replacing `try{f.join();}catch(CompletionException e)` with `try{f.get();}catch(ExecutionException e)`. Predict before running.

get uses ExecutionException instead of CompletionException for this failed computation; the cause remains IOException.

### Пояснение (Русский)
failedFuture сохраняет IOException как exceptional completion. join выбрасывает CompletionException; catch обрабатывает обёртку и печатает простое имя cause IOException. A описывает обёртку get; B печатает саму обёртку вместо cause; C отклоняет generic static-вызов.

Замени `try{f.join();}catch(CompletionException e)` на `try{f.get();}catch(ExecutionException e)`. Сначала предскажи результат.

get использует ExecutionException вместо CompletionException для данного сбоя; причиной остаётся IOException.

**Verification expectation:** "IOException"; normal completion.

---

## OCP25-J09-090

**Correct answer: A, C, D — The printed invariant is true.; Lost updates are possible.; A final value of 200 is possible but not guaranteed.**

**Topic:** Expert concurrency traps · **Difficulty:** L5 · **Reference:** JLS17.4.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html#jls-17.4.5)

### Explanation (English)
Each volatile n++ reads n, adds one, and writes it back; the read and write are separate synchronization actions, not one atomic update. Two threads can read the same value and overwrite each other's increments. Each write is one greater than a previously read value, with at most 200 increment writes and no overflow, so after both joins the final value is positive and at most 200. Serial execution can produce 200. A,C,D true; B confuses volatile visibility/ordering with atomicity; E assumes one particular interleaving. Example: both read 0, both write 1, so two increments contributed only one. One passing probe checks the bound, not all interleavings or absence of lost updates.

Transfer exercise: replace the volatile counter with AtomicInteger, replace n++ with n.incrementAndGet(), and print n.get() after both joins. Predict the exact result. Each atomic increment contributes one update, so 200 is guaranteed under the stated assumptions. The original invariant is not a proof of atomicity.

### Пояснение (Русский)
Каждый volatile n++ читает n, прибавляет единицу и записывает назад; чтение и запись — отдельные synchronization actions, не одно атомарное обновление. Два потока могут прочитать одно значение и перезаписать инкременты друг друга. Каждая запись на единицу больше прочитанного значения, всего не более 200 записей и без переполнения, поэтому после обоих join итог положителен и не превышает 200. Последовательное выполнение может дать 200. A,C,D верны; B путает видимость/упорядочивание volatile с атомарностью; E предполагает одно чередование. Например: оба читают 0, оба пишут 1, два инкремента дали лишь единицу. Один успешный тест проверяет границу, не все interleaving и не отсутствие потерь.

Практика переноса: замени volatile-счётчик на AtomicInteger, n++ на n.incrementAndGet(), а после обоих join выведи n.get(). Предскажи точное значение. Каждый атомарный инкремент учитывается, поэтому при заданных условиях гарантировано 200. Исходный инвариант не доказывает атомарность.

**Verification expectation:** "true"; normal completion.
