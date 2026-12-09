# J10 — Object serialization labs / Сериализация объектов

Supplementary cases, not additional bank questions. Only locally produced trusted byte arrays are deserialized. / Дополнительные сценарии, не новые вопросы банка. Десериализуются только собственные доверенные массивы байтов.

[Java Object Serialization Specification](https://docs.oracle.com/en/java/javase/25/docs/specs/serialization/index.html)

<a id="028"></a>

## Related question J10-028

### SER

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;int n=7;transient int t=9;}
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(new D());}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){D d=(D)i.readObject();System.out.print(d.n+":"+d.t);}
}
}
```

Expected / Ожидание: "7:0".

EN: Default serialization preserves ordinary instance fields; transient fields are omitted and restored to default values.

RU: Обычное поле экземпляра сохраняется, transient не записывается и после чтения получает значение по умолчанию.

### UID

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=42L;}
public static void main(String[] args) throws Exception {
System.out.print(ObjectStreamClass.lookup(D.class).getSerialVersionUID());
}
}
```

Expected / Ожидание: "42".

EN: An explicit serialVersionUID identifies the class serialization version; it is not a serialized instance field.

RU: Явный serialVersionUID задаёт версию сериализуемого класса, а не поле состояния экземпляра.

### STATIC

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;int n=7;static int s=8;}
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(new D());}D.s=99;try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){D d=(D)i.readObject();System.out.print(d.n+":"+D.s);}
}
}
```

Expected / Ожидание: "7:99".

EN: Static state belongs to the class and is not restored by ordinary object deserialization.

RU: Статическое состояние принадлежит классу и не восстанавливается при обычной десериализации.

<a id="029"></a>

## Related question J10-029

### PARENT

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {
static class P {int p=5;} static class D extends P implements Serializable {private static final long serialVersionUID=1L;int n=7;}
public static void main(String[] args) throws Exception {
D d=new D();d.p=19;var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(d);}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){D r=(D)i.readObject();System.out.print(r.p+":"+r.n);}
}
}
```

Expected / Ожидание: "5:7".

EN: The nonserializable superclass constructor initializes p; the serializable subclass field n is restored from the stream.

RU: Конструктор несериализуемого предка инициализирует p, поле сериализуемого потомка n восстанавливается из потока.

### GRAPH

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;Object x=new Object();}
public static void main(String[] args) throws Exception {
try(var o=new ObjectOutputStream(new ByteArrayOutputStream())){o.writeObject(new D());}
}
}
```

Expected / Ожидание: NotSerializableException.

EN: A serializable root does not make its nontransient referenced objects serializable.

RU: Serializable у корня не делает сериализуемыми объекты, на которые ссылаются его обычные поля.

### TRANSIENT

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {
static class D implements Serializable {private static final long serialVersionUID=1L;transient Object x=new Object();}
public static void main(String[] args) throws Exception {
var b=new ByteArrayOutputStream();try(var o=new ObjectOutputStream(b)){o.writeObject(new D());}try(var i=new ObjectInputStream(new ByteArrayInputStream(b.toByteArray()))){System.out.print(((D)i.readObject()).x==null);}
}
}
```

Expected / Ожидание: "true".

EN: Marking the nonserializable reference transient excludes it from default serialization.

RU: transient исключает несериализуемую ссылку из стандартной сериализации.

<a id="030"></a>

## Related question J10-030

### CHECKED

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {

public static void main(String[] args)  {
new ObjectInputStream(new ByteArrayInputStream(new byte[0])).readObject();
}
}
```

Expected / Ожидание: compile failure.

EN: Without handling or declaring checked IOException and ClassNotFoundException this code cannot compile.

RU: Без обработки или объявления checked IOException и ClassNotFoundException код не компилируется.

### HEADER

Predict compilation and execution / Предскажи компиляцию и выполнение.

```java
import java.io.*;
class Test {

public static void main(String[] args) throws Exception {
new ObjectInputStream(new ByteArrayInputStream(new byte[0]));
}
}
```

Expected / Ожидание: EOFException.

EN: ObjectInputStream reads a serialization header during construction; an empty stream cannot supply it.

RU: ObjectInputStream читает заголовок уже в конструкторе; пустой поток не содержит его.
