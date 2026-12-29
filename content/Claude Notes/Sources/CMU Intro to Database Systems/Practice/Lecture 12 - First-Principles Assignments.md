# Lecture 12 — First-Principles Assignments

Related note: [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] (see "First-principles breakdown") · Answers: [[Lecture 12 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — Hash join as the default
**Claim**: "Hash join is almost always the right default join algorithm, because it converts an I/O cost that scales with the product of both tables' sizes into one that scales with their sum."

### Assignment 2 — Why block nested loop join isn't asymptotically better
**Claim**: "Block nested loop join only beats naive nested loop join by improving constants, not the underlying algorithmic complexity — yet this constant-factor improvement is what makes it usable in practice."

### Assignment 3 — Deterministic hashing as a correctness guarantee
**Claim**: "A Grace (partitioned) hash join is correct — it never misses a true match — purely because the same deterministic hash function is applied to both tables with the same modulus."

### Assignment 4 — Sortedness eliminates comparisons, not just orders data
**Claim**: "A sort-merge join is cheap specifically because sortedness lets the algorithm prove, without checking, that certain comparisons would never match — not merely because sorted data looks tidier."

### Assignment 5 — The I/O-dominant cost model's own boundary
**Claim**: "Every join algorithm's ranking in this lecture (hash > sort-merge > nested loop, roughly) is a direct consequence of assuming disk I/O dominates total cost — and that ranking is not guaranteed to hold if that assumption weakens."
