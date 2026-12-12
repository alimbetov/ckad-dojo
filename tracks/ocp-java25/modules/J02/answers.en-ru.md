# J02 — Answer key and detailed explanations

Sources: JLS SE 25 and JEP links in README.md. Authored; independent review and JDK 25 qualification pending.

## OCP25-J02-001

**Correct answer: D — 5**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.3)

### Explanation (English)
Selector 2 enters case 2, adding 2; colon fall-through then adds 3 at case 3. break exits switch before default. D=5. A assumes arrow rules; B rejects valid colon syntax; C assumes default runs after break.

Try changing `case 2:x+=2;` to `case 2:x+=2;break;`. Predict the result first.

Execution enters case 2 with x equal to 0. The addition gives 2 and the new break exits the switch before case 3 can add another 3.

### Пояснение (Русский)
Мысленно поставь палец на case 2. Здесь x меняется с 0 на 2. После этой строки нет break, поэтому выполнение продолжается в case 3 и x становится 5. Затем break выводит из switch. Ответ D. Чтобы получить 2 (A), нужен более ранний выход. Синтаксис с двоеточиями допустим (B), а до присваивания 9 (C) управление не доходит.

Замени `case 2:x+=2;` на `case 2:x+=2;break;` и предскажи результат.

Начни со строки case 2 при x = 0. После прибавления x равен 2. Новый break выводит управление из switch раньше, чем case 3 успеет прибавить ещё 3.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-002

**Correct answer: B — 2**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 14.11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.3)

### Explanation (English)
Arrow rule case 2 executes x=2 and terminates the switch normally without fall-through. B correct; A selects default; C sums adjacent rules; D selects case 3. Replacing arrows with colon groups requires explicit breaks to preserve behavior.

Try changing `switch(2)` to `switch(7)`. Predict the result first.

No numbered label matches 7. The default arrow assigns 9 and control continues at print. Arrow rules execute just the selected arm.

### Пояснение (Русский)
Значение в switch равно 2. Ветвь case 2 со стрелкой присваивает x значение 2 и заканчивается. Ответ B. Ветвь default (A) нужна, только если ни одна метка не совпала. Для 5 (C) пришлось бы выполнить соседнюю ветвь, а 3 (D) — результат другой ветви.

Замени `switch(2)` на `switch(7)` и предскажи результат.

Для 7 нет подходящей числовой метки. Выполняется ветвь default со значением 9, затем управление переходит к print. У ветвей со стрелками продолжения в соседней ветви нет.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-003

**Correct answer: D — 6**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 15.28 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.28)

### Explanation (English)
The case 1 block declares local a=2; yield a*3 supplies the switch expression value 6, assigned to x. A ignores multiplication; B selects default; C rejects legal yield in a rule block.

### Пояснение (Русский)
Блок case 1 объявляет a=2; yield a*3 даёт switch expression значение 6, присваиваемое x. A игнорирует умножение; B выбирает default; C запрещает допустимый yield в блоке.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J02-004

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 15.28.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.28.1)

### Explanation (English)
A switch-expression rule block cannot complete normally without a value. Local declaration int a=2 is not yield and leaves a normal exit. B correct; A invents an implicit block result; C assumes implicit last-expression result; D treats default as repairing a different invalid rule. Add yield a.

### Пояснение (Русский)
Блок switch expression не может нормально завершиться без значения. int a=2 — не yield и оставляет нормальный выход. B верно; A придумывает неявный результат блока; C предполагает неявный результат последнего выражения; D считает default исправлением другого правила. Добавьте yield a.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-005

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.1)

### Explanation (English)
Switch expressions require exhaustive coverage. Cases 1 and 2 cannot cover int; the initializer n=1 does not relax that rule. A correct; D incorrectly uses the initializer to establish exhaustiveness; B,C assume execution before source checking. Add default->0 or the equivalent colon group.

### Пояснение (Русский)
Switch expression требует exhaustiveness. Cases 1 и 2 не покрывают int; инициализатор n=1 не ослабляет правило. A верно; D ошибочно использует инициализатор для exhaustiveness; B,C предполагают выполнение до проверки исходника. Добавьте default->0 либо эквивалентную colon group.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-006

**Correct answer: C — 0**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 14.11.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.2)

### Explanation (English)
This traditional int switch statement need not be exhaustive. Selector 8 matches no label, so the statement completes normally and x stays 0. C correct; A selects an unmatched case; B overgeneralizes expression exhaustiveness; D assumes a MatchException for traditional no-match.

### Пояснение (Русский)
Этот традиционный int switch statement не обязан быть exhaustive. 8 не совпадает с меткой, statement нормально завершается, x=0. C верно; A выбирает несовпавший case; B обобщает exhaustiveness expression; D предполагает MatchException при традиционном no-match.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J02-007

**Correct answer: D — 6:3**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 15.28.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.28.2)

### Explanation (English)
The selector is evaluated once as 2. Enter case 2, increment n to 3, fall through to the next colon group, yield 3*2=6. Output 6:3. A ignores increment; B incorrectly reselects default; C rejects valid colon expression with yield.

### Пояснение (Русский)
Selector вычисляется один раз как 2. Case 2 увеличивает n до 3, fall-through в следующую colon group, yield 3*2=6. Вывод 6:3. A игнорирует инкремент; B ошибочно выбирает default; C отвергает colon expression с yield.

**Verification expectation:** "6:3"; normal completion.

---

## OCP25-J02-008

**Correct answer: B — Compilation fails**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
A switch block uses either rules or labeled statement groups, not a mixture. The case uses ->, while default uses colon, so B. A ignores the uniform block grammar; C,D predict outputs from invalid syntax. Change default to default->3.

### Пояснение (Русский)
Switch block использует либо rules, либо labeled statement groups, не смесь. Case со стрелкой, default с двоеточием, поэтому B. A игнорирует единую грамматику блока; C,D предсказывают вывод недопустимого синтаксиса. Замените default на default->3.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-009

**Correct answer: D — 1**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
A comma-separated constant label denotes alternatives for one rule. The String B matches the second constant and yields 1. D correct; A wrongly selects default; B rejects legal multiple constants; C invents implicit zero.

### Пояснение (Русский)
Метка из констант через запятую задаёт альтернативы одного rule. String B совпадает со второй константой, yield 1. D верно; A выбирает default; B отвергает несколько констант; C придумывает implicit zero.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-010

**Correct answer: B — A, followed by NullPointerException**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 15.28.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.28.2)

### Explanation (English)
A is printed before evaluating the switch expression. The null selector matches neither constant nor ordinary default; evaluation throws NPE before assignment and the second print. B correct; A rejects legal source; C assumes default handles null; D selects a nonmatching B.

### Пояснение (Русский)
A выводится до вычисления switch expression. Null-selector не совпадает с константой или обычным default; NPE до присваивания и второго print. B верно; A отвергает код; C считает default обработчиком null; D выбирает несовпадающее B.

**Verification expectation:** "A" then NullPointerException.

---

## OCP25-J02-011

**Correct answer: D — 7**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.2)

### Explanation (English)
case null,default is a special combined label, covering null and remaining nonnull selector values. Here null selects 7. A rejects supported Java 25 syntax; B ignores explicit null handling; C selects unmatched A.

### Пояснение (Русский)
case null,default — специальная объединённая метка, покрывающая null и остальные nonnull selector values. Null выбирает 7. A отвергает синтаксис Java 25; B игнорирует явную обработку null; C выбирает несовпавшее A.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J02-012

**Correct answer: B — NullPointerException before any output**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 14.11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.3)

### Explanation (English)
Integer is a valid traditional selector type, but null without case null causes NPE before any rule executes. B correct; A rejects legal type; C assumes null equals 1; D assumes ordinary default matches null.

### Пояснение (Русский)
Integer — допустимый традиционный selector, но null без case null вызывает NPE до rule. B верно; A запрещает тип; C считает null равным 1; D считает обычный default совпадающим с null.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J02-013

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
Both final int constant expressions evaluate to 1. Duplicate case values are forbidden regardless of distinct names. A correct; D,B predict runtime exceptions; C confuses different names with different constant values. Changing b to 2 removes the collision.

### Пояснение (Русский)
Обе final int константы равны 1. Повтор case value запрещён независимо от разных имён. A верно; D,B предсказывают runtime; C путает разные имена и разные значения констант. Замена b на 2 устраняет конфликт.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-014

**Correct answer: B — Compilation fails**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 15.29 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.29)

### Explanation (English)
a is non-final and therefore not a constant variable, even if effectively final. A numeric case label requires a compatible constant expression. B correct; A,C assume execution; D confuses effectively final with a constant variable. Declare final int a=1 to make it constant.

### Пояснение (Русский)
a не final, значит не constant variable, даже если effectively final. Числовой case требует совместимое constant expression. B верно; A,C предполагают выполнение; D путает effectively final с constant variable. final int a=1 делает её константой.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-015

**Correct answer: C — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
The constant 128 cannot be assigned to byte using constant narrowing. The case label must be compatible with the selector type, so C. A,B assume unreachable label accepted; D wrongly exempts unreachable case constants from compatibility checks. Widen the selector to int or change the constant.

### Пояснение (Русский)
Константа 128 не представима в byte при constant narrowing. Case label должна быть совместима с selector, C. A,B предполагают принятие недостижимой метки; D ошибочно исключает недостижимые case constants из проверки совместимости. Расширьте selector до int или измените константу.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-016

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.2)

### Explanation (English)
In a switch statement an expression rule must be a statement expression (e.g. invocation or assignment). Arithmetic 2+3 is not one. B correct; A assumes the result may be discarded; C invents printing; D assumes default repairs invalid rule. In a switch expression arithmetic can supply a value.

### Пояснение (Русский)
В switch statement expression rule должна быть statement expression (например вызов или присваивание). Арифметика 2+3 не подходит. B верно; A предполагает отбрасывание результата; C придумывает печать; D считает default исправлением. В switch expression арифметика может дать значение.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-017

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.15 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.15)

### Explanation (English)
A break cannot transfer control through a switch expression; it does not yield a result. A correct; D invents zero; B assumes default after break; C assumes a value can be omitted. Replace break with yield a suitable int.

### Пояснение (Русский)
Break не может передать управление через switch expression и не возвращает значение. A верно; D придумывает 0; B предполагает default после break; C считает отсутствие значения допустимым. Замените break на yield с int.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-018

**Correct answer: B — IllegalArgumentException before any output**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 15.28.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.28.1)

### Explanation (English)
A throw rule is a legal abrupt completion of a switch expression. Selector 1 throws IllegalArgumentException; x assignment and print are never reached. B correct; A incorrectly requires yield on a throwing path; C treats default as fallback; D names a different exception.

### Пояснение (Русский)
Throw rule — допустимое abrupt completion switch expression. Selector 1 выбрасывает IllegalArgumentException; присваивание x и print не достигаются. B верно; A требует yield на throwing path; C считает default fallback; D называет другой тип.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J02-019

**Correct answer: D — 2**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 14.11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.1)

### Explanation (English)
Both enum constants are covered, so the switch expression is exhaustive without default. E.B selects 2. A demands default; B invents zero; C selects A.

### Пояснение (Русский)
Обе enum constants покрыты, switch expression exhaustive без default. E.B выбирает 2. A требует default; B придумывает 0; C выбирает A.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-020

**Correct answer: A, C — The expression is not exhaustive.; Adding case B -> 2; makes the expression exhaustive.**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.1)

### Explanation (English)
The static E type has constants A and B; only A is covered. A,C true: adding B makes it exhaustive. B wrongly uses initializer for type coverage; D predicts MatchException from invalid source; E demands redundant default.

### Пояснение (Русский)
Статический E имеет A и B; покрыта только A. A,C верны: добавление B даёт exhaustiveness. B ошибочно использует инициализатор; D предсказывает MatchException из invalid source; E требует лишний default.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-021

**Correct answer: A — 3**

**Difficulty:** L2 · **Topic:** pattern · **JLS / JEP:** 6.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.1.1)

### Explanation (English)
Successful instanceof matches abc as String and introduces s on the RHS of && and in the true branch. Length is 3, which exceeds 2, so A. D prints threshold; B denies flow scope; C assumes guard fails.

### Пояснение (Русский)
Успешный instanceof сопоставляет abc со String, вводит s справа от && и в true branch. Длина 3 больше 2, A. D печатает порог; B отрицает flow scope; C считает guard ложным.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-022

**Correct answer: C, D — The original source fails compilation.; Replacing || with && makes the condition compile.**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 6.3.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.1.2)

### Explanation (English)
RHS of || is evaluated when the pattern is false, where s is not introduced. C,D true: original fails; && would establish s and evaluate isEmpty=false. A assumes short-circuit repairs source; B predicts runtime; E removes rather than introduces s.

### Пояснение (Русский)
RHS || вычисляется при ложном pattern, где s не введена. C,D верны: исходник не компилируется; && установил бы s и isEmpty=false. A считает short-circuit исправлением исходника; B предсказывает runtime; E удаляет, не вводит s.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-023

**Correct answer: A — ABC**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 6.3.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.2.2)

### Explanation (English)
If the negated match is true, throw prevents normal completion of that path. Reaching the next statement establishes that the original pattern matched. s=abc; toUpperCase yields ABC. D ignores transformation; B denies post-if flow scope; C assumes failed match.

### Пояснение (Русский)
Если отрицательный match истинен, throw исключает нормальное завершение пути. Достижение следующего statement гарантирует исходный match. s=abc; toUpperCase даёт ABC. D игнорирует преобразование; B отрицает post-if flow scope; C предполагает неуспешный match.

**Verification expectation:** "ABC"; normal completion.

---

## OCP25-J02-024

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 6.3.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.2.2)

### Explanation (English)
The nonmatching path prints N and can complete normally, so reaching later print does not establish a match. s is out of scope there; B. A incorrectly uses the initializer's runtime type to establish scope; C relies on the actual initializer; D assumes both prints run. Replacing the first print with throw establishes scope.

### Пояснение (Русский)
Путь без match печатает N и может завершиться нормально, поэтому достижение следующего print не гарантирует match. s вне scope, B. A ошибочно использует runtime type инициализатора для scope; C опирается на инициализатор; D считает оба print выполняемыми. Замена первого print на throw устанавливает scope.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-025

**Correct answer: C — abc**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 6.3.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.1.2)

### Explanation (English)
The left negated pattern is false when o matches String, introducing s in the RHS of ||. s.isEmpty is false too; the entire condition is false and else sees s. C abc; A wrongly takes true branch; B ignores flow scope through negation; D omits else.

### Пояснение (Русский)
Левый отрицательный pattern ложен при match String, вводя s в RHS ||. s.isEmpty тоже false; всё условие false, else видит s. C abc; A ошибочно выбирает true branch; B игнорирует scope через отрицание; D пропускает else.

**Verification expectation:** "abc"; normal completion.

---

## OCP25-J02-026

**Correct answer: B — N**

**Difficulty:** L2 · **Topic:** pattern · **JLS / JEP:** 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
A top-level instanceof type pattern never matches a null reference. The else branch prints N. A assumes s is bound to null; C rejects legal pattern; D treats the test as a dereference.

### Пояснение (Русский)
Top-level instanceof type pattern не совпадает с null-ссылкой. Else печатает N. A предполагает s=null; C отвергает pattern; D считает тест разыменованием.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-027

**Correct answer: B — x**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 15.20.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.20.2)

### Explanation (English)
Java 25 permits this applicable same-type String pattern. The testing conversion is legal; nonnull x matches and prints x. A invents dereference; C assumes no match; D applies an obsolete restriction. Prior qualification records a Java 21 comparison as well; a null s would not match.

### Пояснение (Русский)
Java 25 разрешает применимый pattern того же типа String. Testing conversion допустим; ненулевой x совпадает и печатается. A придумывает dereference; C предполагает отсутствие match; D применяет устаревшее ограничение. Ранее зафиксирована проверка Java 21; null s не совпал бы.

**Verification expectation:** "x"; normal completion. Historical JDK25 CI exposed the outdated key; correction requires successor CI.

---

## OCP25-J02-028

**Correct answer: C — ab:a**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 4.12.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.4)

### Explanation (English)
Pattern variable s is not implicitly final. s+="b" assigns a new String ab to s; o still references a. C correct; A falsely forbids reassignment; B assumes alias variable changes with s; D ignores reassignment.

### Пояснение (Русский)
Pattern variable s не является implicit final. s+="b" присваивает новую String ab в s; o всё ещё ссылается на a. C верно; A запрещает переназначение; B считает переменную o меняющейся вместе с s; D игнорирует запись.

**Verification expectation:** "ab:a"; normal completion.

---

## OCP25-J02-029

**Correct answer: A — 1**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
The first String pattern matches abcd and its nonconstant guard length>3 is true. The later String pattern is not dominated by this guarded label. A=1; D ignores successful first match; B assumes any guard dominates; C selects default.

### Пояснение (Русский)
Первый String pattern совпадает abcd, nonconstant guard length>3 истинен. Поздний String не доминируется guarded label. A=1; D игнорирует первый match; B считает любой guard доминирующим; C выбирает default.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-030

**Correct answer: B — 2**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.2)

### Explanation (English)
ab matches the first String type but fails its guard. Matching continues to the second unguarded String, yielding 2. B correct; A ignores guard; C assumes dominance; D treats failed guard as immediate default.

### Пояснение (Русский)
ab совпадает с первым String type, но guard ложен. Поиск продолжается до второго unguarded String, значение 2. B верно; A игнорирует guard; C предполагает dominance; D считает ложный guard немедленным default.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-031

**Correct answer: A, B — The earlier CharSequence case dominates String.; Removing CharSequence makes the source compile and print 2.**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
CharSequence covers every nonnull String, so the later String label is dominated. A,B true. C leaves the dominance error and removes coverage; D postpones static checking; E assumes invalid source executes. Reverse the two labels to preserve both branches legally.

### Пояснение (Русский)
CharSequence покрывает любой ненулевой String, поэтому поздняя String dominated. A,B верны. C сохраняет dominance error и убирает coverage; D откладывает static check; E предполагает выполнение invalid source. Обратный порядок сохраняет обе ветки допустимо.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-032

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
The earlier unguarded String matches every String accepted by the later guarded String. Dominance rejects the latter before runtime. A correct; B,C,D are not possible outputs of this source. Put the guarded specialization first.

### Пояснение (Русский)
Ранний unguarded String совпадает с каждым String, принимаемым поздним guarded String. Dominance отклоняет поздний до runtime. A верно; B,C,D — невозможный вывод этого исходника. Поставьте guarded specialization первой.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-033

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
A guard that is the constant expression true is treated as unguarded for dominance. The second String is therefore dominated. A correct; D,B,C assume execution. A nonconstant guard would not have that dominance effect.

### Пояснение (Русский)
Guard с constant expression true рассматривается как unguarded при dominance. Второй String dominated. A верно; D,B,C предполагают выполнение. Неконстантный guard не имел бы такого эффекта.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-034

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
A guard with constant expression false is specifically forbidden. The compiler does not simply skip it. B correct; A assumes first guard succeeds; C invents an exception for a following total type case; D assumes runtime selection. A nonconstant false-at-runtime guard is different.

### Пояснение (Русский)
Guard с constant expression false прямо запрещён. Компилятор не просто пропускает его. B верно; A считает первый guard истинным; C придумывает исключение при следующем total type case; D предполагает runtime selection. Неконстантный guard, ложный при выполнении, отличается.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-035

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
The unconditional Object pattern covers every nonnull value of selector type Object, and default is another match-all label. Both cannot coexist. A correct; D,B,C assume valid execution. Remove default; null still requires explicit case null.

### Пояснение (Русский)
Unconditional Object pattern покрывает все ненулевые значения selector Object, default — другая match-all label. Оба не могут сосуществовать. A верно; D,B,C предполагают выполнение. Удалите default; для null нужен явный case null.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-036

**Correct answer: A, E — The expression is exhaustive by type coverage.; The original throws NullPointerException.**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 15.28.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.28.2)

### Explanation (English)
The unconditional Object pattern establishes exhaustive type coverage but does not handle a null selector. A,E true: NPE before print. B,C confuse coverage with null matching; D adds a forbidden second match-all label and ordinary default does not handle null.

### Пояснение (Русский)
Unconditional Object pattern даёт exhaustive type coverage, но не обрабатывает null-selector. A,E верны: NPE до print. B,C путают coverage с null matching; D добавляет запрещённую вторую match-all label, обычный default не обрабатывает null.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J02-037

**Correct answer: C — 0**

**Difficulty:** L2 · **Topic:** pattern · **JLS / JEP:** 14.11.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.2)

### Explanation (English)
case null matches the actual null selector and yields 0; Object covers remaining nonnull values. C correct; A uses the Object case for null; B wrongly requires default; D ignores explicit null label.

### Пояснение (Русский)
case null совпадает с null-selector и выдаёт 0; Object покрывает остальные nonnull. C верно; A использует Object case для null; B требует default; D игнорирует явную метку null.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J02-038

**Correct answer: C — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.2)

### Explanation (English)
An enhanced switch statement with pattern labels and Object selector must be exhaustive. String alone is insufficient, so C. A applies traditional statement no-match semantics; B postpones source failure; D assumes selector value is printed without a matching rule.

### Пояснение (Русский)
Enhanced switch statement с pattern labels и selector Object обязан быть exhaustive. Одного String недостаточно, C. A применяет traditional no-match; B переносит ошибку исходника на runtime; D считает значение печатаемым без подходящей ветки.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-039

**Correct answer: A — 5**

**Difficulty:** L2 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
Nonnull P is deconstructed by its component accessors; int patterns bind a=2,b=3. Addition is numeric 5. A correct; D uses concatenation; B assumes nonmatch; C rejects legal record pattern.

### Пояснение (Русский)
Nonnull P деконструируется через component accessors; int patterns связывают a=2,b=3. Числовая сумма 5. A верно; D использует конкатенацию; B предполагает nonmatch; C отвергает record pattern.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-040

**Correct answer: B — 8**

**Difficulty:** L3 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
R deconstructs into nonnull P; nested P deconstructs its int components. var infers int for a=2 and b=4; multiplication gives 8. B correct; A rejects nested record pattern; C adds instead; D concatenates.

### Пояснение (Русский)
R деконструируется в ненулевой P; вложенный P деконструирует int components. var выводит int для a=2,b=4; умножение даёт 8. B верно; A отвергает nested record pattern; C складывает; D конкатенирует.

**Verification expectation:** "8"; normal completion.

---

## OCP25-J02-041

**Correct answer: A, C — The outer P record must be non-null for a match.; The output is true.**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
The outer P is nonnull; its declared component type is String. A directly nested type pattern unconditional for that component type is null-matching, so s binds null and the equality prints true. A,C true; B assumes binding dereferences null; D transfers top-level matching rules; E invents a nonnull invariant for records.

### Пояснение (Русский)
Внешний P ненулевой; объявленный тип компонента String. Непосредственно вложенный type pattern, unconditional для типа компонента, допускает null, поэтому s связывается с null, сравнение печатает true. A,C верны; B считает binding разыменованием; D переносит top-level правила; E придумывает nonnull invariant record.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J02-042

**Correct answer: C — N**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
The component type is Object, so nested String is not unconditional for it. Null does not match that pattern; the overall match fails normally and else prints N. C correct; A incorrectly treats every nested pattern as null-matching; B rejects legal pattern; D assumes a failed match throws.

### Пояснение (Русский)
Тип компонента Object, поэтому nested String не unconditional для него. Null не совпадает; весь match завершается неуспехом, else печатает N. C верно; A считает любой nested pattern допускающим null; B отвергает pattern; D считает nonmatch исключением.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-043

**Correct answer: A — N**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
Outer R matches, but its p component is null. No record pattern matches null, so the nested P(var s) fails before deconstruction and else prints N. A correct; D rejects legal nesting; B confuses record pattern with unconditional type pattern; C assumes nonmatch is a dereference.

### Пояснение (Русский)
Внешний R совпадает, но p=null. Ни один record pattern не совпадает с null, nested P(var s) неуспешен до деконструкции, else печатает N. A верно; D отвергает вложенность; B путает record pattern с unconditional type pattern; C считает nonmatch разыменованием.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-044

**Correct answer: C — Compilation fails**

**Difficulty:** L2 · **Topic:** record · **JLS / JEP:** 14.30.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.1)

### Explanation (English)
P has two components, but the record pattern contains only one. The arity mismatch is a source error. C correct; A invents implicit ignored patterns; B,D assume partial positional matching is legal. Use P(int a,_) in standard Java 25 to ignore the second component.

### Пояснение (Русский)
P имеет два компонента, pattern содержит один. Несовпадение arity — ошибка исходника. C верно; A придумывает неявные ignored patterns; B,D считают частичный positional match допустимым. P(int a,_) в standard Java 25 игнорирует второй компонент.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-045

**Correct answer: C — Compilation fails**

**Difficulty:** L2 · **Topic:** record · **JLS / JEP:** 6.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4)

### Explanation (English)
Both nested patterns declare variable a in overlapping scope. Duplicate declaration is forbidden; repeating a does not constrain equality of components. C correct; A,D assume execution; B confuses a variable declaration with an equality constraint. Rename the second variable and compare explicitly in a guard or condition.

### Пояснение (Русский)
Оба вложенных pattern объявляют a в пересекающемся scope. Повтор объявления запрещён; повтор a не проверяет равенство компонентов. C верно; A,D предполагают выполнение; B путает объявление переменной с ограничением равенства. Переименуйте вторую переменную и сравните явно в guard или условии.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-046

**Correct answer: B — 2**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.1)

### Explanation (English)
Record-pattern inference uses the static Box<String> selector type, inferring Box<String> rather than a raw Box. var s has type String, so length() is legal and returns 2. B correct; A assumes nonmatch; C treats s as Object; D invents failed runtime cast.

### Пояснение (Русский)
Record-pattern inference использует статический Box<String>, выводя Box<String>, не raw Box. var s имеет String, length() допустим и возвращает 2. B верно; A предполагает nonmatch; C считает s типом Object; D придумывает failed cast.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-047

**Correct answer: A — 2**

**Difficulty:** L3 · **Topic:** record · **JLS / JEP:** 14.11.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.2)

### Explanation (English)
First P pattern binds x=1,y=2, but x>y is false. Matching continues to the next unguarded P, yielding 2. A correct; D assumes dominance from nonconstant guard; B jumps to default; C ignores guard.

### Пояснение (Русский)
Первый P связывает x=1,y=2, но x>y false. Поиск продолжается к следующему unguarded P, результат 2. A верно; D предполагает dominance от nonconstant guard; B переходит сразу к default; C игнорирует guard.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-048

**Correct answer: A — 1**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
The selector is a nonnull P. The nested String pattern is unconditional for the String component type, hence null-matching. s==null is safe and true, yielding 1. A correct; B assumes first pattern fails; C confuses null component with null selector; D ignores successful P match.

### Пояснение (Русский)
Selector — ненулевой P. Nested String unconditional для String-компонента, значит null-matching. s==null безопасно и true, результат 1. A верно; B считает первый pattern неуспешным; C путает null-компонент с null-selector; D игнорирует match P.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-049

**Correct answer: A — MatchException before any output**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
Record deconstruction invokes accessor x(); it throws IllegalStateException. The matching operation wraps that failure in MatchException with the original cause. A correct; D assumes direct field read; B treats exceptional accessor as normal nonmatch; C ignores the specified wrapper.

### Пояснение (Русский)
Деконструкция record вызывает accessor x(); он выбрасывает IllegalStateException. Matching оборачивает сбой в MatchException с исходным cause. A верно; D предполагает прямое чтение поля; B трактует исключение accessor как обычный nonmatch; C игнорирует wrapper.

**Verification expectation:** "" then MatchException.

---

## OCP25-J02-050

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** record · **JLS / JEP:** 14.30.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.1)

### Explanation (English)
Without preview, the primitive component pattern must be compatible under standard record-pattern rules; long cannot replace this int component type. B correct; A predicts runtime cast; C assumes ordinary widening applies to patterns; D treats an invalid pattern as normal nonmatch. Use int x or var x.

### Пояснение (Русский)
Без preview primitive component pattern должен соответствовать стандартным правилам record pattern; long не заменяет этот int component type. B верно; A предсказывает runtime cast; C считает обычное widening применимым к pattern; D трактует invalid pattern как nonmatch. Используйте int x или var x.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-051

**Correct answer: A — 2**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 14.22 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.22)

### Explanation (English)
Reachability deliberately permits the body of if(false) despite the constant condition. Runtime selects else, assigning x=2. A correct; D transfers while(false) rules; B ignores assignment; C selects then.

### Пояснение (Русский)
Reachability специально допускает тело if(false) несмотря на constant condition. Runtime выбирает else, x=2. A верно; D переносит правила while(false); B игнорирует запись; C выбирает then.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-052

**Correct answer: A — Compilation fails**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 14.22 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.22)

### Explanation (English)
The constant false while condition makes its body unreachable by JLS reachability rules. Compilation fails before either print. A correct; B describes a nonconstant false condition; C assumes dead-code elimination precedes source validity checking; D assumes execution.

### Пояснение (Русский)
Константное false в while делает тело unreachable по JLS. Ошибка компиляции до обоих print. A верно; B описывает неконстантное false; C считает dead-code elimination предшествующим проверке исходника; D предполагает выполнение.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-053

**Correct answer: A — Compilation fails**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.22 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.22)

### Explanation (English)
final boolean b=false is a constant variable, so the for condition is constant false and the loop body is unreachable. A correct; D,B,C predict outputs from invalid source. Removing final changes reachability analysis, even if b remains effectively final.

### Пояснение (Русский)
final boolean b=false — constant variable, for condition constant false, тело unreachable. A верно; D,B,C предсказывают вывод invalid source. Удаление final меняет reachability, даже если b effectively final.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-054

**Correct answer: B — Y**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 14.22 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.22)

### Explanation (English)
Non-final b is not a constant variable, so static reachability permits the while body. Runtime b=false skips it and prints Y. B correct; A treats effectively final as constant; C,D incorrectly execute X.

### Пояснение (Русский)
Non-final b не constant variable, static reachability допускает while body. Runtime b=false пропускает его, печатает Y. B верно; A считает effectively final константой; C,D ошибочно выполняют X.

**Verification expectation:** "Y"; normal completion.

---

## OCP25-J02-055

**Correct answer: D — 0:1**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 14.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.13)

### Explanation (English)
do executes the body before checking its condition. i++ prints old 0 and sets i=1. 1<0 is false, next print gives :1. D correct; A misses increment; B skips first body; C rejects legal do syntax.

### Пояснение (Русский)
do выполняет тело до проверки. i++ печатает старое 0, i=1. 1<0 false, следующий print :1. D верно; A пропускает increment; B пропускает первое тело; C отвергает do.

**Verification expectation:** "0:1"; normal completion.

---

## OCP25-J02-056

**Correct answer: B, C — The output includes U1.; The final value of i is 3.**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.14.1.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.14.1.3)

### Explanation (English)
Trace: i=0 prints B0 then U0; i=1 continues directly to updates, printing U1 without B1; i=2 prints B2 then U2. All updates increment, ending i=3. B,C true; A confuses continue with break; D includes skipped body; E assumes continue exits loop.

### Пояснение (Русский)
Трасса: i=0 печатает B0 затем U0; i=1 continue прямо к update, U1 без B1; i=2 печатает B2 затем U2. Все update увеличивают, итог i=3. B,C верны; A путает continue с break; D включает пропущенное тело; E считает continue выходом.

**Verification expectation:** "B0U0U1B2U2"; normal completion.

---

## OCP25-J02-057

**Correct answer: D — 1**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 14.14.1.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.14.1.3)

### Explanation (English)
i=0 completes body and update, giving 1. At i=1 break exits before another update. D=1; A executes the skipped increment; B assumes full loop; C ignores the first update.

### Пояснение (Русский)
i=0 завершает body и update, получает 1. При i=1 break выходит до следующего update. D=1; A выполняет пропущенный increment; B предполагает полный цикл; C игнорирует первый update.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-058

**Correct answer: B — 2:2**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.13 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.13)

### Explanation (English)
First i++ yields 0, sets i=1 and continues to the do condition, which is true. Second i++ yields 1, sets i=2, prints 2; condition false, then :2. B correct; A treats continue as break; C prints the old postfix value; D adds an extra increment.

### Пояснение (Русский)
Первый i++ выдаёт 0, ставит i=1, continue к do condition, которая true. Второй i++ выдаёт 1, ставит i=2, печатает 2; condition false, затем :2. B верно; A считает continue выходом; C печатает старое postfix; D добавляет лишний increment.

**Verification expectation:** "2:2"; normal completion.

---

## OCP25-J02-059

**Correct answer: D — 3**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.16 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.16)

### Explanation (English)
For each outer i, j=0 increments n once. At j=1 continue outer skips the remaining inner iterations and proceeds to the outer update. Three outer iterations contribute 3. D correct; A counts only one outer iteration; B assumes two inner increments; C ignores continue.

### Пояснение (Русский)
Для каждого outer i j=0 один раз увеличивает n. При j=1 continue outer пропускает остаток внутреннего цикла и идёт к outer update. Три outer iteration дают 3. D верно; A считает один outer; B предполагает два inner increment; C игнорирует continue.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-060

**Correct answer: A — 2**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.15 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.15)

### Explanation (English)
At i=0,j=0 and j=1, the condition is false and n increments twice. At j=2, i+j==2, break outer exits both loops. A=2; B counts the breaking iteration; C ignores break; D treats it as an inner-only exit.

### Пояснение (Русский)
При i=0,j=0 и j=1 условие false, n увеличивается дважды. При j=2 i+j==2, break outer выходит из обоих циклов. A=2; B считает прерывающую итерацию; C игнорирует break; D считает выходом только inner.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-061

**Correct answer: D — 2**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 14.15 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.15)

### Explanation (English)
A labeled break may exit any enclosing statement bearing its label, including a block. n increases to 2 and break skips n+=10. D correct; A ignores break; B ignores first increment; C incorrectly restricts labeled break to loops.

### Пояснение (Русский)
Labeled break может выйти из любого enclosing statement с меткой, включая блок. n увеличивается до 2, break пропускает n+=10. D верно; A игнорирует break; B игнорирует increment; C ограничивает labeled break циклами.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-062

**Correct answer: B — Compilation fails**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 14.16 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.16)

### Explanation (English)
A labeled continue must target an enclosing iteration statement. The label here belongs to a plain block, so B compile failure. A predicts runtime; C assumes execution; D confuses labeled continue with labeled break. break block would be legal.

### Пояснение (Русский)
Labeled continue должен нацеливаться на enclosing iteration statement. Здесь метка обычного блока, B ошибка компиляции. A предсказывает runtime; C предполагает выполнение; D путает labeled continue с labeled break. break block был бы допустим.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-063

**Correct answer: D — 32**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.15 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.15)

### Explanation (English)
i=0 and 2 select default, contributing 1+10 each. i=1 breaks only the switch, then contributes 10. Total 11+10+11=32. D correct; A applies loop continue; B omits later contributions; C ignores default increments.

### Пояснение (Русский)
i=0 и 2 выбирают default, по 1+10. i=1 break выходит только из switch, затем добавляет 10. Сумма 11+10+11=32. D верно; A применяет loop continue; B пропускает вклады; C игнорирует default increment.

**Verification expectation:** "32"; normal completion.

---

## OCP25-J02-064

**Correct answer: B — 22**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.16 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.16)

### Explanation (English)
For i=1, continue bypasses the remainder of the enclosing for body, not merely the switch. i=0 and 2 each contribute 11; total 22. B correct; A wrongly bans continue inside switch; C applies switch break; D omits an iteration's addition.

### Пояснение (Русский)
При i=1 continue пропускает остаток enclosing for body, не только switch. i=0 и 2 дают по 11, всего 22. B верно; A запрещает continue внутри switch; C применяет switch break; D теряет вклад итерации.

**Verification expectation:** "22"; normal completion.

---

## OCP25-J02-065

**Correct answer: D — ab**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.14.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.14.2)

### Explanation (English)
Enhanced for assigns the array's reference value to local b. append mutates the shared StringBuilder from a to ab; b=new StringBuilder("c") changes only b. D correct; A ignores mutation; B assumes loop variable final; C assumes assignment writes the slot.

### Пояснение (Русский)
Enhanced for присваивает ссылку из массива локальной b. append меняет общий StringBuilder с a на ab; b=new StringBuilder("c") меняет только b. D верно; A игнорирует mutation; B считает loop variable final; C считает assignment записью в массив.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J02-066

**Correct answer: B — Compilation fails**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 6.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3)

### Explanation (English)
The local j declared in the for initializer is scoped to that for statement, including condition, update and body, not following statements. B correct; A,C,D predict runtime values of an out-of-scope variable. Declare j before for to keep it accessible.

### Пояснение (Русский)
Локальная j в initializer for имеет scope внутри for, включая condition, update и body, не после него. B верно; A,C,D предсказывают runtime значения переменной вне scope. Объявите j до for для последующего доступа.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-067

**Correct answer: D — 5**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 16.2.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.7)

### Explanation (English)
The condition true is a boolean constant expression, so the nonassignment false path is vacuous for definite assignment. n is definitely assigned 5 before print. D correct; A omits output; B applies nonconstant-condition rule; C assumes default zero.

### Пояснение (Русский)
true — boolean constant expression, путь false без присваивания невозможен по DA. n definitely assigned 5 до print. D верно; A пропускает вывод; B применяет правило nonconstant condition; C предполагает default 0.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-068

**Correct answer: B, E — The original fails definite assignment.; Declaring b final makes it compile and print 5.**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 16.2.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.7)

### Explanation (English)
Non-final b is not a constant variable. DA considers the false path, leaving n unassigned before print. B,E true: final boolean b=true would make the condition constant and the read legal. A relies on runtime initializer; C predicts runtime; D transfers field defaults.

### Пояснение (Русский)
Non-final b не constant variable. DA учитывает путь false, n остаётся неназначенной перед print. B,E верны: final boolean b=true делает условие constant и чтение допустимым. A опирается на runtime initializer; C предсказывает runtime; D переносит field defaults.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-069

**Correct answer: D — 3**

**Difficulty:** L2 · **Topic:** flow · **JLS / JEP:** 16.2.11 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.11)

### Explanation (English)
A do loop executes its body at least once; n=3 precedes the false condition and every normal exit. D correct; A skips print; B applies a possibly zero-iteration loop rule; C assumes default. Contrast while with a nonconstant condition and no prior assignment.

### Пояснение (Русский)
do выполняет тело хотя бы раз; n=3 предшествует false condition и каждому нормальному выходу. D верно; A пропускает print; B применяет правило цикла с возможными нулём итераций; C предполагает default. Сравните while с nonconstant condition без предыдущей записи.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-070

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.10)

### Explanation (English)
Even with while(true), an exiting break may be reached before n=5. Since b is nonconstant, DA must consider that break path, so the final read fails. B correct; A ignores both breaks; C assumes second path always runs; D overlooks the unassigned break path despite guaranteed loop entry.

### Пояснение (Русский)
Даже в while(true) break может достигаться до n=5. b неконстантна, DA учитывает этот break path, поэтому финальное чтение не компилируется. B верно; A игнорирует break; C считает второй путь обязательным; D игнорирует break path без присваивания несмотря на гарантированный вход в цикл.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-071

**Correct answer: D — 2**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 16.2.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.7)

### Explanation (English)
The blank final local is definitely unassigned before each mutually exclusive branch and definitely assigned on both normal exits. Runtime b=false selects n=2. D correct; A wrongly counts two source assignments as two path assignments; B selects then; C assumes default.

### Пояснение (Русский)
Blank final local definitely unassigned до каждой взаимоисключающей ветки и definitely assigned на обоих normal exits. Runtime b=false выбирает n=2. D верно; A считает две записи в исходнике двумя записями на одном пути; B выбирает then; C предполагает default.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-072

**Correct answer: C — Compilation fails**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 16.2.12 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.12)

### Explanation (English)
Assignment to a blank final requires definite unassignment at that point. A repeated loop body cannot establish that property on subsequent iterations. C correct; A ignores that the same blank final is shared across iterations; B,D assume runtime. Declare final int n=i inside the loop for a fresh variable each iteration.

### Пояснение (Русский)
Запись blank final требует definite unassignment в точке записи. Повторяемое тело цикла не гарантирует это свойство на следующих итерациях. C верно; A игнорирует, что один blank final используется между итерациями; B,D предполагают runtime. final int n=i внутри тела создаст новую переменную каждой итерации.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-073

**Correct answer: D — 10**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 16.2.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.9)

### Explanation (English)
Both possible normal exits assign n: case 1 assigns 10 before break, default assigns 20. DA therefore holds after switch; actual k=1 prints 10. D correct; A overlooks default coverage and assigned break; B assumes zero; C selects default.

### Пояснение (Русский)
Оба normal exit присваивают n: case 1 — 10 до break, default — 20. DA после switch соблюдена, k=1 печатает 10. D верно; A игнорирует default coverage и присвоенный break; B предполагает 0; C выбирает default.

**Verification expectation:** "10"; normal completion.

---

## OCP25-J02-074

**Correct answer: C — Compilation fails**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 16.2.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.2.9)

### Explanation (English)
This traditional switch statement is legal without default but may complete normally with no matching label. That path leaves local n unassigned; the following read fails. C correct; A relies on current k; B applies enhanced-switch no-match failure; D invents default local initialization.

### Пояснение (Русский)
Traditional switch допустим без default, но может нормально завершиться без совпавшей метки. На этом пути local n неназначена; следующее чтение не компилируется. C верно; A опирается на текущее k; B применяет enhanced-switch no-match failure; D придумывает default initialization local.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-075

**Correct answer: C, D, E — JEP 507 is a preview feature in Java 25.; Using int n=1 and case 1 makes this a legal standard switch.; Standard Java 25 rejects the code without preview.**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** JEP507 (https://openjdk.org/jeps/507)

### Explanation (English)
Java 25 standard switch does not accept primitive long selectors; the extension is JEP 507, third preview. Standard Java 21 also rejects it. C,D,E true; A confuses exhaustiveness with selector legality; B claims premature availability; F confuses preview with final. An int selector and compatible int constant make the example standard.

### Пояснение (Русский)
Standard Java 25 switch не принимает primitive long selector; расширение — JEP 507, third preview. Standard Java 21 также отвергает. C,D,E верны; A путает exhaustiveness с допустимостью selector; B утверждает раннюю доступность; F путает preview с final. int selector и совместимая int-константа делают пример standard.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-076

**Correct answer: C — Compilation fails**

**Difficulty:** L3 · **Topic:** version · **JLS / JEP:** JEP507 (https://openjdk.org/jeps/507)

### Explanation (English)
In Java 25, generalized primitive top-level instanceof patterns require preview. Standard compilation rejects int n in this context. C correct; A,B,D assume execution. Use o instanceof Integer n in standard Java 25; it would match the boxed Integer 1.

### Пояснение (Русский)
В Java 25 обобщённые primitive top-level instanceof patterns требуют preview. Standard compilation отклоняет int n в данном контексте. C верно; A,B,D предполагают выполнение. o instanceof Integer n в standard Java 25 совпал бы с boxed Integer 1.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-077

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Topic:** version · **JLS / JEP:** JEP507 (https://openjdk.org/jeps/507)

### Explanation (English)
Primitive boolean switch is part of the generalized preview feature, not standard Java 25. Both true/false cases do not fix the unsupported selector type. D correct; A predicts runtime no-match; B confuses exhaustive coverage with allowed selector types; C assumes execution. A normal if/else or ternary is standard.

### Пояснение (Русский)
Primitive boolean switch — часть generalized preview, не standard Java 25. Cases true/false не исправляют неподдерживаемый selector. D верно; A предсказывает runtime no-match; B путает exhaustive coverage с допустимыми selector types; C предполагает выполнение. Обычные if/else или ternary стандартны.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-078

**Correct answer: B — Y**

**Difficulty:** L2 · **Topic:** version · **JLS / JEP:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
Unnamed variable in a type pattern is final since Java 22. Standard Java 25 accepts String _ and matches nonnull a, printing Y. B correct; A assumes dereference; C assumes nonmatch; D applies pre-final Java 21 restrictions. Java 21 needs its corresponding preview.

### Пояснение (Русский)
Unnamed variable в type pattern стабилен с Java 22. Standard Java 25 принимает String _, совпадает с ненулевым a, печатает Y. B верно; A предполагает dereference; C предполагает nonmatch; D применяет ограничения до финализации Java 21. Java 21 требует соответствующий preview.

**Verification expectation:** "Y"; normal completion.

---

## OCP25-J02-079

**Correct answer: D — Compilation fails**

**Difficulty:** L2 · **Topic:** version · **JLS / JEP:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
An unnamed pattern variable intentionally introduces no usable name. The pattern can match, but print(_) is illegal because _ cannot be referenced as an expression. D correct; A,B,C assume execution. Use String s and print(s) if the bound value is needed.

### Пояснение (Русский)
Unnamed pattern variable намеренно не вводит используемое имя. Pattern может совпасть, но print(_) недопустим, _ нельзя использовать как expression. D верно; A,B,C предполагают выполнение. Используйте String s и print(s), если нужно значение.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-080

**Correct answer: C — 3**

**Difficulty:** L2 · **Topic:** version · **JLS / JEP:** JEP456 (https://openjdk.org/jeps/456)

### Explanation (English)
P has two components. int x binds the first 3, and the unnamed pattern _ matches and ignores the second. C correct; A assumes nonmatch; B prints the ignored component; D applies Java 21 non-preview limitations. Java 22 finalized unnamed patterns.

### Пояснение (Русский)
P имеет два компонента. int x связывает первый 3, unnamed pattern _ совпадает и игнорирует второй. C верно; A предполагает nonmatch; B печатает игнорируемый компонент; D применяет ограничения Java 21 без preview. Java 22 финализировал unnamed patterns.

**Verification expectation:** "3"; normal completion.
