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

**Correct answer: C — 2:2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 8.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.1)

### Explanation (English)
Both constructors increment the same static field, initially 0, to 2. Both qualified reads access it after construction. A assumes historical values; B rejects legal (though discouraged) instance qualification; D assumes separate fields.

### Пояснение (Русский)
Оба конструктора увеличивают одно static-поле с 0 до 2. Оба чтения после создания обращаются к нему. A предполагает исторические значения; B запрещает допустимую, хотя нежелательную, квалификацию экземпляром; D предполагает отдельные поля.

**Verification expectation:** "2:2"; normal completion.

---

## OCP25-J03-003

**Correct answer: D — 2:1**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 8.3.1.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.3.1.1)

### Explanation (English)
Each object owns a separate n, initialized to 0 and incremented once by its constructor. Only a receives another increment. A assumes shared storage; B ignores a.n++; C rejects legal field access.

### Пояснение (Русский)
Каждый объект имеет отдельное n, изначально 0, конструктор увеличивает его один раз. Только a получает дополнительный инкремент. A предполагает общую память; B игнорирует a.n++; C отвергает допустимый доступ.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J03-004

**Correct answer: D — 9:4**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 6.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4.1)

### Explanation (English)
Parameter x shadows the field. x++ changes 8 to 9; this.x explicitly reads field 4. A treats both as the same variable; B increments the field rather than parameter; C wrongly forbids shadowing.

### Пояснение (Русский)
Параметр x затеняет поле. x++ меняет 8 на 9; this.x явно читает поле 4. A отождествляет переменные; B увеличивает поле вместо параметра; C запрещает допустимое затенение.

**Verification expectation:** "9:4"; normal completion.

---

## OCP25-J03-005

**Correct answer: A — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 6.5.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.5.6.1)

### Explanation (English)
A static method has no implicit current A instance; unqualified instance field x is illegal. B assumes an object exists; C uses a default instead of a source error; D predicts runtime dereference. Use an explicit A receiver or a nonstatic method.

### Пояснение (Русский)
Static-метод не имеет неявного экземпляра A; неквалифицированное instance-поле x недопустимо. B предполагает наличие объекта; C подставляет default вместо ошибки исходника; D предсказывает runtime. Нужен явный receiver A или нестатический метод.

**Verification expectation:** Compilation failure.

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

**Correct answer: C — NullPointerException before any output**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 15.11.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.11.1)

### Explanation (English)
x is an instance field; evaluating a.x requires a nonnull object. a is null, so NPE occurs before print. A assumes a default on a nonexistent object; B confuses runtime and compile time; D assumes access to an uncreated instance.

### Пояснение (Русский)
x — instance field; a.x требует ненулевого объекта. a=null, NPE до print. A предполагает default несуществующего объекта; B путает runtime и компиляцию; D предполагает доступ к несозданному экземпляру.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J03-009

**Correct answer: D — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.2)

### Explanation (English)
Return type is not part of the method signature used for overloading. Both declarations have signature f(), so compilation fails before invocation. A,B assume a return type selects a method; C postpones the declaration conflict to runtime.

### Пояснение (Русский)
Тип результата не входит в сигнатуру для перегрузки. Оба объявления имеют f(), поэтому ошибка компиляции до вызова. A,B предполагают выбор по return type; C переносит конфликт объявлений на runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-010

**Correct answer: A — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.4.1)

### Explanation (English)
A variable-arity int... parameter has declared array type int[]. Both methods have the same signature f(int[]). A correct; B assumes distinct overloads; C,D predict runtime errors despite invalid declarations.

### Пояснение (Русский)
Параметр int... имеет объявленный тип int[]. Оба метода имеют сигнатуру f(int[]). A верно; B предполагает разные перегрузки; C,D предсказывают runtime при недопустимых объявлениях.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-011

**Correct answer: B — 2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 15.12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.2)

### Explanation (English)
The argument value 2 is copied into the parameter n. Incrementing that independent local does not modify main's n. C assumes pass-by-reference; A rejects legal invocation; D assumes resetting the caller variable.

### Пояснение (Русский)
Значение 2 копируется в параметр n. Инкремент независимой локальной не меняет n в main. C предполагает pass-by-reference; A отвергает вызов; D предполагает сброс переменной вызывающего.

**Verification expectation:** "2"; normal completion.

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

**Correct answer: C — AB**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 4.12.4 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html#jls-4.12.4)

### Explanation (English)
final forbids reassigning field b, not modifying the object it references. append changes the builder to AB. A confuses final with immutability; B invents an exception; D ignores mutation.

### Пояснение (Русский)
final запрещает переназначать b, не менять объект по ссылке. append меняет builder на AB. A путает final с неизменяемостью; B придумывает исключение; D игнорирует изменение.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-014

**Correct answer: D — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 16.9 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-16.html#jls-16.9)

### Explanation (English)
A blank final instance field must be definitely assigned when every constructor completes normally. The false branch leaves n unassigned, even if this call passes true. D correct; A,B assume call-site argument repairs the constructor; C assumes default assignment satisfies the blank-final rule.

### Пояснение (Русский)
Blank final поле должно быть definitely assigned при любом нормальном завершении конструктора. Ветка false оставляет n неназначенным, даже если вызов передаёт true. D верно; A,B считают аргумент исправлением конструктора; C считает default достаточным для blank final.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-015

**Correct answer: A — 3:2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L2 · **JLS:** 6.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.4.1)

### Explanation (English)
Local n=3 shadows the static field; A.n explicitly reads class field 2. A correct; B ignores shadowing; C treats local assignment as a field write; D rejects valid syntax.

### Пояснение (Русский)
Локальная n=3 затеняет static field; A.n явно читает поле 2. A верно; B игнорирует затенение; C считает локальную запись записью поля; D отвергает синтаксис.

**Verification expectation:** "3:2"; normal completion.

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

**Correct answer: C — 3**

**Topic:** Initialization Order · **Difficulty:** L2 · **JLS:** 12.4.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.4.1)

### Explanation (English)
Creating A[] creates an array of three null references, not three A instances, and does not initialize A. length=3. A assumes element construction; B dereferences a nonexistent element although none is read; D assumes array creation initializes the component class.

### Пояснение (Русский)
Создание A[] создаёт массив трёх null-ссылок, не три экземпляра A, и не инициализирует A. length=3. A предполагает создание элементов; B предполагает разыменование, которого нет; D считает создание массива триггером класса компонента.

**Verification expectation:** "3"; normal completion.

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

**Correct answer: C — 5**

**Topic:** Initialization Order · **Difficulty:** L2 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
Field initializer sets n=1, instance block doubles to 2, constructor adds 3 to 5. C correct; A ignores initializers; B ignores constructor; D uses another operation order.

### Пояснение (Русский)
Field initializer задаёт n=1, instance block удваивает до 2, constructor добавляет 3 до 5. C верно; A игнорирует initializers; B — constructor; D меняет порядок.

**Verification expectation:** "5"; normal completion.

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

**Correct answer: B — AB**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 8.8.7 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7)

### Explanation (English)
B() has no explicit constructor invocation, so implicit super() executes before its body. A prints A then B prints B. A option rejects accessible super(); C reverses order; D omits superclass construction.

### Пояснение (Русский)
B() не имеет explicit constructor invocation, значит implicit super() выполняется до тела. A печатает A, затем B печатает B. Вариант A отвергает доступный super(); C обращает порядок; D пропускает superclass construction.

**Verification expectation:** "AB"; normal completion.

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

**Correct answer: D — 4B**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
Explicit super(4) invokes A(int), printing 4 before B's epilogue prints B. D correct; A reverses order; B omits epilogue; C rejects valid super invocation.

### Пояснение (Русский)
Явный super(4) вызывает A(int), вывод 4 до B в epilogue. D верно; A обращает порядок; B пропускает epilogue; C отвергает вызов super.

**Verification expectation:** "4B"; normal completion.

---

## OCP25-J03-036

**Correct answer: D — 2A**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 12.5 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-12.html#jls-12.5)

### Explanation (English)
this(2) invokes A(int) first, printing 2. Once it returns, the delegating constructor prints A. D correct; A reverses delegation; B omits caller epilogue; C rejects a legal constructor chain.

### Пояснение (Русский)
this(2) сначала вызывает A(int), вывод 2. После возврата делегирующий constructor печатает A. D верно; A обращает делегирование; B пропускает epilogue; C отвергает допустимую цепочку.

**Verification expectation:** "2A"; normal completion.

---

## OCP25-J03-037

**Correct answer: A — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8.7.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-8.html#jls-8.8.7.1)

### Explanation (English)
The constructor chain cycles A()→A(int)→A(). Direct or indirect recursive alternate constructor invocation is a compile-time error. A correct; B predicts stack overflow instead; C,D assume execution occurs.

### Пояснение (Русский)
Цепочка зациклена A()→A(int)→A(). Прямое или косвенное рекурсивное this-вызов конструктора запрещён при компиляции. A верно; B предсказывает stack overflow; C,D предполагают выполнение.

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

**Correct answer: C — A**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 6.6.1 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-6.html#jls-6.6.1)

### Explanation (English)
The static factory is inside A and may invoke A's private constructor. The constructor prints A. C correct; option A assumes private forbids same-class access; B invents null; D ignores construction.

### Пояснение (Русский)
Static factory внутри A может вызвать private constructor A. Конструктор печатает A. C верно; вариант A считает private запретом внутри класса; B придумывает null; D игнорирует создание.

**Verification expectation:** "A"; normal completion.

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

**Correct answer: B — 0**

**Topic:** Constructors, this, super · **Difficulty:** L2 · **JLS:** 15.12.4.2 (https://docs.oracle.com/javase/specs/jls/se25/html/jls-15.html#jls-15.12.4.2)

### Explanation (English)
The varargs invocation with zero arguments creates an empty int[] and passes it. length=0. A assumes a null array; C assumes one dummy element; D rejects a legal zero-argument variable-arity invocation.

### Пояснение (Русский)
Varargs-вызов без аргументов создаёт пустой int[] и передаёт его. length=0. A предполагает null-массив; C — фиктивный элемент; D отвергает допустимый вызов.

**Verification expectation:** "0"; normal completion.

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

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Both simple names refer to the parameter. The instance field stays at its default zero.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Оба простых имени относятся к параметру. Поле остаётся равным нулю по умолчанию.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J03-047

**Correct answer: A — 3**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
The delegated constructor assigns the blank final field; the no-arg constructor need not assign it again.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Делегированный конструктор присваивает пустое final-поле; конструктору без аргументов не нужно повторять присваивание.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-048

**Correct answer: A, B, D — The source fails compilation.; The int constructor assigns x.; The path attempts two assignments to x.**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
The delegated constructor assigns blank final x; a second write is forbidden. C treats final as per-constructor; E confuses compile-time with runtime.

### Пояснение (Русский)
Делегированный конструктор присваивает blank final x; вторая запись запрещена. C трактует final отдельно для каждого конструктора; E путает compile-time и runtime.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-049

**Correct answer: B — D**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
A bare return is allowed in a constructor after implicit superclass invocation; new completes normally.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Пустой return допустим в конструкторе после неявного вызова родителя; new завершается нормально.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "D"; normal completion.

---

## OCP25-J03-050

**Correct answer: C — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Constructors cannot return a value; a bare return differs from return expression.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Конструктор не может возвращать значение; пустой return отличается от return с выражением.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-051

**Correct answer: D — 2:A**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Record components generate public accessors with component names, not getX-style names.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Компоненты record создают public-accessors с именами компонентов, не getX.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2:A"; normal completion.

---

## OCP25-J03-052

**Correct answer: D — true**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Generated record equality compares component values for the same record type, not reference identity.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Сгенерированное равенство record сравнивает компоненты одного типа record, а не ссылки.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J03-053

**Correct answer: A — false**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Record equality uses component equality; arrays retain identity-based equals. Two distinct arrays are unequal.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Record использует равенство компонентов; массивы сохраняют equals по идентичности. Разные массивы не равны.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "false"; normal completion.

---

## OCP25-J03-054

**Correct answer: B — AB**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Record fields are final references, not deeply immutable objects. The accessor returns the mutable component.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Поля record — final-ссылки, не глубоко неизменяемые объекты. Accessor возвращает изменяемый компонент.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-055

**Correct answer: A, B — The output is 3.; The implicit parameter x is normalized before field assignment.**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Compact constructors can modify parameters, followed by implicit final component assignment. C is forbidden, D contradicts final, E ignores normalization.

### Пояснение (Русский)
Компактный конструктор может изменить параметр, затем выполняется неявное присваивание final-компонента. C запрещено, D противоречит final, E игнорирует нормализацию.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-056

**Correct answer: C — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
A compact canonical constructor cannot explicitly assign component fields; the compiler performs implicit assignment afterward.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Компактный канонический конструктор не может явно присваивать поля компонентов; компилятор присваивает их после тела.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-057

**Correct answer: D — 3**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
An explicit canonical constructor must assign components itself; assigning x+1 is legal.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Явный канонический конструктор присваивает компоненты самостоятельно; x+1 допустимо.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-058

**Correct answer: A — 3**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Noncanonical constructor delegates to the canonical constructor via this(3).
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Неканонический конструктор делегирует каноническому через this(3).
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-059

**Correct answer: B — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
A noncanonical record constructor must delegate to another record constructor, ultimately canonical.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Неканонический конструктор record обязан делегировать другому конструктору, в итоге каноническому.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-060

**Correct answer: B — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
A record may not declare extra instance fields; static fields are permitted.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Record не может объявлять дополнительные поля экземпляра; static-поля разрешены.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-061

**Correct answer: C — 3**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Static members are permitted in a record, and the accessor provides the instance component.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Static-члены record разрешены, accessor возвращает компонент экземпляра.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-062

**Correct answer: D — 6**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
A record can explicitly declare a compatible public accessor. The simple name x reads the component field.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Record может явно объявить совместимый public-accessor. Простое имя x читает поле компонента.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J03-063

**Correct answer: A — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
An explicit record accessor must be public, even when the record itself is package-private.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Явный accessor record обязан быть public даже при package-private record.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-064

**Correct answer: A — true**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Every record directly extends java.lang.Record; a plain instanceof test is legal.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Каждый record напрямую наследует java.lang.Record; обычная проверка instanceof допустима.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "true"; normal completion.

---

## OCP25-J03-065

**Correct answer: B — 1:3**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Ordinal starts at zero in declaration order; values returns all three constants.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
ordinal начинается с нуля по порядку объявления; values возвращает все три константы.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "1:3"; normal completion.

---

## OCP25-J03-066

**Correct answer: C — IllegalArgumentException before any output**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Enum.valueOf uses the exact case-sensitive declared name; lowercase a is absent.
Normal output alternatives are invalid because the uncaught exception prevents normal completion.

### Пояснение (Русский)
Enum.valueOf использует точное имя с учётом регистра; a отсутствует.
Варианты нормального вывода неверны: неперехваченное исключение препятствует нормальному завершению.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J03-067

**Correct answer: D — 2**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
Each constant invokes the enum constructor with its own argument; B stores 2.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Каждая константа вызывает конструктор enum со своим аргументом; B хранит 2.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J03-068

**Correct answer: D — Compilation fails**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
An enum constructor cannot be public or protected; implicit or explicit private access is allowed.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Конструктор enum не может быть public или protected; допустим неявный или явный private.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-069

**Correct answer: A — A**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
values returns a fresh array; changing an array slot does not change enum constants or later values arrays.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
values возвращает новый массив; изменение ячейки не меняет константы или последующие массивы.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J03-070

**Correct answer: B — 2:1**

**Topic:** Records and Enums · **Difficulty:** L3 · **JLS:** 8.9,8.10

### Explanation (English)
A has a constant-specific class body overriding f; B inherits the default implementation.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
У A собственное тело класса константы с override f; B наследует реализацию по умолчанию.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J03-071

**Correct answer: C — 6**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Java 25 permits local computation before explicit super; k is a local, not instance state. Java 21 standard rejects this ordering.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Java 25 допускает локальное вычисление до явного super; k локальная переменная, не состояние экземпляра. Java 21 без preview отклоняет порядок.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "6"; normal completion.

---

## OCP25-J03-072

**Correct answer: C — IllegalArgumentException before any output**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Prologue validates n and throws before superclass invocation. No A output occurs.
Normal output alternatives are invalid because the uncaught exception prevents normal completion.

### Пояснение (Русский)
Пролог проверяет n и выбрасывает исключение до родительского вызова. A не выводится.
Варианты нормального вывода неверны: неперехваченное исключение препятствует нормальному завершению.

**Verification expectation:** "" then IllegalArgumentException.

---

## OCP25-J03-073

**Correct answer: D — BAC**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
A static print in the prologue is legal. The order is prologue B, superclass A, epilogue C.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Static-вывод в прологе разрешён. Порядок: пролог B, родитель A, эпилог C.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "BAC"; normal completion.

---

## OCP25-J03-074

**Correct answer: A — AB**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
With no explicit invocation the constructor has an empty prologue and implicit super() first, even in Java 25.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Без явного вызова пролог пуст, implicit super() идёт первым даже в Java 25.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-075

**Correct answer: A, B — The source compiles in standard Java 25.; The superclass virtual call prints 7.**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Own-field simple assignment without a declaration initializer is legal before super in Java 25; virtual call sees 7. Java 21 rejects it, no initializer resets it, and inherited fields are ineligible.

### Пояснение (Русский)
Простое присваивание собственному полю без инициализатора допустимо до super в Java 25; виртуальный вызов видит 7. Java 21 отклоняет, сбрасывающего инициализатора нет, унаследованные поля недопустимы.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J03-076

**Correct answer: B — 9**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
A blank final field of B may be initialized by simple assignment in the prologue; this.x is allowed as that LHS.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Пустое final-поле B можно инициализировать простым присваиванием в прологе; this.x допустим слева.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "9"; normal completion.

---

## OCP25-J03-077

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Early assignment is forbidden to a field with a declaration initializer. The compiler prevents conflicting initialization.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Раннее присваивание полю с инициализатором объявления запрещено. Компилятор предотвращает конфликт инициализации.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-078

**Correct answer: D — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Early construction context cannot read an instance field of the current object, even one without initializer.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Early construction context не может читать поле создаваемого экземпляра, даже без инициализатора.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-079

**Correct answer: A — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Increment reads and writes the field; early simple assignment permission does not permit x++.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Инкремент читает и пишет поле; разрешение простого раннего присваивания не разрешает x++.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-080

**Correct answer: A — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Compound assignment reads the previous field value; it is forbidden in early construction context.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Составное присваивание читает прежнее значение поля; это запрещено в early construction context.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-081

**Correct answer: B — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Early assignment may target own declared fields, not inherited instance fields. A.x belongs to A.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Раннее присваивание допускается собственным полям, не унаследованным. A.x принадлежит A.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-082

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Calling an instance method on the current object in the prologue is forbidden even if the body is empty.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Вызов метода создаваемого объекта в прологе запрещён даже при пустом теле.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-083

**Correct answer: D — 4**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
A static helper is permitted in explicit constructor invocation arguments; it does not access the instance.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Static helper допустим в аргументах явного вызова конструктора; он не обращается к экземпляру.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J03-084

**Correct answer: A, B, D — The source fails compilation.; The super(x) argument is in early construction context.; Replacing super(x) with super(3) removes the forbidden read.**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Invocation arguments are early construction context. Prior assignment does not permit reading x. The literal removes the forbidden read. C confuses writing and reading; E assumes invalid source executes.

### Пояснение (Русский)
Аргументы вызова — early construction context. Предыдущее присваивание не разрешает чтение x. Литерал устраняет запрещённое чтение. C путает запись и чтение; E предполагает выполнение некорректного кода.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-085

**Correct answer: A — 2**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Static fields are not fields of the object under construction; incrementing B.x is legal.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Static-поля не являются полями создаваемого объекта; инкремент B.x разрешён.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J03-086

**Correct answer: B — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Publishing or reading this as a value in early construction context is forbidden. Only narrow own-field assignment qualification is permitted.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Публиковать или читать this как значение в early construction context запрещено. Допустим лишь ограниченный квалификатор раннего присваивания.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-087

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
An explicit constructor invocation is a special top-level constructor-body element, not an if substatement.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Явный вызов конструктора — специальный элемент верхнего уровня тела, не подинструкция if.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-088

**Correct answer: C — Compilation fails**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
A constructor prologue cannot return before constructor invocation. Throwing is allowed, but a normal return is not.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Пролог не может выполнять return до вызова конструктора. Throw разрешён, нормальный return нет.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-089

**Correct answer: D — 5**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
Java 25 allows a noncanonical record constructor prologue before this(...); it still delegates to canonical construction.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Java 25 допускает пролог неканонического конструктора record перед this(...); делегирование каноническому сохраняется.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J03-090

**Correct answer: A — 34**

**Topic:** Java 25 Flexible Constructor Bodies · **Difficulty:** L4 · **JLS:** 8.8.7,8.8.7.1,12.5; JEP 513

### Explanation (English)
The prologue local remains in scope through the invocation and epilogue. Super prints 3, then epilogue prints 4.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Локальная переменная пролога остаётся в области вызова и эпилога. Super выводит 3, затем эпилог 4.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "34"; normal completion.
