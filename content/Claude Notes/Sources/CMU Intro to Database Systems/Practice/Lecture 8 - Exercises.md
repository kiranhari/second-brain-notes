# Lecture 8 — Exercises

Related note: [[Lecture 8 - B+Trees]] · Answers: [[Lecture 8 - Exercises - Answers]]

1. Explain, step by step, what happens when you insert a key into a B+Tree leaf that has room, versus one that's full. Name every pointer/key that changes in the full case, and every level of the tree that could be affected in the worst case.

2. A table has a composite index on `(country, city, zip)`. For each of the following queries, say whether the index can serve it as a full lookup, a prefix lookup, a skip scan, or not at all — and justify each answer from the lecture's own §7 logic: (a) `WHERE country='US' AND city='Pittsburgh'`, (b) `WHERE zip='15213'`, (c) `WHERE country='US' AND zip='15213'`.

3. Trace through deleting a key that leaves a leaf below half-full, but where the only sibling available would also drop below half-full if it lent a key. What has to happen, and what happens if the resulting merge propagates all the way to the root?

4. Explain why a classic B-tree (not a B+Tree) can answer "does this key exist" faster in the best case, but why the lecture still prefers B+Trees for a disk-oriented DBMS. Use the random-vs-sequential I/O argument explicitly.

5. A junior engineer wants to store duplicate keys (e.g., a ZIP-code index where many rows share a ZIP) by chaining extra overflow pages directly beneath a full leaf, the way chained hashing handles bucket overflow. Explain why the lecture calls this approach a mistake, and what the alternative is.

6. Design (in prose) how you'd decide the node size for a new B+Tree index, given that the underlying storage is (a) NVMe SSD with near-memory-speed random access, versus (b) spinning magnetic disk. Which direction does node size move in each case, and why?
