---
title: "Chapter 3.1 — First-Principles Assignments"
tags: [book-notes, algorithms, first-principles]
---

# Chapter 3.1 — First-Principles Assignments
Unit note: [[Chapter 3.1 - Symbol Tables]] · Answers: [[Chapter 3.1 - First-Principles Assignments - Answers]]

1. **The search-vs-insert tradeoff.** Restate, without naming any specific data structure, why no array-based or simple-linked-list-based symbol table can have both fast search and fast insert at once. Name the assumption about memory layout this depends on. Identify the ground truth about contiguous vs. pointer-based storage this rests on. Rebuild the argument in your own words. Find a boundary case where this tradeoff doesn't matter.

2. **Why null is banned, not handled.** Restate the book's null-key policy as a general software-design principle, not specific to Java. Name the assumption about client code behavior this policy depends on to actually simplify things. Identify the ground truth about where runtime errors are cheapest to prevent. Rebuild why "ban it at the boundary" beats "handle it everywhere downstream." Find a case where banning null keys could be the wrong design choice.

3. **The "performance trap" of convenience methods.** Restate why adding a slow method "for completeness" to an otherwise fast data structure is dangerous. Name the assumption about how clients use an API that makes this dangerous (rather than harmless). Identify the ground truth about API design and discoverability this depends on. Rebuild the argument for why documenting Big-O per method matters as much as documenting behavior. Find a realistic boundary case where a "slow" convenience method is actually fine to include.
