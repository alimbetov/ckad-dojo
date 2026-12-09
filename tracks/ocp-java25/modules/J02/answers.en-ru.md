# J02 — Answer key and detailed explanations

Sources: JLS SE 25 and JEP links in README.md. Authored; independent review and JDK 25 qualification pending.

## OCP25-J02-001

**Correct answer: D — 5**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.3)

### Explanation (English)
Selector 2 enters case 2, adding 2; colon fall-through then adds 3 at case 3. break exits switch before default. D=5. A assumes arrow rules; B rejects valid colon syntax; C assumes default runs after break.

### Пояснение (Русский)
Selector 2 входит в case 2, добавляет 2; colon fall-through добавляет 3 в case 3. break выходит до default. D=5. A предполагает arrow rules; B отвергает colon syntax; C считает default выполняемым после break.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-002

**Correct answer: B — 2**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 14.11.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.3)

### Explanation (English)
Arrow rule case 2 executes x=2 and terminates the switch normally without fall-through. B correct; A selects default; C sums adjacent rules; D selects case 3. Replacing arrows with colon groups requires explicit breaks to preserve behavior.

### Пояснение (Русский)
Arrow rule case 2 выполняет x=2 и завершает switch без fall-through. B верно; A выбирает default; C суммирует соседние правила; D выбирает case 3. Замена стрелок на colon groups требует break для сохранения поведения.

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
A switch-expression rule block cannot complete normally without a value. Local declaration int a=2 is not yield and leaves a normal exit. B correct; A predicts runtime; C assumes implicit last-expression result; D treats default as repairing a different invalid rule. Add yield a.

### Пояснение (Русский)
Блок switch expression не может нормально завершиться без значения. int a=2 — не yield и оставляет нормальный выход. B верно; A предсказывает runtime; C предполагает неявный результат последнего выражения; D считает default исправлением другого правила. Добавьте yield a.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-005

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.1)

### Explanation (English)
Switch expressions require exhaustive coverage. Cases 1 and 2 cannot cover int; the initializer n=1 does not relax that rule. D correct; A invents default zero; B,C assume execution before source checking. Add default->0 or the equivalent colon group.

### Пояснение (Русский)
Switch expression требует exhaustiveness. Cases 1 и 2 не покрывают int; инициализатор n=1 не ослабляет правило. D верно; A придумывает default 0; B,C предполагают выполнение до проверки исходника. Добавьте default->0 либо эквивалентную colon group.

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
A switch block uses either rules or labeled statement groups, not a mixture. The case uses ->, while default uses colon, so B. A,C,D predict outputs from invalid syntax. Change default to default->3.

### Пояснение (Русский)
Switch block использует либо rules, либо labeled statement groups, не смесь. Case со стрелкой, default с двоеточием, поэтому B. A,C,D предсказывают вывод недопустимого синтаксиса. Замените default на default->3.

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

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
Both final int constant expressions evaluate to 1. Duplicate case values are forbidden regardless of distinct names. D correct; A,B predict runtime exceptions; C assumes duplicate labels accepted. Changing b to 2 removes the collision.

### Пояснение (Русский)
Обе final int константы равны 1. Повтор case value запрещён независимо от разных имён. D верно; A,B предсказывают runtime; C считает дубли допустимыми. Замена b на 2 устраняет конфликт.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-014

**Correct answer: B — Compilation fails**

**Difficulty:** L2 · **Topic:** switch · **JLS / JEP:** 15.29 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.29)

### Explanation (English)
a is non-final and therefore not a constant variable, even if effectively final. A numeric case label requires a compatible constant expression. B correct; A,C,D assume execution. Declare final int a=1 to make it constant.

### Пояснение (Русский)
a не final, значит не constant variable, даже если effectively final. Числовой case требует совместимое constant expression. B верно; A,C,D предполагают выполнение. final int a=1 делает её константой.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-015

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
The constant 128 cannot be assigned to byte using constant narrowing. The case label must be compatible with the selector type, so D. A,B assume unreachable label accepted; C predicts arithmetic failure. Widen the selector to int or change the constant.

### Пояснение (Русский)
Константа 128 не представима в byte при constant narrowing. Case label должна быть совместима с selector, D. A,B предполагают принятие недостижимой метки; C предсказывает arithmetic failure. Расширьте selector до int или измените константу.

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

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Topic:** switch · **JLS / JEP:** 14.15 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.15)

### Explanation (English)
A break cannot transfer control through a switch expression; it does not yield a result. D correct; A invents zero; B assumes default after break; C assumes a value can be omitted. Replace break with yield a suitable int.

### Пояснение (Русский)
Break не может передать управление через switch expression и не возвращает значение. D верно; A придумывает 0; B предполагает default после break; C считает отсутствие значения допустимым. Замените break на yield с int.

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

**Correct answer: D — 3**

**Difficulty:** L2 · **Topic:** pattern · **JLS / JEP:** 6.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.1.1)

### Explanation (English)
Successful instanceof matches abc as String and introduces s on the RHS of && and in the true branch. Length is 3, which exceeds 2, so D. A prints threshold; B denies flow scope; C assumes guard fails.

### Пояснение (Русский)
Успешный instanceof сопоставляет abc со String, вводит s справа от && и в true branch. Длина 3 больше 2, D. A печатает порог; B отрицает flow scope; C считает guard ложным.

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

**Correct answer: D — ABC**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 6.3.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.2.2)

### Explanation (English)
If the negated match is true, throw prevents normal completion of that path. Reaching the next statement establishes that the original pattern matched. s=abc; toUpperCase yields ABC. A ignores transformation; B denies post-if flow scope; C assumes failed match.

### Пояснение (Русский)
Если отрицательный match истинен, throw исключает нормальное завершение пути. Достижение следующего statement гарантирует исходный match. s=abc; toUpperCase даёт ABC. A игнорирует преобразование; B отрицает post-if flow scope; C предполагает неуспешный match.

**Verification expectation:** "ABC"; normal completion.

---

## OCP25-J02-024

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 6.3.2.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.2.2)

### Explanation (English)
The nonmatching path prints N and can complete normally, so reaching later print does not establish a match. s is out of scope there; B. A predicts null dereference; C relies on the actual initializer; D assumes both prints run. Replacing the first print with throw establishes scope.

### Пояснение (Русский)
Путь без match печатает N и может завершиться нормально, поэтому достижение следующего print не гарантирует match. s вне scope, B. A предсказывает dereference; C опирается на инициализатор; D считает оба print выполняемыми. Замена первого print на throw устанавливает scope.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-025

**Correct answer: D — abc**

**Difficulty:** L4 · **Topic:** pattern · **JLS / JEP:** 6.3.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.3.1.2)

### Explanation (English)
The left negated pattern is false when o matches String, introducing s in the RHS of ||. s.isEmpty is false too; the entire condition is false and else sees s. D abc; A wrongly takes true branch; B ignores flow scope through negation; C omits else.

### Пояснение (Русский)
Левый отрицательный pattern ложен при match String, вводя s в RHS ||. s.isEmpty тоже false; всё условие false, else видит s. D abc; A ошибочно выбирает true branch; B игнорирует scope через отрицание; C пропускает else.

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

**Correct answer: D — 1**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
The first String pattern matches abcd and its nonconstant guard length>3 is true. The later String pattern is not dominated by this guarded label. D=1; A ignores successful first match; B assumes any guard dominates; C selects default.

### Пояснение (Русский)
Первый String pattern совпадает abcd, nonconstant guard length>3 истинен. Поздний String не доминируется guarded label. D=1; A игнорирует первый match; B считает любой guard доминирующим; C выбирает default.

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

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
A guard that is the constant expression true is treated as unguarded for dominance. The second String is therefore dominated. D correct; A,B,C assume execution. A nonconstant guard would not have that dominance effect.

### Пояснение (Русский)
Guard с constant expression true рассматривается как unguarded при dominance. Второй String dominated. D верно; A,B,C предполагают выполнение. Неконстантный guard не имел бы такого эффекта.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-034

**Correct answer: B — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
A guard with constant expression false is specifically forbidden. The compiler does not simply skip it. B correct; A assumes first guard succeeds; C,D assume runtime selection after invalid declaration. A nonconstant false-at-runtime guard is different.

### Пояснение (Русский)
Guard с constant expression false прямо запрещён. Компилятор не просто пропускает его. B верно; A считает первый guard истинным; C,D предполагают runtime selection после invalid declaration. Неконстантный guard, ложный при выполнении, отличается.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-035

**Correct answer: D — Compilation fails**

**Difficulty:** L3 · **Topic:** pattern · **JLS / JEP:** 14.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1)

### Explanation (English)
The unconditional Object pattern covers every nonnull value of selector type Object, and default is another match-all label. Both cannot coexist. D correct; A,B,C assume valid execution. Remove default; null still requires explicit case null.

### Пояснение (Русский)
Unconditional Object pattern покрывает все ненулевые значения selector Object, default — другая match-all label. Оба не могут сосуществовать. D верно; A,B,C предполагают выполнение. Удалите default; для null нужен явный case null.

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

**Correct answer: D — 0**

**Difficulty:** L2 · **Topic:** pattern · **JLS / JEP:** 14.11.1.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.11.1.2)

### Explanation (English)
case null matches the actual null selector and yields 0; Object covers remaining nonnull values. D correct; A uses the Object case for null; B wrongly requires default; C ignores explicit null label.

### Пояснение (Русский)
case null совпадает с null-selector и выдаёт 0; Object покрывает остальные nonnull. D верно; A использует Object case для null; B требует default; C игнорирует явную метку null.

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

**Correct answer: D — 5**

**Difficulty:** L2 · **Topic:** record · **JLS / JEP:** 14.30.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.30.2)

### Explanation (English)
Nonnull P is deconstructed by its component accessors; int patterns bind a=2,b=3. Addition is numeric 5. D correct; A uses concatenation; B assumes nonmatch; C rejects legal record pattern.

### Пояснение (Русский)
Nonnull P деконструируется через component accessors; int patterns связывают a=2,b=3. Числовая сумма 5. D верно; A использует конкатенацию; B предполагает nonmatch; C отвергает record pattern.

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

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
The outer record is non-null. Its unconditional nested String pattern binds the null component, so the equality test prints true. A null record cannot be deconstructed. Binding null does not dereference it, and records may have null reference components.

### Пояснение (Русский)
Внешний record ненулевой. Безусловный вложенный String-шаблон связывает null-компонент, поэтому сравнение выводит true. Null-record нельзя декомпозировать. Связывание null не разыменовывает его; ссылочные компоненты могут быть null.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J02-042

**Correct answer: C — N**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
String is not unconditional for an Object component. Null fails this nested type pattern; matching fails normally.

### Пояснение (Русский)
String не безусловен для компонента Object. Null не совпадает с таким вложенным шаблоном; сопоставление нормально не проходит.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-043

**Correct answer: D — N**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
A record pattern cannot deconstruct null, including when nested. The outer record matches but the component record pattern fails.

### Пояснение (Русский)
Record pattern не декомпозирует null, в том числе вложенный. Внешний record совпадает, но вложенный шаблон не проходит.

**Verification expectation:** "N"; normal completion.

---

## OCP25-J02-044

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1

### Explanation (English)
The pattern arity must equal record arity. P has two components, not one; ignoring a component still requires a pattern.

### Пояснение (Русский)
Арность шаблона должна совпадать с арностью record. У P два компонента; игнорирование компонента всё равно требует шаблон.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-045

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 6.3,14.30.1

### Explanation (English)
Component patterns cannot introduce duplicate variables in overlapping scopes. Repeating a does not mean a value equality test.

### Пояснение (Русский)
Шаблоны компонентов не могут вводить одинаковые переменные в пересекающейся области. Повтор a не означает проверку равенства.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-046

**Correct answer: B — 2**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1,18.5.5

### Explanation (English)
Record pattern type arguments are inferred from Box<String>; s is String, not raw Object. length is 2.

### Пояснение (Русский)
Аргументы типа record pattern выводятся из Box<String>; s имеет тип String, а не raw Object. Длина 2.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-047

**Correct answer: D — 2**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.11.1.2,14.30

### Explanation (English)
The first deconstruction succeeds but 1>2 is false. The unguarded P pattern then matches.

### Пояснение (Русский)
Первая декомпозиция успешна, но 1>2 ложно. Затем совпадает P без guard.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-048

**Correct answer: A — 1**

**Difficulty:** L5 · **Topic:** record · **JLS / JEP:** 14.30.2,14.11.1.2

### Explanation (English)
The nested unconditional String pattern binds null; the guard compares it safely. The selector itself is non-null.

### Пояснение (Русский)
Вложенный безусловный String-шаблон связывает null; guard безопасно сравнивает его. Сам селектор ненулевой.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-049

**Correct answer: D — MatchException before any output**

**Difficulty:** L5 · **Topic:** record · **JLS / JEP:** 14.30.2

### Explanation (English)
Deconstruction invokes the accessor. Its exception is wrapped in MatchException with the original cause; no value is printed.

### Пояснение (Русский)
Декомпозиция вызывает accessor. Его исключение оборачивается в MatchException с исходной причиной; вывода нет.

**Verification expectation:** "" then MatchException.

---

## OCP25-J02-050

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** record · **JLS / JEP:** 14.30.1, JEP 507

### Explanation (English)
Without preview, a primitive component pattern must match its primitive component type exactly. int-to-long pattern matching is not standard widening here.

### Пояснение (Русский)
Без preview примитивный шаблон компонента должен точно соответствовать типу. Сопоставление int с long здесь не стандартное расширение.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-051

**Correct answer: D — 2**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.9,14.22

### Explanation (English)
if(false) is legal under reachability rules; else executes. Unlike while(false), the then branch is permitted.

### Пояснение (Русский)
if(false) допустим по правилам достижимости; выполняется else. В отличие от while(false), then разрешён.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-052

**Correct answer: A — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.22

### Explanation (English)
The while(false) body is unreachable by the JLS rules. The compiler rejects it; Y is never executed.

### Пояснение (Русский)
Тело while(false) недостижимо по JLS. Компилятор отклоняет код; Y не выполняется.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-053

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 4.12.4,14.22

### Explanation (English)
b is a false constant variable, so the basic for body is unreachable. No runtime behavior is possible.

### Пояснение (Русский)
b — константная переменная false, поэтому тело for недостижимо. Выполнение невозможно.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-054

**Correct answer: B — Y**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.12,14.22

### Explanation (English)
b is not a constant variable; reachability permits the body. At runtime the condition is false, so only Y prints.

### Пояснение (Русский)
b не константная переменная; достижимость допускает тело. При выполнении условие ложно, выводится только Y.

**Verification expectation:** "Y"; normal completion.

---

## OCP25-J02-055

**Correct answer: D — 0:1**

**Difficulty:** L3 · **Topic:** flow · **JLS / JEP:** 14.13

### Explanation (English)
do executes once before testing; postfix prints 0 and increments to 1. The condition fails, followed by :1.

### Пояснение (Русский)
do выполняется до проверки; постфикс печатает 0 и увеличивает до 1. Условие ложно, затем :1.

**Verification expectation:** "0:1"; normal completion.

---

## OCP25-J02-056

**Correct answer: B, C — The output includes U1.; The final value of i is 3.**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.14.1,14.16

### Explanation (English)
continue transfers to the update expressions. B1 is skipped but U1 is printed; i advances. All three updates run, and the condition fails at i=3.

### Пояснение (Русский)
continue переходит к update. B1 пропускается, но U1 выводится; i увеличивается. Все три update выполняются, условие ложно при i=3.

**Verification expectation:** "B0U0U1B2U2"; normal completion.

---

## OCP25-J02-057

**Correct answer: D — 1**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.14.1,14.15

### Explanation (English)
break exits before the update at i=1. It does not increment to 2 or finish the full loop.

### Пояснение (Русский)
break выходит до update при i=1. Он не увеличивает до 2 и не завершает все итерации.

**Verification expectation:** "1"; normal completion.

---

## OCP25-J02-058

**Correct answer: B — 2:2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.13,14.16

### Explanation (English)
continue in do reaches the condition. First iteration increments to 1 and continues; second increments to 2, prints 2 and exits.

### Пояснение (Русский)
continue в do переходит к условию. Первая итерация увеличивает до 1; вторая до 2, печатает 2 и выходит.

**Verification expectation:** "2:2"; normal completion.

---

## OCP25-J02-059

**Correct answer: D — 3**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.16

### Explanation (English)
Only j=0 increments for each outer iteration; j=1 continues the outer loop. Three outer iterations yield 3.

### Пояснение (Русский)
Только j=0 увеличивает на каждой внешней итерации; j=1 продолжает внешний цикл. Три итерации дают 3.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-060

**Correct answer: A — 2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.15

### Explanation (English)
At i=0, j=0 and j=1 increment. j=2 triggers the labeled break, exiting both loops.

### Пояснение (Русский)
При i=0, j=0 и j=1 увеличивают n. j=2 вызывает именованный break, завершая оба цикла.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-061

**Correct answer: D — 2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.7,14.15

### Explanation (English)
A labeled break may target a labeled block. It exits at n=2 and skips the addition of 10.

### Пояснение (Русский)
Именованный break может завершать помеченный блок. Выход при n=2 пропускает прибавление 10.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-062

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.16

### Explanation (English)
A labeled continue must target an iteration statement, not an arbitrary block. A labeled break would be legal.

### Пояснение (Русский)
Именованный continue обязан ссылаться на цикл, а не произвольный блок. Именованный break был бы допустим.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-063

**Correct answer: D — 32**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.15

### Explanation (English)
Unlabeled break exits only the switch. n++ occurs twice and n+=10 three times, totaling 32.

### Пояснение (Русский)
Неименованный break завершает только switch. n++ выполняется дважды, n+=10 трижды, итого 32.

**Verification expectation:** "32"; normal completion.

---

## OCP25-J02-064

**Correct answer: B — 22**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.16

### Explanation (English)
continue targets the enclosing loop, skipping n+=10 for i=1. Each of the other iterations contributes 11.

### Пояснение (Русский)
continue относится к окружающему циклу, пропуская n+=10 при i=1. Остальные итерации дают по 11.

**Verification expectation:** "22"; normal completion.

---

## OCP25-J02-065

**Correct answer: D — ab**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 14.14.2

### Explanation (English)
The loop variable copies a reference. append mutates the shared object; reassigning b does not replace the array slot.

### Пояснение (Русский)
Переменная цикла копирует ссылку. append меняет общий объект; переназначение b не заменяет ячейку массива.

**Verification expectation:** "ab"; normal completion.

---

## OCP25-J02-066

**Correct answer: B — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 6.3

### Explanation (English)
j is scoped to the for initializer, condition, update and body; the later print cannot refer to it.

### Пояснение (Русский)
j видима в инициализаторе, условии, update и теле for; следующий print не может к ней обращаться.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-067

**Correct answer: D — 5**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.7

### Explanation (English)
Constant true establishes definite assignment after the if. There is no possible false outcome for this constant under DA rules.

### Пояснение (Русский)
Константа true устанавливает definite assignment после if. По правилам DA нет возможного ложного исхода для этой константы.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J02-068

**Correct answer: B, E — The original fails definite assignment.; Declaring b final makes it compile and print 5.**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.7

### Explanation (English)
The non-final boolean is not a constant variable; the false path leaves n unassigned under DA. final makes its true initializer a constant expression and establishes assignment. Locals have no automatic zero; rejected source never runs.

### Пояснение (Русский)
Boolean без final не константная переменная; ложный путь оставляет n неприсвоенной по DA. final делает true константным и устанавливает присваивание. Локальные не получают ноль автоматически; отклонённый код не запускается.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-069

**Correct answer: D — 3**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.11

### Explanation (English)
The do body runs before testing, and every normal exit assigns n. This differs from a while that might not execute.

### Пояснение (Русский)
Тело do выполняется до проверки, каждый нормальный выход присваивает n. Это отличается от while, который может не выполниться.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J02-070

**Correct answer: B — Compilation fails**

**Difficulty:** L5 · **Topic:** flow · **JLS / JEP:** 16.2.10

### Explanation (English)
A reachable break exits before n is assigned. DA requires assignment before every break that exits the loop.

### Пояснение (Русский)
Достижимый break выходит до присваивания n. DA требует присваивания перед каждым выходящим break.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-071

**Correct answer: D — 2**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.7

### Explanation (English)
A blank final local can be assigned once on mutually exclusive branches. Both paths assign n; else selects 2.

### Пояснение (Русский)
Пустую final-локальную можно присвоить по разу во взаимоисключающих ветвях. Оба пути присваивают n; else выбирает 2.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J02-072

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Topic:** flow · **JLS / JEP:** 16.2.12

### Explanation (English)
The loop cannot guarantee that n is definitely unassigned before each write. A later iteration could assign final again; compilation fails.

### Пояснение (Русский)
Цикл не гарантирует definite unassignment перед каждой записью. Следующая итерация могла бы повторно присвоить final; ошибка компиляции.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-073

**Correct answer: D — 10**

**Difficulty:** L5 · **Topic:** flow · **JLS / JEP:** 16.2.9

### Explanation (English)
Both normal exits assign n, including the break path. DA holds; case 1 selects 10.

### Пояснение (Русский)
Оба нормальных выхода присваивают n, включая путь break. DA выполняется; case 1 выбирает 10.

**Verification expectation:** "10"; normal completion.

---

## OCP25-J02-074

**Correct answer: C — Compilation fails**

**Difficulty:** L5 · **Topic:** flow · **JLS / JEP:** 16.2.9

### Explanation (English)
A traditional non-exhaustive switch may match no label and leave n unassigned. The switch itself is legal, but the read fails DA.

### Пояснение (Русский)
Традиционный неисчерпывающий switch может не совпасть ни с одной меткой и оставить n неприсвоенной. Сам switch допустим, чтение нарушает DA.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-075

**Correct answer: C, D, E — JEP 507 is a preview feature in Java 25.; Using int n=1 and case 1 makes this a legal standard switch.; Standard Java 25 rejects the code without preview.**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.11, JEP 507

### Explanation (English)
Both standard versions reject long switch selectors. JEP 507 is third preview, not final. A standard int selector with an int case works. A default cannot fix the unsupported selector type.

### Пояснение (Русский)
Обе стандартные версии отвергают long-селектор. JEP 507 — третий preview, не стабильная возможность. int-селектор и int-case допустимы. Default не исправляет неподдерживаемый тип.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-076

**Correct answer: C — Compilation fails**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 15.20.2, JEP 507

### Explanation (English)
A top-level primitive pattern is a Java 25 preview feature. In standard mode use an Integer pattern instead.

### Пояснение (Русский)
Примитивный шаблон верхнего уровня — preview Java 25. В стандартном режиме используйте Integer.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-077

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.11, JEP 507

### Explanation (English)
Primitive boolean switch is unsupported without preview. Exhaustively listing true and false cannot legalize the selector.

### Пояснение (Русский)
Switch по примитивному boolean без preview не поддерживается. Перечисление true и false не делает селектор допустимым.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-078

**Correct answer: B — Y**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.30.1, JEP 456

### Explanation (English)
Unnamed pattern variable _ is final since Java 22 and legal in standard Java 25. Standard Java 21 rejects it without its preview.

### Пояснение (Русский)
Безымянная переменная шаблона _ финализирована в Java 22 и допустима в стандартной Java 25. Стандартная Java 21 без preview отклоняет её.

**Verification expectation:** "Y"; normal completion.

---

## OCP25-J02-079

**Correct answer: D — Compilation fails**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 6.1,14.30.1, JEP 456

### Explanation (English)
_ introduces no usable identifier. The declaration may be legal in Java 25, but using _ as an expression is not.

### Пояснение (Русский)
_ не вводит доступный идентификатор. Объявление допустимо в Java 25, но использование _ как выражения запрещено.

**Verification expectation:** Compilation failure.

---

## OCP25-J02-080

**Correct answer: C — 3**

**Difficulty:** L4 · **Topic:** version · **JLS / JEP:** 14.30.1, JEP 456

### Explanation (English)
Unnamed pattern _ ignores the second component; x binds 3. The feature is final since Java 22 and needs preview in Java 21.

### Пояснение (Русский)
Безымянный шаблон _ игнорирует второй компонент; x связывает 3. Возможность финализирована в Java 22, в Java 21 требует preview.

**Verification expectation:** "3"; normal completion.
