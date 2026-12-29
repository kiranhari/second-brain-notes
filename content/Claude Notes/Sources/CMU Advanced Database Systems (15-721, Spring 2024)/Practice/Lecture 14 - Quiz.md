---
title: "Lecture 14 — Quiz"
tags: [book-notes, course-notes, quiz]
---

# Lecture 14 — Quiz

Multiple choice, no answers here — see [[Lecture 14 - Quiz - Answers]]. Based on [[Lecture 14 - Query Optimizer Implementation 2]].

## Medium

**M1.** In Cascades terminology, what is a "multi-expression"?
A. A fully materialized physical operator tree ready for execution
B. A placeholder representing a yet-unresolved combination of logical or physical alternatives below it in the search
C. A SQL expression appearing in a WHERE clause specifically
D. The final, chosen best plan stored permanently in the catalog

**M2.** What is the main difference Cascades introduced over Volcano that the lecture emphasizes?
A. Cascades supports distributed execution while Volcano does not
B. Cascades uses incremental materialization of alternatives via groups/multi-expressions, instead of immediately materializing everything at each node
C. Cascades only works for OLTP workloads
D. Cascades eliminated the need for a cost model entirely

**M3.** What does the memo table primarily prevent during Cascades-style search?
A. SQL injection attacks
B. Redundant re-computation of already-solved sub-problems, and infinite transformation loops
C. Disk I/O during query execution
D. The need for any cost model at all

**M4.** Why does the lecture say Cascades' timeout is based on transformation count rather than wall-clock time?
A. Transformation counting is faster to implement in C++
B. Wall-clock time cannot be measured accurately on most hardware
C. A wall-clock timeout would make plan choice depend on incidental system load, breaking reproducibility for the same query and data
D. Transformation-count timeouts always produce a faster-running final plan

**M5.** What is an uncorrelated subquery?
A. A subquery that cannot be expressed using SQL joins
B. A subquery whose inner query does not reference anything from the outer query, so it can be executed once and reused
C. A subquery that always returns multiple rows
D. A subquery that must be rewritten using a UNION

**M6.** Per the lecture, which real system is described as more faithful to the original Cascades paper's DSL-driven rule style than SQL Server's raw C++ implementation?
A. Apache Calcite
B. MongoDB
C. CockroachDB
D. GPORCA (Orca)

**M7.** What does PostgreSQL's `geqo_threshold` control?
A. The maximum number of indexes a table may have
B. The minimum number of FROM-items (tables) a query must join before genetic query optimization engages
C. The number of CPU cores used for query execution
D. The timeout, in seconds, for the entire query optimizer

## Hard

**H1.** Why does the lecture argue that bottom-up join-order search sometimes enables earlier branch-and-bound pruning than top-down search?
A. Bottom-up search always considers fewer total join orders
B. Bottom-up search reaches physical (and therefore truly costable) sub-plans earlier, whereas purely logical sub-plans in a top-down search can only be bound by rough estimates
C. Top-down search cannot use a memo table at all
D. Bottom-up search never needs a cost model

**H2.** A query joins tables P, Q, R. The memo table already has an entry for `scan(P)` with cost 15 from an earlier part of the search. Later, while exploring a different join order that also needs `scan(P)`, what does Cascades do?
A. Re-derives the cost of scanning P from scratch, since memo entries are order-specific
B. Looks up the existing memo entry for `scan(P)` and reuses its cost without re-traversing
C. Always picks a different physical operator than before to ensure plan diversity
D. Discards the memo entry because the join order changed

**H3.** What specifically does the "duplicate-elimination scan" introduced during dependent-join unnesting (Section 11) guarantee?
A. That the final result set contains no NULL values
B. That exactly one inner result stream is produced per distinct correlated value, preventing duplicate join matches once the dependent join is flattened
C. That the query optimizer never times out
D. That the outer query's table is scanned using an index rather than a sequential scan

**H4.** Why does SQL Server's optimizer sometimes halt query planning to trigger an `ANALYZE`-equivalent statistics collection mid-plan (per the "pre-exploration" stage described in the lecture)?
A. Because the SQL standard requires it before every query
B. Because the optimizer discovers it lacks the statistics needed for accurate cost estimates — e.g., right after a bulk load — and needs fresh data before proceeding
C. Because ANALYZE must run before any SELECT statement by default
D. Because it is required to detect SQL injection

**H5.** The lecture's worked A-B-C join example assigns scan(A) cost 10, scan(B) cost 20, and the hash join of A and B cost 80 (10+20+50). Why does the search not need to recompute scan(A) and scan(B) when later evaluating the flipped join order B-join-A?
A. Because flipped join orders are skipped entirely as redundant
B. Because the scan costs for A and B are already in the memo table, independent of which join order is currently being evaluated — joining order affects the join multi-expression, not the base scans
C. Because scan costs are always zero after the first table is scanned
D. Because the cost model recalculates all costs from scratch at each new join order by design

**H6.** What is the central limitation the lecture identifies in SQL Server's ~22-rule, hand-written approach to correlated-subquery decorrelation (pre-dating the dependent-join technique)?
A. It only works for subqueries inside the SELECT list
B. It cannot handle any correlated subquery at all
C. Hand-enumerated rules cannot practically cover every combination of predicate type and clause position a correlated subquery might use, making the approach fundamentally incomplete
D. It requires rewriting the entire query in a different SQL dialect

## Very Hard

**VH1.** Suppose a branch-and-bound search has found a complete plan with cost 500. While exploring an entirely different join order, it reaches a partial plan with accumulated cost 480, still missing one more join. Under the principle of optimality, can the search safely prune this partial plan?
A. Yes, because 480 is close enough to 500 to assume it won't improve
B. No — it cannot be pruned yet, since 480 is still less than 500 and the remaining join could, in principle, bring the total to something below 500; pruning is only valid once accumulated cost meets or exceeds the current best complete-plan cost
C. Yes, because branch-and-bound always prunes any plan with more than one join remaining
D. No — branch-and-bound never prunes partial plans, only complete ones

**VH2.** A new, from-scratch OLAP system targets analytic queries that routinely join 20-40 tables, and the team is deciding between PostgreSQL-style GEQO (genetic search) and a greedy heuristic search above a size threshold. Based on the lecture's own stated position, which is more defensible, and why?
A. GEQO is categorically better because genetic algorithms always converge to the global optimum given enough generations
B. Greedy search is the more defensible default at this scale per the lecture's own stated instructor preference — genetic search's correctness-preserving engineering overhead is a real ongoing cost, and the instructor explicitly suggests greedy search is probably the better tradeoff for very large join counts
C. Neither approach works above 20 tables; only exhaustive dynamic programming is viable
D. GEQO is preferable because it requires no engineering effort to keep mutated plans semantically valid

**VH3.** Consider a query with a correlated subquery whose correlation predicate is `e2.salary > e1.salary` (a strict inequality) rather than `e2.dept = e1.dept` (an equality) from the worked exercise. Why would pushing the dependent join past this kind of predicate be meaningfully harder than the equality case covered in the lecture?
A. It isn't harder — all predicate types decorrelate identically once you apply duplicate-elimination
B. Inequality correlation predicates generally cannot be resolved via a simple duplicate-elimination-plus-GROUP-BY rewrite the way an equality can; the resulting join condition and any needed aggregation/grouping must be derived from the specific comparison semantics, which is exactly why the lecture notes 1983-2001-era hand-written rules struggled to generalize across predicate types, and why a fully general method (rather than per-predicate-type rules) was needed
C. Inequality predicates are illegal inside correlated subqueries in standard SQL
D. Inequality predicates always force the query to run as an uncorrelated subquery instead

**VH4.** The lecture states Cascades' branch-and-bound pruning relies on cost accumulating monotonically as a plan is extended. Which of the following would most directly break the validity of this pruning strategy if it were true of some hypothetical cost model?
A. The cost model assigns identical costs to sequential and index scans
B. The cost model allows a later operator in the plan to sometimes reduce the plan's accumulated cost below an earlier partial value (non-monotonic accumulation)
C. The cost model uses estimated rather than measured statistics
D. The cost model is expressed in abstract cost units rather than real milliseconds

**VH5.** A student argues that since Cascades' search is "entirely cost-based," the existence of rules that "always fire" (e.g., always generating sequential-scan and index-scan alternatives for a base table) contradicts that description, implying Cascades secretly has a separate, non-cost-based stage. Per the lecture's own clarification, why is this not actually a contradiction?
A. It is a contradiction — Cascades secretly does run a separate heuristic stage before cost-based search
B. An "always-fire" rule only controls which alternatives get *generated* into the search space; which of those generated alternatives is ultimately *chosen* still happens entirely through the same unified cost-based evaluation — generation and selection are separate concerns
C. Always-fire rules only apply to queries with fewer than 12 tables
D. Always-fire rules replace the cost model entirely for base-table scans

**VH6.** Per community research on PostgreSQL's GEQO documentation, which detail most directly explains why GEQO uses a "steady state" genetic algorithm rather than whole-generational replacement?
A. Steady-state replacement is required by the SQL standard
B. Steady-state (replacing only the least-fit individuals, not the whole generation at once) allows faster convergence toward improved plans, which matters for keeping query planning time reasonable
C. Steady-state replacement guarantees finding the global optimum
D. Steady-state replacement disables mutation entirely, which whole-generational replacement cannot do
