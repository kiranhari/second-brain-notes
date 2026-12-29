# Lecture 13 — Exercises

Related note: [[Lecture 13 - Query Execution Part 1]] · Answers: [[Lecture 13 - Exercises - Answers]]

1. Explain, step by step, what happens (which operators get `next()` called on them, in what order) when a `Projection(HashJoin(Scan(R), Scan(S)))` plan runs under the pure iterator model. Be explicit about which part of this plan is a pipeline breaker and why.

2. A junior engineer argues: "the materialization model is strictly worse than the iterator model, so no real system should ever use it." Using the lecture's own examples (MonetDB, RavenDB), explain under what specific conditions the materialization model is actually a reasonable engineering choice, and what technique (operator fusion) makes it tolerable at all.

3. Explain why "vectorized" and "push-based" are two independent design axes rather than one package deal. Give a real-system example from the lecture of each axis being chosen independently of the other.

4. A table has indexes on `age` and `department` separately (no composite index). A query filters `WHERE age < 30 AND department = 'CS' AND country = 'US'`. Walk through exactly how a multi-index (bitmap) scan would answer this query, including which predicate is resolved without any index at all.

5. Describe the Halloween problem in your own words: what moves, what gets revisited, and why is it specifically an UPDATE (not a SELECT) that triggers it. Then explain, at a high level, how an engine avoids it.

6. The lecture's live demo shows Postgres going from ~4s to ~2.7s with JIT compilation enabled, while DuckDB runs the same query in under a second with no compilation at all. Explain why this result does **not** imply JIT compilation is a bad optimization — what is it actually optimizing, and why does it hit a ceiling that a different storage/processing-model choice doesn't?
