# Java 25 diagnostic — original questions

10 minutes; answer before reading answers.md. For each snippet predict compile status, output, or exception. Snippets are independent.

1. `var x = 7 / 2; System.out.println(x);`
2. `String a = "ab"; String b = new String("ab"); System.out.println(a == b); System.out.println(a.equals(b));`
3. `List<? extends Number> xs = List.of(1,2); xs.add(3);` (java.util.List imported)
4. `System.out.println(java.util.stream.Stream.of(1,2,3,4).filter(n -> n%2==0).mapToInt(n -> n).sum());`
5. `var x = java.util.Optional.of("a"); System.out.println(x.orElseThrow());`
6. `try { throw new IllegalStateException(); } finally { System.out.println("cleanup"); }`
7. Can a record declare an additional non-static instance field?
8. Can a permitted direct subclass of a sealed class be non-sealed?
9. Does Thread.startVirtualThread(Runnable) return an already-started Thread?
10. `int n = switch ("A") { case "A" -> 1; default -> 0; }; System.out.println(n);`

Score 1 per question; Q2 and Q6 require the complete result. No certification inference from this small diagnostic.
