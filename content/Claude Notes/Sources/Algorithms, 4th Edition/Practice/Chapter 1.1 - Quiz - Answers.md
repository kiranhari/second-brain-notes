---
title: "Chapter 1.1 — Quiz — Answers"
tags: [book-notes, algorithms, quiz, answers]
---

# Chapter 1.1 — Quiz — Answers
Questions: [[Chapter 1.1 - Quiz]]

## Medium

**M1. B — `1`.** Integer division truncates toward zero; `5/3 = 1` exactly, discarding the remainder. (A) is what `5.0/3.0` would give with `double` operands. (C) would require rounding, which `int` division never does. (D) is wrong — `int / int` is perfectly legal Java.

**M2. B.** `int[] a = {1, 2, 3, 4, 5};` is the book's "initializing declaration" short form — it declares, creates, and initializes in one statement. (A) creates an array of five zeros, not 1–5. (C) uses invalid array-creation syntax (`new int(5)` is not valid Java — arrays use square brackets). (D) is not valid Java syntax; arrays have no `.fill(...)` varargs method like this.

**M3. B — `3`.** Casting a `double` to `int` **truncates** the fractional part rather than rounding, so `3.7` becomes `3`, not `4`. (C) would be the reverse cast direction. (D) is wrong — this is a legal, common cast.

**M4. B — `&`.** `&` is the bitwise AND for integer types, operating per bit position; `&&` is the boolean/logical AND with short-circuit evaluation. (C) `||` is boolean OR, and (D) `^^` is not a Java operator at all (bitwise XOR is `^`).

**M5. B.** The book's three rules of thumb are explicitly: a base case, subproblems that converge toward it, and non-overlapping subproblems. (A), (C), and (D) each include at least one irrelevant or incorrect requirement not stated by the book (recursion requires none of `static`, `try/catch`, or a `void` return type).

## Hard

**H1. B.** Arrays are objects; Java passes the *value of the reference* to that object. `scale()`'s local parameter `a` points to the very same array object as the caller's `myArray`, so writing through `a[0]` mutates shared storage visible to both. (A) incorrectly assumes array contents are copied on call. (C)/(D) are both fabricated constraints — `static` is irrelevant here, and passing arrays as arguments is completely ordinary Java.

**H2. B.** Reassigning the *local parameter variable* `a` inside the method only changes what that local variable points to — it does not change what the caller's `myArray` variable points to, since the reference itself was passed by value (a copy of the reference, not a shared slot). This is the mirror case of H1: mutating *through* the reference is visible to the caller; reassigning the reference *itself* is not. (A) is the common misconception this question tests. (C)/(D) are both false — reassigning a parameter is completely legal, and it doesn't null out the caller's variable.

**H3. B.** This is the Joshua Bloch-documented bug: when `lo` and `hi` are both large, `lo + hi` can exceed `Integer.MAX_VALUE` and overflow into a negative number, breaking the binary search. `lo + (hi - lo) / 2` avoids ever summing two large values, since `hi - lo` is bounded by the array's size. (A), (C), (D) are all invented — there's no language requirement, performance, or recursion-related reason for the specific form; it's purely about correctness under overflow.

**H4. B.** Java's dangling-else rule binds an `else` to the nearest preceding `if` that doesn't already have its own `else`, regardless of indentation — this can surprise programmers whose indentation implies a different structure, which is exactly why the book recommends explicit braces. (A) and (C) describe plausible-looking but incorrect rules (indentation has no semantic meaning in Java). (D) is false — this is legal, unambiguous (to the compiler), just visually misleading to humans.

**H5. B.** Piping connects one program's standard output stream directly to another's standard input stream; data flows incrementally as it's produced and consumed, so at no point does the full dataset need to sit in memory or in an intermediate file — this is exactly why the book can describe processing "1000000000" values via piping even without the disk space to store them all. (A), (C), (D) are all fabricated mechanisms not described anywhere in the source.

## Very Hard

**V1. B.** With no base case, every call to `f` makes two more recursive calls that never terminate on their own — eventually each thread of recursion either runs out of call-stack space (producing `StackOverflowError`) or, in principle, would recurse forever without stack limits. There is no implicit base case in Java (A is false), the compiler does not detect or enforce missing base cases at compile time (C is false), and nothing about this code computes Fibonacci numbers correctly at all without a base case (D is false — it would also need `f(1)=1, f(0)=0` to even resemble Fibonacci, which this code lacks).

**V2. B.** The book's `rank()` logic specifically assumes ascending order: `if (key < a[mid]) hi = mid - 1;` assumes "smaller values are to the left." On a descending array, that assumption is backwards, so the search will discard the *correct* half on the very first mismatch and silently return the wrong answer (or `-1` even when the key is present) rather than crashing — a particularly dangerous failure mode because it fails silently rather than erroring loudly. (A) is the most tempting wrong answer, since it sounds reasonable, but the book's halving logic is direction-specific, not direction-agnostic. (C) and (D) both describe failure modes that don't match what actually happens (indices stay in bounds; only specific keys incidentally located at computed `mid` positions would appear to "work" by coincidence, not systematically).

**V3. B.** This combines H1's aliasing insight with the recursion rules from Section 1.1: each recursive call receives the same array reference (passed by value, but referencing the same underlying object, exactly as in H1), so writes through `a[lo] = 0` at every level of recursion all mutate the one shared array. The recursion terminates correctly because `lo` strictly increases toward the base case `lo > hi`, visiting every index from the original `lo` to `hi` exactly once. (A) repeats the common aliasing misconception; (C) incorrectly assumes each recursive call gets an independent copy of the array (it doesn't — only the reference value is copied, not the array contents); (D) is false since the recursion properly terminates via its base case, regardless of array size (bounded by stack depth for astronomically large arrays, but not "always," contradicting D's absolute claim).

**V4. B.** The entire economic argument for "sort once, binary-search many times" (worked out in Exercise 6 of this unit) rests on amortizing one `O(N log N)` sort cost over many `O(log N)` lookups. If the whitelist changes between nearly every lookup, you're effectively paying a fresh `O(N log N)` sort (or at least an `O(N)` insertion-shift to keep it sorted) for almost every single query, which erases the asymptotic advantage entirely — the per-lookup amortized cost converges back toward the cost of maintaining sorted order, not `O(log N)`. (A) ignores this amortization math entirely. (C) is false — binary search works fine on any sorted array regardless of modification history, as long as it's re-sorted (or kept sorted) before each search. (D) is a fabricated JVM behavior with no basis in the source or in reality.
