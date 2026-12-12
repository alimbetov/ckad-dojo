# Diagnostic answer key
1. 3; integer division.
2. false then true; identity versus String content equality.
3. Compilation fails: wildcard capture does not permit adding an Integer to an unknown subtype of Number (also List.of is immutable, but compilation fails first).
4. 6; sum of 2 and 4.
5. a; Optional is present.
6. Prints cleanup, then propagates IllegalStateException if uncaught; finally does not consume it.
7. No; record components define the instance state, additional instance fields are forbidden.
8. Yes, if otherwise legal; direct permitted subclasses must be final, sealed or non-sealed (records implicitly final).
9. Yes; join it if completion is required.
10. 1; switch expression yields a value.

Lab Diagnostic.java expected output:
```
3
false
true
6
a
1
```
