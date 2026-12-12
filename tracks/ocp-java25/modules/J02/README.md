# J02 — Control Flow, Switch Expressions & Pattern Matching

Java SE 25, standard mode (no preview). Original practice, not live exam questions. Objective alignment remains provisional.

## Learning objectives / Цели
EN: Trace switch and loop control; prove definite assignment and reachability; analyze flow-scoped variables, guard order, dominance, exhaustiveness, null matching, record deconstruction and version boundaries.
RU: Отслеживать switch и циклы; доказывать definite assignment и достижимость; анализировать flow scope, порядок guard, dominance, исчерпываемость, null, декомпозицию record и границы версий.

## 1. Switch statement vs expression
EN: Colon groups can fall through; arrow rules cannot. Expressions require exhaustiveness and a value (yield in a block) or abrupt completion. Traditional statements may omit default; enhanced statements require exhaustiveness. An ordinary default does not handle null. Numeric labels must be compatible constant expressions and distinct.
RU: Группы с двоеточием допускают проваливание, стрелки нет. Выражения требуют исчерпываемости и значения (yield в блоке) или аварийного завершения. Традиционные инструкции могут не иметь default, расширенные обязаны быть исчерпывающими. Обычный default не обрабатывает null. Числовые метки должны быть совместимыми константными выражениями и различаться.

## 2. Flow scoping and guards
EN: Pattern variables exist where matching is established by flow rules. RHS of && can access a successful binding; RHS of || generally cannot, unless negation establishes it. Abrupt completion of a nonmatching branch can extend scope. Put specific patterns before broader unguarded patterns. Guards execute only after matching. Constant-true guards count as unguarded for dominance; constant-false guards are invalid.
RU: Переменные шаблона существуют там, где правила потока доказывают совпадение. RHS && видит успешную переменную; RHS || обычно нет, кроме отрицания, доказывающего совпадение. Аварийное завершение несовпадающей ветви может расширить область. Конкретные шаблоны ставьте перед общими без guard. Guard вычисляется после совпадения. Константный true эквивалентен отсутствию guard для dominance; false запрещён.

## 3. Record patterns
EN: Component patterns are matched recursively; arity must match. A nested unconditional type pattern can bind a null component, but a record pattern cannot deconstruct null. Accessor failure is wrapped in MatchException. Generic record arguments may be inferred. Unnamed patterns ignore components in Java 25.
RU: Компоненты сопоставляются рекурсивно; арность обязана совпадать. Вложенный безусловный типовой шаблон может связать null-компонент, но record pattern не декомпозирует null. Сбой accessor оборачивается в MatchException. Аргументы generic record могут выводиться. Безымянные шаблоны игнорируют компоненты в Java 25.

## 4. Loops and labels
EN: Basic for continue executes updates; break does not. Do-while continue reaches the condition. Break in switch exits that switch; continue targets a surrounding loop. Labeled break may target a block, labeled continue requires an iteration statement. Enhanced-for copies values/references rather than aliasing array slots.
RU: continue в for выполняет update; break нет. continue в do-while переходит к условию. break в switch завершает switch; continue относится к окружающему циклу. Именованный break может завершать блок; continue требует цикл. Enhanced-for копирует значения/ссылки, не связывает переменную с ячейкой массива.

## 5. Definite assignment and reachability
EN: DA is a compiler proof, not inference from actual runtime input. All relevant paths must assign before reading; final additionally requires definite unassignment before writing. Constant expressions affect rules. if(false) is allowed, while(false) is rejected for an unreachable body.
RU: DA — доказательство компилятора, а не предположение по фактическому входу. Все соответствующие пути должны присвоить до чтения; final требует definite unassignment перед записью. Константные выражения влияют на правила. if(false) допустим, while(false) запрещён из-за недостижимого тела.

## 6. Java 21 vs 25 (standard mode)
| Feature | Java 21 | Java 25 |
|---|---|---|
| Record patterns, reference pattern switch, when | Final | Final |
| Unnamed variables and patterns | Preview only | Final since 22 |
| General primitive patterns and long/boolean switch | Not supported | JEP 507 third preview only |
EN: Exact primitive component patterns in records are already standard in Java 21. Do not confuse them with generalized primitive matching. Preview is not presumed to be an exam objective.
RU: Точные примитивные шаблоны компонентов record уже стандартны в Java 21. Не путать их с обобщённым примитивным matching. Preview не считается экзаменационной темой автоматически.

## Exam English
- Exhaustive — исчерпывающее покрытие, не null-безопасность.
- Dominated — запрещённая метка из-за более раннего шаблона.
- Definitely assigned — доказано компилятором, а не наблюдалось при исполнении.
- Completes normally — нормальное завершение, не abrupt transfer.
- Before any output — до любого вывода; учитывайте частичный stdout.

## Study and verification
Attempt [80 questions](questions.en.md) in blocks of 20 (48 minutes per block), then read [EN/RU answers](answers.en-ru.md). Record missed rules and solve changed examples. Run tools/qualify_j02.py with JDK 25 from the repository. Do not count familiar questions as unseen mock evidence.

## References
[JLS 25 §6](https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html) · [§14](https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html) · [§15](https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html) · [§16](https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html) · [JEP 440](https://openjdk.org/jeps/440) · [JEP 441](https://openjdk.org/jeps/441) · [JEP 456](https://openjdk.org/jeps/456) · [JEP 507](https://openjdk.org/jeps/507)

Status: AUTHORED; independent review, exact official objectives, JDK 25 CI pending. No exam readiness claim.

## Exam-style admission and regression
72 single-answer / 8 multi-select, 91 executable cases. Historical run [48245711231](https://github.com/alimbetov/ckad-dojo/actions/runs/48245711231) observed 79/80: J02-027 outdated redundant-instanceof rule. Corrected using JLS 25 §15.20.2 and §14.30.3, plus a local JDK 21 test. Successor CI required.
