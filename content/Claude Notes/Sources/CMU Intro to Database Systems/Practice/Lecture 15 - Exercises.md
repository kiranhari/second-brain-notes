# Lecture 15 — Exercises

Related note: [[Lecture 15 - Database Query Optimizers Part 1]] · Answers: [[Lecture 15 - Exercises - Answers]]

1. Walk through the five-stage pipeline (parse → bind → logical plan → optimize → physical plan) for the query `SELECT name FROM employees WHERE dept_id = 3`. Name, concretely, what artifact exists after each stage, and which stage would throw an error if `employees` didn't actually exist.

2. Reproduce the lecture's own six-step worked example from memory: starting from a naive cross-join-based plan for joining `employee` and `department`, list each of the five transformations applied in order, and state (in your own words, not exact numbers) why each one can only help, never hurt, the I/O cost.

3. A query has the filter `WHERE a.x = 5 AND b.y = 10 AND a.x = b.z`. Explain how predicate splitting (§4) would decompose this filter, and describe one plausible reordering of the resulting independent filters that would make the query cheaper to evaluate, citing the lecture's own reasoning for why reordering is safe.

4. Explain, in your own words, why a heuristic/rule-based optimizer "falls apart" once a query joins more than two tables, but works fine for queries with zero or one join. Use the concept of "magic constants" explicitly in your answer.

5. The lecture shows Postgres correctly using an index for `ORDER BY value` but failing for `ORDER BY value + 0`. Propose two different concrete SQL rewrites a developer could make (without touching the optimizer's code) to get the index used again, and explain why each rewrite works from the SARGability concept in §9.

6. Explain the difference between bottom-up (forward chaining) and top-down (backward chaining) search, using the artist/appears/album join from the lecture as your running example for both directions. Name one real system that uses each.

7. System R's dynamic-programming algorithm restricts the search to left-deep join trees. Describe, using a 4-table join (A, B, C, D) as your example, one specific join tree shape that this restriction would exclude from consideration, and explain in your own words why 1970s hardware constraints made that exclusion worth the correctness trade-off.
