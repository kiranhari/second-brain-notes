---
title: "Chapter 1.2 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 1.2 — First-Principles Assignments
Unit note: [[Chapter 1.2 - Data Abstraction]] · Answers: [[Chapter 1.2 - First-Principles Assignments - Answers]]

**1. ADTs let implementations be swapped without touching client code.**
Restate this claim in one jargon-free sentence. Name one assumption it depends on. Identify the ground truth (a general engineering principle, not specific to Java) it's really an instance of. Rebuild the explanation in your own words from that ground truth. Find a realistic boundary case where the guarantee breaks down even though the API's method signatures never changed.

**2. `final` on a reference-type field does not make the referenced object immutable.**
Restate the claim plainly. Name the assumption a programmer might wrongly make that causes this to surprise them. Identify the ground truth about what a Java variable of reference type actually stores. Rebuild, from that ground truth, exactly why `final` doesn't propagate immutability into the referenced object. Find the boundary: what *would* need to be true for `final` alone to guarantee full immutability?

**3. The `equals()` contract's class-check step.**
Restate why `equals()` checks `getClass()` before casting its argument. Name an assumption about how `equals()` might get called that makes this check necessary. Identify the ground truth about Java's type system that explains why an unguarded cast can fail at runtime rather than compile time. Rebuild the reasoning for the exact order of the four checks (identity, null, class, fields). Find a boundary case — a situation where comparing by `getClass()` produces a result some programmers would argue is wrong.
