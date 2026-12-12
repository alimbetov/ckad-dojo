# R5.3 retired J09 questions and explanations

Supplementary; original evidence is historical.

## OCP25-J09-002

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->{});t.start();t.join();System.out.print(t.getState());
}
}
```

- A. `RUNNABLE`
- B. `WAITING`
- C. `TERMINATED`
- D. `NEW`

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


## OCP25-J09-005

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->System.out.print(Thread.currentThread().getName()),"worker");t.start();t.join();
}
}
```

- A. `worker`
- B. `main`
- C. `No output`
- D. `Compilation fails`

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


## OCP25-J09-031

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();synchronized(l){System.out.print(Thread.holdsLock(l));}
}
}
```

- A. `true`
- B. `false`
- C. `IllegalMonitorStateException`
- D. `Compilation fails`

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

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();synchronized(l){}System.out.print(Thread.holdsLock(l));
}
}
```

- A. `false`
- B. `true`
- C. `IllegalMonitorStateException`
- D. `Compilation fails`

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


## OCP25-J09-034

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=null;synchronized(l){}
}
}
```

- A. `No output`
- B. `Compilation fails`
- C. `NullPointerException`
- D. `IllegalMonitorStateException`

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


## OCP25-J09-036

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();l.notify();
}
}
```

- A. `InterruptedException`
- B. `No output`
- C. `Compilation fails`
- D. `IllegalMonitorStateException`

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


## OCP25-J09-042

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var l=new ReentrantLock();l.unlock();
}
}
```

- A. `IllegalMonitorStateException`
- B. `No output`
- C. `InterruptedException`
- D. `Compilation fails`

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


## OCP25-J09-068

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.startVirtualThread(()->System.out.print(Thread.currentThread().isVirtual()));t.join();
}
}
```

- A. `false`
- B. `No output`
- C. `Compilation fails`
- D. `true`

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


## OCP25-J09-071

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofVirtual().unstarted(()->{});t.setPriority(Thread.MAX_PRIORITY);System.out.print(t.getPriority());
}
}
```

- A. `1`
- B. `IllegalArgumentException`
- C. `5`
- D. `10`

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


## OCP25-J09-074

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofVirtual().name("v").start(()->System.out.print(Thread.currentThread().getName()));t.join();
}
}
```

- A. `v`
- B. `main`
- C. `No output`
- D. `Compilation fails`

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

