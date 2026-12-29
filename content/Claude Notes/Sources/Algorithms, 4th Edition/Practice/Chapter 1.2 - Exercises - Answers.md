---
title: "Chapter 1.2 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 1.2 — Exercises — Answers
Questions: [[Chapter 1.2 - Exercises]]

1. **String immutability trace.** Prints `"Hello World"` unchanged. `String` is immutable — `toUpperCase()` and `substring()` each *return a new* `String` object with the transformed value; they never modify the string that invoked them. Since neither return value is captured (`s = s.toUpperCase()` was not written), both calls have no visible effect, and `s` still refers to the original object.

2. **Reference swap efficiency.** It swaps which array `a` and `b` refer to. It is maximally efficient regardless of array size, because `a`, `b`, and `t` are *references* — the statement copies three small reference values, never touching (let alone copying) the millions of actual array elements.

3. **Aliasing with ADTs.** Prints `"2 ones"`. `Counter c2 = c1;` copies the reference, not the object — `c1` and `c2` both point at the single `Counter` object created by `new Counter("ones")`. Both `increment()` calls (one via `c1`, one via `c2`) mutate that same shared object's `count`, so by the time `c1` is printed, `count` has been incremented twice through the one object both names refer to.

4. **Design an immutable type.**
   ```java
   public class Rational {
       private final long numerator;
       private final long denominator;
       public Rational(int numerator, int denominator) { ... } // reduce via gcd in constructor
       public Rational plus(Rational b) { ... }
       public Rational minus(Rational b) { ... }
       public Rational times(Rational b) { ... }
       public Rational divides(Rational b) { ... }
       public boolean equals(Rational that) { ... }
       public String toString() { ... }
   }
   ```
   Both `numerator` and `denominator` should be `final` — a `Rational` value is defined entirely by these two numbers and is never meant to change after construction; every arithmetic operation (`plus`, `times`, etc.) returns a *new* `Rational` rather than mutating the receiver, which is exactly the immutable-ADT pattern the book uses for `Date`. Using `long` (as the book suggests) rather than `int` reduces (but doesn't eliminate) the chance of overflow during intermediate multiplication in operations like `times()`.

5. **Spot the immutability bug.** `coords` is `private final`, but that only guarantees the *reference* `coords` never gets reassigned — it says nothing about the contents of the array it points to. Two separate leaks exist: (1) the constructor stores the *exact* array reference passed in (`coords = a;`), so if the calling code still holds `a` after construction, mutating `a[0] = ...` afterward silently changes the `Vector`'s state, bypassing the API entirely; (2) `getCoords()` hands the caller a *direct reference* to the internal array, so any caller can mutate `coords` through the returned reference just as easily. The fix: defensively copy `a` in the constructor (`coords = a.clone();` or a manual copy loop) and return a defensive copy (or an unmodifiable view) from `getCoords()` rather than the live internal array.

6. **equals() contract.**
   ```java
   public boolean equals(Object x) {
       if (this == x) return true;
       if (x == null) return false;
       if (this.getClass() != x.getClass()) return false;
       Point that = (Point) x;
       if (this.x != that.x) return false;
       if (this.y != that.y) return false;
       return true;
   }
   ```
   This follows the book's `Date.equals()` pattern exactly: identity shortcut, explicit null rejection (satisfying the "not null" clause of the contract), class-match check via `getClass()` (so a `Point` is never accidentally considered equal to some unrelated type), then field-by-field comparison on the safely-cast argument.
