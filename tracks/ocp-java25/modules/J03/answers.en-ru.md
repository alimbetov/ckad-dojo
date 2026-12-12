# J03 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See module guide for sources.

## OCP25-J03-001

**Correct answer: B — 0:false:null**

**Topic:** Classes, Fields, Methods · **Difficulty:** L1 · **JLS:** 4.12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.5)

### Explanation (English)
Instance fields default to 0, false and null. String concatenation renders null as text. A confuses fields with unassigned locals; C uses the wrong boolean default; D assumes an empty String.

### Пояснение (Русский)
Поля получают 0, false и null по умолчанию. Конкатенация отображает null текстом. A путает поля с неинициализированными локальными; C неверно задаёт boolean default; D предполагает пустую строку.

**Verification expectation:** "0:false:null"; normal completion.

---

## OCP25-J03-002

**Correct answer: B — A7B7**

**Topic:** Class initialization through inherited static fields · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Reading inherited n initializes its declaring class A, not B. Reading B.x then initializes B.

Distractors in order (A = `AB77`; C = `A77`; D = `B7A7`): Initializes B too early; skips B initialization; reverses superclass order.

### Пояснение (Русский)
Чтение B.n инициализирует объявивший поле класс A, а не B. Только чтение B.x запускает инициализацию B.

Правильный ответ — B. Неверные варианты по порядку (A = `AB77`; C = `A77`; D = `B7A7`): Слишком рано инициализирует B; пропускает B; меняет порядок классов.

**Verification expectation:** "A7B7"; normal completion.

---

## OCP25-J03-003

**Correct answer: C — 0:9:**

**Topic:** Constructor dispatch before subclass initialization · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The superclass constructor invokes the override while B.n is still zero. B's initializer sets 8 then increments; the constructor calls show again.

Distractors in order (A = `8:9:`; B = `9:9:`; D = `0:8:`): Runs field initializer too early; runs all subclass initialization too early; skips instance block.

### Пояснение (Русский)
Конструктор A вызывает переопределённый метод, когда B.n ещё равно 0. Затем инициализатор поля задаёт 8, блок добавляет 1, тело B снова вызывает show.

Правильный ответ — C. Неверные варианты по порядку (A = `8:9:`; B = `9:9:`; D = `0:8:`): Рано запускает инициализатор поля; рано запускает всю инициализацию B; пропускает блок.

**Verification expectation:** "0:9:"; normal completion.

---

## OCP25-J03-004

**Correct answer: D — 12:7**

**Topic:** Constructor delegation and shadowing · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Initialization produces 6 once per instance. A(5) adds five; the delegating constructor adds one. A(1) adds one to its own six.

Distractors in order (A = `11:7`; B = `18:7`; C = `12:1`): Skips delegating epilogue; repeats initialization; ignores existing field.

### Пояснение (Русский)
Инициализация выполняется один раз и даёт 6. A(5) прибавляет 5, затем A() прибавляет 1. Отдельный A(1) получает 6+1.

Правильный ответ — D. Неверные варианты по порядку (A = `11:7`; B = `18:7`; C = `12:1`): Пропускает эпилог делегирующего конструктора; повторяет инициализацию; игнорирует текущее поле.

**Verification expectation:** "12:7"; normal completion.

---

## OCP25-J03-005

**Correct answer: A — 7:9**

**Topic:** Nested class and captured outer instance · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Each inner object retains its own enclosing instance. i sees the updated a.n, j sees b.n; each adds its own field 2.

Distractors in order (B = `5:9`; C = `9:9`; D = `7:7`): Freezes outer field at construction; shares enclosing instance b; shares enclosing instance a.

### Пояснение (Русский)
Каждый Inner связан со своим внешним объектом. i читает обновлённое a.n=5, j читает b.n=7. Оба прибавляют собственное поле 2.

Правильный ответ — A. Неверные варианты по порядку (B = `5:9`; C = `9:9`; D = `7:7`): Замораживает внешнее поле; использует b для обоих; использует a для обоих.

**Verification expectation:** "7:9"; normal completion.

---

## OCP25-J03-006

**Correct answer: A, C — The output is 7.; Static lookup uses declared type A.**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 15.12.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.1)

### Explanation (English)
a.f() is a static invocation resolved using declared A. The qualifier is evaluated but its reference is discarded; null does not cause dereference. A,C true; B,D assume virtual invocation; E incorrectly bans expression-qualified static calls. Prefer A.f().

### Пояснение (Русский)
a.f() — static-вызов, разрешённый по объявленному A. Квалификатор вычисляется, ссылка отбрасывается; null не разыменовывается. A,C верны; B,D предполагают виртуальный вызов; E запрещает допустимую квалификацию выражением. Предпочтительно A.f().

**Verification expectation:** "7"; normal completion.

---

## OCP25-J03-007

**Correct answer: C — 7**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 15.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.11.1)

### Explanation (English)
Field x is static; the qualifier a is evaluated but its null value is discarded. The shared field contains 7. A assumes instance dereference; B forbids legal syntax; D assumes null resets class state.

### Пояснение (Русский)
x — static; квалификатор a вычисляется, его null отбрасывается. Общее поле содержит 7. A предполагает разыменование экземпляра; B запрещает синтаксис; D считает null сбросом состояния класса.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J03-008

**Correct answer: B — AB:2**

**Topic:** Local class captures reference not immutable object · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The variable b is effectively final although the referenced object mutates. The local class captures that reference and observes AB.

Distractors in order (A = `A:2`; C = `Compilation fails`; D = `AB:1`): Captures a snapshot; confuses mutability with reassignment; miscounts length.

### Пояснение (Русский)
Ссылка b effectively final: ей не присваивают другую ссылку. Сам StringBuilder изменяем. Локальный класс захватывает ссылку и видит AB.

Правильный ответ — B. Неверные варианты по порядку (A = `A:2`; C = `Compilation fails`; D = `AB:1`): Захватывает снимок; путает изменение объекта и присваивание ссылки; неверно считает длину.

**Verification expectation:** "AB:2"; normal completion.

---

## OCP25-J03-009

**Correct answer: D — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.2)

### Explanation (English)
Return type is not part of the method signature used for overloading. Both declarations have signature f(), so compilation fails before invocation. A,B assume a return type selects a method; C incorrectly uses runtime return-type overload selection.

### Пояснение (Русский)
Тип результата не входит в сигнатуру для перегрузки. Оба объявления имеют f(), поэтому ошибка компиляции до вызова. A,B предполагают выбор по return type; C ошибочно предполагает runtime-выбор по return type.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-010

**Correct answer: A — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.1)

### Explanation (English)
A variable-arity int... parameter has declared array type int[]. Both methods have the same signature f(int[]). A correct; B incorrectly treats varargs as a distinct parameter type; C,D predict runtime errors despite invalid declarations.

### Пояснение (Русский)
Параметр int... имеет объявленный тип int[]. Оба метода имеют сигнатуру f(int[]). A верно; B ошибочно считает varargs отдельным типом параметра; C,D предсказывают runtime при недопустимых объявлениях.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-011

**Correct answer: C — 12**

**Topic:** Anonymous class field shadowing · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The parameter n=3 is captured, x=2 belongs to the anonymous object, and Test.this.n reads the current outer value 7.

Distractors in order (A = `9`; B = `7`; D = `Compilation fails`): Uses original outer value; omits captured or local data; rejects effectively final capture.

### Пояснение (Русский)
Параметр n=3 захвачен, x=2 принадлежит анонимному объекту, Test.this.n читает текущее значение 7 внешнего объекта. Сумма 12.

Правильный ответ — C. Неверные варианты по порядку (A = `9`; B = `7`; D = `Compilation fails`): Использует исходное внешнее значение; теряет захваченные или локальные данные; отвергает допустимый захват.

**Verification expectation:** "12"; normal completion.

---

## OCP25-J03-012

**Correct answer: A, C — The output is AB.; Java passes the reference value by value.**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 15.12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.2)

### Explanation (English)
The reference value is copied; both references initially designate the same builder. append mutates it to AB; assigning the local parameter to a new builder C does not change the caller reference. A,C true; B,D,E confuse reference copying with aliasing or object copying.

### Пояснение (Русский)
Копируется значение ссылки; обе ссылки сначала обозначают один builder. append меняет его на AB; запись новой ссылки C в параметр не меняет ссылку вызывающего. A,C верны; B,D,E путают копирование ссылки с общей переменной или копией объекта.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-013

**Correct answer: D — ABC:true**

**Topic:** Final reference and record aliasing · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Compact constructor mutates the supplied builder, then stores its reference. final prevents reassignment, not mutation; the record accessor returns the same reference.

Distractors in order (A = `AB:false`; B = `ABC:false`; C = `Compilation fails`): Assumes copy; assumes a distinct builder; treats final as deep immutability.

### Пояснение (Русский)
Компактный конструктор изменяет переданный StringBuilder, затем сохраняет его ссылку. final запрещает переназначение, а не изменение объекта. Аксессор возвращает ту же ссылку.

Правильный ответ — D. Неверные варианты по порядку (A = `AB:false`; B = `ABC:false`; C = `Compilation fails`): Предполагает копию; предполагает другой builder; путает final с глубокой неизменяемостью.

**Verification expectation:** "ABC:true"; normal completion.

---

## OCP25-J03-014

**Correct answer: D — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 16.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.9)

### Explanation (English)
A blank final instance field must be definitely assigned when every constructor completes normally. The false branch leaves n unassigned, even if this call passes true. D correct; A,B assume the call-site argument repairs the constructor; C assumes default assignment satisfies the blank-final rule.

### Пояснение (Русский)
Blank final поле должно быть definitely assigned при любом нормальном завершении конструктора. Ветка false оставляет n неназначенным, даже если вызов передаёт true. D верно; A,B считают аргумент исправлением конструктора; C считает default достаточным для blank final.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-015

**Correct answer: A — 3I4**

**Topic:** Static constant and class initialization · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
C is a compile-time constant; accessing it does not initialize A. B is a wrapper and not a constant variable, so its read initializes A.

Distractors in order (B = `I34`; C = `34`; D = `3I0`): Initializes on constant access; never initializes A; uses default field value after initialization.

### Пояснение (Русский)
C — константное примитивное поле, чтение не запускает инициализацию A. B имеет тип Integer и не является constant variable: чтение запускает блок I, затем возвращает 4.

Правильный ответ — A. Неверные варианты по порядку (B = `I34`; C = `34`; D = `3I0`): Инициализирует на чтении C; не инициализирует A; использует значение по умолчанию после инициализации.

**Verification expectation:** "3I4"; normal completion.

---

## OCP25-J03-016

**Correct answer: A — SICIC**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
First new A triggers static initialization S once. Each allocation executes instance initializer I then constructor C. Two objects yield SICIC. B repeats class initialization; C reverses initialization and omits an I; D omits S.

### Пояснение (Русский)
Первый new A запускает static initialization S один раз. Каждый объект выполняет instance initializer I, затем constructor C. Итог SICIC. B повторяет инициализацию класса; C меняет порядок и теряет I; D пропускает S.

**Verification expectation:** "SICIC"; normal completion.

---

## OCP25-J03-017

**Correct answer: B — ABC1**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.2)

### Explanation (English)
Reading nonconstant A.c triggers class initialization. Static field initializers and blocks execute in textual order A,B,C; c is 1 after mark returns. B correct; A rejects valid declarations; C groups fields before blocks; D initializes only the accessed field.

### Пояснение (Русский)
Чтение неконстантного A.c запускает инициализацию класса. Static initializers и блоки выполняются текстуально A,B,C; c=1 после mark. B верно; A отвергает объявления; C группирует поля до блоков; D инициализирует только читаемое поле.

**Verification expectation:** "ABC1"; normal completion.

---

## OCP25-J03-018

**Correct answer: C — ABCD**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
After superclass construction, the instance initializers run in textual order A,B,C, then the constructor body D. C correct; A groups field initializers; B omits body; D executes body too early.

### Пояснение (Русский)
После конструктора суперкласса instance initializers выполняются текстуально A,B,C, затем тело D. C верно; A группирует поля; B пропускает тело; D выполняет тело слишком рано.

**Verification expectation:** "ABCD"; normal completion.

---

## OCP25-J03-019

**Correct answer: D — ABab**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.2)

### Explanation (English)
Initializing B first initializes superclass A: A then B. Object construction then invokes A's constructor a before B's epilogue b. D ABab correct; A interleaves class and object initialization; B reverses superclass order; C reverses constructor order.

### Пояснение (Русский)
Инициализация B сначала инициализирует A: A затем B. Создание объекта вызывает конструктор A a до epilogue B b. D ABab верно; A смешивает инициализацию класса и объекта; B обращает порядок классов; C — конструкторов.

**Verification expectation:** "ABab"; normal completion.

---

## OCP25-J03-020

**Correct answer: D — A5**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 12.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)

### Explanation (English)
The nonconstant field x is declared in A, so accessing it via B.x initializes A only. A prints then 5. A option incorrectly initializes B too; B option initializes the wrong class; C treats x as a constant variable.

### Пояснение (Русский)
Неконстантное x объявлено в A, поэтому B.x инициализирует только A. Печатается A затем 5. Вариант A ошибочно инициализирует B; B — неправильный класс; C считает x constant variable.

**Verification expectation:** "A5"; normal completion.

---

## OCP25-J03-021

**Correct answer: A, C, D — The output is 4.; N is a constant variable.; Changing N to static final Integer can trigger class initialization.**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)

### Explanation (English)
N is a final primitive initialized by a constant expression, hence a constant variable. Reading it does not trigger initialization of A. A,C,D true; B,E incorrectly make every static field access an initialization trigger. A final Integer is not a constant variable.

### Пояснение (Русский)
N — final primitive с constant expression, значит constant variable. Чтение не запускает инициализацию A. A,C,D верны; B,E считают любое static-чтение триггером. Final Integer не является constant variable.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J03-022

**Correct answer: B — A4**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 4.12.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.4)

### Explanation (English)
Integer is a reference type other than String, so N is not a constant variable despite final and literal initializer. Reading A.N initializes A, printing A, then boxed 4. B correct; A rejects boxing; C assumes constant inlining; D reads default instead of initialized value.

### Пояснение (Русский)
Integer — ссылочный тип, отличный от String; N не constant variable несмотря на final и литерал. Чтение A.N инициализирует A, выводит A, затем 4. B верно; A отвергает boxing; C предполагает inlining; D читает default вместо инициализированного.

**Verification expectation:** "A4"; normal completion.

---

## OCP25-J03-023

**Correct answer: B — 2SICIC**

**Topic:** Arrays and active class use · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Array allocation does not initialize its component class. First new A triggers static initialization; both new expressions run instance block and constructor.

Distractors in order (A = `S2ICIC`; C = `2SICSIC`; D = `2CC`): Initializes on array allocation; repeats static initialization; skips initializers.

### Пояснение (Русский)
Создание массива не инициализирует класс элементов. Первый new A запускает статический блок; оба new выполняют блок экземпляра и конструктор.

Правильный ответ — B. Неверные варианты по порядку (A = `S2ICIC`; C = `2SICSIC`; D = `2CC`): Инициализирует при создании массива; повторяет static блок; пропускает инициализаторы.

**Verification expectation:** "2SICIC"; normal completion.

---

## OCP25-J03-024

**Correct answer: C — A**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 12.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)

### Explanation (English)
A.class obtains a Class object without initializing A. getSimpleName returns A, so exactly one A prints from print, not the static initializer. B invents an initializer failure; D assumes initialization; option A rejects valid class-literal access.

### Пояснение (Русский)
A.class получает Class без инициализации A. getSimpleName возвращает A; ровно одна A из print, не static initializer. B придумывает сбой инициализации; D предполагает инициализацию; вариант A отвергает class literal.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J03-025

**Correct answer: D — Compilation fails**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 8.3.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.3)

### Explanation (English)
The simple name y occurs in an instance variable initializer before y's declaration. The forward-reference restriction rejects it. D correct; A describes a qualified read of the default value; B assumes later initializer already ran; C invents null for int.

### Пояснение (Русский)
Простое имя y используется в instance initializer до объявления y. Правило illegal forward reference отклоняет его. D верно; A описывает квалифицированное чтение default; B считает поздний initializer уже выполненным; C придумывает null для int.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-026

**Correct answer: A — 0:5**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 8.3.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.3)

### Explanation (English)
this.y is a qualified field access, not the prohibited simple-name forward reference. At x's initializer, y still has default 0. Then y becomes 5; output 0:5. B runs y too early; C overgeneralizes the restriction; D ignores y's initializer.

### Пояснение (Русский)
this.y — квалифицированный доступ, не запрещённое простое имя. При инициализации x у y ещё default 0. Затем y=5; вывод 0:5. B выполняет y слишком рано; C обобщает запрет; D игнорирует initializer y.

**Verification expectation:** "0:5"; normal completion.

---

## OCP25-J03-027

**Correct answer: B — 0:5**

**Topic:** Initialization Order · **Difficulty:** L3 · **JLS:** 8.3.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.3)

### Explanation (English)
A.y is a qualified access permitted before the declaration in the static initializer. At that moment y is default 0, so x=0; next y=5. B correct; A ignores y's initializer; C assumes reverse order; D overgeneralizes forward-reference restrictions.

### Пояснение (Русский)
A.y — допустимый квалифицированный доступ до объявления в static initializer. Пока y=0, поэтому x=0; затем y=5. B верно; A игнорирует initializer y; C предполагает обратный порядок; D обобщает запрет forward reference.

**Verification expectation:** "0:5"; normal completion.

---

## OCP25-J03-028

**Correct answer: B — 0**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
B object fields initially have defaults. A's constructor calls virtual f, dispatching to B.f before B.y=7 runs, so y is 0. A rejects legal overriding; C assumes A.f selected; D assumes subclass initialization is already complete. Avoid calling overridable methods from constructors.

### Пояснение (Русский)
Поля B изначально имеют default. Конструктор A вызывает виртуальный f, dispatch в B.f до B.y=7, поэтому y=0. A отвергает override; C предполагает A.f; D считает инициализацию B завершённой. Избегайте overridable methods в конструкторах.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J03-029

**Correct answer: C — STAaBbAaBb**

**Topic:** Superclass and subclass initialization order · **Difficulty:** L5 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Static initialization proceeds A then B once. For each object, A field and constructor precede B field and constructor.

Distractors in order (A = `TSAaBbAaBb`; B = `STABabABab`; D = `STAaBbSTAaBb`): Reverses static order; runs subclass field before superclass constructor; repeats static initialization.

### Пояснение (Русский)
Статические поля A и B инициализируются один раз в порядке наследования. Для каждого объекта поле и конструктор A предшествуют полю и конструктору B.

Правильный ответ — C. Неверные варианты по порядку (A = `TSAaBbAaBb`; B = `STABabABab`; D = `STAaBbSTAaBb`): Меняет порядок static; рано запускает поле B; повторяет static.

**Verification expectation:** "STAaBbAaBb"; normal completion.

---

## OCP25-J03-030

**Correct answer: A, C, E — The output is 3.; this(1) delegates to the int constructor.; The instance initializer runs once for the object.**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
this(1) delegates to A(int). After superclass construction the instance block increments shared n to 1 once, int constructor adds 1, then no-arg epilogue increments again to 3. A,C,E true; B double-counts the block; D reverses delegation.

### Пояснение (Русский)
this(1) делегирует A(int). После superclass construction instance block увеличивает n до 1 один раз, int constructor добавляет 1, epilogue без аргументов увеличивает до 3. A,C,E верны; B дважды считает блок; D обращает делегирование.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-031

**Correct answer: A — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 8.8.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.9)

### Explanation (English)
A declares A(int), so no default no-argument constructor is generated. new A() has no applicable constructor. A correct; B,C assume automatic generation; D postpones overload failure to runtime.

### Пояснение (Русский)
A объявляет A(int), поэтому default no-arg constructor не генерируется. Для new A() нет применимого конструктора. A верно; B,C предполагают автогенерацию; D переносит ошибку выбора на runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-032

**Correct answer: A — No output; normal completion**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 8.8.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.9)

### Explanation (English)
void A() is a method, not a constructor because it declares a return type. With no constructor declarations, A receives a default constructor. new A() does not call the method. A correct; B confuses method with constructor; C assumes no default; D invents null.

### Пояснение (Русский)
void A() — метод, не конструктор, поскольку имеет return type. Без объявлений конструкторов A получает default constructor. new A() не вызывает метод. A верно; B путает метод с конструктором; C предполагает отсутствие default; D придумывает null.

**Verification expectation:** ""; normal completion.

---

## OCP25-J03-033

**Correct answer: D — P6E**

**Topic:** Flexible constructor prologue and delegation · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Java 25 permits a prologue that computes a local and invokes static output before super. The superclass receives 6; the epilogue prints E.

Distractors in order (A = `6PE`; B = `P3E`; C = `Compilation fails`): Moves super before prologue; passes original n; applies obsolete pre-25 restriction.

### Пояснение (Русский)
Java 25 разрешает пролог конструктора: локальное вычисление и обращение к System.out не используют строящийся this. super получает 6, эпилог печатает E.

Правильный ответ — D. Неверные варианты по порядку (A = `6PE`; B = `P3E`; C = `Compilation fails`): Переносит super перед прологом; передаёт n вместо k; применяет старое ограничение.

**Verification expectation:** "P6E"; normal completion.

---

## OCP25-J03-034

**Correct answer: C — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
B() implicitly invokes super(), but A declares only A(int). No applicable superclass constructor exists, so C correct. A assumes an implicit zero argument; B predicts runtime; D assumes the super call is omitted.

### Пояснение (Русский)
B() неявно вызывает super(), но A объявляет только A(int). Подходящего superclass constructor нет, C верно. A предполагает неявный нулевой аргумент; B предсказывает runtime; D считает super пропущенным.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-035

**Correct answer: A — 2:7:true**

**Topic:** Record compact constructor normalization · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
Compact constructor parameters can be reassigned; implicit field assignments occur after its body. Both inputs become a=2,b=7.

Distractors in order (B = `5:7:false`; C = `2:5:true`; D = `Compilation fails`): Ignores swap; ignores b+=a; confuses parameter reassignment with assignment to final fields.

### Пояснение (Русский)
Параметры компактного конструктора можно менять. Неявные присваивания полям выполняются после тела. Оба набора аргументов превращаются в a=2,b=7.

Правильный ответ — A. Неверные варианты по порядку (B = `5:7:false`; C = `2:5:true`; D = `Compilation fails`): Игнорирует обмен; игнорирует b+=a; путает параметры с final-полями.

**Verification expectation:** "2:7:true"; normal completion.

---

## OCP25-J03-036

**Correct answer: B — 4:true:false**

**Topic:** Record auxiliary constructor and canonical normalization · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
The auxiliary constructor delegates to the canonical compact constructor, which normalizes n. Record equality compares component values; identity remains distinct.

Distractors in order (A = `-4:true:false`; C = `4:false:false`; D = `4:true:true`): Skips normalization; uses identity for equals; interns record instances.

### Пояснение (Русский)
Дополнительный конструктор делегирует каноническому, нормализующему n. equals сравнивает компоненты, == — ссылки. Два new создают разные экземпляры.

Правильный ответ — B. Неверные варианты по порядку (A = `-4:true:false`; C = `4:false:false`; D = `4:true:true`): Пропускает нормализацию; сравнивает ссылки в equals; предполагает интернирование.

**Verification expectation:** "4:true:false"; normal completion.

---

## OCP25-J03-037

**Correct answer: A — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7.1)

### Explanation (English)
The constructor chain cycles A()→A(int)→A(). Direct or indirect recursive alternate constructor invocation is a compile-time error. A correct; B predicts stack overflow instead; C wrongly treats overloading as an exception to cycle detection; D assumes execution.

### Пояснение (Русский)
Цепочка зациклена A()→A(int)→A(). Прямое или косвенное рекурсивное this-вызов конструктора запрещён при компиляции. A верно; B предсказывает stack overflow; C считает перегрузку исключением из запрета цикла; D предполагает выполнение.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-038

**Correct answer: B — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
A constructor body can contain at most one explicit constructor invocation at the top level, either this or super. Java 25 permits a prologue but not both calls. B correct; A predicts runtime; C,D assume both are legal.

### Пояснение (Русский)
Тело конструктора может иметь максимум один explicit constructor invocation верхнего уровня: this или super. Java 25 разрешает prologue, но не оба вызова. B верно; A предсказывает runtime; C,D предполагают допустимость обоих.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-039

**Correct answer: C — 10:2**

**Topic:** Nested record static context and explicit outer reference · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
A nested record is implicitly static but can hold an explicit reference to Test. sum reads the current t.n.

Distractors in order (A = `7:2`; B = `10:8`; D = `Compilation fails`): Freezes outer field; changes unrelated component; forbids explicit reference.

### Пояснение (Русский)
Вложенный record неявно static, но компонент t явно хранит внешний объект. sum читает текущее t.n=8 и прибавляет k=2.

Правильный ответ — C. Неверные варианты по порядку (A = `7:2`; B = `10:8`; D = `Compilation fails`): Замораживает внешнее поле; меняет независимый компонент; запрещает явную ссылку.

**Verification expectation:** "10:2"; normal completion.

---

## OCP25-J03-040

**Correct answer: C — I**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
short widens to both int and long in the strict invocation phase. int is more specific than long, so A(int) prints I. A assumes ambiguity; B ignores output; D chooses the wider overload.

### Пояснение (Русский)
short расширяется до int и long на strict invocation phase. int более специфичен, чем long, поэтому A(int) печатает I. A предполагает неоднозначность; B игнорирует вывод; D выбирает более широкий тип.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J03-041

**Correct answer: D — L**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 15.12.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2)

### Explanation (English)
int→long is strict primitive widening; int→Integer needs boxing in the later loose phase. The first applicable phase wins, so L. A prioritizes boxing incorrectly; B assumes ambiguity; C ignores output.

### Пояснение (Русский)
int→long — strict primitive widening; int→Integer требует boxing на поздней loose phase. Побеждает первая применимая фаза, поэтому L. A ошибочно приоритизирует boxing; B предполагает неоднозначность; C игнорирует вывод.

**Verification expectation:** "L"; normal completion.

---

## OCP25-J03-042

**Correct answer: A — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
null converts to String and Integer, both applicable reference overloads. Neither is more specific than the other; ambiguous invocation fails compilation. B assumes arbitrary selection; C,D predict runtime errors. Cast null to one parameter type to disambiguate.

### Пояснение (Русский)
null совместим со String и Integer, обе ссылочные перегрузки применимы. Ни одна не более специфична; вызов неоднозначен, ошибка компиляции. B предполагает произвольный выбор; C,D предсказывают runtime. Cast null к одному типу устраняет неоднозначность.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-043

**Correct answer: B — S**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 15.12.2.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.2.5)

### Explanation (English)
null is compatible with both Object and String; String is a subtype of Object and hence the more specific parameter. A(String) prints S without dereferencing the argument. A assumes ambiguity; C selects the less specific overload; D assumes null dereference.

### Пояснение (Русский)
null совместим с Object и String; String — подтип Object, более специфичный параметр. A(String) печатает S без разыменования аргумента. A предполагает неоднозначность; C выбирает менее специфичную; D предполагает null dereference.

**Verification expectation:** "S"; normal completion.

---

## OCP25-J03-044

**Correct answer: D — 6:5:true**

**Topic:** Enum constant-specific implementation and construction · **Difficulty:** L4 · **Reference:** JLS SE 25 (https://docs.oracle.com/javase/specs/jls/se25/html/)

### Explanation (English)
A has a constant-specific subclass overriding f. B uses the enum implementation. getDeclaringClass returns E for both constants.

Distractors in order (A = `3:5:true`; B = `6:5:false`; C = `Compilation fails`): Ignores override; confuses runtime class with declaring enum; rejects legal constant body.

### Пояснение (Русский)
A имеет специфичное для константы тело с override f. B использует метод E. getDeclaringClass возвращает E для обеих констант.

Правильный ответ — D. Неверные варианты по порядку (A = `3:5:true`; B = `6:5:false`; C = `Compilation fails`): Игнорирует override; путает runtime-класс с объявляющим enum; отвергает допустимое тело.

**Verification expectation:** "6:5:true"; normal completion.

---

## OCP25-J03-045

**Correct answer: C — NullPointerException before any output**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 15.12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.2)

### Explanation (English)
The explicit (int[])null matches the array parameter in fixed-arity mode. No empty array is synthesized; n is null and n.length throws NPE before output. A,D assume a generated array; B rejects valid argument typing.

### Пояснение (Русский)
Явный (int[])null соответствует параметру-массиву в fixed-arity mode. Пустой массив не создаётся; n=null, n.length выбрасывает NPE до вывода. A,D предполагают сгенерированный массив; B отвергает типизацию.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J03-046

**Correct answer: D — 0**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 6.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4.1)

### Explanation (English)
Both occurrences of x in x=x refer to the parameter, which shadows the field. The field retains its default 0. A assumes this.x=x; B rejects legal self-assignment; C invents null.

### Пояснение (Русский)
Оба x в x=x — параметр, затеняющий поле. Поле сохраняет default 0. A предполагает this.x=x; B запрещает допустимое самоприсваивание; C придумывает null.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J03-047

**Correct answer: A — 3**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 16.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.9)

### Explanation (English)
A() delegates to A(int), which definitely assigns the blank final x to 3. The delegating constructor need not assign it again. B ignores delegation; C wrongly requires assignment in every body; D invents runtime validation.

### Пояснение (Русский)
A() делегирует A(int), который definitely assigns blank final x=3. Делегирующий конструктор не обязан присваивать повторно. B игнорирует делегирование; C требует запись в каждом теле; D придумывает runtime-проверку.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-048

**Correct answer: A, B, D — The source fails compilation.; The int constructor assigns x.; The path attempts two assignments to x.**

**Topic:** Constructors, this, super · **Difficulty:** L4 · **JLS:** 16.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.9)

### Explanation (English)
After this(3), x is already definitely assigned, not definitely unassigned. x=4 is an illegal second assignment on the same path. A,B,D true; C misunderstands final across delegation; E predicts runtime for a source error.

### Пояснение (Русский)
После this(3) x уже definitely assigned, не definitely unassigned. x=4 — недопустимая вторая запись на одном пути. A,B,D верны; C неверно понимает final при делегировании; E предсказывает runtime при ошибке исходника.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-049

**Correct answer: B — D**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 14.17 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.17)

### Explanation (English)
A constructor may use bare return in its epilogue. Implicit super() has already executed; no blank final remains unassigned. main prints D after normal construction. A invents failure; C confuses bare return with return of a value; D assumes main also returns.

### Пояснение (Русский)
Конструктор может использовать return без значения в epilogue. Implicit super() уже выполнен; нет неназначенных blank final. main печатает D после нормального создания. A придумывает сбой; C путает return без значения с возвратом значения; D предполагает выход и из main.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J03-050

**Correct answer: C — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 14.17 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.17)

### Explanation (English)
A constructor has no result type and cannot return a value. return 1 is rejected. A,D assume invalid source executes; B invents runtime validation. Bare return in the epilogue would be legal here.

### Пояснение (Русский)
Конструктор не имеет типа результата и не может вернуть значение. return 1 отклоняется. A,D предполагают выполнение недопустимого исходника; B придумывает runtime-проверку. Return без значения в epilogue здесь допустим.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-051

**Correct answer: D — 2:A**

**Topic:** Records and Enums · **Difficulty:** L1 · **JLS:** 8.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.3)

### Explanation (English)
The record declares component fields and corresponding public accessors x() and s(). The canonical constructor initializes them from 2 and A. D correct; A,C assume defaults after construction; B rejects generated accessors.

### Пояснение (Русский)
Record объявляет component fields и public accessors x(), s(). Canonical constructor инициализирует их 2 и A. D верно; A,C предполагают defaults после создания; B отвергает сгенерированные accessors.

**Verification expectation:** "2:A"; normal completion.

---

## OCP25-J03-052

**Correct answer: D — true**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.3)

### Explanation (English)
Implicit record equals compares the same record class and corresponding component values. Both int components equal 2, so true despite distinct objects. A applies reference identity; B rejects generated equals; C invents null.

### Пояснение (Русский)
Неявный record equals сравнивает класс record и значения компонентов. Оба int равны 2, true несмотря на разные объекты. A применяет reference identity; B отвергает generated equals; C придумывает null.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J03-053

**Correct answer: A — false**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.3)

### Explanation (English)
Record equality for reference components uses their equals semantics. Arrays inherit Object.equals (identity), so distinct int[] objects are unequal despite identical contents. A correct; B assumes deep array comparison; C rejects array components; D invents null.

### Пояснение (Русский)
Record equality ссылочных компонентов использует их equals. Массивы наследуют Object.equals (identity), разные int[] неравны при одинаковом содержимом. A верно; B предполагает deep comparison; C запрещает array components; D придумывает null.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J03-054

**Correct answer: B — AB**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.3)

### Explanation (English)
The component reference is final but points to a mutable StringBuilder. Accessor b() exposes that reference, and append mutates its contents to AB. A invents runtime validation; C assumes defensive copying; D confuses shallow finality with deep immutability.

### Пояснение (Русский)
Ссылка компонента final, но указывает на изменяемый StringBuilder. Accessor b() отдаёт ссылку, append меняет содержимое на AB. A придумывает runtime-проверку; C предполагает defensive copy; D путает shallow finality с deep immutability.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-055

**Correct answer: A, B — The output is 3.; The implicit parameter x is normalized before field assignment.**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.10.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.4.2)

### Explanation (English)
In a compact canonical constructor x denotes the implicit parameter. Math.abs changes -3 to 3; the compiler assigns the component field after the body. A,B true; C wrongly requires explicit field assignment; D confuses parameter mutation with field mutation; E ignores normalization.

### Пояснение (Русский)
В compact canonical constructor x — неявный параметр. Math.abs меняет -3 на 3; компилятор присваивает поле компонента после тела. A,B верны; C ошибочно требует явную запись поля; D путает изменение параметра и поля; E игнорирует нормализацию.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-056

**Correct answer: C — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.10.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.4.2)

### Explanation (English)
A compact constructor may normalize parameters but must not explicitly assign component fields. this.x=x is a source error; implicit assignments occur at normal completion. A assumes explicit assignment replaces implicit assignment; D assumes execution; B postpones rejection to runtime. A normal explicit canonical constructor can assign this.x.

### Пояснение (Русский)
Compact constructor может нормализовать параметры, но не может явно присваивать component fields. this.x=x — ошибка исходника; неявные записи при нормальном завершении. A предполагает замену неявной записи явной; D предполагает выполнение; B переносит отказ на runtime. Обычный explicit canonical constructor может присвоить this.x.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-057

**Correct answer: D — 3**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.10.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.4.1)

### Explanation (English)
This is a normal explicit canonical constructor, not a compact one. It assigns the field exactly once from x+1=3. D correct; A ignores addition; B assumes default; C incorrectly transfers the compact-constructor assignment restriction.

### Пояснение (Русский)
Это обычный explicit canonical constructor, не compact. Он присваивает поле один раз значением x+1=3. D верно; A игнорирует сложение; B предполагает default; C ошибочно переносит ограничение compact constructor.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-058

**Correct answer: A — 3**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.10.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.4)

### Explanation (English)
The noncanonical no-arg constructor delegates via this(3) to the canonical constructor. The component x is initialized to 3; accessor reads 3. B assumes default; C rejects valid delegation; D invents null.

### Пояснение (Русский)
Noncanonical no-arg constructor делегирует this(3) в canonical constructor. Компонент x=3, accessor читает 3. B предполагает default; C отвергает делегирование; D придумывает null.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-059

**Correct answer: B — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.10.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.4)

### Explanation (English)
Every noncanonical record constructor must contain an alternate constructor invocation. R() lacks this(...), so compilation fails. A predicts runtime; C assumes default initialization; D invents implicit canonical delegation. Java 25 allows a prologue but still requires delegation.

### Пояснение (Русский)
Каждый noncanonical record constructor должен содержать alternate constructor invocation. У R() нет this(...), ошибка компиляции. A предсказывает runtime; C предполагает default; D придумывает неявное canonical delegation. Java 25 разрешает prologue, но делегирование обязательно.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-060

**Correct answer: B — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.10.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.2)

### Explanation (English)
A record body cannot declare additional instance fields; its instance state is represented by components. int y=1 violates this constraint. B correct; A invents an initializer exception; C,D assume execution. A static field would be legal.

### Пояснение (Русский)
Тело record не может объявлять дополнительные instance fields; состояние экземпляра представлено компонентами. int y=1 нарушает правило. B верно; A придумывает исключение для initializer; C,D предполагают выполнение. Static field допустим.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-061

**Correct answer: C — 3**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.10.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.2)

### Explanation (English)
Static fields are permitted in a record body. R.y=1 and new R(2).x()=2; integer addition yields 3. A ignores y; B overgeneralizes the ban on instance fields; D ignores x.

### Пояснение (Русский)
Static fields разрешены в record. R.y=1, new R(2).x()=2; int-сложение даёт 3. A игнорирует y; B обобщает запрет instance fields; D игнорирует x.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-062

**Correct answer: D — 6**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.3)

### Explanation (English)
An explicit public accessor may replace the generated one if it meets signature constraints. Its body reads field x=3 and doubles it, returning 6 without changing the field. A assumes generated behavior; B rejects legal accessor; C confuses field read x with recursive x().

### Пояснение (Русский)
Явный public accessor заменяет generated при соблюдении сигнатуры. Тело читает поле x=3 и удваивает до 6 без изменения поля. A предполагает generated behavior; B отвергает accessor; C путает чтение x с рекурсивным x().

**Verification expectation:** "6"; normal completion.

---

## OCP25-J03-063

**Correct answer: A — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.10.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.3)

### Explanation (English)
A record component accessor must be public. The package-access x() violates that requirement even if main never invokes it. A correct; B,C assume compilation; D predicts linkage rather than the source error.

### Пояснение (Русский)
Accessor компонента record обязан быть public. Package-access x() нарушает правило, даже если main его не вызывает. A верно; B,C предполагают компиляцию; D предсказывает linkage вместо ошибки исходника.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-064

**Correct answer: A — true**

**Topic:** Records and Enums · **Difficulty:** L1 · **JLS:** 8.10 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10)

### Explanation (English)
Every record class directly extends java.lang.Record. The nonnull R instance satisfies instanceof Record. B denies the superclass relationship; C rejects a valid test; D confuses instanceof with a cast.

### Пояснение (Русский)
Каждый record напрямую наследует java.lang.Record. Ненулевой R удовлетворяет instanceof Record. B отрицает наследование; C отвергает допустимый тест; D путает instanceof с cast.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J03-065

**Correct answer: B — 1:3**

**Topic:** Records and Enums · **Difficulty:** L1 · **JLS:** 8.9.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.9.3)

### Explanation (English)
Enum constants have zero-based ordinals in declaration order A=0,B=1,C=2. values returns all three. B 1:3 correct; C uses one-based indexing; D omits one constant; A rejects generated API.

### Пояснение (Русский)
Enum constants имеют ordinal от нуля в порядке объявления A=0,B=1,C=2. values возвращает все три. B 1:3 верно; C использует индексы с единицы; D пропускает константу; A отвергает generated API.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J03-066

**Correct answer: C — IllegalArgumentException before any output**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.9.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.9.3)

### Explanation (English)
valueOf requires an exact case-sensitive constant name. Lowercase a does not match A or B, so IllegalArgumentException occurs before print. A assumes dynamic creation; B describes null input; D assumes case-insensitive matching.

### Пояснение (Русский)
valueOf требует точное регистрозависимое имя константы. a не совпадает с A или B, IllegalArgumentException до print. A предполагает динамическое создание; B описывает null-аргумент; D предполагает игнорирование регистра.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J03-067

**Correct answer: D — 2**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.9.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.9.2)

### Explanation (English)
Each enum constant is constructed with its own argument. E.B invokes E(2), assigning final n=2. D correct; A reads A's argument; B assumes default; C rejects legal enum constructor parameters.

### Пояснение (Русский)
Каждая enum constant создаётся со своим аргументом. E.B вызывает E(2), final n=2. D верно; A читает аргумент A; B предполагает default; C отвергает параметры enum constructor.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J03-068

**Correct answer: D — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L2 · **JLS:** 8.9.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.9.2)

### Explanation (English)
Enum constructors cannot be public or protected; the declaration public E() is illegal. D correct; A,B assume successful compilation; C postpones access restriction to runtime. Omit the modifier or use private.

### Пояснение (Русский)
Enum constructors не могут быть public или protected; public E() недопустим. D верно; A,B предполагают компиляцию; C переносит ограничение на runtime. Уберите модификатор или используйте private.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-069

**Correct answer: A — A**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.9.3)

### Explanation (English)
values returns an array of constants in declaration order; changing one returned array does not alter the enum's constants or a subsequent values result. A correct; B assumes a shared mutable array; C invents null; D rejects an ordinary array element assignment.

### Пояснение (Русский)
values возвращает массив констант в порядке объявления; изменение возвращённого массива не меняет константы enum или следующий результат values. A верно; B предполагает общий mutable array; C придумывает null; D отвергает обычную запись элемента.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J03-070

**Correct answer: B — 2:1**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.9.1)

### Explanation (English)
A's constant-specific class body overrides f, returning 2. B uses the enum class implementation returning 1. Virtual dispatch yields 2:1. A rejects constant-specific bodies; C ignores override; D applies A's override to B.

### Пояснение (Русский)
Constant-specific class body A переопределяет f, возвращая 2. B использует реализацию enum с 1. Virtual dispatch даёт 2:1. A запрещает constant-specific body; C игнорирует override; D переносит override A на B.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J03-071

**Correct answer: C — 6**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Java 25 permits a constructor prologue before explicit super. Computing local k=n*2 does not access the object under construction. super receives 6 and prints it. A applies Java 21's first-statement rule; B assumes default; D ignores multiplication. Standard Java 21 rejects this source.

Try changing `super(k);` to `super(n);`. Predict the result first.

The local calculation still assigns 6 to k. Read the actual argument at the call site: super receives n, whose value is still 3. The superclass constructor prints that argument.

### Пояснение (Русский)
Подставь 3 вместо n. Первая строка конструктора B вычисляет k = 6, вторая передаёт эту шестёрку в конструктор A, который её печатает. Ответ C. В Java 25 такое вычисление перед super разрешено, поскольку использует параметр и локальную переменную. В режиме Java 21 без preview этот код отклоняется, отсюда ошибка при выборе A. Ноль (B) нигде не передаётся, а 3 (D) — исходный параметр до умножения.

Замени `super(k);` на `super(n);` и предскажи результат.

Локальная переменная k получила 6. Посмотри, какое имя теперь стоит в скобках у super. Это n, в котором по-прежнему 3. Именно его напечатает конструктор родителя.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J03-072

**Correct answer: C — IllegalArgumentException before any output**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
The prologue checks n before the explicit superclass constructor invocation. For -1 it completes abruptly by throwing IllegalArgumentException; A() is never invoked, so there is no A output. A assumes super always precedes validation; B applies the pre-25 restriction; D ignores throw. Java 21 rejects this placement.

Try changing `new B(-1)` to `new B(0)`. Predict the result first.

The guard tests n < 0. With zero, the throw is skipped and the superclass constructor runs once. With −1, execution stops before reaching super().

### Пояснение (Русский)
Начни с new B(-1). Проверка n < 0 сразу выбрасывает IllegalArgumentException. Управление не доходит до super(), поэтому конструктор A не успевает напечатать ни одного символа. Ответ C. Варианты A и D предполагают вызов родителя. В Java 25 проверка аргумента перед super() допустима, поэтому вариант B отпадает. В стандартном режиме Java 21 такой порядок строк отклоняется.

Замени `new B(-1)` на `new B(0)` и предскажи результат.

Проверка n < 0 при нуле ложна. Код проходит дальше до super(), и конструктор родителя печатает A один раз. При исходном −1 выполнение обрывается раньше.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J03-073

**Correct answer: D — BAC**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
The prologue calls static print via System.out and emits B; then explicit super() emits A; the epilogue emits C. D BAC correct. A uses the old superclass-first assumption; B moves super after the epilogue; C applies Java 21 grammar. No current-instance reference is needed in the prologue.

### Пояснение (Русский)
Prologue вызывает print через System.out и выводит B; explicit super() — A; epilogue — C. D BAC верно. A предполагает старый superclass-first порядок; B переносит super после epilogue; C применяет грамматику Java 21. Prologue не использует текущий экземпляр.

**Verification expectation:** "BAC"; normal completion.

---

## OCP25-J03-074

**Correct answer: A — AB**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Without explicit this/super, the constructor has an empty prologue and implicit super() before its epilogue. Output AB in Java 21 and 25. B assumes Java 25 moves implicit super after statements; C omits superclass construction; D rejects legal implicit invocation.

### Пояснение (Русский)
Без explicit this/super конструктор имеет пустой prologue и implicit super() до epilogue. Вывод AB в Java 21 и 25. B считает, что Java 25 переносит implicit super после statements; C пропускает superclass; D отвергает неявный вызов.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-075

**Correct answer: A, B — The source compiles in standard Java 25.; The superclass virtual call prints 7.**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
B's own x has no declaration initializer; a simple assignment in early construction context is permitted. x=7 precedes A(), whose virtual f dispatches to B.f and reads 7. A,B true; C applies this Java 25 feature to standard Java 21; D invents a later initializer; E incorrectly permits inherited fields. Default initialization occurs before the prologue.

### Пояснение (Русский)
Собственное x класса B без declaration initializer можно присвоить простой записью в early construction context. x=7 до A(), виртуальный f вызывает B.f и читает 7. A,B верны; C переносит Java 25 на standard Java 21; D придумывает поздний initializer; E разрешает inherited fields. Default initialization происходит до prologue.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J03-076

**Correct answer: B — 9**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 16.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.9)

### Explanation (English)
A blank final field declared by B can be assigned by this.x=n in the early construction context. The reference to this is restricted to the permitted assignment target, not an escaping object. A's virtual call observes 9. B correct; A invents runtime failure; C ignores early assignment; D applies Java 21 rules. Definite assignment remains required.

### Пояснение (Русский)
Blank final поле B можно присвоить через this.x=n в early construction context. this используется только как разрешённая цель записи, не escaping object. Виртуальный вызов A наблюдает 9. B верно; A придумывает сбой; C игнорирует раннюю запись; D применяет Java 21. Definite assignment остаётся обязательным.

**Verification expectation:** "9"; normal completion.

---

## OCP25-J03-077

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Early assignment is limited to own instance fields without a declaration initializer. x already declares =1, so x=2 before super is forbidden. C correct; A,B assume the write executes and argue about overwrite; D ignores the declaration initializer restriction. Removing =1 would permit the simple early assignment in Java 25.

### Пояснение (Русский)
Ранняя запись ограничена собственными instance fields без declaration initializer. У x объявлено =1, x=2 до super запрещено. C верно; A,B предполагают выполнение и спорят о перезаписи; D игнорирует ограничение declaration initializer. Удаление =1 разрешило бы простую раннюю запись в Java 25.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-078

**Correct answer: D — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 6.5.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.6.1)

### Explanation (English)
The prologue may assign an eligible field but may not read the current object's instance field. print(x) reads x, so compilation fails even though default 0 exists. A assumes default can be read; B confuses default initialization with permission to read; C predicts runtime. The restriction is on the source access.

### Пояснение (Русский)
Prologue может присваивать допустимое поле, но не читать instance field текущего объекта. print(x) читает x, ошибка компиляции несмотря на default 0. A считает default доступным; B путает default initialization с разрешением чтения; C предсказывает runtime. Ограничение касается доступа в исходнике.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-079

**Correct answer: A — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 15.14.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.14.2)

### Explanation (English)
x=2 is a permitted simple early assignment, but x++ reads the old field value as well as writing a new one. Early reading is forbidden. A correct; B confuses definite assignment with early access permission; C,D assume execution. Definite assignment does not relax the early-context restriction.

### Пояснение (Русский)
x=2 — допустимая простая ранняя запись, но x++ читает старое значение и записывает новое. Раннее чтение запрещено. A верно; B путает definite assignment с разрешением раннего доступа; C,D предполагают выполнение. Definite assignment не ослабляет ограничение early context.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-080

**Correct answer: A — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 15.26.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.26.2)

### Explanation (English)
Compound assignment x+=2 requires reading x and then storing a result. The early context allows only the eligible simple assignment, not read-modify-write. A correct; B,C assume execution; D ignores the read performed by compound assignment. x=2 would be legal.

### Пояснение (Русский)
Compound assignment x+=2 требует чтения x и записи результата. Early context разрешает допустимую простую запись, не read-modify-write. A верно; B,C предполагают выполнение; D игнорирует чтение при compound assignment. x=2 допустимо.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-081

**Correct answer: B — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 6.5.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.6.1)

### Explanation (English)
The field x is declared in superclass A, not B. The early-write exception covers fields declared in the class under construction whose constructor contains the prologue, not inherited fields. B correct; A,D assume the write executes; C ignores the declaring-class restriction. Move it after super().

### Пояснение (Русский)
Поле x объявлено в A, не B. Исключение для ранней записи касается полей, объявленных в классе конструктора с prologue, не inherited fields. B верно; A,D предполагают выполнение записи; C игнорирует ограничение declaring class. Перенесите её после super().

**Verification expectation:** Compilation failure.

---

## OCP25-J03-082

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 6.5.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.7.1)

### Explanation (English)
Unqualified instance method f() would invoke a method on the current B object before superclass construction. Such access is forbidden in early construction context, even for an empty body. C correct; A,B predict runtime; D assumes empty method makes access legal.

### Пояснение (Русский)
Неквалифицированный instance method f() вызвал бы метод текущего B до superclass construction. Early construction context запрещает такой доступ даже с пустым телом. C верно; A,B предсказывают runtime; D считает пустое тело оправданием.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-083

**Correct answer: D — 4**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L2 · **JLS:** 8.8.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7.1)

### Explanation (English)
The argument to super is an early construction context, but f is static and needs no current B receiver. f returns 4, A(int) prints 4. D correct; A assumes default; B overgeneralizes early-context restrictions; C invents null. This form also works in Java 21.

### Пояснение (Русский)
Аргумент super — early construction context, но f static и не требует текущего B. f возвращает 4, A(int) печатает 4. D верно; A предполагает default; B обобщает запрет; C придумывает null. Форма работает и в Java 21.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J03-084

**Correct answer: A, B, D — The source fails compilation.; The super(x) argument is in early construction context.; Replacing super(x) with super(3) removes the forbidden read.**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Although x=3 is an allowed early write, super(x) reads that field in the early construction context, including invocation arguments. A,B,D true; C incorrectly treats prior assignment as permission to read; E predicts execution of invalid source. super(3) or a local n=3 avoids the forbidden field read.

### Пояснение (Русский)
Хотя x=3 — разрешённая ранняя запись, super(x) читает поле в early context, включающем аргументы вызова. A,B,D верны; C считает предварительное присваивание разрешением чтения; E предсказывает выполнение недопустимого исходника. super(3) или локальная n=3 исключают запрещённое чтение поля.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-085

**Correct answer: A — 2**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
Static x belongs to the class, not the object under construction. x++ in the prologue is legal and increments 1 to 2 before super. A correct; B ignores increment; C incorrectly applies instance-field read restriction to static fields; D invents runtime failure.

### Пояснение (Русский)
Static x принадлежит классу, не создаваемому объекту. x++ в prologue допустим, увеличивает 1 до 2 до super. A верно; B игнорирует инкремент; C переносит запрет чтения instance field на static; D придумывает сбой.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J03-086

**Correct answer: B — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 15.8.3 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.8.3)

### Explanation (English)
Passing this to print would expose the current object from the early construction context, outside the narrow permitted field-assignment target. Compilation fails. A,D confuse this with null; C assumes execution. After super, using this as an argument is allowed.

### Пояснение (Русский)
Передача this в print раскрывает текущий объект из early context вне узкого разрешения цели присваивания поля. Ошибка компиляции. A,D путают this с null; C предполагает выполнение. После super передача this допустима.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-087

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
An explicit constructor invocation is a special top-level part of the constructor body, not an arbitrary statement that can be nested in if. Java 25 permits statements before it, not conditional placement inside a nested statement. C correct; A,B assume runtime; D incorrectly treats constant conditions as a grammar exception.

### Пояснение (Русский)
Explicit constructor invocation — особая часть тела верхнего уровня, не произвольный statement внутри if. Java 25 разрешает statements до вызова, не условное размещение во вложенном statement. C верно; A,B предполагают runtime; D считает constant condition исключением грамматики.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-088

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L3 · **JLS:** 14.17 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-14.html#jls-14.17)

### Explanation (English)
A return statement targeting the constructor is forbidden in its early construction context. Unlike throwing, it would attempt normal completion without the required constructor invocation. C correct; A,B predict runtime; D ignores the early-context return restriction; bare return after super is legal subject to definite assignment.

### Пояснение (Русский)
Return, завершающий конструктор, запрещён в early construction context. В отличие от throw он пытался бы нормально завершить без обязательного вызова конструктора. C верно; A,B предсказывают runtime; D игнорирует запрет return в early context; bare return после super допустим с учётом definite assignment.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-089

**Correct answer: D — 5**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.10.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.10.4)

### Explanation (English)
Java 25 permits a prologue in a noncanonical record constructor before its required this invocation. Parsing "5" yields local n=5, this(n) invokes canonical R(int), accessor returns 5. D correct; A assumes default; B applies the Java 21 rule; C assumes valid decimal parsing fails. No instance access is needed.

### Пояснение (Русский)
Java 25 разрешает prologue в noncanonical record constructor до обязательного this-вызова. Парсинг "5" даёт n=5, this(n) вызывает canonical R(int), accessor возвращает 5. D верно; A предполагает default; B применяет Java 21; C считает допустимый parsing ошибкой. Доступ к экземпляру не нужен.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J03-090

**Correct answer: A — 34**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
Local n=3 is initialized in the prologue and remains in scope in the epilogue. super(n) prints 3; after return n+1 prints 4, giving 34. B reverses execution; C omits the epilogue; D assumes n loses scope or applies Java 21 grammar. Java 25 prologue and epilogue share the constructor block scope.

### Пояснение (Русский)
Локальная n=3 инициализируется в prologue и остаётся в scope epilogue. super(n) печатает 3; после возврата n+1 печатает 4, итог 34. B обращает порядок; C пропускает epilogue; D считает n вне scope или применяет Java 21. Prologue и epilogue используют область блока конструктора.

**Verification expectation:** "34"; normal completion.
