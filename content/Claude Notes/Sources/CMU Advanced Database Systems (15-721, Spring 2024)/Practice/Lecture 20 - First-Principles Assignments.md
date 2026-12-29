## Lecture 20 — First-Principles Assignments
See [[Lecture 20 - DuckDB Embedded Database System]] for the lecture's own first-principles breakdown. Answers: [[Lecture 20 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim in one sentence with no vendor jargon; (2) name one assumption the claim depends on, and argue what would happen if it were false; (3) identify the ground truths — the more basic facts that would have to hold for the claim to be true; (4) rebuild the argument in your own words, without the source's own terminology; (5) find one realistic situation where this would stop working or backfire.

1. **Claim**: "DuckDB proves that fast columnar OLAP execution and distributed, disaggregated-storage scale-out are two independent design axes, not one inseparable package."

2. **Claim**: "Switching from a pull-based (Volcano) execution model to a push-based one is what let DuckDB support asynchronous remote I/O and per-pipeline backpressure, not merely a performance optimization."

3. **Claim**: "Because DuckDB and its host Python/R process share one address space, data can move between them with zero serialization or copying cost."

4. **Claim**: "MotherDuck's decision to remain shared-nothing on the compute side, rather than becoming a distributed rewrite of DuckDB, preserves the embedded engine's core design identity at the cost of ruling out intra-query horizontal parallelism."

5. **Claim**: "DuckDB's unified vector format trades a small amount of representational uniformity for avoiding a combinatorial explosion in the number of compiled execution primitives."
