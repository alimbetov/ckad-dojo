# J09 — 90 English questions

Java 25 standard mode; 78 single-answer and 12 multi-select; follow each instruction. Output means stdout. Assume no external interruption or resource exhaustion. Distinguish observations from guaranteed behavior.

## OCP25-J09-001

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->{});System.out.print(t.getState());
}
}
```

- A. `TERMINATED`
- B. `NEW`
- C. `RUNNABLE`
- D. `WAITING`

---

## OCP25-J09-002

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static int x,y;
public static void main(String[] args) throws Exception {
x=7;Thread t=new Thread(()->y=x+1);t.start();t.join();System.out.print(y);
}
}
```

- A. `8`
- B. `0 or 8`
- C. `7`
- D. `Compilation fails`

---

## OCP25-J09-003

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->{});t.start();t.join();t.start();
}
}
```

- A. `No output`
- B. `InterruptedException`
- C. `Compilation fails`
- D. `IllegalThreadStateException`

---

## OCP25-J09-004

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->System.out.print(Thread.currentThread().getName().equals("worker")),"worker");t.run();
}
}
```

- A. `The code fails compilation.`
- B. `The output is false.`
- C. `The output is true.`
- D. `Calling run directly here executes on the caller thread.`
- E. `A separate thread is started by run().`

---

## OCP25-J09-005

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static int x,y;
public static void main(String[] args) throws Exception {
x=5;try(var pool=Executors.newSingleThreadExecutor()){Future<?> f=pool.submit(()->{y=x*2;});f.get();System.out.print(y);}
}
}
```

- A. `0 or 10`
- B. `10`
- C. `5`
- D. `Compilation fails`

---

## OCP25-J09-006

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Runnable r=()->System.out.print("R");r.run();r.run();
}
}
```

- A. `Compilation fails`
- B. `RR`
- C. `R`
- D. `IllegalThreadStateException`

---

## OCP25-J09-007

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Runnable r=()->{return 1;};r.run();
}
}
```

- A. `No output`
- B. `ClassCastException`
- C. `Compilation fails`
- D. `1`

---

## OCP25-J09-008

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Callable<Integer> c=()->7;System.out.print(c.call());
}
}
```

- A. `Compilation fails`
- B. `ExecutionException`
- C. `7`
- D. `null`

---

## OCP25-J09-009

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Runnable r=()->{throw new IOException();};r.run();
}
}
```

- A. `IOException`
- B. `No output`
- C. `ExecutionException`
- D. `Compilation fails`

---

## OCP25-J09-010

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Callable<Integer> c=()->{throw new IOException("I");};c.call();
}
}
```

- A. `IOException`
- B. `ExecutionException`
- C. `No output`
- D. `Compilation fails`

---

## OCP25-J09-011

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->{});t.setDaemon(true);System.out.print(t.isDaemon());
}
}
```

- A. `Compilation fails`
- B. `true`
- C. `false`
- D. `IllegalThreadStateException`

---

## OCP25-J09-012

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->{});t.start();t.join();System.out.print(t.isAlive());
}
}
```

- A. `Compilation fails`
- B. `false`
- C. `true`
- D. `IllegalThreadStateException`

---

## OCP25-J09-013

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread.currentThread().interrupt();System.out.print(Thread.interrupted()+":"+Thread.interrupted());
}
}
```

- A. `false:false`
- B. `InterruptedException`
- C. `true:false`
- D. `true:true`

---

## OCP25-J09-014

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread.currentThread().interrupt();System.out.print(Thread.currentThread().isInterrupted()+":"+Thread.currentThread().isInterrupted());
}
}
```

- A. `true:false`
- B. `false:false`
- C. `InterruptedException`
- D. `true:true`

---

## OCP25-J09-015

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Thread.currentThread().interrupt();try{Thread.sleep(1);}catch(InterruptedException e){System.out.print(Thread.currentThread().isInterrupted());}
}
}
```

- A. `false`
- B. `true`
- C. `InterruptedException`
- D. `Compilation fails`

---

## OCP25-J09-016

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){Future<Integer> f=e.submit(()->42);System.out.print(f.get());}
}
}
```

- A. `42`
- B. `null`
- C. `ExecutionException`
- D. `Compilation fails`

---

## OCP25-J09-017

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){Future<?> f=e.submit((Runnable)()->{});System.out.print(f.get());}
}
}
```

- A. `Compilation fails`
- B. `null`
- C. `0`
- D. `ExecutionException`

---

## OCP25-J09-018

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){Future<String> f=e.submit(()->{},"OK");System.out.print(f.get());}
}
}
```

- A. `Compilation fails`
- B. `ExecutionException`
- C. `OK`
- D. `null`

---

## OCP25-J09-019

Which three statements are correct about the code? (Choose three.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){var f=e.submit(()->{throw new IOException("I");});try{f.get();}catch(ExecutionException x){System.out.print(x.getCause().getClass().getSimpleName());}}
}
}
```

- A. `The task failure is silently ignored.`
- B. `The task may throw a checked IOException.`
- C. `Future.get directly throws the original IOException.`
- D. `Future.get wraps the failure in ExecutionException.`
- E. `The printed cause class is IOException.`

---

## OCP25-J09-020

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
FutureTask<Integer> f=new FutureTask<>(()->1);System.out.print(f.isDone());
}
}
```

- A. `true`
- B. `CancellationException`
- C. `Compilation fails`
- D. `false`

---

## OCP25-J09-021

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
FutureTask<Integer> f=new FutureTask<>(()->1);f.run();f.run();System.out.print(f.get());
}
}
```

- A. `1`
- B. `The task is executed twice but get returns 1`
- C. `IllegalThreadStateException`
- D. `CancellationException`

---

## OCP25-J09-022

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
FutureTask<Integer> f=new FutureTask<>(()->1);f.cancel(false);System.out.print(f.isDone()+":"+f.isCancelled());
}
}
```

- A. `false:false`
- B. `true:true`
- C. `true:false`
- D. `false:true`

---

## OCP25-J09-023

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
FutureTask<Integer> f=new FutureTask<>(()->1);f.cancel(false);f.get();
}
}
```

- A. `InterruptedException`
- B. `No output`
- C. `CancellationException`
- D. `ExecutionException`

---

## OCP25-J09-024

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
FutureTask<Integer> f=new FutureTask<>(()->1);f.get(0,TimeUnit.MILLISECONDS);
}
}
```

- A. `get returns null.`
- B. `TimeoutException is thrown.`
- C. `The timeout cancels the Future automatically.`
- D. `The task runs because get starts it.`
- E. `The unstarted FutureTask has no completed result.`

---

## OCP25-J09-025

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
FutureTask<Integer> f=new FutureTask<>(()->3);f.run();System.out.print(f.resultNow());
}
}
```

- A. `null`
- B. `IllegalStateException`
- C. `Compilation fails`
- D. `3`

---

## OCP25-J09-026

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
FutureTask<Integer> f=new FutureTask<>(()->3);f.resultNow();
}
}
```

- A. `IllegalStateException`
- B. `TimeoutException`
- C. `CancellationException`
- D. `3`

---

## OCP25-J09-027

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){e.shutdown();System.out.print(e.isShutdown());}
}
}
```

- A. `Compilation fails`
- B. `true`
- C. `false until isTerminated becomes true`
- D. `RejectedExecutionException`

---

## OCP25-J09-028

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){e.shutdown();e.submit(()->1);}
}
}
```

- A. `No output`
- B. `RejectedExecutionException`
- C. `CancellationException`
- D. `ExecutionException`

---

## OCP25-J09-029

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger();try(var e=Executors.newSingleThreadExecutor()){e.submit(a::incrementAndGet);}System.out.print(a.get());
}
}
```

- A. `The source fails because executors are not AutoCloseable.`
- B. `The output is 1.`
- C. `ExecutorService.close merely initiates shutdown and never waits.`
- D. `Normal close waits for submitted tasks to terminate.`
- E. `The output is necessarily 0.`

---

## OCP25-J09-030

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newFixedThreadPool(2)){var fs=e.invokeAll(List.<Callable<Integer>>of(()->2,()->1));System.out.print(fs.get(0).get()+":"+fs.get(1).get());}
}
}
```

- A. `1:2`
- B. `ExecutionException`
- C. `Compilation fails`
- D. `2:1`

---

## OCP25-J09-031

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static volatile int n; static final CountDownLatch read=new CountDownLatch(2); static void update(){int old=n;read.countDown();try{read.await();}catch(InterruptedException e){throw new AssertionError(e);}n=old+1;}
public static void main(String[] args) throws Exception {
Thread a=new Thread(Test::update),b=new Thread(Test::update);a.start();b.start();a.join();b.join();System.out.print(n);
}
}
```

- A. `2`
- B. `0`
- C. `1`
- D. `The value is nondeterministic between 1 and 2.`

---

## OCP25-J09-032

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static final AtomicInteger n=new AtomicInteger(); static final CountDownLatch ready=new CountDownLatch(2);static void update(){ready.countDown();try{ready.await();}catch(InterruptedException e){throw new AssertionError(e);}n.incrementAndGet();}
public static void main(String[] args) throws Exception {
Thread a=new Thread(Test::update),b=new Thread(Test::update);a.start();b.start();a.join();b.join();System.out.print(n.get());
}
}
```

- A. `0`
- B. `1`
- C. `1 or 2`
- D. `2`

---

## OCP25-J09-033

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();try{synchronized(l){throw new RuntimeException();}}catch(RuntimeException e){System.out.print(Thread.holdsLock(l));}
}
}
```

- A. `Compilation fails`
- B. `false`
- C. `true`
- D. `IllegalMonitorStateException`

---

## OCP25-J09-034

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {

public static void main(String[] args) throws Exception {
var l=new ReentrantLock();l.lock();try{System.out.print(l.tryLock()+":"+l.getHoldCount()+":");l.unlock();System.out.print(l.isHeldByCurrentThread());}finally{l.unlock();}
}
}
```

- A. `true:2:true`
- B. `false:1:true`
- C. `true:2:false`
- D. `IllegalMonitorStateException`

---

## OCP25-J09-035

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();synchronized(l){synchronized(l){System.out.print(Thread.holdsLock(l));}}
}
}
```

- A. `false`
- B. `Deadlock guaranteed`
- C. `Compilation fails`
- D. `true`

---

## OCP25-J09-036

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {

public static void main(String[] args) throws Exception {
var l=new ReentrantLock();var result=new AtomicBoolean(true);l.lock();try{Thread t=new Thread(()->{boolean got=l.tryLock();try{result.set(got);}finally{if(got)l.unlock();}});t.start();t.join();System.out.print(result.get()+":"+l.isHeldByCurrentThread());}finally{l.unlock();}
}
}
```

- A. `true:true`
- B. `false:true`
- C. `false:false`
- D. `The program must deadlock.`

---

## OCP25-J09-037

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();l.wait(1);
}
}
```

- A. `IllegalMonitorStateException`
- B. `InterruptedException`
- C. `No output`
- D. `Compilation fails`

---

## OCP25-J09-038

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();synchronized(l){Thread.sleep(1);System.out.print(Thread.holdsLock(l));}
}
}
```

- A. `Compilation fails`
- B. `true`
- C. `false`
- D. `IllegalMonitorStateException`

---

## OCP25-J09-039

Which three statements are correct about the code? (Choose three.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
Object l=new Object();synchronized(l){l.wait(1);System.out.print(Thread.holdsLock(l));}
}
}
```

- A. `The output is true.`
- B. `wait retains the target monitor throughout waiting.`
- C. `wait releases the target monitor during waiting.`
- D. `The monitor is reacquired before normal return.`
- E. `sleep also releases all owned monitors.`

---

## OCP25-J09-040

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var l=new ReentrantLock();l.lock();try{System.out.print(l.getHoldCount());}finally{l.unlock();}
}
}
```

- A. `2`
- B. `IllegalMonitorStateException`
- C. `1`
- D. `0`

---

## OCP25-J09-041

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var l=new ReentrantLock();l.lock();l.lock();try{System.out.print(l.getHoldCount());}finally{l.unlock();l.unlock();}
}
}
```

- A. `1`
- B. `0`
- C. `Deadlock guaranteed`
- D. `2`

---

## OCP25-J09-042

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {

public static void main(String[] args) throws Exception {
String a=new String("x"),b=new String("x");var r=new AtomicReference<>(a);System.out.print(a.equals(b)+":"+r.compareAndSet(b,"y")+":"+r.compareAndSet(a,"z")+":"+r.get());
}
}
```

- A. `true:true:false:y`
- B. `false:false:true:z`
- C. `true:false:true:z`
- D. `true:true:true:z`

---

## OCP25-J09-043

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var l=new ReentrantLock();boolean ok=l.tryLock();try{System.out.print(ok);}finally{if(ok)l.unlock();}
}
}
```

- A. `Compilation fails`
- B. `true`
- C. `false`
- D. `InterruptedException`

---

## OCP25-J09-044

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger(2);System.out.print(a.getAndIncrement()+":"+a.get());
}
}
```

- A. `3:2`
- B. `2:3`
- C. `3:3`
- D. `2:2`

---

## OCP25-J09-045

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger(2);System.out.print(a.incrementAndGet()+":"+a.get());
}
}
```

- A. `2:2`
- B. `3:2`
- C. `3:3`
- D. `2:3`

---

## OCP25-J09-046

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger(2);System.out.print(a.compareAndSet(2,5)+":"+a.get());
}
}
```

- A. `false:2`
- B. `true:2`
- C. `false:5`
- D. `true:5`

---

## OCP25-J09-047

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger(2);System.out.print(a.compareAndSet(3,5)+":"+a.get());
}
}
```

- A. `false:2`
- B. `true:5`
- C. `false:5`
- D. `true:2`

---

## OCP25-J09-048

Which three statements are correct about the code? (Choose three.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new AtomicInteger();Runnable r=()->{for(int i=0;i<100;i++)a.incrementAndGet();};Thread x=new Thread(r),y=new Thread(r);x.start();y.start();x.join();y.join();System.out.print(a.get());
}
}
```

- A. `Both joins complete before the final read.`
- B. `AtomicInteger requires an additional synchronized block for this operation.`
- C. `The output is 200.`
- D. `A lost increment is allowed here.`
- E. `Each incrementAndGet is atomic.`

---

## OCP25-J09-049

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static int n;static synchronized void inc(){n++;}
public static void main(String[] args) throws Exception {
Runnable r=()->{for(int i=0;i<100;i++)inc();};Thread x=new Thread(r),y=new Thread(r);x.start();y.start();x.join();y.join();System.out.print(n);
}
}
```

- A. `The final result is not guaranteed because n is not volatile`
- B. `200`
- C. `100`
- D. `199`

---

## OCP25-J09-050

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new LongAdder();a.add(2);a.increment();System.out.print(a.sum());
}
}
```

- A. `1`
- B. `Compilation fails`
- C. `3`
- D. `2`

---

## OCP25-J09-051

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new ConcurrentHashMap<String,Integer>();m.put("x",null);
}
}
```

- A. `No output`
- B. `IllegalArgumentException`
- C. `The call returns null and does not add a mapping`
- D. `NullPointerException`

---

## OCP25-J09-052

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new ConcurrentHashMap<String,Integer>();m.put(null,1);
}
}
```

- A. `No output`
- B. `IllegalArgumentException`
- C. `The null key is accepted only when its value is nonnull`
- D. `NullPointerException`

---

## OCP25-J09-053

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new ConcurrentHashMap<String,Integer>();System.out.print(m.putIfAbsent("x",1)+":"+m.putIfAbsent("x",2)+":"+m.get("x"));
}
}
```

- A. `null:1:1`
- B. `null:1:2`
- C. `1:2:2`
- D. `NullPointerException`

---

## OCP25-J09-054

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new ConcurrentHashMap<String,Integer>();m.computeIfAbsent("x",k->null);System.out.print(m.containsKey("x"));
}
}
```

- A. `Compilation fails`
- B. `false`
- C. `true`
- D. `NullPointerException`

---

## OCP25-J09-055

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new ConcurrentHashMap<String,Integer>();m.put("x",1);m.compute("x",(k,v)->null);System.out.print(m.containsKey("x"));
}
}
```

- A. `NullPointerException`
- B. `Compilation fails`
- C. `false`
- D. `true`

---

## OCP25-J09-056

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var m=new ConcurrentHashMap<String,Integer>();m.put("x",1);System.out.print(m.replace("x",2,3)+":"+m.get("x"));
}
}
```

- A. `false:3`
- B. `true:1`
- C. `false:1`
- D. `true:3`

---

## OCP25-J09-057

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new CopyOnWriteArrayList<>(List.of(1,2));var it=a.iterator();a.add(3);var b=new ArrayList<Integer>();it.forEachRemaining(b::add);System.out.print(b);
}
}
```

- A. `The iterator observes a creation-time snapshot.`
- B. `A ConcurrentModificationException is required.`
- C. `The iterator can remove elements from the backing list.`
- D. `The output is [1, 2].`
- E. `The iterator must see 3.`

---

## OCP25-J09-058

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new CopyOnWriteArrayList<>(List.of(1));var it=a.iterator();it.next();it.remove();
}
}
```

- A. `UnsupportedOperationException`
- B. `No output`
- C. `ConcurrentModificationException`
- D. `IllegalStateException`

---

## OCP25-J09-059

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var a=new CopyOnWriteArrayList<>(List.of(1));System.out.print(a.addIfAbsent(1)+":"+a.size());
}
}
```

- A. `true:1`
- B. `false:1`
- C. `true:2`
- D. `false:2`

---

## OCP25-J09-060

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var q=new ArrayBlockingQueue<Integer>(1);System.out.print(q.offer(1)+":"+q.offer(2));
}
}
```

- A. `IllegalStateException`
- B. `true:false`
- C. `true:true`
- D. `false:false`

---

## OCP25-J09-061

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var q=new ArrayBlockingQueue<Integer>(1);q.add(1);q.add(2);
}
}
```

- A. `InterruptedException`
- B. `Compilation fails`
- C. `IllegalStateException`
- D. `No output`

---

## OCP25-J09-062

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var q=new ArrayBlockingQueue<Integer>(1);System.out.print(q.poll(0,TimeUnit.MILLISECONDS));
}
}
```

- A. `The call blocks until another thread inserts an element`
- B. `TimeoutException`
- C. `InterruptedException`
- D. `null`

---

## OCP25-J09-063

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var q=new LinkedBlockingQueue<Integer>();q.put(1);System.out.print(q.take());
}
}
```

- A. `1`
- B. `null`
- C. `InterruptedException`
- D. `Compilation fails`

---

## OCP25-J09-064

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var q=new ConcurrentLinkedQueue<Integer>();q.offer(2);q.offer(1);System.out.print(q.poll()+":"+q.poll());
}
}
```

- A. `2:1`
- B. `1:2`
- C. `2:2`
- D. `null:2`

---

## OCP25-J09-065

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var q=new PriorityBlockingQueue<Integer>();q.put(2);q.put(1);System.out.print(q.take()+":"+q.take());
}
}
```

- A. `Compilation fails`
- B. `1:2`
- C. `2:1`
- D. `2:2`

---

## OCP25-J09-066

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofVirtual().unstarted(()->{});System.out.print(t.isVirtual()+":"+t.getState());
}
}
```

- A. `false:NEW`
- B. `Compilation fails`
- C. `true:NEW`
- D. `true:RUNNABLE`

---

## OCP25-J09-067

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofPlatform().unstarted(()->{});System.out.print(t.isVirtual());
}
}
```

- A. `true`
- B. `The result depends on the current carrier thread`
- C. `UnsupportedOperationException`
- D. `false`

---

## OCP25-J09-068

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {

public static void main(String[] args) throws Exception {
Thread t=Thread.ofVirtual().unstarted(()->{});System.out.print(t.isVirtual()+":"+t.isDaemon()+":");t.setDaemon(false);
}
}
```

- A. `true:false: then normal completion`
- B. `true:true: then normal completion`
- C. `Compilation fails`
- D. `true:true: then IllegalArgumentException`

---

## OCP25-J09-069

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofVirtual().unstarted(()->{});System.out.print(t.isDaemon());
}
}
```

- A. `The source fails compilation.`
- B. `The virtual thread is a daemon.`
- C. `It can be converted to non-daemon before start.`
- D. `Its daemon status depends on the carrier.`
- E. `The rule applies even before start.`

---

## OCP25-J09-070

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofVirtual().unstarted(()->{});t.setDaemon(false);
}
}
```

- A. `UnsupportedOperationException`
- B. `IllegalArgumentException`
- C. `No output`
- D. `IllegalThreadStateException`

---

## OCP25-J09-071

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static final InheritableThreadLocal<String> K=new InheritableThreadLocal<>();
public static void main(String[] args) throws Exception {
K.set("A");Thread t=Thread.ofVirtual().inheritInheritableThreadLocals(false).unstarted(()->System.out.print(K.get()));K.set("B");t.start();t.join();System.out.print(":"+K.get());K.remove();
}
}
```

- A. `null:B`
- B. `A:B`
- C. `B:B`
- D. `Compilation fails`

---

## OCP25-J09-072

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newVirtualThreadPerTaskExecutor()){var f=e.submit(()->Thread.currentThread().isVirtual());System.out.print(f.get());}
}
}
```

- A. `Compilation fails`
- B. `RejectedExecutionException`
- C. `true`
- D. `false`

---

## OCP25-J09-073

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
try(var e=Executors.newVirtualThreadPerTaskExecutor()){var a=e.submit(()->Thread.currentThread());var b=e.submit(()->Thread.currentThread());System.out.print(a.get()==b.get());}
}
}
```

- A. `true`
- B. `The result depends on whether the same carrier is reused`
- C. `ExecutionException`
- D. `false`

---

## OCP25-J09-074

What is the result of compiling and running with standard JDK 25? Assume normal scheduling progress and no external interruption. (Select one.)

```java
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static final ScopedValue<String> K=ScopedValue.newInstance();
public static void main(String[] args) throws Exception {
ScopedValue.where(K,"A").run(()->{System.out.print(K.get()+":");Thread t=Thread.startVirtualThread(()->System.out.print(K.isBound()+":"));try{t.join();}catch(InterruptedException e){throw new AssertionError(e);}ScopedValue.where(K,"B").run(()->System.out.print(K.get()+":"));System.out.print(K.get()+":");});System.out.print(K.isBound());
}
}
```

- A. `A:true:B:A:false`
- B. `A:false:B:A:false`
- C. `A:false:B:B:true`
- D. `Compilation fails`

---

## OCP25-J09-075

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var local=new ThreadLocal<Integer>();local.set(7);var t=Thread.startVirtualThread(()->System.out.print(local.get()));t.join();
}
}
```

- A. `NullPointerException`
- B. `null`
- C. `7`
- D. `0`

---

## OCP25-J09-076

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var local=new InheritableThreadLocal<Integer>();local.set(7);var t=Thread.ofVirtual().inheritInheritableThreadLocals(true).start(()->System.out.print(local.get()));t.join();
}
}
```

- A. `NullPointerException`
- B. `7`
- C. `null`
- D. `0`

---

## OCP25-J09-077

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var local=new InheritableThreadLocal<Integer>();local.set(7);var t=Thread.ofVirtual().inheritInheritableThreadLocals(false).start(()->System.out.print(local.get()));t.join();
}
}
```

- A. `0`
- B. `NullPointerException`
- C. `null`
- D. `7`

---

## OCP25-J09-078

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var t=Thread.ofVirtual().unstarted(()->{});t.start();t.join();t.start();
}
}
```

- A. `No output`
- B. `UnsupportedOperationException`
- C. `Compilation fails`
- D. `IllegalThreadStateException`

---

## OCP25-J09-079

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static final ScopedValue<String> KEY=ScopedValue.newInstance();
public static void main(String[] args) throws Exception {
ScopedValue.where(KEY,"A").run(()->System.out.print(KEY.get()));
}
}
```

- A. `Java 25 requires preview for ScopedValue.`
- B. `The output is A.`
- C. `ScopedValue is final in standard Java 21.`
- D. `The binding is accessible inside the run scope.`
- E. `The binding persists after the scope exits.`

---

## OCP25-J09-080

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static final ScopedValue<String> KEY=ScopedValue.newInstance();
public static void main(String[] args) throws Exception {
ScopedValue.where(KEY,"A").run(()->{});System.out.print(KEY.isBound());
}
}
```

- A. `false`
- B. `true`
- C. `Compilation fails`
- D. `NoSuchElementException`

---

## OCP25-J09-081

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static int x;
public static void main(String[] args) throws Exception {
Thread t=new Thread(()->x=7);t.start();t.join();System.out.print(x);
}
}
```

- A. `volatile is required to guarantee visibility after join.`
- B. `The worker's actions happen-before successful join return.`
- C. `join changes the worker's assignment into an atomic increment.`
- D. `The output may be 0 after successful join.`
- E. `The output is 7.`

---

## OCP25-J09-082

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static int x;
public static void main(String[] args) throws Exception {
x=9;Thread t=new Thread(()->System.out.print(x));t.start();t.join();
}
}
```

- A. `Either 0 or 9 is permitted`
- B. `Compilation fails`
- C. `9`
- D. `0`

---

## OCP25-J09-083

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static int x;
public static void main(String[] args) throws Exception {
try(var e=Executors.newSingleThreadExecutor()){var f=e.submit(()->{x=4;});f.get();System.out.print(x);}
}
}
```

- A. `0`
- B. `Either 0 or 4 is permitted`
- C. `Compilation fails`
- D. `4`

---

## OCP25-J09-084

Which two statements are correct about the code? (Choose two.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static int x;
public static void main(String[] args) throws Exception {
var l=new CountDownLatch(1);Thread t=new Thread(()->{x=6;l.countDown();});t.start();l.await();t.join();System.out.print(x);
}
}
```

- A. `The code needs volatile to publish x.`
- B. `The output is 6.`
- C. `await always waits for the entire worker to terminate.`
- D. `The write before countDown is visible after successful await.`
- E. `A CountDownLatch can be reset with countDown.`

---

## OCP25-J09-085

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var l=new CountDownLatch(1);l.countDown();l.countDown();System.out.print(l.getCount());
}
}
```

- A. `0`
- B. `-1`
- C. `1`
- D. `IllegalStateException`

---

## OCP25-J09-086

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new Semaphore(1);System.out.print(s.tryAcquire()+":"+s.tryAcquire());s.release();
}
}
```

- A. `IllegalStateException`
- B. `true:false`
- C. `true:true`
- D. `false:false`

---

## OCP25-J09-087

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var s=new Semaphore(0);s.release();System.out.print(s.availablePermits());
}
}
```

- A. `IllegalMonitorStateException`
- B. `IllegalStateException`
- C. `1`
- D. `0`

---

## OCP25-J09-088

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var f=CompletableFuture.completedFuture(2).thenApply(x->x*3);System.out.print(f.join());
}
}
```

- A. `ExecutionException`
- B. `Compilation fails`
- C. `6`
- D. `2`

---

## OCP25-J09-089

What is the result of compiling and executing the following complete class? Assume no external interruption or resource exhaustion. (Select one.)

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
public static void main(String[] args) throws Exception {
var f=CompletableFuture.<Integer>failedFuture(new IOException("I"));try{f.join();}catch(CompletionException e){System.out.print(e.getCause().getClass().getSimpleName());}
}
}
```

- A. `ExecutionException`
- B. `CompletionException`
- C. `Compilation fails`
- D. `IOException`

---

## OCP25-J09-090

Which three statements are correct about the code? (Choose three.) Assume no external interruption or resource exhaustion.

```java
import java.io.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;
class Test {
static volatile int n;
public static void main(String[] args) throws Exception {
Runnable r=()->{for(int i=0;i<100;i++)n++;};Thread a=new Thread(r),b=new Thread(r);a.start();b.start();a.join();b.join();System.out.print(n<=200&&n>0);
}
}
```

- A. `The printed invariant is true.`
- B. `volatile makes n++ atomic.`
- C. `Lost updates are possible.`
- D. `A final value of 200 is possible but not guaranteed.`
- E. `The only legal final value is 100.`
