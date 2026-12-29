## Lecture 18 — Exercises
See [[Lecture 18 - Databricks Photon and Spark SQL]] for the full note. Answers: [[Lecture 18 - Exercises - Answers]]

1. Photon is described as a "library" rather than a standalone system like Dremel or Snowflake. Explain precisely what architectural consequence this has for how a single query plan can simultaneously contain both plain-Spark-SQL (JVM) operators and Photon (C++) operators, and why that mix is possible at all without breaking correctness.

2. A colleague argues: "Databricks should have just rewritten Spark SQL's whole execution engine in C++ using JIT compilation like Hyper, instead of building Photon's precompiled-primitives approach — that would obviously be faster." Using the lecture's own stated reasoning, construct the strongest argument against this, grounded specifically in Databricks's organizational and operational context (not just raw performance).

3. Walk through, step by step, what Catalyst's physical-to-physical pass actually optimizes for when deciding where to inject Photon operators into a plan, and explain concretely why it runs bottom-up rather than top-down.

4. Compare BigQuery/Dremel's approach to an overflowing hash partition (dynamically adding new partitions, from [[Lecture 17 - Google BigQuery and Dremel]]) against Spark/Photon's approach (pre-allocating extra partitions, then consolidating underutilized ones). Are these actually different solutions to the same problem, or the same solution described two different ways? Justify your answer using the lecture's own "there's no free lunch" framing.

5. Explain why expression fusion (horizontal fusion within one operator) is something Databricks can do confidently using its own telemetry, but the original on-premises VectorWise/X100 system could not do with the same confidence. What specifically changes between an on-prem system and a cloud-service system that makes this possible?

6. Design a scenario (a specific query shape and data distribution) where Photon's "micro" batch-level adaptivity (switching between precompiled variants) would provide no benefit at all, even though the data genuinely varies batch to batch. What property would the data need to have for this to happen?
