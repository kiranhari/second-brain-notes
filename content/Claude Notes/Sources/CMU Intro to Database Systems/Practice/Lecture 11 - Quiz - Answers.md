# Lecture 11 — Quiz — Answers

Related note: [[Lecture 11 - Sorting and Aggregation Algorithms]] · Questions: [[Lecture 11 - Quiz]]

## Medium

**M1. Answer: B** — Because each input run is already sorted, once a page's contents have been consumed nothing later in that run can be smaller, so it never needs to be revisited (§5). (A), (C), (D) misstate the mechanism.

**M2. Answer: B** — A "run" is a sorted (or to-be-sorted) chunk of key-value pairs produced by one pass of the algorithm (§3, §5). (A), (C), (D) describe unrelated concepts.

**M3. Answer: C** — Early materialization carries the full tuple along in the run (standard for row stores, since the whole tuple is already fetched); late materialization carries only a record ID/pointer (common for column stores, to avoid copying data that may be discarded) (§3). (A) reverses the definitions; (B), (D) are false.

**M4. Answer: B** — Top-N heap sort applies specifically when `ORDER BY` is paired with a `LIMIT`, bounding the needed output, letting a single O(n) scan with a small heap suffice (§4). (A), (C), (D) are not the stated condition.

**M5. Answer: B** — Reusing the same hash function for both the partitioning pass and the in-partition hash table would simply preserve whatever collision groupings the first function already created, rather than spreading keys further apart (§9). (A), (C), (D) are false/irrelevant.

**M6. Answer: B** — Scanning an index can substitute for a sort only if the table is clustered on that index, so leaf-order traversal reads tuples in physical sequential order rather than via scattered random I/O (§7). (A), (C), (D) are not the deciding factor.

## Hard

**H1. Answer: A** — Pass zero with B=5 produces ⌈64/5⌉ = 13 runs of size 5. Passes = 1 + ⌈log₂(13)⌉ = 1 + 4 = 5 (§5's formula, applied to two-way merge).

**H2. Answer: C** — With K=4, run size multiplies by 4 each pass instead of 2, so passes = 1 + ⌈log₄(13)⌉ = 1 + 2 = 3 — fewer passes than the two-way case's 5, because a larger merge fan-in shrinks the number of passes needed for the same N and B (§5).

**H3. Answer: B** — External sort's pass zero reads many unsorted pages and (over subsequent passes) merges toward one final sorted run — many-to-one. Hashing's phase 1 reads one input stream once and fans it out into many partition buckets — one-to-many, the opposite shape (§9). (A) reverses which algorithm does which; (C), (D) are false.

**H4. Answer: B** — Per the lecture's own stated reasoning, if a sort is already mandatory for another reason in the same plan, piggybacking aggregation onto it is nearly free and preferred over building a separate hash table from scratch (§5, §8, First-principles breakdown Claim 2). (A) contradicts the lecture's conditional framing; (C), (D) are not realistic optimizer behaviors.

## Very Hard

**V1. Answer: C** — Pass zero with B=3 produces ⌈1,000,000/3⌉ ≈ 333,334 runs; passes = 1 + ⌈log₂(333,334)⌉ = 1 + 19 = 20. Total I/O = 2N × passes = 2,000,000 × 20 = 40,000,000 ≈ 40 million (§5's cost formula).

**V2. Answer: B** — The lecture explicitly states that when a sort is already mandatory elsewhere in the plan (e.g., an `ORDER BY` on the same key), piggybacking aggregation onto that sort is cheaper than paying for a separate hash table — directly refuting an unconditional "always prefer hashing" rule (§8, §9, First-principles breakdown Claim 2). (A), (C), (D) are not the lecture's stated exception.

**V3. Answer: C** — The talk's reasoning is to push filtering/aggregation close to the (larger) cloud-resident data first, minimizing what crosses the network, and only bring the already-reduced result home to join with the small local dataset — running the final join locally avoids transferring the large unreduced cloud data across the network (§10, "dual execution"). (A), (B), (D) misstate the optimization's direction.
