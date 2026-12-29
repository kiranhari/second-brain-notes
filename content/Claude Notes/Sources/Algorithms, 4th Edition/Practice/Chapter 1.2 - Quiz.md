---
title: "Chapter 1.2 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 1.2 — Quiz
Unit note: [[Chapter 1.2 - Data Abstraction]] · Answers: [[Chapter 1.2 - Quiz - Answers]]

## Medium

**M1.** What distinguishes a constructor from an ordinary instance method in its signature?
A. It must be declared `static`
B. It shares the class's name and has no return type
C. It must take exactly zero arguments
D. It must be declared `private`

**M2.** In the book's vocabulary, what are the three essential properties of an object?
A. Type, size, and scope
B. State, identity, and behavior
C. Visibility, mutability, and name
D. Constructor, destructor, and method

**M3.** What does `Counter c2 = c1;` actually do, given `c1` is a `Counter` reference?
A. Creates a brand-new `Counter` object with the same state as `c1`
B. Copies the reference, so `c1` and `c2` both refer to the same object
C. Throws a compile-time error, since `Counter` has no copy constructor
D. Calls `c1.clone()` implicitly

**M4.** Which statement about `private` and `final` instance variables is correct, per this book's convention?
A. All instance variables should be `public` for easy client access
B. Instance variables should be `private`, and additionally `final` if their value never changes after construction
C. `final` on an instance variable makes the entire object immutable, regardless of its type
D. `private` and `final` are mutually exclusive modifiers in Java

**M5.** What is a "defensive copy," and when is it needed?
A. A copy of a method's source code kept for backup purposes
B. A copy made of a mutable argument (or of internal state before returning it) to prevent a client from bypassing the API and mutating hidden state
C. A copy of an exception's stack trace for debugging
D. A copy of an interface's method signatures into a subclass

## Hard

**H1.** Why does the book avoid implementation inheritance (subclassing) in most of its own code?
A. Java does not support subclassing for ADTs
B. Subclassing causes the "fragile base class problem" — subclasses become fully dependent on superclass internals, so superclass changes can silently break them
C. Subclassing is slower at runtime than interface inheritance
D. Subclassing requires the `final` keyword on every superclass method

**H2.** A class has `private final double[] data;` set directly from a constructor argument array, with no copying. What is the risk?
A. None — `final` guarantees the array's contents can never change
B. A `NullPointerException` will always occur
C. The caller can still mutate the array's contents through its own original reference after construction, silently changing the object's state despite `final`
D. The JVM will refuse to compile the class

**H3.** Why does `equals()`'s contract require checking `getClass()` (or an equivalent) rather than just casting the argument directly?
A. To avoid a `ClassCastException` when the argument is actually a different, unrelated type — casting without checking could throw at runtime instead of returning `false`
B. `getClass()` is required by the Java language specification for all methods
C. It makes `equals()` run faster
D. It is purely a stylistic convention with no functional effect

**H4.** What is the key functional difference between interface inheritance (`implements`) and implementation inheritance (subclassing) as used in this book?
A. Interface inheritance provides a compiler-checked method contract with no shared implementation code; subclassing shares both a contract and actual inherited code/state
B. They are functionally identical in Java; only the syntax differs
C. Interface inheritance is only usable with static methods
D. Subclassing cannot be used with abstract data types at all

**H5.** In the `StaticSETofInts` ADT, why does the constructor make a defensive copy of the input array before sorting it?
A. To avoid mutating (and secretly reordering) the array the client still holds a reference to, which the client did not ask to have sorted
B. Because `Arrays.sort()` requires a separate array to operate correctly
C. To make the constructor run in constant time
D. Defensive copying is required by Java for all array parameters

## Very Hard

**V1.** A class designer wants a truly immutable `Schedule` type that wraps a `List<Date>` internally, where `Date` itself is immutable (all fields primitive and `final`). The designer defensively copies the list in the constructor (`this.dates = new ArrayList<>(input);`) but has a getter `public List<Date> getDates() { return dates; }`. Is `Schedule` truly immutable? Why or why not?
A. Yes — defensively copying in the constructor is sufficient on its own
B. No — `getDates()` still leaks a direct reference to the internal mutable `List`, so a caller can add/remove/clear it, even though each individual `Date` inside is immutable
C. Yes — since `Date` is immutable, any collection of `Date` objects is automatically immutable too
D. No — `ArrayList` cannot be used in immutable types under any circumstances

**V2.** Combine the aliasing and the pass-by-value ideas: a method `void reset(Counter c) { c = new Counter("reset"); }` is called as `reset(myCounter);`. What is true of `myCounter` afterward, and why, consistent with the identical reasoning used for array reassignment in Section 1.1?
A. `myCounter` now refers to the new "reset" `Counter`, since objects are passed by reference
B. `myCounter` is completely unaffected — only the local parameter `c` was reassigned to a new object; the reference passed by value to the method was a copy, so redirecting that copy doesn't touch the caller's variable
C. A compile-time error occurs, since parameters cannot be reassigned
D. `myCounter` becomes `null`

**V3.** Why does the book claim an ADT's API can never be a *complete, formally verifiable* specification of behavior for all possible inputs (citing the "specification problem")?
A. Because English language is inherently too imprecise for any technical use
B. Because determining whether two arbitrary programs compute the same thing is mathematically undecidable, so no formal specification language could be mechanically checked against an arbitrary implementation in general
C. Because Java does not support formal specification languages
D. Because APIs are only ever written after the implementation, making them inherently incomplete

**V4.** A data type `SmallDate` packs month/day/year into a single `int` as `value = year*512 + month*32 + day`, relying on day ≤ 31 and month ≤ 15 to avoid field overlap. A client calls `new SmallDate(13, 1, 2024)` (month 13 — invalid, but not checked in the version from the chapter). What best describes the resulting failure mode, and why is it dangerous?
A. The constructor throws an `IllegalArgumentException` immediately
B. The invalid month bleeds into the bits reserved for the year field during encoding, silently producing a wrong but valid-looking date with no visible error at the point of corruption — dangerous precisely because it fails silently rather than loudly
C. Nothing goes wrong, because month/day/year accessors simply clip out-of-range values automatically
D. The JVM detects the encoding collision and refuses to run
