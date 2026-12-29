# Lecture 15 — Quiz

Related note: [[Lecture 15 - Database Query Optimizers Part 1]] · Answers: [[Lecture 15 - Quiz - Answers]]

## Medium

**M1.** In the query-processing pipeline, what does the binder produce right before the optimizer takes over?
A) A fully executable physical plan
B) A logical plan, with all names resolved to catalog object IDs
C) A raw abstract syntax tree with unresolved string identifiers
D) A finished cost estimate for the query

**M2.** Why don't rule-based (heuristic) transformations like predicate pushdown need a cost model?
A) They are relational-algebra-guaranteed equivalences that are always safe to apply
B) The optimizer always runs out of time before reaching the cost model
C) Cost models only apply to physical operators, never logical ones
D) Heuristics are applied only after the cost model has already run

**M3.** Which operator is selection (filter) commutative with, according to the lecture?
A) Nothing — selection is never commutative
B) Everything except outer joins
C) Only with projection
D) Only with inner joins, never with other filters

**M4.** What single transformation rule does Pavlo call the most important thing to remember from the whole course?
A) Always push projections to the top of the plan
B) Never do a cross join / Cartesian product unless explicitly asked for
C) Always use a hash join over a sort-merge join
D) Always sort before filtering

**M5.** What is a logical plan, as distinguished from a physical plan?
A) It specifies exactly which join algorithm to use
B) It states what the query wants (e.g., "join A and B") without saying how to do it
C) It is only produced after the cost model runs
D) It is identical to the AST produced by the parser

**M6.** Why is picking the optimal join order described as NP-hard?
A) Because SQL syntax makes it ambiguous
B) Because the number of possible join orderings grows combinatorially with the number of tables
C) Because joins can only be evaluated at runtime
D) Because relational algebra doesn't define join commutativity

## Hard

**H1.** In the lecture's six-step worked example (naive plan to optimized plan), which single change took the query from 2,000,000 I/Os down to 54,000 I/Os?
A) Switching from materialization to the vectorized execution model
B) Replacing the cross join with an inner join
C) Pushing the filter below the join
D) Choosing a sort-merge join over a nested-loop join

**H2.** What specifically makes Oracle's 1980s "semantic optimizer" a bad design, per the lecture?
A) It used too much memory for its cost model
B) It chose join order purely by the order tables appeared in the FROM clause, which is not a real optimization signal
C) It refused to support SQL at all
D) It only worked with hash joins

**H3.** Why does SQL Server count the number of transformation rules applied (rather than wall-clock time) as its stopping criterion for cost-based search?
A) Rule counting is faster to compute than a timer
B) It guarantees a deterministic, reproducible plan for the same query regardless of how loaded the machine is
C) Postgres requires this approach by the SQL standard
D) It avoids having to implement a cost model at all

**H4.** What does "SARGable" mean, and what's the catch the lecture demonstrates live?
A) It means a predicate can run only on a sequential scan; the catch is sequential scans are always slower
B) It means a predicate's shape matches what an available index can serve directly; the catch is that eligibility doesn't guarantee the cost model will actually choose to use that index
C) It means a predicate must reference exactly one column; the catch is composite indexes can never be SARGable
D) It means a query has no WHERE clause at all

**H5.** In System R's bottom-up dynamic-programming join algorithm, what survives from one "level" to the next?
A) Every possible plan generated at that level, unfiltered
B) Only the single cheapest plan found so far for each distinct relation/combination of relations
C) Only plans that use a hash join
D) Nothing — each level restarts the search from scratch

**H6.** Why did System R restrict its search to left-deep join trees only?
A) Bushy trees are relationally invalid
B) 1970s hardware had very limited memory/CPU, so restricting the search space to left-deep trees made the problem tractable, at the cost of sometimes missing the true optimal plan
C) Left-deep trees are required for hash joins to work at all
D) Right-deep trees always produce incorrect results

## Very Hard

**VH1.** Postgres fails to use an available B+Tree index for `ORDER BY value + 0 LIMIT 20` even though it successfully uses the same index for `ORDER BY value LIMIT 20`. Given the lecture's explanation, which classification is correct, and why does adding `ANALYZE` statistics not fix it?
A) This is a cost-model failure — fresh statistics about `value + 0`'s distribution would fix it
B) This is a rule-based/SARGability failure — Postgres does literal structural matching and never performs the symbolic simplification `value + 0 ≡ value` needed to even consider the index eligible, so no amount of statistics changes the outcome
C) This is expected and correct behavior, since `value + 0` is a genuinely different column
D) This only happens when the column allows NULLs

**VH2.** DuckDB chooses a sequential-scan-plus-hash-join plan over an available index for a `ORDER BY ... LIMIT 20` query, running faster than Postgres's index-based plan on the same logical query. What does this demonstrate about the relationship between SARGability and the final chosen plan?
A) DuckDB doesn't support SARGable predicates at all
B) An index being eligible (SARGable) is necessary but not sufficient — the cost model can still correctly choose not to use it if a different physical plan is cheaper for that engine's architecture
C) This proves indexes are never useful in columnar engines
D) This is a bug in DuckDB that will be fixed in a later version

**VH3.** A query hint locks in a specific join order based on today's data distribution. Combine the lecture's hint discussion (§6) with the cost-based-search framing (§7) to explain the specific long-term risk this creates, beyond "it might be suboptimal today."
A) There is no long-term risk; hints are always strictly better than leaving it to the optimizer
B) As the data's statistical distribution shifts over time, the hint doesn't adapt (unlike a cost-based optimizer re-planning with fresh statistics), so a plan that was correct when written can silently become wrong, with no automatic signal that it needs revisiting
C) Hints are automatically invalidated after 30 days by every major database system
D) The risk is purely syntactic — hints cause SQL parse errors when they go stale

**VH4.** The lecture argues that System R's original cost model couldn't natively account for physical properties like sort order, requiring a penalty-based patch. Explain, using the hash-join-vs-sort-merge-join contrast, exactly why this gap exists and what concrete query symptom it would produce if left unpatched.
A) Hash joins and sort-merge joins always produce identically ordered output, so there is no gap
B) A hash join scrambles output order while a sort-merge join preserves it; without tracking this, the DP algorithm could pick a cheaper-by-raw-I/O hash-join plan that then needs an unaccounted-for extra sort to satisfy an ORDER BY, making the "cheapest" plan actually not the cheapest once that hidden sort is added
C) The gap only affects queries with no ORDER BY clause
D) Sort-merge joins are always faster, so no patch was ever necessary in practice

**VH5.** A query planner is asked to optimize a 1,500-table dashboard-generated join. Explain why plain System R-style exhaustive dynamic programming is unusable here even with left-deep-tree pruning, and name the real, documented mechanism PostgreSQL actually switches to in this regime.
A) Postgres simply throws an error above 64 joined tables
B) Even left-deep-tree dynamic programming remains quadratic-or-worse in the number of relations, which is intractable at 1,500 tables; Postgres switches to the Genetic Query Optimizer (GEQO), encoding candidate join orders as chromosomes and evolving a population via the standard cost model as a fitness function, trading guaranteed optimality for tractable planning time
C) Postgres falls back to treating the query as a single giant cross join
D) Postgres requires the application to pre-sort the 1,500 tables manually before planning begins
