# J12 — Bilingual answers

## OCP25-J12-001

**Correct answer: A — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
Java 22 finalized unnamed variables, so release 25 permits int _=1 and prints D. Release 21 standard mode rejects the unnamed declaration. A correct; B,C incorrectly accept 21; D incorrectly rejects 25. The comparison is between two release targets, not a claim that the feature first appeared in 25.

Try changing `System.out.print("D");` to `System.out.print(_);`. Predict the result first.

On release 25, the declaration is legal but an unnamed variable cannot be read by writing _. On standard release 21, the declaration itself is already invalid. Both compilation attempts fail, for different reasons.

### Release transfer (R4.6)
Replace `int _=1;System.out.print("D");` with `int value=1;System.out.print(value);`. Compile on 17 / 21 / 25: PASS / PASS / PASS. A named local variable is readable in all three releases.

### Пояснение (Русский)
Здесь _ означает, что у переменной нет имени для последующих обращений. В стандартном режиме Java 25 объявление допустимо, а print печатает D. В режиме Java 21 без preview объявление отклоняется. Ответ A. Варианты B и C ошибочно допускают режим 21, а D отклоняет работающий режим 25. Возможность стала стандартной в Java 22.

Замени `System.out.print("D");` на `System.out.print(_);` и предскажи результат.

В режиме 25 объявлять безымянную переменную можно, но прочитать её через _ нельзя. В стандартном режиме 21 ошибка возникает уже в объявлении. Обе компиляции завершаются ошибкой по разным причинам.

Сравнение релизов R4.6: Замени `int _=1;System.out.print("D");` на `int value=1;System.out.print(value);`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Именованная локальная переменная читается во всех трёх релизах.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "D".

---

## OCP25-J12-002

**Correct answer: B — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
The catch parameter _ discards the exception binding but does not prevent the catch body from executing; 25 prints C. Java 21 needs preview for this syntax. B correct; A denies final 25 support; C,D incorrectly accept standard 21.

Try changing `catch(RuntimeException _)` to `catch(RuntimeException ex)`. Predict the result first.

With a named catch parameter the entire example uses syntax supported by both releases. The catch handles the exception and prints C when the program is run.

### Пояснение (Русский)
Смотри отдельно на тип исключения и на имя параметра catch. Тип RuntimeException подходит, поэтому в Java 25 обработчик выполняется и печатает C. Знак _ позволяет не давать пойманному исключению имя. В стандартном режиме Java 21 такой синтаксис не компилируется. Ответ B. Вариант A исключает рабочий режим 25, а C и D ошибочно допускают режим 21.

Замени `catch(RuntimeException _)` на `catch(RuntimeException ex)` и предскажи результат.

У параметра catch теперь есть имя ex. Эту форму поддерживают обе версии языка. Код компилируется в обоих режимах, а при запуске обработчик печатает C.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "C".

---

## OCP25-J12-003

**Correct answer: D — Only release 25 compiles; Output: 12**

**Topic:** Unnamed lambda parameter, target typing and stream reduction · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
Unnamed lambda parameters are final language syntax after Java 21; the target BiFunction supplies parameter types. Each second argument is doubled, then reduced to 12.

Distractors in order (A = `Output: 6`; B = `Compilation fails on release 25`; C = `Both releases compile and print 12`): Skips doubling; rejects legal 25 syntax; incorrectly accepts 21 without preview.

### Пояснение (Русский)
В Java 21 без preview параметр _ недоступен, в 25 допустим. Целевой BiFunction задаёт типы параметров. Второй аргумент удваивается, затем 2+4+6=12.

Правильный ответ — D. Неверные варианты по порядку (A = `Output: 6`; B = `Compilation fails on release 25`; C = `Both releases compile and print 12`): Пропускает удвоение; отвергает допустимый синтаксис 25; ошибочно принимает Java 21 без preview.

**Verification expectation:** Only release 25 compiles; Output: 12. See exact steps in qualification manifest.

---

## OCP25-J12-004

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
Record patterns are final in 21, but the unnamed component pattern _ is final only from 22. Under release 25 P binds x=1 and ignores y, printing 1. D correct; A,B accept 21 incorrectly; C denies 25. Replacing _ with int y makes the pattern standard 21.

### Release transfer (R4.6)
Replace `P(int x,_)` with `P(int x,int y)`. Compile on 17 / 21 / 25: FAIL / PASS / PASS. Naming both record components removes the Java 22 requirement, but record patterns still require 21.

### Пояснение (Русский)
Record patterns стабильны в 21, но unnamed component pattern _ — с 22. В release 25 P связывает x=1, игнорирует y, вывод 1. D верно; A,B ошибочно принимают 21; C отвергает 25. Замена _ на int y делает pattern стандартным в 21.

Сравнение релизов R4.6: Замени `P(int x,_)` на `P(int x,int y)`. Компиляция 17 / 21 / 25: FAIL / PASS / PASS. Именование обоих компонентов убирает требование Java 22, но record patterns требуют 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-005

**Correct answer: A, C — Neither standard release compiles.; Java 25 allows declaring an unnamed local but not referencing it.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
In 21 standard mode int _=1 is invalid. In 25 the declaration is legal but the identifier is intentionally unavailable, so print(_) fails. A,C true; B,E confuse an unnamed declaration with a readable local; D assumes preview is unnecessary in 21.

### Release transfer (R4.6)
Replace `int _=1;System.out.print(_);` with `int n=1;System.out.print(n);`. Compile on 17 / 21 / 25: PASS / PASS / PASS. The unnamed variable cannot be read even in Java 25; a named local can.

### Пояснение (Русский)
В standard 21 int _=1 недопустимо. В 25 объявление допустимо, но имя намеренно недоступно, поэтому print(_) не компилируется. A,C верны; B,E путают unnamed declaration с читаемой local; D считает preview ненужным в 21.

Сравнение релизов R4.6: Замени `int _=1;System.out.print(_);` на `int n=1;System.out.print(n);`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Безымянную переменную нельзя читать даже в Java 25; именованную можно.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-006

**Correct answer: A — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP440 (https://openjdk.org/jeps/440)

### Explanation (English)
Named record patterns became final in Java 21. Both releases accept P(int a,int b) and deconstruct 1,2, printing 3. A correct; B assumes removal in 25; C assumes the feature first became standard after 21; D rejects both incorrectly.

### Release transfer (R4.6)
Same source; compare standard releases. Compile on 17 / 21 / 25: FAIL / PASS / PASS. Record deconstruction is final in Java 21 (JEP 440); it is not standard in 17.

### Пояснение (Русский)
Named record patterns стабильны с Java 21. Оба release принимают P(int a,int b), деконструируют 1,2, вывод 3. A верно; B предполагает удаление в 25; C считает финализацию после 21; D отвергает оба.

Сравнение релизов R4.6: Тот же исходник; сравни стандартные релизы. Компиляция 17 / 21 / 25: FAIL / PASS / PASS. Декомпозиция record финализирована в Java 21 (JEP 440); в 17 она не стандартна.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-007

**Correct answer: B — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP441 (https://openjdk.org/jeps/441)

### Explanation (English)
Pattern matching for switch with when guards is final from Java 21. The String x matches, length==1 is true and the result is 1 in both releases. B correct; A rejects both; C assumes removal in 25; D assumes 21 lacks standard guards.

### Release transfer (R4.6)
Same source; compare standard releases. Compile on 17 / 21 / 25: FAIL / PASS / PASS. Guarded pattern switch is standard in 21 (JEP 441).

### Пояснение (Русский)
Pattern matching for switch с when guards стабилен с Java 21. String x совпадает, length==1 true, результат 1 в обоих release. B верно; A отвергает оба; C предполагает удаление в 25; D считает standard guards отсутствующими в 21.

Сравнение релизов R4.6: Тот же исходник; сравни стандартные релизы. Компиляция 17 / 21 / 25: FAIL / PASS / PASS. Pattern switch с guard стандартен с 21 (JEP 441).

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-008

**Correct answer: C — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP431 (https://openjdk.org/jeps/431)

### Explanation (English)
Sequenced collections became standard in Java 21. ArrayList implements the sequenced List contract; addFirst(0) inserts before 1, yielding [0,1,2] in both. C correct; A wrongly delays introduction; B denies support; D assumes removal in 25.

### Release transfer (R4.6)
Same source; compare standard releases. Compile on 17 / 21 / 25: FAIL / PASS / PASS. Sequenced collection methods require Java 21 APIs (JEP 431).

### Пояснение (Русский)
Sequenced collections стандартны с Java 21. ArrayList реализует sequenced List; addFirst(0) вставляет перед 1, [0,1,2] в обоих. C верно; A откладывает появление; B отрицает поддержку; D предполагает удаление в 25.

Сравнение релизов R4.6: Тот же исходник; сравни стандартные релизы. Компиляция 17 / 21 / 25: FAIL / PASS / PASS. Методы sequenced collections требуют API Java 21 (JEP 431).

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "[0, 1, 2]".

---

## OCP25-J12-009

**Correct answer: C — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP444 (https://openjdk.org/jeps/444)

### Explanation (English)
Virtual threads are final in Java 21. ofVirtual().unstarted creates a virtual thread without starting it; isVirtual is true in both releases. C correct; A wrongly attributes finalization to later Java; B denies support; D assumes removal. Thread kind does not depend on start state.

### Release transfer (R4.6)
Same source; compare standard releases. Compile on 17 / 21 / 25: FAIL / PASS / PASS. Virtual threads are final in 21 (JEP 444).

### Пояснение (Русский)
Virtual threads стабильны с Java 21. ofVirtual().unstarted создаёт virtual thread без запуска; isVirtual=true в обоих. C верно; A относит финализацию к поздней Java; B отрицает поддержку; D предполагает удаление. Тип потока не зависит от start state.

Сравнение релизов R4.6: Тот же исходник; сравни стандартные релизы. Компиляция 17 / 21 / 25: FAIL / PASS / PASS. Виртуальные потоки финализированы в 21 (JEP 444).

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "true".

---

## OCP25-J12-010

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** JEP485 (https://openjdk.org/jeps/485)

### Explanation (English)
Gatherers were finalized in Java 24; release 21 lacks Stream.gather and Gatherers. In 25 scan starts at 1, emits 1*2=2 and 2*3=6, so [2,6]. D correct; A,B accept the missing API in 21; C wrongly rejects 25.

### Release transfer (R4.6)
Same source; compare standard releases. Compile on 17 / 21 / 25: FAIL / FAIL / PASS. Gatherers became final in Java 24 (JEP 485).

### Пояснение (Русский)
Gatherers финализированы в Java 24; release 21 не имеет Stream.gather и Gatherers. В 25 scan начинает с 1, выдаёт 1*2=2 и 2*3=6, [2,6]. D верно; A,B принимают отсутствующий API в 21; C отвергает 25.

Сравнение релизов R4.6: Тот же исходник; сравни стандартные релизы. Компиляция 17 / 21 / 25: FAIL / FAIL / PASS. Gatherers финализированы в Java 24 (JEP 485).

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "[2, 6]".

---

## OCP25-J12-011

**Correct answer: A — Only release 25 compiles; Output: [[1, 2], [3, 4], [5]]:5**

**Topic:** Gatherer windowFixed, flattening and partial final window · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
Fixed windows are disjoint and retain a final partial window. The list sizes sum to five. Gatherers are unavailable in release 21.

Distractors in order (B = `Output: [[1, 2], [3, 4]]:4`; C = `Output: [[1, 2], [2, 3], [3, 4], [4, 5]]:8`; D = `Both releases compile and produce the same output`): Drops tail; uses sliding windows; incorrectly accepts API in 21.

### Пояснение (Русский)
Окна fixed не перекрываются; последнее неполное окно сохраняется. Размеры 2+2+1=5. Gatherers отсутствуют в release 21.

Правильный ответ — A. Неверные варианты по порядку (B = `Output: [[1, 2], [3, 4]]:4`; C = `Output: [[1, 2], [2, 3], [3, 4], [4, 5]]:8`; D = `Both releases compile and produce the same output`): Теряет хвост; использует скользящие окна; ошибочно принимает API в 21.

**Verification expectation:** Only release 25 compiles; Output: [[1, 2], [3, 4], [5]]:5. See exact steps in qualification manifest.

---

## OCP25-J12-012

**Correct answer: B, D — The output under Java 25 is 6.; Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** JEP506 (https://openjdk.org/jeps/506)

### Explanation (English)
ScopedValue is final in Java 25, preview in 21 and unavailable under standard release 21. where binds K to 3 for the dynamic extent of run; K.get()*2 prints 6. B,D true; A incorrectly makes a dynamic binding permanent; C treats final API as preview; E treats Java 21 preview as final.

### Release transfer (R4.6)
Same source; compare standard releases. Compile on 17 / 21 / 25: FAIL / FAIL / PASS. ScopedValue is final in 25 (JEP 506); standard 21 does not expose the preview API.

### Пояснение (Русский)
ScopedValue стабилен в Java 25, preview в 21, недоступен в standard release 21. where связывает K с 3 на dynamic extent run; K.get()*2 печатает 6. B,D верны; A делает dynamic binding постоянной; C считает final API preview; E считает preview 21 стабильным.

Сравнение релизов R4.6: Тот же исходник; сравни стандартные релизы. Компиляция 17 / 21 / 25: FAIL / FAIL / PASS. ScopedValue финализирован в 25 (JEP 506); стандартный 21 не предоставляет preview API.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "6".

---

## OCP25-J12-013

**Correct answer: B — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
The local n is initialized before the explicit super invocation, legal in Java 25's flexible constructor body. A receives n+1=3 and prints it. B correct; A applies old grammar to 25; C,D accept the pre-super local declaration under standard 21.

### Release transfer (R4.6)
Replace `int n=2;super(n+1);` with `super(3);`. Compile on 17 / 21 / 25: PASS / PASS / PASS. Putting the explicit invocation first makes this constructor portable to 17 and 21.

### Пояснение (Русский)
Локальная n инициализируется до explicit super, допустимо в flexible constructor body Java 25. A получает n+1=3 и печатает. B верно; A применяет старую грамматику к 25; C,D принимают pre-super local в standard 21.

Сравнение релизов R4.6: Замени `int n=2;super(n+1);` на `super(3);`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Вызов super первой инструкцией делает конструктор совместимым с 17 и 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-014

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
B.n is an own field without a declaration initializer. Java 25 permits simple early assignment this.n=3; the subsequent superclass constructor does not overwrite it, so prints 3 after construction. C correct; A,D accept old 21 grammar; B wrongly bans all early instance field writes.

### Release transfer (R4.6)
Replace `this.n=3;super();` with `this.n+=3;super();`. Compile on 17 / 21 / 25: FAIL / FAIL / FAIL. A compound assignment reads the receiver's field; early construction permits only eligible simple writes, not this read.

### Пояснение (Русский)
B.n — собственное поле без declaration initializer. Java 25 допускает простую раннюю запись this.n=3; superclass constructor его не перезаписывает, после создания вывод 3. C верно; A,D принимают старую грамматику 21; B запрещает все ранние записи instance field.

Сравнение релизов R4.6: Замени `this.n=3;super();` на `this.n+=3;super();`. Компиляция 17 / 21 / 25: FAIL / FAIL / FAIL. Составное присваивание читает поле создаваемого объекта; ранняя конструкция допускает только подходящие простые записи, не это чтение.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-015

**Correct answer: A, C — Neither standard release compiles.; A declaration initializer makes this early assignment illegal.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

**Reference:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Java 21 rejects the pre-super statement. Java 25 still forbids early assignment to own fields with declaration initializers; n=1 makes n ineligible. A,C true; B overgeneralizes the exception; D accepts invalid 21 grammar; E predicts output from rejected source. Remove =1 to allow this write in 25.

### Release transfer (R4.6)
Replace `int n=1;B(){n=2;super();}` with `int n;B(){n=2;super();}`. Compile on 17 / 21 / 25: FAIL / FAIL / PASS. Removing the declaration initializer permits the early simple write in 25; no print is present.

### Пояснение (Русский)
Java 21 отклоняет pre-super statement. Java 25 всё ещё запрещает раннюю запись в own fields с declaration initializer; n=1 делает n недопустимым. A,C верны; B обобщает исключение; D принимает invalid grammar 21; E предсказывает вывод отклонённого исходника. Удалите =1 для допустимой записи в 25.

Сравнение релизов R4.6: Замени `int n=1;B(){n=2;super();}` на `int n;B(){n=2;super();}`. Компиляция 17 / 21 / 25: FAIL / FAIL / PASS. Удаление инициализатора объявления разрешает раннюю простую запись в 25; вывода нет.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-016

**Correct answer: A — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP507 (https://openjdk.org/jeps/507)

### Explanation (English)
A primitive long selector is not supported in standard Java 21 or 25. Java 25 extends primitive selectors only in the third preview (JEP 507). A correct; B,C,D incorrectly claim at least one standard release accepts this code. A default label does not change selector compatibility.

### Release transfer (R4.6)
Supplementary preview-only experiment (not standard exam mode): The long switch is rejected without preview and accepted with JEP 507 enabled. Compile using --release 25 --enable-preview; running without --enable-preview must fail; with it output is 1.

### Пояснение (Русский)
Primitive long selector не поддерживается standard Java 21 или 25. Java 25 расширяет primitive selectors только в third preview (JEP 507). A верно; B,C,D ошибочно принимают хотя бы один standard release. Default label не меняет совместимость selector.

Сравнение релизов R4.6: Отдельный preview-эксперимент вне standard mode: switch по long отклоняется без preview и допускается с JEP 507. Компиляция --release 25 --enable-preview; запуск без --enable-preview должен завершиться ошибкой, с ним вывод 1.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-017

**Correct answer: A — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP507 (https://openjdk.org/jeps/507)

### Explanation (English)
The generalized top-level int pattern with primitive operand requires Java 25 preview. Neither standard target accepts it. A correct; B,C,D claim unsupported standard availability. Ordinary primitive comparisons do not imply primitive pattern support.

### Release transfer (R4.6)
Supplementary preview-only experiment (not standard exam mode): The primitive top-level pattern requires JEP 507 preview. Compile using --release 25 --enable-preview; running without --enable-preview must fail; with it output is 3.

### Пояснение (Русский)
Generalized top-level int pattern с primitive operand требует Java 25 preview. Ни один standard target не принимает. A верно; B,C,D утверждают неподдерживаемую standard availability. Обычные сравнения примитивов не означают поддержку primitive pattern.

Сравнение релизов R4.6: Отдельный preview-эксперимент вне standard mode: Примитивный pattern верхнего уровня требует preview JEP 507. Компиляция --release 25 --enable-preview; запуск без --enable-preview должен завершиться ошибкой, с ним вывод 3.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-018

**Correct answer: B — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP459 (https://openjdk.org/jeps/459)

### Explanation (English)
String templates were previewed in Java 21 and 22; they did not become standard in 25. The STR template is rejected under both standard release targets. B correct; A,C,D assume at least one standard target accepts preview syntax. Use ordinary concatenation or formatting for stable code.

### Release transfer (R4.6)
Replace `STR."Value: \{s}"` with `"Value: "+s`. Compile on 17 / 21 / 25: PASS / PASS / PASS. Concatenation is standard in all three; templates are not a Java 25 feature.

### Пояснение (Русский)
String templates preview в Java 21 и 22; не стали standard в 25. STR template отклоняется обоими standard release targets. B верно; A,C,D считают хотя бы один standard target принимающим preview syntax. Для стабильного кода используйте конкатенацию или форматирование.

Сравнение релизов R4.6: Замени `STR."Value: \{s}"` на `"Value: "+s`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Конкатенация стандартна во всех трёх; шаблоны строк не являются возможностью Java 25.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-019

**Correct answer: B — Only release 25 compiles; Output: [1, 2, 3, 4]:1**

**Topic:** Module import, sequenced collection and reversed view · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
Module import brings public exported java.base types into scope in Java 25. reversed is a view: addFirst on it appends to the original; its last element is the original first. Release 21 rejects module-import syntax.

Distractors in order (A = `Output: [4, 1, 2, 3]:3`; C = `Output: [1, 2, 3]:1`; D = `Both releases compile and produce the same output`): Adds to original front; treats reversed as copy; accepts new syntax in 21.

### Пояснение (Русский)
Module import делает публичные экспортированные типы java.base доступными в Java 25. reversed — представление; addFirst добавляет в конец исходного списка, getLast читает его первый элемент. Release 21 не поддерживает этот импорт.

Правильный ответ — B. Неверные варианты по порядку (A = `Output: [4, 1, 2, 3]:3`; C = `Output: [1, 2, 3]:1`; D = `Both releases compile and produce the same output`): Добавляет в начало исходного списка; считает reversed копией; принимает новый синтаксис в 21.

**Verification expectation:** Only release 25 compiles; Output: [1, 2, 3, 4]:1. See exact steps in qualification manifest.

---

## OCP25-J12-020

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** 7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.3)

### Explanation (English)
Java 25 finalizes compact source files and instance main methods (JEP 512). The compiler supplies an implicit class with a candidate main; the launcher invokes it and prints OK. D correct; A,B accept standard 21 preview syntax; C denies final 25.

### Release transfer (R4.6)
Replace `void main(){System.out.print("OK");}` with `class Test {public static void main(String[] args){System.out.print("OK");}}`. Compile on 17 / 21 / 25: PASS / PASS / PASS. An explicit traditional entry point avoids compact-source syntax.

### Пояснение (Русский)
Java 25 финализирует compact source files и instance main methods (JEP 512). Компилятор создаёт implicit class с candidate main; launcher вызывает и печатает OK. D верно; A,B принимают preview syntax в standard 21; C отвергает final 25.

Сравнение релизов R4.6: Замени `void main(){System.out.print("OK");}` на `class Test {public static void main(String[] args){System.out.print("OK");}}`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Явная традиционная точка входа не требует compact source.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "OK".

---

## OCP25-J12-021

**Correct answer: D — Output: 2**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.3)

### Explanation (English)
A compact compilation unit implicitly imports exported public top-level java.base types as if import module java.base appeared. List.of(1,2).size is 2 and instance main is a candidate. D correct; A applies ordinary class import rules; B ignores elements; C wrongly rejects valid launch.

### Пояснение (Русский)
Compact compilation unit неявно импортирует exported public top-level types java.base как import module java.base. List.of(1,2).size=2, instance main — candidate. D верно; A применяет imports обычного класса; B игнорирует элементы; C ошибочно отклоняет запуск.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-022

**Correct answer: C — Output: 4:5:3**

**Topic:** Compact source instance fields and overload selection · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
A compact source declares an implicit class with instance members. Launcher creates an instance; main increments n. Primitive widening precedes boxing, while Integer matches the second overload exactly.

Distractors in order (A = `Output: 5:5:3`; B = `Output: 3:4:2`; D = `Compilation fails`): Prefers boxing; omits increment; rejects compact instance members.

### Пояснение (Русский)
Компактный файл задаёт неявный класс с instance-членами. Launcher создаёт экземпляр; main повышает n до 3. int→long выбирается до boxing, Integer точно совпадает со второй перегрузкой.

Правильный ответ — C. Неверные варианты по порядку (A = `Output: 5:5:3`; B = `Output: 3:4:2`; D = `Compilation fails`): Предпочитает boxing; пропускает инкремент; отвергает instance-члены.

**Verification expectation:** Output: 4:5:3. See exact steps in qualification manifest.

---

## OCP25-J12-023

**Correct answer: D — Output: [2, 4]:[1, 3]**

**Topic:** Compact source implicit imports and stream collector · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
Compact source has implicit java.base module imports, including List and Collectors. partitioningBy separates true (even) and false (odd) elements preserving encounter order.

Distractors in order (A = `Output: [1, 3]:[2, 4]`; B = `Output: [2, 4]:[]`; C = `Compilation fails`): Reverses partitions; loses false partition; requires explicit imports incorrectly.

### Пояснение (Русский)
Компактный файл неявно импортирует экспортированные типы java.base, включая List и Collectors. partitioningBy делит элементы по предикату: true — чётные, false — нечётные, порядок сохраняется.

Правильный ответ — D. Неверные варианты по порядку (A = `Output: [1, 3]:[2, 4]`; B = `Output: [2, 4]:[]`; C = `Compilation fails`): Меняет группы местами; теряет false; ошибочно требует явные imports.

**Verification expectation:** Output: [2, 4]:[1, 3]. See exact steps in qualification manifest.

---

## OCP25-J12-024

**Correct answer: A — Output: AB:2**

**Topic:** Compact source field initialization and method reference · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
The instance method reference captures this, not a snapshot of the return value. get runs after append. Supplier is implicitly imported.

Distractors in order (B = `Output: A:2`; C = `Output: AB:1`; D = `Compilation fails`): Captures return snapshot; miscounts length; rejects this or implicit import.

### Пояснение (Русский)
Instance method reference захватывает this, а не результат get. Вызов get происходит после append. Supplier доступен благодаря неявному импорту.

Правильный ответ — A. Неверные варианты по порядку (B = `Output: A:2`; C = `Output: AB:1`; D = `Compilation fails`): Захватывает снимок результата; неверно считает длину; отвергает this или импорт.

**Verification expectation:** Output: AB:2. See exact steps in qualification manifest.

---

## OCP25-J12-025

**Correct answer: C — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 8.1.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.8)

### Explanation (English)
An implicitly declared class of a compact unit must itself declare a candidate main. Private void main is not a candidate, so the source fails compilation, not merely launch. C correct; A transfers ordinary-class rules; B,D assume execution.

### Release transfer (R4.6)
Replace `private void main()` with `void main()`. Compile on 17 / 21 / 25: FAIL / FAIL / PASS. The compact source must declare a candidate main; removing private supplies one in 25.

### Пояснение (Русский)
Implicitly declared class compact unit обязан объявить candidate main. Private void main не candidate, поэтому ошибка компиляции, не только запуска. C верно; A переносит правила обычного класса; B,D предполагают выполнение.

Сравнение релизов R4.6: Замени `private void main()` на `void main()`. Компиляция 17 / 21 / 25: FAIL / FAIL / PASS. Compact source обязан объявить candidate main; удаление private обеспечивает его в 25.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-026

**Correct answer: B — Output: SICM**

**Topic:** Explicit class instance main and static initialization · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
An instance main is a valid entry point in Java 25. Class initialization prints S; construction prints I then C; main prints M.

Distractors in order (A = `Output: SM`; C = `Output: SIMC`; D = `Launch fails`): Skips instance construction; moves main before constructor; applies pre-25 launch rules.

### Пояснение (Русский)
Instance main — допустимая точка входа Java 25. Инициализация класса печатает S, создание экземпляра — I и C, затем main — M.

Правильный ответ — B. Неверные варианты по порядку (A = `Output: SM`; C = `Output: SIMC`; D = `Launch fails`): Пропускает создание объекта; вызывает main до конструктора; применяет старые правила.

**Verification expectation:** Output: SICM. See exact steps in qualification manifest.

---

## OCP25-J12-027

**Correct answer: A — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
An ordinary explicitly declared class need not declare a launchable main, so private void main compiles as an ordinary method. The launcher has no candidate and fails. A correct; B transfers compact-unit restriction; C,D assume execution.

### Release transfer (R4.6)
Replace `private void main()` with `public static void main(String[] args)`. Compile on 17 / 21 / 25: PASS / PASS / PASS. An ordinary class with a private main can compile but is not launchable; the traditional public static signature works in every target.

### Пояснение (Русский)
Обычный явно объявленный класс не обязан иметь launchable main, поэтому private void main компилируется как обычный метод. Launcher не находит candidate и падает. A верно; B переносит ограничение compact unit; C,D предполагают выполнение.

Сравнение релизов R4.6: Замени `private void main()` на `public static void main(String[] args)`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Обычный класс с private main может компилироваться, но не запускаться; традиционная public static сигнатура работает во всех релизах.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-028

**Correct answer: C — Output: A0**

**Topic:** Candidate main preference and argument count · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
When both candidate main forms exist, the String[] parameter form is preferred. Launch without arguments supplies an empty array.

Distractors in order (A = `Output: N`; B = `Output: A1`; D = `Compilation fails`): Prefers no-argument form; counts class name as argument; rejects legal overloads.

### Пояснение (Русский)
При наличии обеих допустимых форм main выбирается форма с String[]. Без аргументов запуска массив пуст: A0.

Правильный ответ — C. Неверные варианты по порядку (A = `Output: N`; B = `Output: A1`; D = `Compilation fails`): Предпочитает main без аргументов; считает имя класса аргументом; отвергает допустимые перегрузки.

**Verification expectation:** Output: A0. See exact steps in qualification manifest.

---

## OCP25-J12-029

**Correct answer: D — Output: TB0**

**Topic:** Instance main with inherited method and constructor · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
The inherited nonprivate String[] main is a candidate and preferred to no-arg main. Launcher constructs Test then invokes the inherited method.

Distractors in order (A = `Output: TN`; B = `Output: B0`; C = `Launch fails`): Prefers no-arg; skips construction; assumes inherited main invalid.

### Пояснение (Русский)
Унаследованный nonprivate main(String[]) — допустимый кандидат и предпочтительнее main(). Launcher создаёт Test (T), затем вызывает унаследованный метод B0.

Правильный ответ — D. Неверные варианты по порядку (A = `Output: TN`; B = `Output: B0`; C = `Launch fails`): Предпочитает main без аргументов; пропускает конструктор; отвергает унаследованный main.

**Verification expectation:** Output: TB0. See exact steps in qualification manifest.

---

## OCP25-J12-030

**Correct answer: A, C — The output is A.; A String[] candidate has priority over a no-argument candidate.**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
Both declarations are valid candidates, but the Java 25 launch protocol prefers the one-parameter String[] form over a no-arg candidate. String... declares an array parameter, so static main(String...) prints A. A,C true; B reverses priority; D excludes eligible varargs; E rejects legal overloads.

### Пояснение (Русский)
Оба объявления — допустимые candidates, но launch protocol Java 25 предпочитает String[] с одним параметром, а не no-arg. String... объявляет массив, static main(String...) печатает A. A,C верны; B меняет приоритет; D исключает varargs; E отвергает перегрузки.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

## OCP25-J12-031

**Correct answer: D — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
The ordinary class compiles, including its valid instance main. But Test(int) suppresses a default constructor; no nonprivate zero-argument constructor exists for launcher construction. D correct; A wrongly requires launchability for source validity; B,C assume an instance is supplied automatically.

### Пояснение (Русский)
Обычный класс компилируется, instance main корректен. Но Test(int) подавляет default constructor; нет nonprivate zero-argument constructor для launcher. D верно; A требует launchability для компиляции; B,C предполагают автоматическое создание экземпляра.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-032

**Correct answer: A — Output: PA3B**

**Topic:** Flexible constructor body, local validation and epilogue · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
The prologue computes abs and performs static output without accessing the object under construction. The superclass receives 3, then the epilogue runs.

Distractors in order (B = `Output: A3PB`; C = `Output: PA-3B`; D = `Compilation fails`): Moves prologue after super; ignores validation; applies obsolete super-first rule.

### Пояснение (Русский)
Пролог вычисляет abs и печатает P, не обращаясь к строящемуся this. super получает 3, затем эпилог печатает B.

Правильный ответ — A. Неверные варианты по порядку (B = `Output: A3PB`; C = `Output: PA-3B`; D = `Compilation fails`): Переносит пролог после super; игнорирует abs; применяет старое super-first.

**Verification expectation:** Output: PA3B. See exact steps in qualification manifest.

---

## OCP25-J12-033

**Correct answer: A — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
Instance main is a candidate, but launcher construction requires a nonprivate zero-arg constructor. Test() is private, so launch fails after successful compilation. A correct; B confuses ordinary class validity and launch; C,D assume construction succeeds.

### Release transfer (R4.6)
Replace `private Test(){} void main()` with `private Test(){} public static void main(String[] args)`. Compile on 17 / 21 / 25: PASS / PASS / PASS. Static launch does not instantiate Test, so the private constructor does not matter.

### Пояснение (Русский)
Instance main — candidate, но launcher требует nonprivate zero-arg constructor. Test() private, запуск падает после компиляции. A верно; B путает допустимость класса и запуск; C,D предполагают успех создания.

Сравнение релизов R4.6: Замени `private Test(){} void main()` на `private Test(){} public static void main(String[] args)`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Статический запуск не создаёт Test, поэтому private конструктор не мешает.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-034

**Correct answer: B — Output: PIC4**

**Topic:** Flexible constructor delegation and instance initialization · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
The delegating constructor prologue runs first. this(n) invokes the target constructor, whose implicit super precedes field initialization I and body C. Delegating epilogue sees x=4.

Distractors in order (A = `Output: IPC4`; C = `Output: PIC1`; D = `Compilation fails`): Runs field initializer before prologue; ignores addition; rejects pre-this prologue.

### Пояснение (Русский)
Сначала пролог делегирующего конструктора P. this(n) вызывает целевой конструктор: после implicit super инициализируется поле I, тело C прибавляет 3. Эпилог видит x=4.

Правильный ответ — B. Неверные варианты по порядку (A = `Output: IPC4`; C = `Output: PIC1`; D = `Compilation fails`): Рано инициализирует поле; игнорирует прибавление; отвергает пролог перед this.

**Verification expectation:** Output: PIC4. See exact steps in qualification manifest.

---

## OCP25-J12-035

**Correct answer: C — Output: [a, c]:[bb]**

**Topic:** Module import and generic collector target type · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
java.base module import supplies Map, List, Stream and Collectors. groupingBy uses string length and preserves input order within the downstream lists.

Distractors in order (A = `Output: [a]:[bb]`; B = `Output: [bb]:[a, c]`; D = `Compilation fails`): Loses a member; reverses key lookup; rejects imported types or target typing.

### Пояснение (Русский)
Module import java.base предоставляет Map, List, Stream, Collectors. groupingBy группирует по длине строки, сохраняя порядок внутри списков.

Правильный ответ — C. Неверные варианты по порядку (A = `Output: [a]:[bb]`; B = `Output: [bb]:[a, c]`; D = `Compilation fails`): Теряет элемент; путает ключи; отвергает импортированные типы или target typing.

**Verification expectation:** Output: [a, c]:[bb]. See exact steps in qualification manifest.

---

## OCP25-J12-036

**Correct answer: D — Output: java.logging**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

**Reference:** 7.5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5.5)

### Explanation (English)
A module import also imports public types from exported packages of modules read transitively because of the imported module. java.sql requires transitive java.logging; Logger is defined there. D java.logging; A misses transitive imports; B confuses imported and defining module; C assumes java.lang/java.base ownership.

### Пояснение (Русский)
Module import также импортирует public types из exported packages модулей, читаемых транзитивно из-за импортируемого. java.sql requires transitive java.logging; Logger определён там. D java.logging; A игнорирует transitive imports; B путает импортируемый и defining module; C предполагает java.lang/java.base.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.logging".

---

## OCP25-J12-037

**Correct answer: A, D — Both imported modules make a public Date type available.; Compilation fails.**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 7.5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5.5)

### Explanation (English)
java.base exposes java.util.Date and java.sql exposes java.sql.Date, both under simple name Date. No single-type import or qualification disambiguates it. A,D true; B,E invent priority rules; C postpones name resolution to runtime.

### Release transfer (R4.6)
Replace `import module java.sql;` with `import module java.sql; import java.sql.Date;`. Compile on 17 / 21 / 25: FAIL / FAIL / PASS. The explicit single-type import resolves ambiguity; the original main prints nothing.

### Пояснение (Русский)
java.base открывает java.util.Date, java.sql — java.sql.Date, оба simple name Date. Нет single-type import или qualification. A,D верны; B,E придумывают правила приоритета; C переносит name resolution на runtime.

Сравнение релизов R4.6: Замени `import module java.sql;` на `import module java.sql; import java.sql.Date;`. Компиляция 17 / 21 / 25: FAIL / FAIL / PASS. Явный импорт типа разрешает неоднозначность; исходный main ничего не выводит.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-038

**Correct answer: A — Output: java.sql**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 6.5.5.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.5.1)

### Explanation (English)
The explicit single-type import java.sql.Date resolves the simple name despite both module imports. Date.class is defined by java.sql, so A correct. B assumes ambiguity remains; C chooses the other Date; D invents launch failure.

### Release transfer (R4.6)
Replace `import java.sql.Date;` with `import java.util.Date;`. Compile on 17 / 21 / 25: FAIL / FAIL / PASS. A single-type import selects java.util.Date instead of java.sql.Date.

### Пояснение (Русский)
Явный single-type import java.sql.Date разрешает simple name несмотря на оба module imports. Date.class определён java.sql, A верно. B считает неоднозначность сохранённой; C выбирает другой Date; D придумывает сбой запуска.

Сравнение релизов R4.6: Замени `import java.sql.Date;` на `import java.util.Date;`. Компиляция 17 / 21 / 25: FAIL / FAIL / PASS. Явный импорт выбирает java.util.Date вместо java.sql.Date.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.sql".

---

## OCP25-J12-039

**Correct answer: D — Output: java.base:0**

**Topic:** Single-type import resolves module-import collision · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
Explicit single-type import of java.util.Date wins over module-import-on-demand candidates. The constructor argument is epoch milliseconds.

Distractors in order (A = `Output: java.sql:0`; B = `Compilation fails due to ambiguous Date`; C = `Output: java.base:1`): Chooses sql.Date; ignores explicit import priority; changes epoch value.

### Пояснение (Русский)
Явный single-type import java.util.Date имеет приоритет над module import on demand. Конструктор принимает миллисекунды эпохи; getTime возвращает 0.

Правильный ответ — D. Неверные варианты по порядку (A = `Output: java.sql:0`; B = `Compilation fails due to ambiguous Date`; C = `Output: java.base:1`): Выбирает sql.Date; игнорирует приоритет явного импорта; меняет значение эпохи.

**Verification expectation:** Output: java.base:0. See exact steps in qualification manifest.

---

## OCP25-J12-040

**Correct answer: A — Output: ABA:false**

**Topic:** ScopedValue nested binding and restoration · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
The inner dynamic binding shadows A with B, then restores A on exit. After the outer run completes, no binding remains. ScopedValue is final in Java 25.

Distractors in order (B = `Output: ABB:true`; C = `Output: ABA:true`; D = `Compilation fails`): Fails to restore outer binding; leaks binding after outer exit; treats final API as preview.

### Пояснение (Русский)
Внутренняя динамическая привязка временно заменяет A на B. После выхода восстанавливается A, после внешнего run привязка отсутствует. ScopedValue финализирован в Java 25.

Правильный ответ — A. Неверные варианты по порядку (B = `Output: ABB:true`; C = `Output: ABA:true`; D = `Compilation fails`): Не восстанавливает внешнюю привязку; оставляет привязку после выхода; считает финальный API preview.

**Verification expectation:** Output: ABA:false. See exact steps in qualification manifest.

---

## OCP25-J12-041

**Correct answer: C — Output: [1, 3]:3**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 15.7.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.7.4)

### Explanation (English)
Arguments are evaluated left to right. i++ yields 1 and sets i=2; ++i sets i=3 and yields 3. List.of boxes the two values and preserves argument order. C correct; A uses the updated value for postfix, B invents a compile error, D misses the prefix increment.

### Пояснение (Русский)
Аргументы вычисляются слева направо. i++ возвращает 1 и устанавливает i=2; ++i устанавливает i=3 и возвращает 3. List.of упаковывает значения и сохраняет порядок. C верно; A подменяет результат postfix новым значением, B ошибочно предполагает сбой компиляции, D пропускает prefix increment.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "[1, 3]:3".

---

## OCP25-J12-042

**Correct answer: B — Output: 5**

**Topic:** Cross-topic sealed records, pattern matching and streams · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/); Java SE 25 API (https://docs.oracle.com/en/java/javase/25/docs/api/)

### Explanation (English)
The switch is exhaustive across both permitted records. Guarded positive A yields 3; negative A matches the next case and yields 0; B yields length 2. The stream sums 5.

Distractors in order (A = `Output: 3`; C = `Output: 7`; D = `Compilation fails`): Drops B; treats negative as absolute value; misses exhaustive unguarded cases.

### Пояснение (Русский)
Switch исчерпывает разрешённые records. A(3) проходит guard и даёт 3, A(-2) попадает во второй case и даёт 0, B("xy") даёт длину 2. Сумма 5.

Правильный ответ — B. Неверные варианты по порядку (A = `Output: 3`; C = `Output: 7`; D = `Compilation fails`): Теряет B; превращает отрицательное число в модуль; не учитывает исчерпывающие case.

**Verification expectation:** Output: 5. See exact steps in qualification manifest.

---

## OCP25-J12-043

**Correct answer: A — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 15.22.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.22.2)

### Explanation (English)
Relational > binds more tightly than &, so the right operand is a>0. Boolean & evaluates both operands, and a is unboxed from null. A correct; B incorrectly treats & as &&; C ignores both the left false and the exception; D rejects legal source.

### Пояснение (Русский)
Оператор > имеет более высокий приоритет, чем &, поэтому справа a>0. Boolean & вычисляет оба операнда; распаковка null вызывает NPE. A верно; B путает & с &&, C игнорирует false и исключение, D отвергает допустимый код.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-044

**Correct answer: B — Output: AB**

**Topic:** Cross-domain combined problems · **Difficulty:** L2

**Reference:** 8.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10)

### Explanation (English)
The record component field is final, but the StringBuilder it references is mutable. The implicit canonical constructor stores b, not a copy; append changes the shared object to AB. B correct; A rejects legal record syntax, C assumes deep immutability, D ignores the original A.

### Пояснение (Русский)
Поле компонента record является final, но StringBuilder изменяем. Неявный canonical constructor сохраняет b, а не копию; append изменяет общий объект до AB. B верно; A отвергает допустимый record, C предполагает глубокую неизменяемость, D теряет начальное A.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "AB".

---

## OCP25-J12-045

**Correct answer: B — Output: 4**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 8.10.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.4.2)

### Explanation (English)
The compact constructor assigns Math.abs(-4) to parameter n before the implicit component assignment. Deconstruction binds 4 and the guard 4>2 succeeds. B correct; A rejects legal compact constructor/pattern syntax, C ignores normalization, D assumes guard failure.

### Пояснение (Русский)
Compact constructor присваивает Math.abs(-4) параметру n до неявного присваивания полю компонента. Деконструкция связывает 4, guard 4>2 истинен. B верно; A отвергает допустимый синтаксис, C игнорирует нормализацию, D предполагает ложный guard.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-046

**Correct answer: C — Output: 1**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
The selector is a nonnull R. String s is an unconditional nested type pattern for the String component and can bind its null value. The first guard succeeds. C correct; A assumes no record match, B confuses the null component with a null selector, D skips the successful first label.

### Пояснение (Русский)
Selector — ненулевой R. String s — unconditional nested type pattern для компонента String, он может связать null. Первый guard истинен. C верно; A предполагает отсутствие match, B смешивает null компонента и selector, D пропускает успешную первую метку.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-047

**Correct answer: D — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 15.28.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.28.2)

### Explanation (English)
R covers the permitted subtype of sealed S, so the expression is exhaustive at compile time. Exhaustiveness does not make null match a type pattern. Without case null, evaluation throws NPE. D correct; A invents a result, B confuses exhaustiveness with null handling, C chooses the wrong exception.

### Пояснение (Русский)
R покрывает разрешённый subtype sealed S, выражение исчерпывающее при компиляции. Exhaustiveness не означает сопоставление null с type pattern. Без case null возникает NPE. D верно; A придумывает результат, B смешивает полноту покрытия и null handling, C выбирает неверное исключение.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-048

**Correct answer: A, C, E — Runtime overriding selects B.f(Object).; The output is 2.; The declared receiver type controls overload selection.**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** 15.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13)

### Explanation (English)
Receiver expression a has compile-time type A, so overload selection sees f(Object), applicable to String. Invocation on the captured B receiver uses overriding of that signature and returns 2. A,C,E true; B falsely disables virtual dispatch; D selects an overload absent from A.

### Пояснение (Русский)
Выражение a имеет compile-time type A: при выборе overload доступен f(Object), применимый к String. Вызов на захваченном B использует overriding этой сигнатуры и возвращает 2. A,C,E верны; B ошибочно исключает virtual dispatch, D выбирает overload, отсутствующий в A.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-049

**Correct answer: A — Output: 1:2**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 15.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.11.1)

### Explanation (English)
Field selection a.n uses compile-time type A, producing 1. The instance call a.f dispatches to B.f, whose body names B.n=2. A correct; B dispatches field access dynamically, C dispatches the method statically, D rejects legal field hiding.

### Пояснение (Русский)
Выбор поля a.n использует compile-time type A и даёт 1. Instance call a.f динамически выбирает B.f, где B.n=2. A верно; B ошибочно применяет dynamic dispatch к полю, C статически выбирает метод, D отвергает допустимое скрытие поля.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "1:2".

---

## OCP25-J12-050

**Correct answer: B — Output: 4:5**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Java 25 permits the early assignment to B.n, declared without an initializer. Before super executes, n=4. A invokes overridden B.f, printing 4; the epilogue increments n to 5. B correct; A applies the obsolete first-statement restriction, C misses early assignment, D executes the epilogue too soon.

### Release transfer (R4.6)
Replace `n=4;super();n++;` with `super();n=4;n++;`. Compile on 17 / 21 / 25: PASS / PASS / PASS. The superclass callback now observes the default value 0, before the subclass assignment; the final value is 5.

### Пояснение (Русский)
Java 25 допускает раннее присваивание B.n без declaration initializer. До super n=4. A вызывает переопределённый B.f и печатает 4; epilogue увеличивает n до 5. B верно; A применяет старое ограничение first statement, C пропускает раннее присваивание, D преждевременно выполняет epilogue.

Сравнение релизов R4.6: Замени `n=4;super();n++;` на `super();n=4;n++;`. Компиляция 17 / 21 / 25: PASS / PASS / PASS. Вызов метода из конструктора предка теперь видит значение по умолчанию 0 до записи потомка; итог 5.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4:5".

---

## OCP25-J12-051

**Correct answer: C — Compilation fails**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 18.5.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-18.html#jls-18.5.2)

### Explanation (English)
The invocation id(1) infers Integer using boxing; var fixes x to Integer. Assignment of double 2.5 cannot convert to Integer. C correct; A predicts a runtime cast although compilation fails; B assumes var can change its inferred type; D assumes execution (and the source has no print).

### Пояснение (Русский)
Вызов id(1) выводит Integer с boxing; var фиксирует тип x как Integer. double 2.5 нельзя присвоить Integer. C верно; A предсказывает runtime cast при ошибке компиляции, B предполагает изменение выведенного типа var; D предполагает выполнение (в исходнике нет print).

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-052

**Correct answer: D — Output: 1**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 4.5.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.5.1)

### Explanation (English)
A wildcard capture of ? extends Number accepts null, since null converts to any reference type. The concrete ArrayList is mutable. Stream filtering removes null, leaving one element. D correct; A counts the rejected element, B incorrectly bans null insertion, C assumes immutability.

### Пояснение (Русский)
Capture ? extends Number допускает null: null преобразуется к любому ссылочному типу. Конкретный ArrayList изменяем. Filter удаляет null, остаётся один элемент. D верно; A считает удалённый элемент, B ошибочно запрещает null, C предполагает неизменяемость.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-053

**Correct answer: C, E — Compilation fails.; Reading a lower-bounded wildcard does not expose Number.intValue.**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** 5.1.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html#jls-5.1.10)

### Explanation (English)
For ? super Integer the capture upper bound is Object. Stream preserves the captured element type; x.intValue() is not a member of Object. C,E true; A assumes execution; B incorrectly erases the wildcard through stream(); D mistakes the concrete construction type for the declared readable type.

### Пояснение (Русский)
Для ? super Integer верхняя граница capture — Object. Stream сохраняет захваченный тип элемента; у Object нет intValue(). C,E верны; A предполагает выполнение, B ошибочно убирает wildcard через stream(), D смешивает тип создаваемого объекта с объявленным типом чтения.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-054

**Correct answer: A — Throws ClassCastException**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** 4.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.2)

### Explanation (English)
The raw alias permits add(1) with an unchecked warning, polluting a List<String>. At the terminal operation the map adapter must pass a String to length; the actual Integer fails the cast. A correct; B incorrectly applies the generic restriction to a raw alias; C assumes numeric conversion to String; D confuses generic lists with reified arrays.

### Пояснение (Русский)
Raw alias позволяет add(1) с unchecked warning, загрязняя List<String>. При terminal operation адаптер map должен передать String в length; фактический Integer не проходит cast. A верно; B ошибочно применяет generic restriction к raw alias, C предполагает числовое преобразование к String, D смешивает generic list и reified array.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-055

**Correct answer: B — Output: [1, 2]**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
reversed() returns a reverse-order view backed by a. Its first element is a's last, 3. removeFirst removes that element from a, leaving [1,2]. B correct; A assumes unsupported mutation on mutable ArrayList, C removes the original first, D treats the view as an independent copy.

### Пояснение (Русский)
reversed() возвращает обратное представление, связанное с a. Его первый элемент — последний в a, то есть 3. removeFirst удаляет его из a: [1,2]. B верно; A предполагает запрет изменения mutable ArrayList, C удаляет исходный первый элемент, D считает view независимой копией.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "[1, 2]".

---

## OCP25-J12-056

**Correct answer: C — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/TreeSet (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/TreeSet.html)

### Explanation (English)
The comparator returns zero for a and b because both have length 1. TreeSet treats them as equivalent for membership; cc has length 2 and is retained. Sum=1+2=3. C correct; A undercounts lengths, B rejects valid comparator inference, D assumes both equal-length strings remain.

### Пояснение (Русский)
Comparator возвращает 0 для a и b: длина обеих 1. TreeSet считает их эквивалентными для membership; cc длины 2 сохраняется. Сумма 1+2=3. C верно; A занижает сумму, B отвергает допустимый вывод comparator, D сохраняет обе строки равной длины.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-057

**Correct answer: C — Output: 5**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/List (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/List.html)

### Explanation (English)
List.copyOf(a) yields an unmodifiable list whose elements do not reflect later structural changes to mutable a. After add(3), sizes are 3 and 2; concat.count=5. C correct; A treats a as unchanged, B incorrectly freezes the source, D treats the copy as a live view.

### Пояснение (Русский)
List.copyOf(a) создаёт unmodifiable list, элементы которого не отражают последующие структурные изменения mutable a. После add(3) размеры 3 и 2; concat.count=5. C верно; A игнорирует изменение a, B ошибочно замораживает источник, D считает копию live view.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "5".

---

## OCP25-J12-058

**Correct answer: D — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/Map (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Map.html)

### Explanation (English)
The key a exists, mapped to null. getOrDefault uses 9 only for an absent mapping; it returns null here. ofNullable creates an empty Optional, so orElse returns 3. D correct; A conflates null and absence, B ignores Optional fallback, C assumes ofNullable rejects null.

### Пояснение (Русский)
Ключ a существует со значением null. getOrDefault использует 9 только при отсутствии mapping; здесь возвращается null. ofNullable создаёт empty Optional, orElse возвращает 3. D верно; A смешивает null и отсутствие ключа, B игнорирует fallback, C считает ofNullable отвергающим null.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-059

**Correct answer: A — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
Integer.valueOf(1) has reference type Integer. remove(Object) is applicable by reference widening in strict invocation; remove(int) needs unboxing. The first 1 is removed, leaving [2,1], whose sum is 3. A correct; B selects index removal, C ignores removal, D invents ambiguity.

### Пояснение (Русский)
Integer.valueOf(1) имеет ссылочный тип Integer. remove(Object) применим через reference widening в strict invocation; remove(int) требует unboxing. Удаляется первая 1, остаётся [2,1], сумма 3. A верно; B выбирает удаление по индексу, C игнорирует удаление, D придумывает неоднозначность.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-060

**Correct answer: B — Output: 2**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
The int literal 1 selects remove(int) by identity conversion before boxing is considered for remove(Object). Index 1 contains 2; remaining [1,1] reduces to 2. B correct; A rejects valid overload resolution, C removes by value, D ignores removal.

### Пояснение (Русский)
Литерал int 1 выбирает remove(int) по identity conversion до рассмотрения boxing для remove(Object). Индекс 1 содержит 2; остаётся [1,1], сумма 2. B верно; A отвергает допустимый overload resolution, C удаляет по значению, D игнорирует удаление.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-061

**Correct answer: B — Output: 4**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/Optional (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Optional.html)

### Explanation (English)
Creating the lambda does not execute s.length(). s is effectively final and can be captured even though null. Optional.of(4) is present, so orElseGet never calls f. B correct; A confuses null capture with illegal capture, C evaluates the lambda eagerly, D invents zero.

### Пояснение (Русский)
Создание lambda не выполняет s.length(). s effectively final и захватывается даже при null. Optional.of(4) содержит значение, поэтому orElseGet не вызывает f. B верно; A смешивает захват null с недопустимым capture, C преждевременно вычисляет lambda, D придумывает 0.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-062

**Correct answer: C — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** 15.13.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.13.3)

### Explanation (English)
A bound method reference s::length evaluates the receiver at creation and throws NPE if it is null. The assignment to f fails before the Optional expression. C correct; A confuses runtime checking with syntax, B postpones receiver checking until invocation, D assumes lazy receiver checking as for the lambda in Q061.

### Пояснение (Русский)
Bound method reference s::length вычисляет receiver при создании и бросает NPE при null. Присваивание f не завершается, до Optional код не доходит. C верно; A смешивает runtime checking с синтаксисом, B откладывает проверку receiver до вызова, D предполагает ленивую проверку как в lambda Q061.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-063

**Correct answer: D — Output: 0:0**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** util/stream/Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
groupingBy creates groups for length 1 and length 2 as the input reaches it. Downstream filtering rejects all values in each group, leaving counting results zero for both existing keys. D correct; A assumes keys absent, B counts before downstream filtering, C rejects valid collector composition.

### Пояснение (Русский)
groupingBy создаёт группы длины 1 и 2 при поступлении элементов. Downstream filtering отвергает все значения каждой группы, counting даёт ноль для обоих существующих ключей. D верно; A предполагает отсутствие ключей, B считает до фильтрации, C отвергает допустимую композицию collectors.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0:0".

---

## OCP25-J12-064

**Correct answer: A — Output: 0**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/stream/Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
The upstream filter rejects a, bb, c before groupingBy sees any element. No key is created, so size is zero. A correct; B applies downstream-filtering semantics, C counts original elements rather than keys, D rejects legal collector composition.

### Пояснение (Русский)
Upstream filter отвергает a, bb, c до поступления элементов в groupingBy. Ключи не создаются, size=0. A верно; B применяет семантику downstream filtering, C считает исходные элементы вместо ключей, D отвергает допустимую композицию.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0".

---

## OCP25-J12-065

**Correct answer: A — Output: z**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/stream/Stream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Stream.html)

### Explanation (English)
Stream.toList returns an unmodifiable list and does not reject the null element here. Index 1 is valid and yields null; ofNullable produces empty, orElse returns z. A correct; B confuses it with a null-rejecting collector, C ignores fallback, D confuses read access with mutation.

### Пояснение (Русский)
Stream.toList возвращает unmodifiable list и здесь не отвергает null. Индекс 1 допустим и даёт null; ofNullable создаёт empty, orElse возвращает z. A верно; B путает с null-rejecting collector, C игнорирует fallback, D смешивает чтение и изменение.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "z".

---

## OCP25-J12-066

**Correct answer: B — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L2

**Reference:** util/stream/Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
Collectors.toUnmodifiableList explicitly rejects null elements, so collection throws NPE. B correct; A assumes silent null removal, C rejects legal source, D confuses null rejection with an attempted mutation of an already built list.

### Пояснение (Русский)
Collectors.toUnmodifiableList явно запрещает null elements, поэтому сборка бросает NPE. B верно; A предполагает молчаливое удаление null, C отвергает допустимый код, D смешивает запрет null с попыткой изменить готовый список.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-067

**Correct answer: C — Output: 7**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/stream/IntStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/IntStream.html)

### Explanation (English)
IntStream.sum uses int arithmetic. MAX_VALUE+1 wraps to MIN_VALUE, which is not greater than zero. Optional.filter yields empty and orElse returns 7. C correct; A ignores filtering, B assumes checked addition, D assumes automatic widening before summation.

### Пояснение (Русский)
IntStream.sum использует int arithmetic. MAX_VALUE+1 переполняется до MIN_VALUE, не больше нуля. Optional.filter даёт empty, orElse возвращает 7. C верно; A игнорирует фильтр, B предполагает checked addition, D предполагает автоматическое расширение до суммирования.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "7".

---

## OCP25-J12-068

**Correct answer: D — Output: 2147483648**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/stream/LongStream (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/LongStream.html)

### Explanation (English)
asLongStream widens each int to long before sum, so 2147483647+1=2147483648L without int overflow. The boxed Long passes the positive filter. D correct; A wrongly takes fallback, B widens too late, C rejects valid long literals and boxing.

### Пояснение (Русский)
asLongStream расширяет каждый int до long до sum, поэтому 2147483647+1=2147483648L без int overflow. Упакованный Long проходит положительный фильтр. D верно; A ошибочно выбирает fallback, B расширяет слишком поздно, C отвергает допустимые long literals и boxing.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2147483648".

---

## OCP25-J12-069

**Correct answer: D — Output: NoSuchElementException:C**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** 14.20.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.3)

### Explanation (English)
The try body calls orElseThrow on empty Optional, producing NoSuchElementException. Resource close then throws IllegalStateException("C"), which is suppressed on the primary exception. D correct; A reverses primary and suppressed, B assumes close replaces the primary failure, C rejects valid AutoCloseable and catch.

### Пояснение (Русский)
Тело try вызывает orElseThrow у empty Optional, возникает NoSuchElementException. Затем close бросает IllegalStateException("C"), которое добавляется как suppressed к первичному исключению. D верно; A меняет местами primary и suppressed, B считает close заменой первичного сбоя, C отвергает допустимые AutoCloseable и catch.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "NoSuchElementException:C".

---

## OCP25-J12-070

**Correct answer: A — Output: 0**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** 14.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.20.2)

### Explanation (English)
The try evaluates the stream sum to 3 and begins a return. finally executes before control leaves the method; its return 0 completes abruptly and replaces the earlier return. A correct; B ignores finally, C mistakes a discouraged pattern for illegal syntax, D invents an exception.

### Пояснение (Русский)
Try вычисляет сумму 3 и начинает return. До выхода выполняется finally; его return 0 завершает блок abruptly и заменяет предыдущий return. A верно; B игнорирует finally, C считает нежелательный шаблон запрещённым синтаксисом, D придумывает исключение.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0".

---

## OCP25-J12-071

**Correct answer: B — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** nio/file/Files (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/nio/file/Files.html)

### Explanation (English)
With the specified successful file operations, writeString stores two UTF-8 lines, Files.lines yields "1" and "2", parseInt maps them to ints, sum=3. TWR closes the stream. B correct; A assumes an unspecified I/O failure, C concatenates rather than sums, D counts instead of sums. Real I/O failures remain possible outside the exercise assumptions.

### Пояснение (Русский)
При успешных файловых операциях writeString записывает две строки UTF-8, Files.lines даёт "1" и "2", parseInt преобразует их в int, sum=3. TWR закрывает stream. B верно; A предполагает неуказанный сбой I/O, C конкатенирует вместо суммирования, D считает элементы. В реальной среде I/O failure возможен.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-072

**Correct answer: C — Output: ab**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/stream/Collectors (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/stream/Collectors.html)

### Explanation (English)
For the successful file operations, lines supplies a,b,a. distinct removes the duplicate, sorted orders a,b, joining has no delimiter and returns ab. C correct; A sorts without deduplication, B rejects the valid String-valued collector invocation, D ignores distinct. The TWR closes the stream.

### Пояснение (Русский)
При успешных файловых операциях lines даёт a,b,a. distinct удаляет повтор, sorted упорядочивает a,b, joining без разделителя возвращает ab. C верно; A сортирует без удаления повторов, B отвергает допустимый collector с результатом String, D игнорирует distinct. TWR закрывает stream.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "ab".

---

## OCP25-J12-073

**Correct answer: C — Output: [2024-02-29, 2024-03-29]**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** time/LocalDate (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
plusMonths adjusts an invalid target day to the last valid day. Jan 31 becomes Feb 29 in leap year 2024; Feb 29 independently becomes Mar 29. C correct; A ignores map, B assumes invalid-day exception instead of adjustment, D incorrectly carries Jan's original day into the second input.

### Пояснение (Русский)
plusMonths корректирует недопустимый день до последнего допустимого. 31 января превращается в 29 февраля високосного 2024; 29 февраля независимо превращается в 29 марта. C верно; A игнорирует map, B предполагает исключение вместо коррекции, D переносит исходный день января на второй элемент.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "[2024-02-29, 2024-03-29]".

---

## OCP25-J12-074

**Correct answer: D — Output: 2024-01-02:2024-01-01**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** time/LocalDate (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/time/LocalDate.html)

### Explanation (English)
d is effectively final, so capture is legal. LocalDate is immutable; plusDays returns Jan 2 without mutating Jan 1. D correct; A assumes mutation, B rejects valid capture, C discards the supplier result.

### Пояснение (Русский)
d effectively final, поэтому capture допустим. LocalDate неизменяем; plusDays возвращает 2 января без изменения 1 января. D верно; A предполагает мутацию, B отвергает допустимый capture, C теряет результат Supplier.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2024-01-02:2024-01-01".

---

## OCP25-J12-075

**Correct answer: A — Output: 10**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** util/concurrent/Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
The submitted void-compatible task visits the ten values 0..9; every increment updates the AtomicInteger. Future.get waits for normal completion and provides its happens-before guarantee; close also finishes the executor. A correct; B miscounts the half-open range, C ignores completion, D rejects valid Java 25 virtual-thread executor syntax.

### Пояснение (Русский)
Переданная void-compatible задача посещает десять значений 0..9; каждый increment обновляет AtomicInteger. Future.get ждёт нормального завершения и обеспечивает happens-before; close завершает executor. A верно; B неверно считает полуоткрытый диапазон, C игнорирует завершение, D отвергает допустимый virtual-thread executor.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "10".

---

## OCP25-J12-076

**Correct answer: B — Output: 100**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/concurrent/atomic/AtomicInteger (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/atomic/AtomicInteger.html)

### Explanation (English)
range(0,100) contains 100 values. Parallel forEach invokes the action for every value on normal completion; incrementAndGet atomically performs each read-modify-write. After completion get returns 100. B correct; A rejects valid lambda, C assumes a lost update or off-by-one, D ignores execution.

### Пояснение (Русский)
range(0,100) содержит 100 значений. Parallel forEach при нормальном завершении выполняет действие для каждого; incrementAndGet атомарно выполняет read-modify-write. После завершения get=100. B верно; A отвергает допустимую lambda, C предполагает потерю обновления или off-by-one, D игнорирует выполнение.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "100".

---

## OCP25-J12-077

**Correct answer: B — Output: 100**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** util/concurrent/ConcurrentHashMap (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html)

### Explanation (English)
The first merge installs 1 for absent x; each subsequent merge atomically combines the existing value with 1. On normal parallel completion there have been 100 merges, so x=100. B correct; A rejects valid method-reference adaptation, C loses an update or first insertion, D assumes the mapping is absent.

### Пояснение (Русский)
Первый merge устанавливает 1 для отсутствующего x; каждый следующий атомарно объединяет текущее значение с 1. После нормального parallel completion выполнено 100 merge, x=100. B верно; A отвергает допустимую адаптацию method reference, C теряет обновление или первую вставку, D предполагает отсутствие mapping.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "100".

---

## OCP25-J12-078

**Correct answer: C — Output: NoSuchElementException**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/concurrent/Future (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/Future.html)

### Explanation (English)
The callable throws NoSuchElementException in the task. Future.get reports exceptional completion via ExecutionException, whose cause is the original exception. The catch prints the cause's simple name. C correct; A assumes direct propagation, B confuses the task exception with the caller's Future.get wrapper, D prints the wrapper rather than its cause.

### Пояснение (Русский)
Callable бросает NoSuchElementException в задаче. Future.get сообщает exceptional completion через ExecutionException, cause — исходное исключение. Catch печатает simple name причины. C верно; A предполагает прямое распространение, B смешивает исключение задачи с wrapper Future.get у вызывающего, D печатает wrapper вместо cause.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "NoSuchElementException".

---

## OCP25-J12-079

**Correct answer: D — Output: 6**

**Topic:** Cross-domain combined problems · **Difficulty:** L3

**Reference:** util/concurrent/CompletableFuture (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/concurrent/CompletableFuture.html)

### Explanation (English)
completedFuture contains the List; thenApply transforms its value to the int sum 1+2+3=6, boxed as Integer. join retrieves that transformed value. D correct; A counts elements, B retains the original list, C rejects valid generic inference and boxing.

### Пояснение (Русский)
completedFuture содержит List; thenApply преобразует значение в int sum 1+2+3=6, упакованный в Integer. join возвращает преобразованное значение. D верно; A считает элементы, B сохраняет исходный список, C отвергает допустимый вывод типов и boxing.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "6".

---

## OCP25-J12-080

**Correct answer: A, C, D — The output is BA.; The reference captures the ScopedValue key.; The outer binding is restored after the inner scope exits.**

**Topic:** Cross-domain combined problems · **Difficulty:** L4

**Reference:** lang/ScopedValue (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/ScopedValue.html)

### Explanation (English)
K::get captures the nonnull ScopedValue receiver, not the result of invoking get. The nested dynamic binding shadows A with B; s.get observes B inside it. After exit the A binding is restored and the next s.get returns A. A,C,D true; B confuses receiver capture with value capture; E denies restoration.

### Пояснение (Русский)
K::get захватывает ненулевой receiver ScopedValue, не результат вызова get. Вложенная dynamic binding затеняет A значением B; s.get внутри наблюдает B. После выхода восстанавливается A и следующий s.get возвращает A. A,C,D верны; B смешивает capture receiver и capture значения, E отрицает восстановление.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "BA".
