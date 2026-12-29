---
title: "Lecture 6 — First-Principles Assignments"
tags: [book-notes, course-notes, first-principles]
---

# Lecture 6 — First-Principles Assignments
No answers here — see [[Lecture 6 - First-Principles Assignments - Answers]]. Back to the unit note: [[Lecture 6 - Vectorized Query Execution Using SIMD]].

For each assignment: (1) restate the claim in one jargon-free sentence, (2) name one assumption it depends on and argue what happens if that assumption is false, (3) identify the ground truths the claim actually rests on, (4) rebuild the argument in your own words without the source's terminology, (5) find one realistic boundary case where the claim would stop holding or would backfire.

1. **Claim: "Vectorizing a database's inner loops with SIMD is a reliable way to speed up query execution."**

2. **Claim: "Wider SIMD registers (AVX-512's 512 bits) are strictly better than narrower ones (AVX2's 256 bits) for database workloads."**

3. **Claim: "Vertical vectorization (lane-aligned, across-register operations) is the right default technique for databases, while horizontal vectorization (within-register reduction) is a niche case."**

4. **Claim: "Relaxed Operator Fusion's staging breakpoints are worth their added bookkeeping complexity."**

5. **Claim: "A compiler's auto-vectorization, given the right hints (restrict, pragmas), is a sufficient strategy for getting SIMD performance in a database engine, without ever needing hand-written intrinsics."**
