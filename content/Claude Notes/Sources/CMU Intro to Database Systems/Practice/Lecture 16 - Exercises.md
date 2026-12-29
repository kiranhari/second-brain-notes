# Lecture 16 — Exercises

Related note: [[Lecture 16 - Query Optimization Part 2]] · Answers: [[Lecture 16 - Exercises - Answers]]

1. A query joins four base tables with no Cartesian products. Walk through System R's bottom-up dynamic programming level by level: what gets computed and kept at level 1, level 2, level 3, and level 4? Be specific about what gets discarded at each level and why that's safe to do.

2. Explain why a top-down (Cascades-style) optimizer needs a memo table even though it's a depth-first search, while a bottom-up (System R-style) optimizer's level-by-level structure already gives it this "no recomputation" property for free.

3. A table `orders` has a histogram bucket covering `order_total` values 100–149 with a total count of 40 spread across 10 distinct values. Using the lecture's equality-selectivity formula for bucketed histograms, estimate how many rows have `order_total = 120`. State the assumption this estimate silently relies on, and describe one realistic way real data inside that bucket could violate it.

4. Using the join-cardinality formula from the lecture (`N_R × N_S / max(V(A,R), V(A,S))`), estimate the join size of `customers` (N=50,000, V(customer_id)=50,000) joined with `orders` (N=200,000, V(customer_id)=12,000) on `customer_id`. Then explain, in terms of the containment principle, what real-world scenario would make this estimate wrong.

5. A query has two predicates: `country = 'US'` (selectivity 0.3) and `city = 'Chicago'` (selectivity 0.01). Compute the naive independence-assumption estimate for `country = 'US' AND city = 'Chicago'`. Then explain, using the Honda/Accord reasoning from the lecture, why this combined estimate is likely wrong in which direction, and what a DBA could do about it in Postgres.

6. Explain, using the lecture's "house of cards" framing, why a three-table join's cardinality-estimation error is survivable but a 1,500-table dashboard query's isn't — what specifically changes as join count grows, not just in degree but in kind (per §15/§17)?
