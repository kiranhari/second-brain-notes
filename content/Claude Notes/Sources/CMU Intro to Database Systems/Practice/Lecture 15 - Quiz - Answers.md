# Lecture 15 — Quiz — Answers

Related note: [[Lecture 15 - Database Query Optimizers Part 1]] · Questions: [[Lecture 15 - Quiz]]

## Medium

**M1. Answer: B** — Binding resolves all names to catalog object IDs and produces a logical plan stating what the query wants, before the optimizer runs (§1). (A) is the optimizer's output, not the binder's; (C) describes the parser's output, one stage earlier; (D) is the cost model's job, not the binder's.

**M2. Answer: A** — Transformation rules like predicate/projection pushdown are guaranteed correct and non-harmful by relational algebra alone, needing no empirical cost comparison (§4). (B), (C), (D) misdescribe why no cost model is needed.

**M3. Answer: B** — Selection commutes with everything except outer joins, where NULL semantics break the equivalence (§4). (A), (C), (D) misstate the scope.

**M4. Answer: B** — "Never use a cross join unless somebody asks you to do it" is stated as the single most important rule to remember from the whole course (§4-§5). (A), (C), (D) are real but secondary techniques.

**M5. Answer: B** — A logical plan states the what (join A and B) without committing to how; the physical plan adds the how (§1, §3). (A) describes a physical plan; (C), (D) are false.

**M6. Answer: B** — The number of possible join orderings grows combinatorially (binary join orderings for N tables), making exhaustive search intractable at scale (§3). (A), (C), (D) are not the actual reason.

## Hard

**H1. Answer: B** — Replacing the cross join with an inner join (matching tuples while scanning instead of materializing the full cross product) alone took the query from 2,000,000 to 54,000 I/Os (§2). (A), (C), (D) are later steps in the same example that produce smaller further reductions.

**H2. Answer: B** — Oracle's semantic optimizer used FROM-clause table order as a proxy for join order, which Pavlo calls "not real" — not an actual cost-aware decision (§6). (A), (C), (D) are not the described flaw.

**H3. Answer: B** — Counting applied rules rather than wall-clock time means plan generation doesn't vary with current CPU/system load, guaranteeing the same query always produces the same plan (§8). (A), (C), (D) are not the lecture's stated reason.

**H4. Answer: B** — SARGable means a predicate's shape matches what an index can serve directly, but the live demo shows eligibility alone doesn't force the cost model to actually pick that index (§9-§10). (A), (C), (D) misstate the term and the catch.

**H5. Answer: B** — At each level, only the single cheapest plan per distinct relation combination survives to the next level — this is the "divide and conquer" dynamic-programming structure (§11). (A), (C), (D) misdescribe the pruning.

**H6. Answer: B** — Left-deep-only restriction was a deliberate, hardware-forced search-space reduction from the 1970s, trading some truly-optimal plans for tractability (§11). (A), (C), (D) are false claims not supported by the lecture.

## Very Hard

**VH1. Answer: B** — This is a rule-based/SARGability failure: Postgres's planner does literal structural matching on the indexed expression and never performs the symbolic simplification needed to recognize `value + 0 ≡ value`, so no amount of fresh statistics (a cost-model-side fix) can address a rule-based-side gap (§10 and the first-principles breakdown). (A) misclassifies the failure type; (C), (D) are false.

**VH2. Answer: B** — SARGability only establishes that a predicate/index pairing is *eligible*; the cost model still makes the final call, and it can correctly prefer a different physical plan (sequential scan + hash join) if that's genuinely cheaper for that engine's execution model (§9-§10). (A), (C), (D) are unsupported or false.

**VH3. Answer: B** — A hint is static and doesn't re-evaluate as data distributions shift, unlike a cost-based optimizer which re-plans using current statistics; this means a hint that was correct when written can silently go stale with no automatic warning (§6-§7). (A), (C), (D) are false.

**VH4. Answer: B** — A hash join destroys input order while a sort-merge join preserves it; a DP cost comparison that ignores this could choose a hash-join plan that's cheaper by raw I/O alone but then needs an unaccounted extra sort to satisfy an `ORDER BY`, making the "cheapest" choice not actually cheapest once that hidden cost is included — exactly why the historical fix embeds a sort-order penalty directly into the cost function (§11). (A), (C), (D) are false.

**VH5. Answer: B** — Even left-deep-tree-restricted dynamic programming stays quadratic (as a student confirms live) and intractable at 1,500 tables; Postgres's real, documented fallback above its join threshold is the Genetic Query Optimizer (GEQO), which encodes join orders as chromosomes and evolves a population scored by the normal cost model, trading guaranteed optimality for tractable planning time — a real mechanism the lecture itself doesn't name but that directly explains its own "1,500-join dashboard query" anecdote (§3, §11, and "What the source doesn't tell you"). (A), (C), (D) are false.
