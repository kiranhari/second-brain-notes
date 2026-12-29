## Lecture 18 — First-Principles Assignments
See [[Lecture 18 - Databricks Photon and Spark SQL]] for the lecture's own first-principles breakdown. Answers: [[Lecture 18 - First-Principles Assignments - Answers]]

For each assignment: (1) restate the claim in one sentence with no vendor jargon; (2) name one assumption the claim depends on, and argue what would happen if it were false; (3) identify the ground truths — the more basic facts that would have to hold for the claim to be true; (4) rebuild the argument in your own words, without the source's own terminology; (5) find one realistic situation where this would stop working or backfire.

1. **Claim**: "Photon's core engineering decision — precompiled vectorized primitives instead of JIT compilation — was correct specifically because of organizational and operational constraints, not raw performance."

2. **Claim**: "Catalyst's bottom-up physical-to-physical pass, by minimizing JVM-to-C++ transitions weighted by data volume, makes the choice of where to run Photon versus plain Spark SQL an explicit, cost-modeled optimization problem rather than an ad-hoc patchwork."

3. **Claim**: "Because Databricks operates Photon as a multi-tenant cloud service, it can use real customer query telemetry to decide which primitives to fuse together — a capability the original on-premises VectorWise/X100 system structurally could not have."

4. **Claim**: "Adaptive query execution (whether Dremel's recursive repartitioning or Photon's macro/micro adaptivity) is fundamentally a mitigation for missing statistics, not a substitute for actually having them."

5. **Claim**: "Don't throw away a system that's actively profitable for existing customers — improve it incrementally and fine-grained — is the correct business decision even when a from-scratch rewrite would be technically cleaner."
