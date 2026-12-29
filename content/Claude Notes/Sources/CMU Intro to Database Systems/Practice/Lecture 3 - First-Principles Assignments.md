# Lecture 3 — First-Principles Assignments

Related note: [[Lecture 3 - Database Storage Files Pages Tuples]] (see "First-principles breakdown") · Answers: [[Lecture 3 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim with no jargon, (2) name one assumption it depends on and what breaks if it's false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words, (5) find one realistic boundary condition where it stops working.

### Assignment 1 — Slotted pages and indirection
**Claim**: "Slotted pages let a system compact a page without updating any index or external reference to the tuples it moves."

### Assignment 2 — Sequential vs. random I/O
**Claim**: "A storage engine should always prefer writing data sequentially over writing it randomly, even if it means doing extra work (like a double-write buffer)."

### Assignment 3 — Fixed-point decimals
**Claim**: "A database should never use native IEEE 754 floating point to store monetary values."

### Assignment 4 — Page size selection
**Claim**: "There is no single correct database page size — it must be chosen per workload."

### Assignment 5 — Overflow pages and external storage
**Claim**: "The more expensive a storage system's hardware is, the more aggressively it should push large values out of that storage and onto something cheaper."
