---
tags: [book-notes, course-notes, cmu-db, practice, first-principles]
---

# Lecture 25 - First-Principles Assignments

See [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] for the full note, including Claude's own first-principles breakdown of the lecture's central claim. Answers: [[Lecture 25 - First-Principles Assignments - Answers]]

These assignments ask you to do the same derivation Claude's "First-principles breakdown" section did in the note — but now it's your turn, before checking the model answers.

## Assignment 1 — Convergence on pre-compiled primitives
**Claim to examine**: "Every serious OLAP vendor, regardless of starting point, converges on pre-compiled/vectorized primitives over naive interpretation or pure JIT compilation."
1. Restate this claim in one sentence with no jargon.
2. Name one ground truth about modern CPU hardware this claim depends on, and one ground truth about software-engineering staffing/organizations it separately depends on.
3. What would have to be true of an organization for JIT compilation to remain the *better* choice despite this convergence pressure?
4. Rebuild the argument in your own words, without using the words "pre-compiled," "JIT," or "vectorized."
5. Find one realistic kind of workload or data type where the "finite set of primitives" assumption underlying this claim would break down.

## Assignment 2 — Why SQL semantics problems are structural, not vendor bugs
**Claim to examine**: "SQL's NULL-driven inconsistencies (NOT IN vs. NOT EXISTS, SELECT * ambiguity) are structural properties of the language's three-valued logic and underspecified standard, not fixable implementation bugs in any one database."
1. Restate the claim plainly.
2. What assumption about "equivalent queries" is doing the work here — i.e., what do SQL programmers typically assume `NOT IN` and `NOT EXISTS` guarantee, and where does that assumption quietly fail?
3. What ground truth about three-valued logic (true/false/unknown) does this claim depend on?
4. Rebuild the NOT IN/NULL trap from fundamentals, without referencing SQL syntax at all — state it as a general principle about reasoning over incomplete information.
5. Find the boundary: under what condition does the NOT IN trap become impossible to trigger, even with NULL present in the data (hint: think about what you'd have to guarantee about the subquery's column, not about the isolation level or storage engine)?
