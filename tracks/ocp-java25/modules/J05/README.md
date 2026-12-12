# J05 — Arrays, generics and collections

Java SE 25 standard mode. 100 original questions; no exam dumps. Official objective alignment remains provisional.

## J05.1 Arrays
EN: Arrays are reified and covariant for reference components; runtime stores check actual component type. Primitive arrays are Objects but not Object[]. Cloning a multidimensional array is shallow. Binary search requires sorted input; a missing key returns -(insertion point)-1. Arrays.asList is fixed-size and backed by its array.
RU: Массивы reified и ковариантны для ссылочных компонентов; запись проверяет фактический тип компонента. Примитивные массивы являются Object, но не Object[]. Клонирование многомерного массива поверхностное. Binary search требует сортировку; отсутствующий ключ возвращает -(позиция вставки)-1. Arrays.asList фиксированного размера и связан с массивом.

## J05.2 Generics
EN: Generic types are invariant. Type arguments are reference types. Erasure removes ordinary runtime parameterizations; List<?> is reifiable while List<String> is not. Raw types can introduce heap pollution. Method type parameters can be independent from class type parameters. Inference uses target and argument constraints; var does not supply a declared target. Class bounds precede interface bounds.
RU: Generic-типы инвариантны. Аргументы типов ссылочные. Erasure стирает обычные runtime-параметризации; List<?> reifiable, List<String> нет. Raw-типы могут вносить heap pollution. Параметры generic-метода независимы от параметров класса. Вывод учитывает цель и аргументы; var не задаёт объявленный целевой тип. Граница-класс предшествует интерфейсным.

## J05.3 PECS and capture
EN: Producer extends: read as upper bound, no non-null insertion in general. Consumer super: write the lower-bound type or its subtypes, read as Object. Null insertion can pass the type check but still fail the collection contract. Wildcard does not mean immutable. A generic helper can capture an unknown type once to connect reads and writes.
RU: Producer extends: чтение по верхней границе, в общем случае без ненулевой записи. Consumer super: запись нижней границы и подтипов, чтение Object. Null может пройти проверку типов, но нарушить контракт коллекции. Wildcard не означает неизменяемость. Generic helper захватывает неизвестный тип один раз для связи чтения и записи.

```java
static <T> void replaceFirst(List<T> list) {
    list.set(0, list.get(0));
}
```

## J05.4 Collections
EN: Separate structural mutation, replacement and view semantics. List.of/Set.of/Map.of reject null; duplicate set elements or map keys are rejected. ArrayList.remove(int) differs from remove(Object). Unmodifiable wrappers are live views; copyOf is a structural snapshot. HashMap permits null mappings; compute and merge have specific null-result semantics. Queue poll/peek return null on empty; remove/element throw. PriorityQueue iteration order is not priority removal order.
RU: Различайте структурное изменение, замену и представления. List.of/Set.of/Map.of отклоняют null; дубликаты элементов set или ключей map запрещены. ArrayList.remove(int) отличается от remove(Object). Unmodifiable-обёртки — живые представления; copyOf — структурный снимок. HashMap допускает null; compute и merge имеют особые правила null-результата. Queue poll/peek возвращают null при пустоте; remove/element выбрасывают исключение. Порядок итерации PriorityQueue не равен порядку удаления.

## J05.5 Comparators and sequenced collections
EN: TreeSet/TreeMap use compare-zero equivalence; comparator consistency with equals matters. thenComparing is secondary; reversed before or after composition changes semantics. Sequenced collections introduced in Java 21 expose ends and reversed views. Explicit positional insertions can be unsupported by sorted collections. LinkedHashSet.addFirst can reposition an existing member. SequencedMap.firstEntry is a snapshot, not a writable entry.
RU: TreeSet/TreeMap используют эквивалентность compare=0; согласованность компаратора с equals важна. thenComparing вторичен; reversed до/после композиции меняет семантику. Sequenced collections Java 21 предоставляют концы и обратные представления. Явная позиционная вставка может не поддерживаться сортированными коллекциями. LinkedHashSet.addFirst может переместить существующий элемент. SequencedMap.firstEntry — снимок, не изменяемая запись.

## Exam English
- reifiable — тип с доступным runtime-представлением; erased — стёртый.
- backed view — представление, связанное с исходной коллекцией.
- fixed-size — фиксированный размер, не обязательно неизменяемость.
- encounter order — порядок обхода; natural order — естественный порядок.
- insertion point — позиция вставки; most specific — наиболее специфичный.
- consumer/producer — потребитель/производитель; upper/lower bound — верхняя/нижняя граница.

## Study plan
Attempt [questions](questions.en.md) in blocks of 20–25, then [answers EN/RU](answers.en-ru.md). For every missed item trace static type, runtime object, mutation/exception contract and alternative expression. Use new problems for unseen mock scoring.

## References
[JLS 25 §4](https://docs.oracle.com/javase/specs/jls/se25/html/jls-4.html), [§5](https://docs.oracle.com/javase/specs/jls/se25/html/jls-5.html), [§10](https://docs.oracle.com/javase/specs/jls/se25/html/jls-10.html), [§18](https://docs.oracle.com/javase/specs/jls/se25/html/jls-18.html), [java.util](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/package-summary.html), [SequencedCollection](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/SequencedCollection.html), [JEP 431](https://openjdk.org/jeps/431).
Status: AUTHORED; CI and independent review pending.

Expanded bank: 90 single-answer + 10 multiple-answer. 107 executable cases. Runtime probes of implementation behavior do not establish portable contracts. Successor CI required.
