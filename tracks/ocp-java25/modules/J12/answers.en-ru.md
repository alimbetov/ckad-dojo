# J12 — Bilingual answers

## OCP25-J12-001

**Correct answer: A — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Unnamed variables became final in Java 22; the initializer runs but the variable cannot be read.

### Пояснение (Русский)
Unnamed variables стабильны с Java 22; инициализатор выполняется, переменная недоступна для чтения.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "D".

---

## OCP25-J12-002

**Correct answer: B — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Unnamed catch parameters are final language syntax from Java 22; Java 21 requires preview.

### Пояснение (Русский)
Unnamed catch parameters — стабильный синтаксис с Java 22; Java 21 требует preview.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "C".

---

## OCP25-J12-003

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
An unnamed lambda parameter may discard an input in Java 22+; it does not alter the SAM arity.

### Пояснение (Русский)
Unnamed lambda parameter может игнорировать вход с Java 22; арность SAM не меняется.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "5".

---

## OCP25-J12-004

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Unnamed record component patterns are final since Java 22, whereas named record patterns were already final in Java 21.

### Пояснение (Русский)
Unnamed record patterns стабильны с Java 22; именованные record patterns уже стабильны в Java 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-005

**Correct answer: A, C — Neither standard release compiles.; Java 25 allows declaring an unnamed local but not referencing it.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Java 21 standard mode rejects unnamed variables; Java 25 allows declaration but not use of the unnamed variable as an expression.

### Пояснение (Русский)
Стандартный режим Java 21 отклоняет unnamed variables; Java 25 разрешает объявление, но не использование unnamed variable как выражения.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-006

**Correct answer: A — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Record patterns were finalized in Java 21 (JEP 440), so named components work in both releases.

### Пояснение (Русский)
Record patterns финализированы в Java 21 (JEP 440), именованные компоненты работают в обеих версиях.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-007

**Correct answer: B — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Pattern switch with when guards is final in Java 21 (JEP 441).

### Пояснение (Русский)
Pattern switch с when guards стабилен в Java 21 (JEP 441).

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "1".

---

## OCP25-J12-008

**Correct answer: C — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Sequenced collection API arrived in Java 21; addFirst is available in both releases.

### Пояснение (Русский)
Sequenced collections появились в Java 21; addFirst доступен в обеих версиях.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "[0, 1, 2]".

---

## OCP25-J12-009

**Correct answer: C — Both releases compile.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Virtual threads are final in Java 21 (JEP 444), not newly introduced in Java 25.

### Пояснение (Русский)
Virtual threads стабильны с Java 21 (JEP 444), а не впервые в Java 25.

**Verification expectation:** javac release 21: zero exit; javac release 25: zero exit; java launch: stdout "true".

---

## OCP25-J12-010

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Gatherers are final in Java 24 (JEP 485); Java 21 lacks the API.

### Пояснение (Русский)
Gatherers стабильны с Java 24 (JEP 485); Java 21 не имеет API.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "[2, 6]".

---

## OCP25-J12-011

**Correct answer: A — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
The Gatherers API is unavailable under release 21, and produces two fixed windows under 25.

### Пояснение (Русский)
API Gatherers отсутствует под release 21, а под 25 создаёт два фиксированных окна.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-012

**Correct answer: B, D — The output under Java 25 is 6.; Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
ScopedValue is final in Java 25; release 21 without preview rejects it. Within the dynamic binding, K.get() returns 3 and multiplication produces 6.

### Пояснение (Русский)
ScopedValue стабилен в Java 25; release 21 без preview отклоняет его. В динамической привязке K.get() возвращает 3, умножение даёт 6.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "6".

---

## OCP25-J12-013

**Correct answer: B — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Flexible constructor bodies are final in 25; the local computation before super is not standard 21 syntax.

### Пояснение (Русский)
Flexible constructor bodies стабильны в 25; вычисление до super не стандартный синтаксис 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-014

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Java 25 permits eligible own-field simple assignment before super; standard Java 21 does not.

### Пояснение (Русский)
Java 25 разрешает простое присваивание допустимому собственному полю до super; стандарт 21 нет.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "3".

---

## OCP25-J12-015

**Correct answer: A, C — Neither standard release compiles.; A declaration initializer makes this early assignment illegal.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Standard Java 21 rejects the prologue. Java 25 permits early simple assignment only to eligible own fields without declaration initializers; n has an initializer.

### Пояснение (Русский)
Стандартная Java 21 отклоняет пролог. Java 25 допускает раннее присваивание только подходящим собственным полям без инициализаторов; n имеет инициализатор.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-016

**Correct answer: A — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Generalized primitive selectors remain preview under JEP 507 in Java 25. Standard Java 21 and 25 reject long switch.

### Пояснение (Русский)
Обобщённые примитивные селекторы остаются preview по JEP 507 в Java 25. Стандартные 21 и 25 отклоняют long switch.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-017

**Correct answer: A — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Primitive type patterns require preview in Java 25 and are unavailable in standard Java 21.

### Пояснение (Русский)
Primitive type patterns требуют preview в Java 25 и недоступны в стандартном 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-018

**Correct answer: B — Neither standard release compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
String templates were preview in Java 21 and 22 and were not finalized in Java 25. Neither standard mode accepts this source.

### Пояснение (Русский)
String templates были preview в Java 21 и 22 и не финализированы в 25. Оба стандартных режима отклоняют код.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: nonzero exit.

---

## OCP25-J12-019

**Correct answer: C — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Module imports are standard in Java 25 (JEP 511), unavailable in standard Java 21.

### Пояснение (Русский)
Module imports стандартны в Java 25 (JEP 511), недоступны в стандартном 21.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-020

**Correct answer: D — Only release 25 compiles.**

**Topic:** Java 21–25 evolution · **Difficulty:** L4

### Explanation (English)
Compact source files and instance main methods became final in Java 25 (JEP 512); the compact source is preview in 21.

### Пояснение (Русский)
Compact source files и instance main стабильны в Java 25 (JEP 512); компактный исходник в 21 — preview.

**Verification expectation:** javac release 21: nonzero exit; javac release 25: zero exit; java launch: stdout "OK".

---

## OCP25-J12-021

**Correct answer: D — Output: 2**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Compact source files implicitly import exported java.base types, including List.

### Пояснение (Русский)
Compact source files неявно импортируют экспортированные типы java.base, включая List.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-022

**Correct answer: A — Output: 4**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
A compact source can declare instance fields and instance main reads them after construction.

### Пояснение (Русский)
Компактный исходник может объявлять поля экземпляра; instance main читает их после конструирования.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "4".

---

## OCP25-J12-023

**Correct answer: B — Output: 6**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
A compact source can declare helper methods; instance main invokes them normally.

### Пояснение (Русский)
Компактный исходник может объявлять вспомогательные методы; instance main вызывает их обычно.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "6".

---

## OCP25-J12-024

**Correct answer: C — Output: A**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Java 25 provides java.lang.IO with line-oriented output. The class is implicitly imported.

### Пояснение (Русский)
Java 25 предоставляет java.lang.IO с построчным выводом. Класс неявно импортирован.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

## OCP25-J12-025

**Correct answer: C — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
A compact source must declare a candidate main; private main is not a candidate.

### Пояснение (Русский)
Компактный исходник должен объявлять candidate main; private main не кандидат.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-026

**Correct answer: D — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
The implicitly declared class in a compact compilation unit must declare a candidate main method.

### Пояснение (Русский)
Неявный класс compact compilation unit обязан объявить candidate main.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-027

**Correct answer: A — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
An ordinary class may declare a private method called main; it compiles, but that method is not a launch candidate.

### Пояснение (Русский)
Обычный класс может объявить private-метод main; компилируется, но метод не кандидат запуска.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-028

**Correct answer: B — Output: A**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Java 25 allows nonprivate static no-argument void main, including protected access.

### Пояснение (Русский)
Java 25 разрешает nonprivate static void main без аргументов, включая protected.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

## OCP25-J12-029

**Correct answer: B — Output: 0**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
An instance main with String[] is a candidate; no command-line arguments means an empty array.

### Пояснение (Русский)
Instance main с String[] — кандидат; без аргументов командной строки массив пуст.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "0".

---

## OCP25-J12-030

**Correct answer: A, C — The output is A.; A String[] candidate has priority over a no-argument candidate.**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Java 25 prefers the candidate accepting String[]; String... is the array parameter form. The selected static method prints A.

### Пояснение (Русский)
Java 25 предпочитает candidate с String[]; String... — массивная форма параметра. Выбранный static метод печатает A.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "A".

---

## OCP25-J12-031

**Correct answer: D — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Instance launch needs an accessible zero-argument constructor; declaring only Test(int) prevents construction.

### Пояснение (Русский)
Instance launch требует доступного конструктора без аргументов; только Test(int) препятствует созданию.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-032

**Correct answer: A — Output: S**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Static main requires no instance, so a private constructor does not prevent launch.

### Пояснение (Русский)
Static main не требует экземпляра; private-конструктор не препятствует запуску.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "S".

---

## OCP25-J12-033

**Correct answer: A — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
An instance main needs a nonprivate no-arg constructor; a private one is not eligible.

### Пояснение (Русский)
Instance main требует nonprivate no-arg constructor; private не подходит.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-034

**Correct answer: B — Compilation succeeds; launch fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
A method with nonvoid return is valid ordinary Java but not a candidate main.

### Пояснение (Русский)
Метод с nonvoid результатом допустим в обычном Java, но не candidate main.

**Verification expectation:** javac release 25: zero exit; java launch: nonzero exit.

---

## OCP25-J12-035

**Correct answer: C — Output: 2**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Module import includes exported java.util.stream types; Stream is accessible by simple name.

### Пояснение (Русский)
Module import включает экспортированные java.util.stream типы; Stream доступен по простому имени.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "2".

---

## OCP25-J12-036

**Correct answer: D — Output: java.logging**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
java.sql requires java.logging transitively; module import exposes its exported types too.

### Пояснение (Русский)
java.sql требует java.logging транзитивно; module import также открывает его экспортированные типы.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.logging".

---

## OCP25-J12-037

**Correct answer: A, D — Both imported modules make a public Date type available.; Compilation fails.**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
java.base and java.sql both expose a public Date type. The simple name is ambiguous; a single-type import or qualification is needed.

### Пояснение (Русский)
java.base и java.sql открывают public-типы Date. Простое имя неоднозначно; нужен single-type import или квалификация.

**Verification expectation:** javac release 25: nonzero exit.

---

## OCP25-J12-038

**Correct answer: A — Output: java.sql**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
A single-type import disambiguates the types made available by module imports.

### Пояснение (Русский)
Single-type import разрешает неоднозначность типов module imports.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.sql".

---

## OCP25-J12-039

**Correct answer: B — Output: java.base**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
Fully qualifying the type resolves the ambiguity without adding a single-type import.

### Пояснение (Русский)
Полная квалификация типа устраняет неоднозначность без single-type import.

**Verification expectation:** javac release 25: zero exit; java launch: stdout "java.base".

---

## OCP25-J12-040

**Correct answer: C — Compilation fails**

**Topic:** Module imports, compact sources and main · **Difficulty:** L4

### Explanation (English)
An ordinary class does not implicitly import all java.base exported packages; List needs an import or qualification.

### Пояснение (Русский)
Обычный класс не импортирует неявно все экспортированные пакеты java.base; List нужен import или квалификация.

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
