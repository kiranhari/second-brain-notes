---
title: "Chapter 1.2 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 1.2 — Exercises
Unit note: [[Chapter 1.2 - Data Abstraction]] · Answers: [[Chapter 1.2 - Exercises - Answers]]

1. **String immutability trace.** What does the following print, and why?
   ```java
   String s = "Hello World";
   s.toUpperCase();
   s.substring(6, 11);
   StdOut.println(s);
   ```

2. **Reference swap efficiency.** `a[]` and `b[]` are each arrays of millions of integers. What does `int[] t = a; a = b; b = t;` do, and is it efficient? Explain in terms of what is actually being copied.

3. **Aliasing with ADTs.** Trace what gets printed:
   ```java
   Counter c1 = new Counter("ones");
   c1.increment();
   Counter c2 = c1;
   c2.increment();
   StdOut.println(c1);
   ```

4. **Design an immutable type.** Sketch (API + instance variables, no need for a full implementation) an immutable `Rational` ADT for fractions supporting `plus`, `minus`, `times`, `divides`, and `equals`. Explain which instance variables you'd make `final` and why.

5. **Spot the immutability bug.** The following class claims to be immutable. Identify the bug and explain how a client could break the intended invariant.
   ```java
   public class Vector {
       private final double[] coords;
       public Vector(double[] a) { coords = a; }
       public double[] getCoords() { return coords; }
   }
   ```

6. **equals() contract.** Write an `equals()` method for a `Point` class with two `int` fields `x` and `y`, following the book's step-by-step pattern (identity check, null check, class check, field comparison).
