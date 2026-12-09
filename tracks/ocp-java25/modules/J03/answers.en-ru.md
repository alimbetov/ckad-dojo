# J03 — Answer key and bilingual explanations

Authored; runtime and independent review pending. See module guide for sources.

## OCP25-J03-001

**Correct answer: B — 0:false:null**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Fields have default values even without explicit initializers; boolean is false and references null. Locals differ.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Поля получают значения по умолчанию: boolean false, ссылки null. Локальные переменные отличаются.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "0:false:null"; normal completion.

---

## OCP25-J03-002

**Correct answer: C — 2:2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Static n belongs to the class, not each instance. Both constructions increment the same field.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
static n принадлежит классу, не экземплярам. Оба конструктора увеличивают общее поле.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2:2"; normal completion.

---

## OCP25-J03-003

**Correct answer: D — 2:1**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Each instance owns its n; the extra increment affects a only.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
У каждого экземпляра собственное n; дополнительное увеличение касается только a.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2:1"; normal completion.

---

## OCP25-J03-004

**Correct answer: D — 9:4**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Parameter x shadows the field; this.x explicitly denotes the instance field.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Параметр x затеняет поле; this.x явно обозначает поле экземпляра.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "9:4"; normal completion.

---

## OCP25-J03-005

**Correct answer: A — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
A static method has no current instance; the unqualified instance field access is rejected.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
У static-метода нет текущего экземпляра; неквалифицированное обращение к полю запрещено.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-006

**Correct answer: A, C — The output is 7.; Static lookup uses declared type A.**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
A.f is selected statically. The qualifier is evaluated but null is not dereferenced; B/D apply instance rules incorrectly, E invents a restriction.

### Пояснение (Русский)
A.f выбирается статически. Квалификатор вычисляется, но null не разыменовывается; B/D ошибочно применяют instance-правила, E придумывает ограничение.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J03-007

**Correct answer: C — 7**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Static field access evaluates the qualifier but uses the class field; null does not cause dereference.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Обращение к static-полю вычисляет квалификатор, но использует поле класса; null не разыменовывается.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "7"; normal completion.

---

## OCP25-J03-008

**Correct answer: C — NullPointerException before any output**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
An instance field needs an object; null access throws before print.
Normal output alternatives are invalid because the uncaught exception prevents normal completion.

### Пояснение (Русский)
Полю экземпляра нужен объект; обращение через null вызывает исключение до вывода.
Варианты нормального вывода неверны: неперехваченное исключение препятствует нормальному завершению.

**Verification expectation:** "" then NullPointerException.

---

## OCP25-J03-009

**Correct answer: D — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Return type alone cannot distinguish method signatures. Neither declaration can win at runtime.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Один возвращаемый тип не различает сигнатуры методов. Выбора при выполнении нет.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-010

**Correct answer: A — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Varargs int... has array parameter type int[]; these declarations have the same signature.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Параметр int... имеет тип int[]; объявления имеют одинаковую сигнатуру.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-011

**Correct answer: B — 2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Java passes values; modifying a primitive parameter does not modify its caller variable.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Java передаёт значения; изменение примитивного параметра не изменяет переменную вызывающего кода.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2"; normal completion.

---

## OCP25-J03-012

**Correct answer: A, C — The output is AB.; Java passes the reference value by value.**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
append mutates the shared builder; assignment changes only the parameter. B/E assume pass-by-reference, D assumes cloning.

### Пояснение (Русский)
append меняет общий builder; присваивание меняет только параметр. B/E предполагают передачу по ссылке, D — клонирование.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-013

**Correct answer: C — AB**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Final forbids reassigning the reference, not mutating the referenced object.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
final запрещает переназначение ссылки, а не изменение объекта.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-014

**Correct answer: D — Compilation fails**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
A blank final field must be definitely assigned on every normal constructor exit; the false branch leaves it unassigned.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Пустое final-поле должно быть определённо присвоено на каждом нормальном выходе конструктора; ложная ветвь не присваивает.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-015

**Correct answer: A — 3:2**

**Topic:** Classes, Fields, Methods · **Difficulty:** L3 · **JLS:** 8.3,8.4,15.12

### Explanation (English)
Local n shadows the static field; A.n explicitly names the class field.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Локальная n затеняет static-поле; A.n явно обращается к полю класса.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "3:2"; normal completion.

---

## OCP25-J03-016

**Correct answer: A — SICIC**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Class initialization happens once; instance initializer runs before each constructor body.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Класс инициализируется один раз; инициализатор экземпляра выполняется перед каждым телом конструктора.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "SICIC"; normal completion.

---

## OCP25-J03-017

**Correct answer: B — ABC1**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Static field initializers and blocks execute in textual order A,B,C, before the field read.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Static-инициализаторы полей и блоки выполняются в порядке текста A,B,C до чтения поля.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "ABC1"; normal completion.

---

## OCP25-J03-018

**Correct answer: C — ABCD**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Instance initializers execute in textual order after superclass construction and before the constructor epilogue.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Инициализаторы экземпляра выполняются по тексту после родительского конструктора и до эпилога.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "ABCD"; normal completion.

---

## OCP25-J03-019

**Correct answer: D — ABab**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Superclass class initialization precedes subclass initialization; object construction then runs A before B.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Инициализация класса-родителя предшествует подклассу; затем конструктор A выполняется раньше B.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "ABab"; normal completion.

---

## OCP25-J03-020

**Correct answer: D — A5**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Reading an inherited static field initializes only its declaring class A; B is not actively initialized.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Чтение унаследованного static-поля инициализирует только объявивший класс A; B не инициализируется.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "A5"; normal completion.

---

## OCP25-J03-021

**Correct answer: A, C, D — The output is 4.; N is a constant variable.; Changing N to static final Integer can trigger class initialization.**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Reading a constant variable need not initialize its class; Integer is not a constant-variable type. B/E confuse a field mention with active use.

### Пояснение (Русский)
Чтение константной переменной не требует инициализации класса; Integer не тип константной переменной. B/E путают упоминание поля с активным использованием.

**Verification expectation:** "4"; normal completion.

---

## OCP25-J03-022

**Correct answer: B — A4**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Integer is not a constant-variable type, so reading N actively initializes A.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Integer не тип константной переменной; чтение N активно инициализирует A.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "A4"; normal completion.

---

## OCP25-J03-023

**Correct answer: C — 3**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Creating an array of references does not initialize the component class or construct its instances.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Создание массива ссылок не инициализирует класс компонентов и не создаёт экземпляры.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-024

**Correct answer: C — A**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
A class literal does not actively initialize the class; the A printed is the class name.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Литерал класса не запускает активную инициализацию; выведенное A — имя класса.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J03-025

**Correct answer: D — Compilation fails**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
A simple-name reference to a later instance field from an initializer is an illegal forward reference.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Простое имя более позднего поля экземпляра в инициализаторе — запрещённая прямая ссылка.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-026

**Correct answer: A — 0:5**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Qualified this.y bypasses the simple-name forward-reference restriction; y still has default 0 when x is initialized.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Квалифицированное this.y обходит запрет простой прямой ссылки; при инициализации x поле y ещё равно 0.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "0:5"; normal completion.

---

## OCP25-J03-027

**Correct answer: B — 0:5**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
The qualified forward read is legal; preparation defaulted y to zero before textual initialization.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Квалифицированное чтение допустимо; при подготовке y получило ноль до инициализации по тексту.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "0:5"; normal completion.

---

## OCP25-J03-028

**Correct answer: B — 0**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Virtual dispatch selects B.f during A construction, before B's field initializer executes.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Динамическая диспетчеризация выбирает B.f при конструировании A, до инициализатора поля B.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J03-029

**Correct answer: C — 5**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
n=1, block doubles to 2, constructor adds 3. The initializer is not rerun after constructor.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
n=1, блок удваивает до 2, конструктор прибавляет 3. Инициализатор не повторяется.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "5"; normal completion.

---

## OCP25-J03-030

**Correct answer: A, C, E — The output is 3.; this(1) delegates to the int constructor.; The instance initializer runs once for the object.**

**Topic:** Initialization Order · **Difficulty:** L4 · **JLS:** 12.4,12.5,8.3.3

### Explanation (English)
Initializer +1, delegated constructor +1, delegating epilogue +1. B and D duplicate or reverse the sequence.

### Пояснение (Русский)
Инициализатор +1, делегированный конструктор +1, эпилог +1. B и D дублируют или меняют порядок.

**Verification expectation:** "3"; normal completion.

---

## OCP25-J03-031

**Correct answer: A — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
A default no-arg constructor is generated only if no constructor is declared.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Конструктор без параметров генерируется только при отсутствии объявленных конструкторов.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-032

**Correct answer: A — No output; normal completion**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
void A is a method, not a constructor. A has an implicit default constructor; the method is not invoked.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
void A — метод, не конструктор. Есть неявный конструктор по умолчанию; метод не вызывается.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** ""; normal completion.

---

## OCP25-J03-033

**Correct answer: B — AB**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
B implicitly invokes super() before its body, so A prints first.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
B неявно вызывает super() до тела, поэтому A выводится первым.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "AB"; normal completion.

---

## OCP25-J03-034

**Correct answer: C — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Implicit super() cannot resolve because A declares only A(int). B must explicitly invoke an accessible matching constructor.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Неявный super() не разрешается: A объявляет только A(int). B должен вызвать доступный подходящий конструктор явно.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-035

**Correct answer: D — 4B**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Explicit superclass invocation prints 4 before B's epilogue.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Явный вызов родительского конструктора печатает 4 до эпилога B.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "4B"; normal completion.

---

## OCP25-J03-036

**Correct answer: D — 2A**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
this(2) delegates to the overloaded constructor; epilogue resumes afterward.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
this(2) делегирует перегруженному конструктору; затем продолжается эпилог.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "2A"; normal completion.

---

## OCP25-J03-037

**Correct answer: A — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Recursive constructor delegation is rejected at compile time, rather than recursing at runtime.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Рекурсивное делегирование конструкторов запрещено при компиляции, а не рекурсирует при выполнении.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-038

**Correct answer: B — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
One constructor body cannot contain both explicit constructor invocations. Delegation already reaches a superclass constructor.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Тело конструктора не может содержать оба явных вызова. Делегирование уже достигает родительского конструктора.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-039

**Correct answer: C — A**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
A static factory inside A can call its private constructor; it prints A.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Static factory внутри A может вызвать private-конструктор; вывод A.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "A"; normal completion.

---

## OCP25-J03-040

**Correct answer: C — I**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Both primitive widenings are applicable; int is more specific than long.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Оба расширения применимы; int более специфичен, чем long.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "I"; normal completion.

---

## OCP25-J03-041

**Correct answer: D — L**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Strict invocation with widening to long is selected before loose invocation with boxing.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Строгая фаза с расширением до long предшествует фазе с упаковкой.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "L"; normal completion.

---

## OCP25-J03-042

**Correct answer: A — Compilation fails**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Both reference constructors accept null, but unrelated parameter types are incomparable; overload is ambiguous.
All runtime outcomes are invalid because compilation fails.

### Пояснение (Русский)
Оба ссылочных конструктора принимают null, но несвязанные типы несравнимы; перегрузка неоднозначна.
Все варианты результата выполнения неверны: код не компилируется.

**Verification expectation:** Compilation failure.

---

## OCP25-J03-043

**Correct answer: B — S**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
String is more specific than Object; null is a valid reference argument.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
String более специфичен, чем Object; null допустим как ссылочный аргумент.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "S"; normal completion.

---

## OCP25-J03-044

**Correct answer: B — 0**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
Variable-arity invocation creates an empty int array; the constructor sees length 0.
Other outcomes do not follow the stated rule; compilation succeeds and execution produces the stated output.

### Пояснение (Русский)
Вызов varargs создаёт пустой int-массив; конструктор видит длину 0.
Остальные результаты не следуют из указанного правила; код компилируется и выдаёт указанный результат.

**Verification expectation:** "0"; normal completion.

---

## OCP25-J03-045

**Correct answer: C — NullPointerException before any output**

**Topic:** Constructors, this, super · **Difficulty:** L3 · **JLS:** 8.8,12.5

### Explanation (English)
The explicit array argument uses fixed arity; it is null, not an empty array. length access throws.
Normal output alternatives are invalid because the uncaught exception prevents normal completion.

### Пояснение (Русский)
Явный аргумент-массив использует фиксированную арность; он null, не пустой массив. Чтение length вызывает исключение.
Варианты нормального вывода неверны: неперехваченное исключение препятствует нормальному завершению.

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
