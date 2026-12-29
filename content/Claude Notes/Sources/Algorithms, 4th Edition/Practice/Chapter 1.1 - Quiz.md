---
title: "Chapter 1.1 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 1.1 — Quiz
Unit note: [[Chapter 1.1 - Basic Programming Model]] · Answers: [[Chapter 1.1 - Quiz - Answers]]

## Medium

**M1.** What is the value of `5 / 3` in Java, where both operands are `int` literals?
A. `1.6666666666666667`
B. `1`
C. `2`
D. A compile-time error

**M2.** Which of the following correctly creates and fully initializes a 5-element `int` array to the values 1 through 5 in a single statement?
A. `int[] a = new int[5];`
B. `int[] a = {1, 2, 3, 4, 5};`
C. `int a[] = new int(5);`
D. `int[] a; a.fill(1,2,3,4,5);`

**M3.** In Java, what does casting `(int) 3.7` evaluate to?
A. `4`
B. `3`
C. `3.0`
D. A compile-time error

**M4.** Which operator in Java is a bitwise AND (operates per bit position), as opposed to the boolean/logical AND?
A. `&&`
B. `&`
C. `||`
D. `^^`

**M5.** According to the book, what are the three required ingredients of a correct recursive method?
A. A loop, a return statement, and a static modifier
B. A base case, subproblems that shrink toward it, and non-overlapping subproblems
C. A try/catch block, a base case, and a static modifier
D. An array argument, a base case, and a return type of `void`

## Hard

**H1.** A method `void scale(int[] a)` sets `a[0] = 999;` inside its body, then is called as `scale(myArray);`. What happens to `myArray[0]` in the caller after the call returns?
A. It remains unchanged, since arguments are passed by value
B. It becomes `999`, because the array reference was passed by value but the underlying array object is shared
C. It becomes `999` only if `myArray` was declared `static`
D. A compile-time error, since arrays cannot be passed as arguments

**H2.** A method `void reassign(int[] a) { a = new int[10]; }` is called as `reassign(myArray);`. What happens to `myArray` in the caller after the call returns?
A. `myArray` now refers to the new, empty 10-element array
B. `myArray` is unchanged — it still refers to its original array
C. A compile-time error, since you cannot reassign an argument variable
D. `myArray` becomes `null`

**H3.** Which of these is the correct reason the book uses `mid = lo + (hi - lo) / 2` instead of `mid = (lo + hi) / 2` in binary search?
A. It runs faster on modern CPUs
B. It avoids a potential 32-bit integer overflow when `lo` and `hi` are both large
C. It is required by the Java language specification for `while` loops
D. It makes the recursive version easier to write than the iterative version

**H4.** In the "dangling else" scenario, which `if` does an `else` with no braces bind to?
A. The first (outermost) `if` in the statement
B. The nearest preceding `if` that doesn't already have an `else`
C. Whichever `if` is indented at the same level
D. It is ambiguous and Java reports a compile-time error

**H5.** Why does piping (`java A | java B`) remove the practical limit on how much data can be processed, compared to redirecting through an intermediate file?
A. Pipes compress the data automatically
B. The data is streamed and consumed incrementally, so it never needs to be fully materialized in memory or on disk at once
C. Pipes run on a separate, faster I/O bus than file redirection
D. `StdIn` and `StdOut` automatically parallelize across CPU cores when piped

## Very Hard

**V1.** Consider `public static int f(int n) { return f(n-2) + f(n-1); }` with no base case at all. What happens when `f(10)` is called?
A. It returns `0` immediately since there's no explicit base case
B. It recurses until a `StackOverflowError` occurs, since there's no terminating condition
C. The Java compiler rejects the method at compile time for missing a base case
D. It returns the 10th Fibonacci number by default

**V2.** A binary search is run on an array that was sorted in *descending* order instead of ascending. What is the most accurate description of the result?
A. It still works correctly, since binary search only cares that the array is sorted, in either direction
B. It silently returns incorrect results in general, because the `key < a[mid]` / `key > a[mid]` branching logic assumes ascending order specifically
C. It throws an `ArrayIndexOutOfBoundsException` every time
D. It works correctly only if the key happens to be the middle element

**V3.** Combining ideas from aliasing and recursion: a recursive method `void zeroOut(int[] a, int lo, int hi)` sets `a[lo] = 0` then recurses on `(lo+1, hi)` until `lo > hi`. After calling `zeroOut(myArray, 0, myArray.length - 1)`, which statement is true?
A. `myArray` itself is unaffected since arrays are passed by value
B. Every element of `myArray` becomes `0`, because each recursive call shares the same underlying array via its passed-by-value reference
C. Only `myArray[0]` becomes `0`; the rest are untouched because each recursive call gets its own copy
D. A `StackOverflowError` always occurs regardless of array size, since there's no explicit base-case return value

**V4.** Why does the book's whitelist example's "sort once, binary-search many times" strategy stop being worthwhile if the whitelist itself changes (gets new entries added) between almost every lookup?
A. It never stops being worthwhile — sorting cost is always negligible
B. Because each new entry would require re-sorting (or at least re-inserting in order) before the next binary search is valid, so the amortized cost per lookup approaches the cost of a fresh sort rather than `O(log N)`
C. Binary search cannot be used on arrays that have ever been modified
D. `Arrays.sort()` becomes slower after the first call due to JVM caching effects
