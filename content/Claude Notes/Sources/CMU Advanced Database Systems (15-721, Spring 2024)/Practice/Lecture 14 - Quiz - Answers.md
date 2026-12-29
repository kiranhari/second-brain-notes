---
title: "Lecture 14 — Quiz — Answers"
tags: [book-notes, course-notes, quiz, answers]
---

# Lecture 14 — Quiz — Answers

Answer key and explanations for [[Lecture 14 - Quiz]].

## Medium

**M1. B** — A multi-expression is a placeholder standing in for "something below me resolves this, I don't know the details yet" (Section 2). (A) describes a fully resolved physical plan, not a multi-expression. (C) confuses it with WHERE-clause expression handling, which the lecture says Cascades treats through the *same* mechanism, not a distinct concept. (D) describes the final chosen plan, which is the *output* of search, not the placeholder used *during* search.

**M2. B** — The lecture is explicit: Cascades' key innovation over Volcano is incremental materialization via groups/multi-expressions instead of immediately materializing every alternative (Section 2). (A) is not something the lecture claims distinguishes them. (C) is false — Cascades is used for OLAP-heavy systems like SQL Server broadly, not restricted to OLTP. (D) is false — both systems use cost models; Volcano's absence of priorities/WHERE-clause integration is the cited gap, not cost-model absence.

**M3. B** — The memo table's role is avoiding redundant re-computation and avoiding infinite loops from reversible transformations (Section 3). (A) and (C) are unrelated to the memo table's function. (D) is false — the memo table works *with* a cost model, it doesn't replace the need for one.

**M4. C** — The lecture's explicit reasoning: wall-clock timeouts make plan choice depend on how busy the system happens to be, breaking reproducibility; transformation-count timeouts guarantee the same plan for the same query/data regardless of load (Section 6). (A) and (B) are not the stated reasons. (D) is false — transformation-count timeouts guarantee plan *reproducibility*, not that the resulting plan runs faster.

**M5. B** — An uncorrelated subquery doesn't reference anything from the outer query, so it can logically run once and its result reused everywhere needed (Section 10). (A), (C), and (D) are all unrelated or false claims about subqueries generally.

**M6. C** — CockroachDB's rules are defined via a DSL transpiled into Go, which the lecture calls more faithful to Cascades' original rule-definition spirit than SQL Server's raw C++ if/else logic (Section 8). (A) Calcite has its own Java-API rule style, not described this way. (B) MongoDB has no real cost model per the lecture's own aside. (D) Orca also requires its own API implementation but isn't the system singled out for this specific DSL-faithfulness comparison.

**M7. B** — `geqo_threshold` (default 12) is the minimum FROM-item count at which PostgreSQL switches to genetic search instead of exhaustive search (Section 9, confirmed via PostgreSQL's own documentation in the community-research section). (A), (C), and (D) describe unrelated settings.

## Hard

**H1. B** — The lecture's stated reasoning: a purely logical sub-plan has no true cost (only a rough bound at best), so pruning decisions based on it are weaker; bottom-up search reaches physical, truly-costable sub-plans sooner, enabling earlier real pruning (Section 5). (A) is false — bottom-up doesn't inherently consider fewer orders, just reaches costable states sooner. (C) is false — top-down search still uses a memo table (that's the whole Cascades point). (D) is false — a cost model is needed regardless of search direction.

**H2. B** — This is exactly the memo table's purpose: once `scan(P)`'s cost is recorded, any later part of the search needing that same sub-group's cost is served from the memo rather than re-traversed (Sections 3-4). (A) is false — memo entries are keyed by the sub-group/multi-expression, not by which larger join order is currently being explored. (C) and (D) contradict the entire point of memoization.

**H3. B** — The duplicate-elimination scan ensures exactly one inner result stream per distinct correlated value, which is required so that flattening the dependent join into an ordinary join doesn't produce spurious duplicate matches (Section 11, step 3). (A), (C), and (D) are unrelated to what this specific mechanism guarantees.

**H4. B** — SQL Server's pre-exploration stage can detect missing statistics (e.g., right after a bulk load) and halt planning to trigger fresh statistics collection before resuming (Section 6). (A), (C), and (D) are fabricated/unrelated claims not stated in the lecture.

**H5. B** — Memo entries are keyed by sub-group (e.g., "scan A," "scan B"), which is independent of which larger join order is currently being evaluated — join order affects which *join* multi-expression is being costed, not the base-table scan costs feeding into it (Section 4). (A) is false — flipped join orders are explicitly evaluated, just reusing cached scan costs. (C) and (D) are fabricated.

**H6. C** — The lecture is explicit that the ~22-rule SQL Server approach, while workable, cannot practically enumerate every combination of predicate type (`=`, `<`, `>`, `EXISTS`, anti/semi-joins) and clause position, making it fundamentally incomplete — which is exactly the gap the general dependent-join technique closes (Section 10-11). (A), (B), and (D) overstate or mischaracterize the limitation; the rules *can* handle many correlated subqueries, just not generally/completely.

## Very Hard

**VH1. B** — Pruning under the principle of optimality is only valid once a partial plan's accumulated cost already meets or exceeds the best *complete* plan's cost — at 480, with cost only ever increasing as more joins are added, the remaining join could still land the total below 500 (e.g., adding a join costing only 15 would reach 495, better than 500), so pruning now would risk discarding a potentially better plan. This directly follows from cost accumulating monotonically but not yet having *exceeded* the bound (Section 4). (A), (C), and (D) all either prune too early or mischaracterize how branch-and-bound works.

**VH2. B** — This directly reflects the instructor's own explicit, stated position in Section 9: greedy search is probably the better tradeoff at very large join counts, and genetic search's correctness-preserving machinery (ensuring mutated plans stay semantically valid, e.g. respecting outer-join ordering constraints) is real, ongoing engineering cost that "nobody" (per the instructor) has found worth paying outside PostgreSQL's narrow, already-proven GEQO use case. (A) overstates genetic algorithms' convergence guarantees — they are heuristic, not guaranteed-optimal. (C) is false — exhaustive DP is exactly what becomes impractical at this scale, which is the whole reason this choice is being made. (D) is false — genetic search's correctness-preserving work is explicitly characterized as a *cost*, not something it lacks.

**VH3. B** — The lecture's own framing (Section 10-11) is that hand-written rules struggled precisely because different predicate *types* (equality vs. inequality vs. EXISTS, etc.) need different specific rewrites to decorrelate correctly — an equality naturally supports a duplicate-elimination-plus-GROUP-BY rewrite (one best match per correlated key value), while an inequality predicate's "for every outer row, which inner rows satisfy salary > outer_salary" semantics don't collapse to a simple one-to-one GROUP BY the same way; the general dependent-join *framework* still applies, but the specific push-down step for this predicate shape requires its own derivation — which is exactly why hand-enumerated per-predicate-type rules don't generalize, motivating Neumann's fully general method. (A) overstates uniformity across predicate types. (C) is factually wrong — inequality correlation predicates are legal SQL. (D) is a non sequitur; predicate type doesn't change whether a subquery is correlated.

**VH4. B** — Branch-and-bound pruning's validity depends entirely on cost only ever increasing as a plan is extended (monotonic accumulation) — if some later operator could *reduce* total cost below an earlier partial value, a partial plan currently "losing" against the best-known complete plan might still recover and become better, meaning pruning it early would be an unsound, incorrect optimization (Section 4, First-Principles Breakdown). (A), (C), and (D) describe real cost-model characteristics (uniform scan costs, estimated vs. measured stats, abstract cost units) that don't by themselves break monotonicity or pruning validity.

**VH5. B** — The lecture's own Q&A clarification: an "always-fire" rule controls what gets *generated* as candidate alternatives (e.g., always generate both sequential-scan and index-scan options for a table); the actual *selection* among whatever was generated still happens entirely through the unified cost-based search — generation and selection aren't the same step, so always-firing a generation rule doesn't create a separate non-cost-based selection stage (Section 5). (A) directly contradicts the lecture's clarification. (C) and (D) are fabricated and not supported by the lecture.

**VH6. B** — Per PostgreSQL's own documentation (community-research section), steady-state replacement (only replacing the least-fit individuals per step, not the whole generation) is specifically chosen because it allows faster convergence toward improved query plans — essential for keeping total query-planning time reasonable. (A) is fabricated — the SQL standard says nothing about optimizer internals. (C) overstates guarantees — genetic algorithms are heuristic, not optimality-guaranteeing. (D) conflates two independent GEQO design choices (steady-state replacement and disabled mutation) that the documentation describes separately, not as cause-and-effect.
