# J12 — Bilingual answers

## OCP25-J12-001

**Correct answer: A — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
Java 22 finalized unnamed variables, so release 25 permits int _=1 and prints D. Release 21 standard mode rejects the unnamed declaration. A correct; B,C incorrectly accept 21; D incorrectly rejects 25. The comparison is between two release targets, not a claim that the feature first appeared in 25.

### Пояснение (Русский)
Java 22 финализировала unnamed variables, release 25 допускает int _=1 и печатает D. Standard release 21 отклоняет объявление. A верно; B,C ошибочно принимают 21; D отклоняет 25. Сравниваются два release target, не утверждается первое появление в 25.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "D".

---

## OCP25-J12-002

**Correct answer: B — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
The catch parameter _ discards the exception binding but does not prevent the catch body from executing; 25 prints C. Java 21 needs preview for this syntax. B correct; A denies final 25 support; C,D incorrectly accept standard 21.

### Пояснение (Русский)
Catch parameter _ игнорирует binding исключения, но не выполнение catch body; 25 печатает C. Java 21 требует preview для синтаксиса. B верно; A отрицает final support 25; C,D ошибочно принимают standard 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "C".

---

## OCP25-J12-003

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
BiFunction still takes two arguments; unnamed first parameter discards 3, b=4 produces 5. This lambda syntax is final since 22, legal in 25 without preview. C correct; A,D accept standard 21 incorrectly; B denies legal 25.

### Пояснение (Русский)
BiFunction всё ещё принимает два аргумента; unnamed первый игнорирует 3, b=4 даёт 5. Синтаксис стабилен с 22, допустим в 25 без preview. C верно; A,D ошибочно принимают standard 21; B отвергает 25.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "5".

---

## OCP25-J12-004

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
Record patterns are final in 21, but the unnamed component pattern _ is final only from 22. Under release 25 P binds x=1 and ignores y, printing 1. D correct; A,B accept 21 incorrectly; C denies 25. Replacing _ with int y makes the pattern standard 21.

### Пояснение (Русский)
Record patterns стабильны в 21, но unnamed component pattern _ — с 22. В release 25 P связывает x=1, игнорирует y, вывод 1. D верно; A,B ошибочно принимают 21; C отвергает 25. Замена _ на int y делает pattern стандартным в 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-005

**Correct answer: A, C — Neither standard release compiles.; Java 25 allows declaring an unnamed local but not referencing it.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
In 21 standard mode int _=1 is invalid. In 25 the declaration is legal but the identifier is intentionally unavailable, so print(_) fails. A,C true; B,E confuse an unnamed declaration with a readable local; D assumes preview is unnecessary in 21.

### Пояснение (Русский)
В standard 21 int _=1 недопустимо. В 25 объявление допустимо, но имя намеренно недоступно, поэтому print(_) не компилируется. A,C верны; B,E путают unnamed declaration с читаемой local; D считает preview ненужным в 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-006

**Correct answer: A — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP440 (https://openjdk.org/jeps/440)

### Explanation (English)
Named record patterns became final in Java 21. Both releases accept P(int a,int b) and deconstruct 1,2, printing 3. A correct; B assumes removal in 25; C assumes the feature first became standard after 21; D rejects both incorrectly.

### Пояснение (Русский)
Named record patterns стабильны с Java 21. Оба release принимают P(int a,int b), деконструируют 1,2, вывод 3. A верно; B предполагает удаление в 25; C считает финализацию после 21; D отвергает оба.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-007

**Correct answer: B — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP441 (https://openjdk.org/jeps/441)

### Explanation (English)
Pattern matching for switch with when guards is final from Java 21. The String x matches, length==1 is true and the result is 1 in both releases. B correct; A rejects both; C assumes removal in 25; D assumes 21 lacks standard guards.

### Пояснение (Русский)
Pattern matching for switch с when guards стабилен с Java 21. String x совпадает, length==1 true, результат 1 в обоих release. B верно; A отвергает оба; C предполагает удаление в 25; D считает standard guards отсутствующими в 21.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-008

**Correct answer: C — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP431 (https://openjdk.org/jeps/431)

### Explanation (English)
Sequenced collections became standard in Java 21. ArrayList implements the sequenced List contract; addFirst(0) inserts before 1, yielding [0,1,2] in both. C correct; A wrongly delays introduction; B denies support; D assumes removal in 25.

### Пояснение (Русский)
Sequenced collections стандартны с Java 21. ArrayList реализует sequenced List; addFirst(0) вставляет перед 1, [0,1,2] в обоих. C верно; A откладывает появление; B отрицает поддержку; D предполагает удаление в 25.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "[0, 1, 2]".

---

## OCP25-J12-009

**Correct answer: C — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP444 (https://openjdk.org/jeps/444)

### Explanation (English)
Virtual threads are final in Java 21. ofVirtual().unstarted creates a virtual thread without starting it; isVirtual is true in both releases. C correct; A wrongly attributes finalization to later Java; B denies support; D assumes removal. Thread kind does not depend on start state.

### Пояснение (Русский)
Virtual threads стабильны с Java 21. ofVirtual().unstarted создаёт virtual thread без запуска; isVirtual=true в обоих. C верно; A относит финализацию к поздней Java; B отрицает поддержку; D предполагает удаление. Тип потока не зависит от start state.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "true".

---

## OCP25-J12-010

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** JEP485 (https://openjdk.org/jeps/485)

### Explanation (English)
Gatherers were finalized in Java 24; release 21 lacks Stream.gather and Gatherers. In 25 scan starts at 1, emits 1*2=2 and 2*3=6, so [2,6]. D correct; A,B accept the missing API in 21; C wrongly rejects 25.

### Пояснение (Русский)
Gatherers финализированы в Java 24; release 21 не имеет Stream.gather и Gatherers. В 25 scan начинает с 1, выдаёт 1*2=2 и 2*3=6, [2,6]. D верно; A,B принимают отсутствующий API в 21; C отвергает 25.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "[2, 6]".

---

## OCP25-J12-011

**Correct answer: A — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP485 (https://openjdk.org/jeps/485)

### Explanation (English)
The API is missing in release 21, available in 25. windowFixed(2) emits [2,3] and partial [4], so count is 2. A correct; B,C accept 21 incorrectly; D rejects 25. Count is windows, not original elements.

### Пояснение (Русский)
API отсутствует в release 21, доступен в 25. windowFixed(2) выдаёт [2,3] и частичное [4], count=2. A верно; B,C ошибочно принимают 21; D отвергает 25. Считаются окна, не исходные элементы.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-012

**Correct answer: B, D — The output under Java 25 is 6.; Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** JEP506 (https://openjdk.org/jeps/506)

### Explanation (English)
ScopedValue is final in Java 25, preview in 21 and unavailable under standard release 21. where binds K to 3 for the dynamic extent of run; K.get()*2 prints 6. B,D true; A incorrectly makes a dynamic binding permanent; C treats final API as preview; E treats Java 21 preview as final.

### Пояснение (Русский)
ScopedValue стабилен в Java 25, preview в 21, недоступен в standard release 21. where связывает K с 3 на dynamic extent run; K.get()*2 печатает 6. B,D верны; A делает dynamic binding постоянной; C считает final API preview; E считает preview 21 стабильным.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "6".

---

## OCP25-J12-013

**Correct answer: B — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
The local n is initialized before the explicit super invocation, legal in Java 25's flexible constructor body. A receives n+1=3 and prints it. B correct; A applies old grammar to 25; C,D accept the pre-super local declaration under standard 21.

### Пояснение (Русский)
Локальная n инициализируется до explicit super, допустимо в flexible constructor body Java 25. A получает n+1=3 и печатает. B верно; A применяет старую грамматику к 25; C,D принимают pre-super local в standard 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-014

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L3

**Reference:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
B.n is an own field without a declaration initializer. Java 25 permits simple early assignment this.n=3; the subsequent superclass constructor does not overwrite it, so prints 3 after construction. C correct; A,D accept old 21 grammar; B wrongly bans all early instance field writes.

### Пояснение (Русский)
B.n — собственное поле без declaration initializer. Java 25 допускает простую раннюю запись this.n=3; superclass constructor его не перезаписывает, после создания вывод 3. C верно; A,D принимают старую грамматику 21; B запрещает все ранние записи instance field.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-015

**Correct answer: A, C — Neither standard release compiles.; A declaration initializer makes this early assignment illegal.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

**Reference:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Java 21 rejects the pre-super statement. Java 25 still forbids early assignment to own fields with declaration initializers; n=1 makes n ineligible. A,C true; B overgeneralizes the exception; D accepts invalid 21 grammar; E predicts output from rejected source. Remove =1 to allow this write in 25.

### Пояснение (Русский)
Java 21 отклоняет pre-super statement. Java 25 всё ещё запрещает раннюю запись в own fields с declaration initializer; n=1 делает n недопустимым. A,C верны; B обобщает исключение; D принимает invalid grammar 21; E предсказывает вывод отклонённого исходника. Удалите =1 для допустимой записи в 25.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-016

**Correct answer: A — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP507 (https://openjdk.org/jeps/507)

### Explanation (English)
A primitive long selector is not supported in standard Java 21 or 25. Java 25 extends primitive selectors only in the third preview (JEP 507). A correct; B,C,D incorrectly claim at least one standard release accepts this code. A default label does not change selector compatibility.

### Пояснение (Русский)
Primitive long selector не поддерживается standard Java 21 или 25. Java 25 расширяет primitive selectors только в third preview (JEP 507). A верно; B,C,D ошибочно принимают хотя бы один standard release. Default label не меняет совместимость selector.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-017

**Correct answer: A — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP507 (https://openjdk.org/jeps/507)

### Explanation (English)
The generalized top-level int pattern with primitive operand requires Java 25 preview. Neither standard target accepts it. A correct; B,C,D claim unsupported standard availability. Ordinary primitive comparisons do not imply primitive pattern support.

### Пояснение (Русский)
Generalized top-level int pattern с primitive operand требует Java 25 preview. Ни один standard target не принимает. A верно; B,C,D утверждают неподдерживаемую standard availability. Обычные сравнения примитивов не означают поддержку primitive pattern.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-018

**Correct answer: B — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** JEP459 (https://openjdk.org/jeps/459)

### Explanation (English)
String templates were previewed in Java 21 and 22; they did not become standard in 25. The STR template is rejected under both standard release targets. B correct; A,C,D assume at least one standard target accepts preview syntax. Use ordinary concatenation or formatting for stable code.

### Пояснение (Русский)
String templates preview в Java 21 и 22; не стали standard в 25. STR template отклоняется обоими standard release targets. B верно; A,C,D считают хотя бы один standard target принимающим preview syntax. Для стабильного кода используйте конкатенацию или форматирование.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-019

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** 7.5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5.5)

### Explanation (English)
Single-module import declarations are final in Java 25 (JEP 511), not standard Java 21. In 25 java.base exports java.util, so List is available and getFirst returns 4. C correct; A,D accept 21 syntax; B rejects legal 25. The getFirst API itself already exists in 21.

### Пояснение (Русский)
Single-module import declarations стабильны в Java 25 (JEP 511), не standard 21. В 25 java.base экспортирует java.util, List доступен, getFirst=4. C верно; A,D принимают syntax 21; B отвергает 25. Сам getFirst уже существует в 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-020

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L2

**Reference:** 7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.3)

### Explanation (English)
Java 25 finalizes compact source files and instance main methods (JEP 512). The compiler supplies an implicit class with a candidate main; the launcher invokes it and prints OK. D correct; A,B accept standard 21 preview syntax; C denies final 25.

### Пояснение (Русский)
Java 25 финализирует compact source files и instance main methods (JEP 512). Компилятор создаёт implicit class с candidate main; launcher вызывает и печатает OK. D верно; A,B принимают preview syntax в standard 21; C отвергает final 25.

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

**Correct answer: A — Output: 4**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
The field n=3 belongs to the implicitly declared class, whose instance is constructed before instance main runs. n+1 prints 4. A correct; B denies fields in compact source; C ignores addition; D wrongly assumes no instance can be constructed.

### Пояснение (Русский)
n=3 принадлежит implicitly declared class, экземпляр создаётся до instance main. n+1 печатает 4. A верно; B запрещает поля compact source; C игнорирует сложение; D считает создание экземпляра невозможным.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-023

**Correct answer: B — Output: 6**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.3)

### Explanation (English)
The compact compilation unit can contain multiple member methods. The candidate main invokes the instance helper twice(3), returning 6. B correct; A rejects valid launch; C bans helpers; D ignores multiplication.

### Пояснение (Русский)
Compact compilation unit может содержать несколько member methods. Candidate main вызывает instance helper twice(3), возвращает 6. B верно; A отклоняет запуск; C запрещает helper; D игнорирует умножение.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "6".

---

## OCP25-J12-024

**Correct answer: C — Output: A**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** @IO (https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/lang/IO.html)

### Explanation (English)
java.lang.IO is a Java 25 API and java.lang public types are implicitly imported. IO.println writes A followed by a line separator. C correct; A invents null; B denies a candidate instance main; D applies older API availability.

### Пояснение (Русский)
java.lang.IO — API Java 25, public types java.lang импортируются неявно. IO.println пишет A и line separator. C верно; A придумывает null; B отрицает candidate instance main; D применяет старую доступность API.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

## OCP25-J12-025

**Correct answer: C — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 8.1.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.8)

### Explanation (English)
An implicitly declared class of a compact unit must itself declare a candidate main. Private void main is not a candidate, so the source fails compilation, not merely launch. C correct; A transfers ordinary-class rules; B,D assume execution.

### Пояснение (Русский)
Implicitly declared class compact unit обязан объявить candidate main. Private void main не candidate, поэтому ошибка компиляции, не только запуска. C верно; A переносит правила обычного класса; B,D предполагают выполнение.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-026

**Correct answer: D — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 8.1.8 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.1.8)

### Explanation (English)
The helper f is not named main, so the implicitly declared class has no candidate main. This violates the compact compilation unit requirement. D correct; A applies ordinary-class validity; B,C invent output despite no launchable source.

### Пояснение (Русский)
Helper f не называется main, implicitly declared class не имеет candidate main. Нарушено требование compact compilation unit. D верно; A применяет допустимость обычного класса; B,C придумывают вывод без launchable source.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-027

**Correct answer: A — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
An ordinary explicitly declared class need not declare a launchable main, so private void main compiles as an ordinary method. The launcher has no candidate and fails. A correct; B transfers compact-unit restriction; C,D assume execution.

### Пояснение (Русский)
Обычный явно объявленный класс не обязан иметь launchable main, поэтому private void main компилируется как обычный метод. Launcher не находит candidate и падает. A верно; B переносит ограничение compact unit; C,D предполагают выполнение.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-028

**Correct answer: B — Output: A**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
Java 25 accepts void main with no parameters and protected, package or public access. Here main is static, so no instance is needed. B prints A; A invents null; C,D apply older public String[] requirements.

### Пояснение (Русский)
Java 25 допускает void main без параметров с protected, package или public access. Здесь main static, экземпляр не нужен. B печатает A; A придумывает null; C,D применяют старое требование public String[].

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

## OCP25-J12-029

**Correct answer: B — Output: 0**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
The nonprivate instance void main(String[]) is a candidate. Default no-arg constructor creates an instance; the launcher passes an empty argument array when no arguments are given. B=0; A assumes null; C,D reject legal instance launch.

### Пояснение (Русский)
Nonprivate instance void main(String[]) — candidate. Default no-arg constructor создаёт экземпляр; launcher передаёт пустой массив без аргументов. B=0; A предполагает null; C,D отклоняют instance launch.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0".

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

**Correct answer: A — Output: S**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
Static no-arg void main is a candidate and invokes without creating Test. The private constructor is irrelevant to launch. A S correct; B rejects legal class; C incorrectly requires an instance constructor; D invents default output.

### Пояснение (Русский)
Static no-arg void main — candidate, вызывается без создания Test. Private constructor не влияет на запуск. A S верно; B отвергает класс; C требует instance constructor; D придумывает default output.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "S".

---

## OCP25-J12-033

**Correct answer: A — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
Instance main is a candidate, but launcher construction requires a nonprivate zero-arg constructor. Test() is private, so launch fails after successful compilation. A correct; B confuses ordinary class validity and launch; C,D assume construction succeeds.

### Пояснение (Русский)
Instance main — candidate, но launcher требует nonprivate zero-arg constructor. Test() private, запуск падает после компиляции. A верно; B путает допустимость класса и запуск; C,D предполагают успех создания.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-034

**Correct answer: B — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 12.1.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.1.4)

### Explanation (English)
int main() is a legal ordinary method but does not meet the candidate main void return requirement. Compile succeeds, launch fails. B correct; A,D assume the launcher executes a nonvoid main; C wrongly requires every class to have a candidate.

### Пояснение (Русский)
int main() — допустимый обычный метод, но не удовлетворяет void return candidate main. Компиляция успешна, запуск падает. B верно; A,D считают launcher вызывающим nonvoid main; C требует candidate от каждого класса.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-035

**Correct answer: C — Output: 2**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 7.5.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.5.5)

### Explanation (English)
java.base exports java.util.stream, so the module import makes Stream's simple name available. Stream.of(1,2).count=2; static no-arg main is valid in 25. C correct; A ignores input; B denies a launch candidate; D rejects valid module import.

### Пояснение (Русский)
java.base экспортирует java.util.stream, module import открывает simple name Stream. Stream.of(1,2).count=2; static no-arg main допустим в 25. C верно; A игнорирует вход; B отрицает candidate; D отвергает module import.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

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

### Пояснение (Русский)
java.base открывает java.util.Date, java.sql — java.sql.Date, оба simple name Date. Нет single-type import или qualification. A,D верны; B,E придумывают правила приоритета; C переносит name resolution на runtime.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-038

**Correct answer: A — Output: java.sql**

**Topic:** Module imports, compact sources and main · **Difficulty:** L3

**Reference:** 6.5.5.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.5.1)

### Explanation (English)
The explicit single-type import java.sql.Date resolves the simple name despite both module imports. Date.class is defined by java.sql, so A correct. B assumes ambiguity remains; C chooses the other Date; D invents launch failure.

### Пояснение (Русский)
Явный single-type import java.sql.Date разрешает simple name несмотря на оба module imports. Date.class определён java.sql, A верно. B считает неоднозначность сохранённой; C выбирает другой Date; D придумывает сбой запуска.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.sql".

---

## OCP25-J12-039

**Correct answer: B — Output: java.base**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 6.5.5.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.5.2)

### Explanation (English)
The fully qualified name java.util.Date identifies the java.base class directly. No simple-name ambiguity needs resolving; static main prints java.base. B correct; A invents launch failure; C applies ambiguity to qualified access; D chooses java.sql.Date.

### Пояснение (Русский)
Полное имя java.util.Date прямо определяет класс java.base. Не нужно разрешать неоднозначность simple name; static main печатает java.base. B верно; A придумывает launch failure; C применяет ambiguity к qualified access; D выбирает java.sql.Date.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.base".

---

## OCP25-J12-040

**Correct answer: C — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L2

**Reference:** 7.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html#jls-7.3)

### Explanation (English)
An ordinary compilation unit implicitly imports java.lang public types, not every exported java.base package. List is in java.util and no import or qualification is given. C correct; A,B,D assume compilation succeeds. Add import java.util.List or import module java.base.

### Пояснение (Русский)
Обычная compilation unit неявно импортирует public types java.lang, не все exported packages java.base. List находится в java.util, import или qualification нет. C верно; A,B,D предполагают компиляцию. Добавьте import java.util.List или import module java.base.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-041

**Correct answer: C — Output: [1, 3]:3**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Arguments evaluate left to right; postfix contributes 1 and increments to 2, prefix increments to 3. List.of stores both boxed results.

### Пояснение (Русский)
Аргументы вычисляются слева направо: postfix даёт 1 и увеличивает до 2, prefix до 3. List.of сохраняет оба boxed результата.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "[1, 3]:3".

---

## OCP25-J12-042

**Correct answer: D — Output: true**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Short-circuit OR skips unboxing a on the RHS because the left condition is true.

### Пояснение (Русский)
Short-circuit OR пропускает распаковку a справа: слева true.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "true".

---

## OCP25-J12-043

**Correct answer: A — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Boolean & evaluates both sides, so a>0 unboxes null even with a false left operand.

### Пояснение (Русский)
Boolean & вычисляет обе стороны; a>0 распаковывает null даже при false слева.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-044

**Correct answer: B — Output: AB**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
A record stores a final reference, not a defensive copy; mutation through the shared reference is observable.

### Пояснение (Русский)
Record хранит final-ссылку, не защитную копию; изменение общей ссылки наблюдаемо.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "AB".

---

## OCP25-J12-045

**Correct answer: B — Output: 4**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Compact constructor normalizes n before implicit assignment. Record pattern deconstructs 4 and guard succeeds.

### Пояснение (Русский)
Компактный конструктор нормализует n до присваивания. Record pattern получает 4, guard успешен.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-046

**Correct answer: C — Output: 1**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
The nested unconditional String pattern can bind a null component; the guard succeeds for nonnull R selector.

### Пояснение (Русский)
Вложенный безусловный String pattern может связать null-компонент; guard успешен для ненулевого R.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-047

**Correct answer: D — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Coverage of the sealed hierarchy is exhaustive, but null selector requires explicit case null.

### Пояснение (Русский)
Покрытие sealed иерархии исчерпывающе, но null-селектор требует case null.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-048

**Correct answer: A, C, E — Runtime overriding selects B.f(Object).; The output is 2.; The declared receiver type controls overload selection.**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
The declared A receiver makes only f(Object) applicable in lookup; target Function accepts a String passed as Object. Dynamic dispatch invokes the B override of that signature.

### Пояснение (Русский)
Объявленный receiver A делает доступной при поиске только f(Object); Function принимает String как Object. Dynamic dispatch вызывает override B этой сигнатуры.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-049

**Correct answer: A — Output: 1:2**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Static field lookup uses A; overriding selects B.f whose body resolves B.n.

### Пояснение (Русский)
Static field lookup использует A; override выбирает B.f, тело которого разрешает B.n.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "1:2".

---

## OCP25-J12-050

**Correct answer: B — Output: 4:5**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Early assignment precedes super under Java 25. A calls B.f and sees 4; epilogue then increments.

### Пояснение (Русский)
Раннее присваивание предшествует super в Java 25. A вызывает B.f и видит 4; эпилог увеличивает.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4:5".

---

## OCP25-J12-051

**Correct answer: C — Compilation fails**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Inference chooses Integer from the initial argument; var fixes that static type and rejects Double assignment.

### Пояснение (Русский)
Inference выбирает Integer из первого аргумента; var фиксирует тип и отклоняет Double.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-052

**Correct answer: D — Output: 1**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Null is type-compatible with reference capture and ArrayList permits it. Filtering removes null.

### Пояснение (Русский)
Null совместим со ссылочным capture и ArrayList допускает его. Filter удаляет null.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-053

**Correct answer: C, E — Compilation fails.; Reading a lower-bounded wildcard does not expose Number.intValue.**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
The wildcard capture has Object as its upper bound. The stream retains that static element type, so intValue is not available without conversion.

### Пояснение (Русский)
Верхняя граница wildcard capture — Object. Stream сохраняет статический тип элемента, поэтому intValue недоступен без преобразования.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-054

**Correct answer: A — Throws ClassCastException**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Raw alias pollutes the generic list. A method-reference adapter casts the input to String when map executes.

### Пояснение (Русский)
Raw alias загрязняет generic list. Адаптер method reference приводит вход к String при выполнении map.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-055

**Correct answer: B — Output: [1, 2]**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
The reverse view maps its first element to the backing list last; removal writes through.

### Пояснение (Русский)
Reverse-view отображает первый элемент на последний исходного списка; удаление проходит через view.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "[1, 2]".

---

## OCP25-J12-056

**Correct answer: C — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
TreeSet retains one length-one element and one length-two element because compare-zero is membership equivalence; sum is 3.

### Пояснение (Русский)
TreeSet хранит один элемент длины 1 и один длины 2: compare-zero определяет принадлежность; сумма 3.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-057

**Correct answer: C — Output: 5**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
copyOf retains a structural snapshot of size 2; a grows to 3. Concatenation totals five elements.

### Пояснение (Русский)
copyOf сохраняет структурный снимок размера 2; a растёт до 3. Конкатенация даёт пять.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "5".

---

## OCP25-J12-058

**Correct answer: D — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
getOrDefault returns a mapped null; ofNullable creates empty Optional; orElse returns 3.

### Пояснение (Русский)
getOrDefault возвращает отображённый null; ofNullable создаёт empty; orElse возвращает 3.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-059

**Correct answer: A — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Reference remove selects remove(Object), deleting first 1; remaining [2,1] sum to 3.

### Пояснение (Русский)
Ссылочный remove выбирает remove(Object), удаляет первую 1; [2,1] суммируются в 3.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-060

**Correct answer: B — Output: 2**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Primitive int selects index removal; element 2 disappears, leaving [1,1].

### Пояснение (Русский)
Примитивный int выбирает удаление по индексу; элемент 2 исчезает, остаётся [1,1].

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-061

**Correct answer: B — Output: 4**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Lambda defers null dereference; present Optional does not invoke the fallback supplier.

### Пояснение (Русский)
Lambda откладывает разыменование null; present Optional не вызывает fallback supplier.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-062

**Correct answer: C — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Bound method reference evaluates and checks its receiver during creation, before Optional can avoid invoking it.

### Пояснение (Русский)
Bound method reference проверяет receiver при создании, ещё до того, как Optional сможет не вызывать его.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-063

**Correct answer: D — Output: 0:0**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Grouping creates keys 1 and 2 before downstream filtering; each downstream count is zero.

### Пояснение (Русский)
Grouping создаёт ключи 1 и 2 до downstream filtering; каждый count равен нулю.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0:0".

---

## OCP25-J12-064

**Correct answer: A — Output: 0**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Upstream filter removes every element before grouping; no key is created.

### Пояснение (Русский)
Upstream filter удаляет все элементы до grouping; ключи не создаются.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0".

---

## OCP25-J12-065

**Correct answer: A — Output: z**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Stream.toList permits null; Optional.ofNullable turns that element into empty and supplies z.

### Пояснение (Русский)
Stream.toList допускает null; Optional.ofNullable превращает элемент в empty и даёт z.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "z".

---

## OCP25-J12-066

**Correct answer: B — Throws NullPointerException**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
toUnmodifiableList rejects null even though Stream.toList can retain it.

### Пояснение (Русский)
toUnmodifiableList отклоняет null, хотя Stream.toList может его сохранить.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-067

**Correct answer: C — Output: 7**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
int sum wraps to MIN_VALUE, failing the filter; Optional returns 7.

### Пояснение (Русский)
int sum переполняется до MIN_VALUE, filter не проходит; Optional возвращает 7.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "7".

---

## OCP25-J12-068

**Correct answer: D — Output: 2147483648**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Widening before sum avoids int overflow; positive Long passes filter.

### Пояснение (Русский)
Расширение до sum избегает переполнения int; положительный Long проходит filter.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2147483648".

---

## OCP25-J12-069

**Correct answer: D — Output: NoSuchElementException:C**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
orElseThrow creates the primary NoSuchElementException; close failure is suppressed on it.

### Пояснение (Русский)
orElseThrow создаёт основное NoSuchElementException; сбой close подавлен на нём.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "NoSuchElementException:C".

---

## OCP25-J12-070

**Correct answer: A — Output: 0**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
The stream sum is evaluated first, but finally return 0 replaces the pending return.

### Пояснение (Русский)
Сумма stream вычисляется первой, но return 0 из finally заменяет ожидающий return.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0".

---

## OCP25-J12-071

**Correct answer: B — Output: 3**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Files.lines splits into lines; parseInt converts to primitive values and sum adds them; try closes the stream.

### Пояснение (Русский)
Files.lines разделяет строки; parseInt преобразует в примитивы, sum складывает; try закрывает поток.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-072

**Correct answer: C — Output: ab**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
distinct removes repeated a; sorted orders remaining a,b; joining concatenates without delimiters.

### Пояснение (Русский)
distinct удаляет повтор a; sorted упорядочивает a,b; joining соединяет без разделителя.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "ab".

---

## OCP25-J12-073

**Correct answer: C — Output: [2024-02-29, 2024-03-29]**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Each map invocation independently adds one month with day adjustment. The second starts from February 29, not January 31.

### Пояснение (Русский)
Каждый map независимо прибавляет месяц с корректировкой дня. Второй начинается с 29 февраля, не 31 января.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "[2024-02-29, 2024-03-29]".

---

## OCP25-J12-074

**Correct answer: D — Output: 2024-01-02:2024-01-01**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Captured d is effectively final; LocalDate arithmetic returns a new object without mutating d.

### Пояснение (Русский)
Захваченная d effectively final; арифметика LocalDate возвращает новый объект без изменения d.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2024-01-02:2024-01-01".

---

## OCP25-J12-075

**Correct answer: A — Output: 10**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
range excludes 10, giving ten atomic increments. Future.get waits and publishes their completion.

### Пояснение (Русский)
range исключает 10, давая десять атомарных инкрементов. Future.get ждёт и публикует завершение.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "10".

---

## OCP25-J12-076

**Correct answer: B — Output: 100**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
The terminal forEach completes all elements and incrementAndGet is atomic; no lost updates.

### Пояснение (Русский)
Терминальный forEach завершает все элементы, incrementAndGet атомарен; потерянных обновлений нет.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "100".

---

## OCP25-J12-077

**Correct answer: B — Output: 100**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
ConcurrentHashMap.merge is atomic for this key; parallel terminal operation completes all 100 updates.

### Пояснение (Русский)
ConcurrentHashMap.merge атомарен для ключа; parallel terminal operation завершает все 100 обновлений.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "100".

---

## OCP25-J12-078

**Correct answer: C — Output: NoSuchElementException**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
Task failure is wrapped by Future.get; getCause returns the Optional failure type.

### Пояснение (Русский)
Сбой задачи оборачивается Future.get; getCause возвращает тип сбоя Optional.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "NoSuchElementException".

---

## OCP25-J12-079

**Correct answer: D — Output: 6**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
thenApply maps the list to its primitive stream sum, and join retrieves that completed Integer.

### Пояснение (Русский)
thenApply преобразует список в сумму primitive stream, join получает завершённый Integer.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "6".

---

## OCP25-J12-080

**Correct answer: A, C, D — The output is BA.; The reference captures the ScopedValue key.; The outer binding is restored after the inner scope exits.**

**Topic:** Cross-domain combined problems · **Difficulty:** L5

### Explanation (English)
The method reference captures K, not K.get()'s result. get observes B inside the nested scope, then A after that scope exits.

### Пояснение (Русский)
Method reference захватывает K, не результат K.get(). Get наблюдает B внутри вложенной области, затем A после выхода.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "BA".
