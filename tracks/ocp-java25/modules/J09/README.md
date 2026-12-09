# J09 — Concurrency and virtual threads

90 original Java 25 questions, no preview. No assumption about arbitrary scheduling. Runtime checks establish observations/invariants, not proofs of all possible interleavings.

## Threads
EN: Thread.start schedules a distinct thread; a platform Thread.run called directly is an ordinary method call. A thread starts only once. join establishes visibility after termination. Runnable returns void and cannot declare checked exceptions; Callable returns a result and may throw. interrupt is cooperative; interrupted clears current status, isInterrupted does not. sleep does not release monitors.
RU: Thread.start запускает отдельный поток; прямой run платформенного потока — обычный вызов. Поток запускается один раз. join обеспечивает видимость после завершения. Runnable возвращает void без checked exceptions; Callable возвращает результат и может выбрасывать исключение. Interrupt кооперативен; interrupted очищает текущий флаг, isInterrupted нет. sleep не освобождает мониторы.

## Executors
EN: submit returns a Future; Callable result, Runnable null or supplied result. get can block; task failure is wrapped in ExecutionException, cancellation in CancellationException; timed get can time out without cancelling. resultNow requires success. shutdown does not wait, close normally does. invokeAll returns futures in input order. Do not infer completion order from submission order.
RU: submit возвращает Future; результат Callable, null или заданный для Runnable. get может блокировать; сбой оборачивается ExecutionException, отмена — CancellationException; timed get может истечь без отмены. resultNow требует успеха. shutdown не ждёт, close обычно ждёт. invokeAll возвращает Future во входном порядке. Не выводите порядок завершения из порядка отправки.

## Locks and JMM
EN: An instance synchronized method locks this, static synchronized locks the declaring Class. Monitors and ReentrantLock are reentrant; monitor exit occurs even on exceptions. wait requires ownership, releases the target monitor and reacquires it; spurious wakeups require a condition loop. notify requires ownership and is not immediate transfer of the lock. Lock/unlock should use finally. Volatile visibility is not atomic read-modify-write; n++ is not atomic. AtomicInteger operations provide atomic updates. LongAdder.sum is not an atomic snapshot under concurrent updates.
RU: Instance synchronized захватывает this, static synchronized — Class объявления. Мониторы и ReentrantLock реентерабельны; монитор освобождается даже при исключении. wait требует владения, освобождает целевой монитор и захватывает снова; ложные пробуждения требуют цикла условия. notify требует владения и не передаёт lock немедленно. Lock/unlock используют finally. Volatile-видимость не атомарность read-modify-write; n++ не атомарен. AtomicInteger предоставляет атомарные обновления. LongAdder.sum не атомарный снимок при конкурентных изменениях.

## Concurrent collections
EN: ConcurrentHashMap rejects null; atomic conditional operations and compute are preferable to compound get/put. CopyOnWriteArrayList iterators observe a snapshot and reject mutation. BlockingQueue offer/add/put and poll/remove/take differ in capacity/empty handling. Priority queues remove by priority, not FIFO.
RU: ConcurrentHashMap запрещает null; атомарные условные операции и compute предпочтительнее составного get/put. Итераторы CopyOnWriteArrayList видят снимок и запрещают мутации. BlockingQueue offer/add/put и poll/remove/take различаются обработкой ёмкости/пустоты. Приоритетные очереди удаляют по приоритету, не FIFO.

## Virtual threads
EN: Virtual threads became final in Java 21 (JEP 444). They are daemon threads, fixed normal priority, support thread locals, and are suitable for high-concurrency blocking tasks, not automatically faster CPU computation. Use per-task executors rather than pooling virtual threads. JEP 491 (Java 24) removes monitor-related pinning in most cases; native/foreign calls may still pin. Java 25 ScopedValue is final (JEP 506); Structured Concurrency is preview (JEP 505) and is not assumed to be exam scope. No preview in the bank.
RU: Виртуальные потоки стабильны с Java 21 (JEP 444). Они daemon, с фиксированным нормальным приоритетом, поддерживают thread locals и подходят для высокой конкурентности блокирующих задач, не автоматически ускоряют CPU. Используйте per-task executor вместо пула виртуальных потоков. JEP 491 (Java 24) устраняет monitor-related pinning в большинстве случаев; native/foreign вызовы могут по-прежнему закреплять поток. ScopedValue стабилен в Java 25 (JEP 506); Structured Concurrency preview (JEP 505), экзаменационный scope не предполагается. Банк без preview.

## Expert
EN: Start, successful join, Future.get, countDown/await, matching monitor release/acquire and volatile write/read provide specified happens-before relationships. Sleep and yield do not establish such edges. Latch is one-shot; semaphore permits do not have ownership. CompletableFuture.join differs from get in failure wrapper. Never claim a race-free program merely because one test run succeeded.
RU: Start, успешный join, Future.get, countDown/await, соответствующие release/acquire монитора и volatile write/read дают определённые happens-before связи. Sleep/yield не создают таких рёбер. Latch одноразовый; semaphore permits не имеют владельца. CompletableFuture.join отличается от get обёрткой сбоя. Успешный единичный запуск не доказывает отсутствие гонки.

Study: [questions](questions.en.md) → [EN/RU answers](answers.en-ru.md); draw happens-before edges before reasoning about output.
References: [JLS 17](https://docs.oracle.com/javase/specs/jls/se25/html/jls-17.html), [Thread](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/Thread.html), [concurrent](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/package-summary.html), [ExecutorService](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ExecutorService.html), [JEP 444](https://openjdk.org/jeps/444), [JEP 491](https://openjdk.org/jeps/491), [JEP 505](https://openjdk.org/jeps/505), [JEP 506](https://openjdk.org/jeps/506).
Status: AUTHORED; historical base CI GREEN on ed33143; expanded successor, independent review and official objectives pending.

Expanded bank: 78 single-answer and 12 multiple-answer questions; 97 executable cases. Historical runtime evidence is distinct from current revision. Independent review pending.

Historical J09 [90-case GREEN](https://github.com/alimbetov/ckad-dojo/actions/runs/48249097783). Expanded J09: 97 cases; the Java 21 comparison uses JDK25 --release 21, not a separate JDK21 runtime.
