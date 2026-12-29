---
title: "Chapter 1.1 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 1.1 — First-Principles Assignments
Unit note: [[Chapter 1.1 - Basic Programming Model]] · Answers: [[Chapter 1.1 - First-Principles Assignments - Answers]]

These assignments ask you to derive and defend the chapter's core claims yourself, the same way the note's "First-principles breakdown" section did — not just restate what the book says.

**1. Binary search's efficiency claim.**
Restate in one jargon-free sentence why binary search is faster than brute-force linear search. Then name one assumption this claim depends on (something that has to be true about the data or the operations for the speed-up to hold). Argue concretely what happens to binary search's advantage if that assumption is false. Identify the ground truth (a basic mathematical or structural fact) that the whole argument ultimately rests on. Finally, find one realistic situation where binary search's advantage would stop applying or would backfire.

**2. Pass-by-value and array mutation.**
Restate, without using the words "reference" or "pointer," what actually gets copied when you call a method with an array argument. Name one assumption a Java programmer might wrongly make about this (a common misconception). Identify the ground truth about how Java represents arrays in memory that makes the real behavior inevitable. Rebuild the explanation of why `Arrays.sort(a)` works as a mutating call, from that ground truth, in your own words. Find a realistic boundary case where this behavior could surprise a programmer who assumed arrays behave like primitive values.

**3. The API-as-contract claim.**
Restate the book's claim that an API is "a contract between the client and the implementation." Name one assumption this claim depends on for it to actually deliver real-world value (hint: think about what the client is and isn't allowed to depend on). Identify the ground truth about software maintenance or team collaboration that makes this contract valuable rather than just a formality. Rebuild, in your own words, why swapping an implementation behind a stable API is safe. Find a boundary case where the "contract" breaks down in practice even though the API signature didn't change.

**4. Why sort-then-search beats brute force at scale, but not always.**
Restate the economic tradeoff between brute-force linear search and "sort once, binary-search repeatedly," without invoking Big-O notation. Name one assumption baked into this argument about how many times the reference data will be queried versus how often it changes. Identify the ground truth (a basic cost-accounting principle, not specific to algorithms) that the whole argument is really an instance of. Rebuild the argument in your own words using that general principle. Find the boundary condition — stated precisely — at which the tradeoff flips in the other direction.
