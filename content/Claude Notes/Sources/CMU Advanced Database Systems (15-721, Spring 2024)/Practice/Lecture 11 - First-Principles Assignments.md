---
title: "Lecture 11 - First-Principles Assignments"
tags: [first-principles, database-systems, udf, course-notes]
---

# Lecture 11 — First-Principles Assignments

For [[Lecture 11 - User-Defined Function Optimizations]]. No answers here — see [[Lecture 11 - First-Principles Assignments - Answers]].

1. **Derive the optimizer-opacity problem from scratch.** Without naming Froid, batching, or any specific system, start from these two primitives alone: (a) a cost-based query optimizer chooses between candidate execution plans by comparing *estimated* costs, and (b) a cost estimate for any operation requires some model of what that operation actually does (how much data it touches, how selective it is, whether it can be parallelized). Derive, from just these two facts, why an externally-written, uninspected function must always default to the optimizer's most conservative possible treatment of it — and explain why this conclusion holds regardless of how fast the function's own internals happen to run.

2. **Build the case for "inlining is a translation, not an optimization" from the ground up.** Without citing the lecture's dead-code-elimination example directly, reconstruct the argument yourself: identify what capability the query optimizer already possesses for ordinary SQL before any UDF is involved, and show how converting a UDF into relational-algebra form is sufficient, on its own, to make that *pre-existing* capability apply to the UDF's logic — without inventing or crediting any new optimization technique to the inlining process itself.

3. **Reconstruct why decorrelation sophistication, not the inlining transformation, is the real bottleneck.** Starting only from the definition of inlining (translate a UDF into a relational expression and embed it in the calling query) and the definition of decorrelation (an optimizer's ability to simplify nested, correlated subquery structure into efficient joins), derive why two engines that both correctly perform the *same* inlining transformation on the *same* UDF could nonetheless see wildly different real-world performance outcomes — and identify exactly which step in the pipeline (translation vs. subsequent optimization) is responsible for the divergence.

4. **Derive why batching sidesteps the decorrelation bottleneck, from the definition of a correlated subquery alone.** A correlated subquery's defining property is that each outer row determines a different, dependent nested computation. Starting from this definition, and from the lecture's description of a state table with one independent row per input tuple, derive why representing a UDF's computation as parallel UPDATE statements against a state table avoids introducing the kind of nested, correlated subquery structure that an optimizer would need to decorrelate in the first place — rather than merely being "easier to decorrelate."

5. **Derive the boundary condition under which inlining/batching provide zero benefit, from the mechanisms themselves, not from the lecture's stated example.** Both inlining and batching derive their benefit from (a) removing per-invocation overhead across many invocations and/or (b) exposing structure an optimizer can exploit across many rows. Using only these two stated benefit sources, derive the precise condition on a UDF's *invocation pattern* (not its internal logic) under which both techniques necessarily provide zero benefit — and explain why no refinement of either technique's internal mechanics could ever change this conclusion for a UDF meeting that condition.
