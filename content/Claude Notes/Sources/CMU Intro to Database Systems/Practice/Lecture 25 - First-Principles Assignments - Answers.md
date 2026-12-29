---
tags: [book-notes, course-notes, cmu-db, practice, first-principles]
---

# Lecture 25 - First-Principles Assignments - Answers

See [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] for the full note. Assignments: [[Lecture 25 - First-Principles Assignments]]

## Assignment 1 — Convergence on pre-compiled primitives

1. **Plain restatement**: No matter which kind of team builds a fast analytical database, they all end up pre-building a library of small, tested, fast building-block operations instead of either interpreting queries slowly or generating brand-new machine code for every query on the fly.

2. **Ground truths**: Hardware side — modern superscalar CPUs punish unpredictable branches and reward wide, uniform SIMD-style operations, a fact about silicon, not database design (§2-§3). Staffing/organizational side — very few engineers are simultaneously expert in compilers, databases, and a specific low-level runtime (JVM internals, LLVM IR), so systems that depend on that rare combination of expertise are expensive to build and dangerous to maintain over time (§4-§5).

3. **What would make JIT remain the better choice**: An organization that has already built (or is willing to build) dedicated tooling to make generated code debuggable — exactly what HyPer/Umbra did with their custom reverse-engineering debugger — and that has a stable supply of compiler+database+runtime experts to maintain that tooling indefinitely. Absent that investment, JIT's raw-speed advantage doesn't survive contact with real production maintenance.

4. **Rebuilt without the jargon words**: Every fast analytical database ends up doing the same two things: building its speed-critical operations once, ahead of time, out of a small number of reusable, well-tested pieces; and assembling those pre-built pieces differently for each incoming request rather than writing brand-new code for every request from scratch. Systems that instead generate brand-new code per request get real speed, but at the cost of losing the ability to cleanly trace a failure back to its cause — and that cost compounds over the system's lifetime in a way raw speed doesn't offset.

5. **Where the assumption breaks down**: Semi-structured or self-describing data with no fixed schema (e.g., raw JSON fields, or Parquet files from an unknown, never-before-seen source) — the lecture's own example is Photon's JSON type-guessing fallback (§5): since the type of a value genuinely isn't known ahead of time, the system can't pre-compile a primitive for "the operation on this exact type," and must fall back to a slower, more general path, which is already a crack in the "finite primitives" assumption that the pre-compiled-primitives convergence argument otherwise depends on.

## Assignment 2 — Why SQL semantics problems are structural, not vendor bugs

1. **Plain restatement**: SQL's handling of missing/unknown values (NULL) is built on three-valued logic baked into the language's foundations, so different-looking-but-"equivalent" ways of writing the same query can give different answers once NULL is involved — and this isn't something any one vendor can patch away without changing SQL itself.

2. **The hidden assumption**: SQL programmers assume that `NOT IN (subquery)` and `NOT EXISTS (correlated subquery)` are interchangeable ways of expressing "this value is not in that set" — an assumption that holds only when the subquery's column can never contain NULL. The assumption fails silently (no syntax error, no warning) the moment that column can contain NULL, because `NOT IN` evaluates via a chain of `<>` comparisons (any of which can become `UNKNOWN` against NULL) while `NOT EXISTS` evaluates via row existence (which NULL simply can never satisfy, cleanly).

3. **Ground truth about three-valued logic**: In SQL, any comparison involving NULL evaluates to `UNKNOWN`, not `TRUE` or `FALSE`, and a `WHERE` clause only keeps rows where the condition evaluates to `TRUE` — `UNKNOWN` is treated the same as `FALSE` for filtering purposes, but propagates differently through `AND`/`OR`/`NOT` than an actual `FALSE` would, which is precisely the mechanism that makes `NOT IN` and `NOT EXISTS` diverge.

4. **Rebuilt without SQL syntax**: If you're checking whether something is excluded from a set, and that set might contain an item whose value you don't actually know, then "is this specific thing equal to the unknown item?" has no definite yes-or-no answer — it's genuinely unknowable, not false. A check built on "is it equal to every item in the set" (which requires a definite answer for *every* comparison to combine them) breaks down the instant one comparison is unknowable, while a check built on "does a matching item exist" doesn't have this problem, because an unknowable item simply can never count as a match in the first place.

5. **The boundary**: The `NOT IN` trap becomes structurally impossible, regardless of what else is in the data, specifically when the subquery's column is declared `NOT NULL` (or the subquery explicitly filters `WHERE col IS NOT NULL`) — guaranteeing no row in that specific column can ever be the unknowable NULL value removes the exact condition the trap depends on, independent of how NULLs are handled anywhere else in the schema.
