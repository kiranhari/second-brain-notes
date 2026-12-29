---
title: "Chapter 3 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 3 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 3 - First-Principles Assignments - Answers]].

### Assignment 1 — Recursion's "free" bookkeeping
1. Restate, in one jargon-free sentence, the claim that the recursive `look_for_key` function tracks remaining boxes "for free" without an explicit pile variable.
2. Name one assumption this claim depends on.
3. Argue what would happen to that "free" bookkeeping if this assumption were false.
4. Identify the ground truths (more basic facts about function calls, memory, or the runtime) that must hold for the claim to be true at all.
5. Find one realistic situation where this "free" bookkeeping becomes a liability rather than a convenience.

### Assignment 2 — The base case as the thing that makes recursion correct
1. Restate the claim "every recursive function needs a base case" plainly, without using the words "base case" or "recursive case."
2. Name an assumption implicit in trusting that a written base case will actually be reached.
3. What ground truth about how recursive calls move toward (or away from) a target value explains why a base case can exist in code yet never actually execute?
4. Rebuild the argument for why a missing *or* unreachable base case produces the exact same practical failure, from those ground truths.
5. Find the boundary: describe a realistic function where it's genuinely hard to tell, just by reading the code, whether the base case is actually reachable for all valid inputs.

### Assignment 3 — Each stack frame's isolated local variables
1. Restate the claim "each call to `fact` has its own copy of `x`" in one sentence, without referring to `fact` or `x` specifically.
2. Name the assumption that makes this isolation possible at the level of the language runtime.
3. What ground truths about memory allocation explain why two active calls to the *same* function don't overwrite each other's local variables?
4. Rebuild, from those ground truths, an argument for why this isolation is exactly what makes recursion (as opposed to some shared-global-variable alternative) produce correct results.
5. Find a boundary case: a realistic scenario (hint: think about mutable default arguments, or global/shared state referenced inside a recursive function) where this per-call isolation guarantee would NOT actually protect you from bugs.

### Assignment 4 — "Clarity for the programmer, not speed for the program"
1. Restate the claim that recursion's benefit is clarity, not performance, in one plain sentence.
2. Name the assumption behind why a human reader would find a recursive version "clearer" than an iterative one for some problems.
3. What ground truth about how deeply nested, self-similar problems (trees, nested boxes) map onto recursive code structure explains why clarity and recursion often go together?
4. Rebuild, from first principles, an argument for *when* the iterative version would actually be just as clear, or clearer, despite the problem being recursively structured.
5. Find the boundary: under what circumstances should you choose recursion for clarity even while explicitly accepting a real, measurable performance cost — and when does that tradeoff stop being worth it?
