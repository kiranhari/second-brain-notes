# Lecture 16 — Quiz — Answers

Related note: [[Lecture 16 - Query Optimization Part 2]] · Questions: [[Lecture 16 - Quiz]]

## Medium

**M1. Answer: B** — The lecture closes the loop on the search algorithm (bottom-up vs. top-down) and the cost model (statistics → cardinality estimation), the two optimizer components Lecture 15 left unfinished (§1). (A), (C), (D) are earlier/unrelated pipeline stages.

**M2. Answer: A** — A cost model's number only needs to be internally consistent for ranking plans within the same system; Postgres's units mean nothing to Oracle's (§1). (B), (C), (D) are false.

**M3. Answer: B** — System R, DB2, Postgres, MySQL, and DuckDB all use bottom-up/forward-chaining search (§2). (A) lists the top-down systems instead; (C), (D) are false.

**M4. Answer: B** — At each level, only the cheapest plan per distinct joined-relation set survives; everything costlier for that same set is discarded immediately (§3). (A), (C), (D) misdescribe the DP structure.

**M5. Answer: B** — At 13+ joined tables, Postgres abandons DP and falls back to a genetic algorithm (§3). (A), (C), (D) are false.

**M6. Answer: A** — Logical cost is the estimated output tuple count, independent of which physical algorithm (hash/sort-merge/nested-loop) implements the operator (§6). (B), (C), (D) describe physical cost instead.

**M7. Answer: A** — The uniformity assumption treats every value inside a histogram bucket as equally frequent (§9, §12). (B), (C), (D) are false.

## Hard

**H1. Answer: A** — Depth-first traversal naturally revisits the same sub-problem (e.g., "best access path for a given table") from multiple branches; the memo table caches the answer so it's never recomputed (§4). (B), (C), (D) misstate the purpose.

**H2. Answer: B** — Enforcer nodes require a candidate to already satisfy a needed physical property before being considered, letting the search skip evaluating candidates that can't satisfy it rather than generating-then-discarding them (§4). (A), (C), (D) are false.

**H3. Answer: A** — The formula is the Cartesian-product size (N_R × N_S) divided by the larger side's distinct-value count for the join attribute (§14). (B), (C), (D) misstate the formula.

**H4. Answer: A** — The containment principle assumes every join-key value on the referencing side matches the referenced side; without it the formula has no way to estimate how many keys fail to match (§14). (B), (C), (D) are false.

**H5. Answer: A** — Microbenchmarking at startup measures actual disk/network/CPU performance on that specific machine, so the cost model adapts automatically to new hardware, unlike Postgres's static config-file constants (§7). (B), (C), (D) are false.

**H6. Answer: A** — The core difficulty is estimating how many tuples from each side actually find a match on the other — trivial for 1:1 lookups, essentially intractable in general for M:N joins (§14). (B), (C), (D) are false.

## Very Hard

**VH1. Answer: A** — When one predicate nearly fully determines the other (model implies make), the true combined selectivity is close to the smaller individual selectivity, but multiplying two selectivities that both "already contain" most of the same information produces a far smaller number than reality — an order-of-magnitude error, not mere rounding noise (§13). (B), (C), (D) are false; staleness/histogram-shape issues are a separate failure mode from correlation.

**VH2. Answer: A** — Unbiased noise would scatter roughly symmetrically around the true value as join count grows, keeping the aggregate trend flat; a consistent downward drift specifically indicates the per-join assumptions (uniformity, independence, containment) all bias the same direction and compound rather than cancel (§15, §17). (B), (C), (D) are false.

**VH3. Answer: A** — Pavlo attributes SQL Server's advantage specifically to its use of sampling against real data rather than relying purely on histograms, which sidesteps the uniformity/independence assumptions histograms are forced into (§9, §17). (B), (C), (D) are false.

**VH4. Answer: A** — An underestimated input volume can lead the optimizer to pick a nested-loop join (good only when data fits comfortably in memory) when the true, larger volume would have been much better served by a hash join (§15). (B), (C), (D) are false.

**VH5. Answer: A** — DP computes and caches the optimal sub-plan per distinct relation set once, and many different full-plan candidates reuse that same cached sub-plan rather than each full-permutation enumeration recomputing the identical sub-join's cost redundantly — both approaches can reach the same optimal full plan, but exhaustive permutation enumeration wastes enormous redundant work getting there (§3). (B), (C), (D) are false.
