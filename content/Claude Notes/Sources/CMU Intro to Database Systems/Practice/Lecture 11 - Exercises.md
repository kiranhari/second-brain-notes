# Lecture 11 — Exercises

Related note: [[Lecture 11 - Sorting and Aggregation Algorithms]] · Answers: [[Lecture 11 - Exercises - Answers]]

1. A table has 500 pages and your query is allowed a buffer budget of B=10 pages. Walk through, pass by pass, how two-way external merge sort would sort this table: how many runs does pass zero produce, what size are they, and how many total passes (and total I/Os) are needed? Now redo the calculation for K-way merge with K=9 (using all B−1 available input buffers per merge pass) and compare the pass count.

2. Explain why, during a merge pass, the algorithm never needs to re-read a page it has already fully consumed from one of the two input runs. What specific property of the input runs guarantees this?

3. A query has `SELECT DISTINCT course_id FROM enroll ORDER BY course_id`. Explain, step by step, why the optimizer can satisfy both the `DISTINCT` and the `ORDER BY` with a single sort, rather than sorting once and then separately building a hash table for the distinct elimination.

4. Trace through external hashing aggregation on a small dataset: explain why a key can be guaranteed to appear in only one partition after phase 1, and why this guarantee is the reason phase 2 can process each partition in complete isolation with a small amount of memory.

5. Explain why the same lecture claims "hashing is generally better than sorting for aggregation on modern hardware" and yet immediately provides a case (piggybacking on an existing sort) where sorting-based aggregation is preferred. Is this a contradiction? Justify your answer using the lecture's own reasoning.

6. A junior engineer wants to speed up a sort-heavy workload by writing one generic `compare(a, b)` function that introspects each value's runtime type on every call. Using §6 of the lecture note (code specialization, suffix truncation, normalized keys), explain what's wrong with this approach at scale and name two concrete techniques real systems use instead.

7. The MotherDuck talk argues that most real analytical queries touch far less data than is actually stored. Explain, using the talk's own 2×2 (data size × compute size) framework, which quadrant benefits most from MotherDuck's "duckling" per-user instance model, and why.
