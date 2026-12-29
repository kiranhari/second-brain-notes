---
title: "Lecture 22 - Exercises"
tags: [book-notes, course-notes, practice]
---

# Lecture 22 — Amazon Redshift: Exercises

Open-ended, applied questions. See [[Lecture 22 - Amazon Redshift Data Warehouse System]] for the full note. Answers: [[Lecture 22 - Exercises - Answers]].

1. Redshift's global compilation cache safely reuses a compiled fragment across two completely unrelated customers because the cached artifact encodes physical structure ("scan this column of this type with this predicate"), not customer data. Design an analogous fleet-wide cache for a *different* multi-tenant system of your choosing (e.g., a CDN, a SaaS form-builder, a managed Kubernetes platform). What is the "shape" you'd cache, and what would make it *unsafe* to share across tenants if you got the abstraction boundary wrong?

2. AQUA was introduced in 2021 as a marketed hardware differentiator and was quietly retired around 2022, replaced by generic Nitro-based acceleration, without a public announcement. Walk through how you would detect, as an outside customer (not an AWS employee), that a cloud vendor had silently deprecated a feature you depended on. What signals would you monitor, and what would you do differently in your own architecture to reduce the blast radius if a similar feature you relied on disappeared?

3. The lecture argues that Redshift doing *both* pre-compiled vectorized primitives (for scan/filter leaves) and full holistic C++ compilation (for everything else) is unusual — most systems this semester picked one or the other. Explain, from first principles, why combining both approaches could be strictly better than either alone, and then explain a scenario where it could backfire (e.g., where the "scaffolding" cost of stitching precompiled primitives into fresh-compiled code outweighs the compilation-time savings).

4. Pavlo argues that enterprise customers shouldn't make build-vs-buy OLAP decisions based on a vendor's own relative-only benchmark chart (§12 of the note). Design a short (5-8 step) evaluation protocol an organization could actually follow instead, using only things a prospective customer (not the vendor) can control or verify.

5. The lecture frames Redshift's dual (shared-nothing-origin, later shared-disk) architecture as partly explaining why AQUA and the compilation service are built as *global, cluster-independent* services rather than per-customer-cluster components. Explain the causal link Pavlo draws between "originally shared-nothing" and "global accelerator/compiler services," and argue whether a system that started shared-disk from day one (like BigQuery) would have had the same incentive to build these as separate global services.

6. (Optional, harder) Using the innovator's-dilemma framing from §13, pick one of this course's other named vendors (Oracle, Teradata, Snowflake, Databricks, or AWS/Redshift itself) and argue concretely what a disruptive upstart competing against *that* company's current OLAP offering in 2026 would need to do differently, given that — per this lecture's own closing thesis — raw execution-engine internals are now commoditized.
