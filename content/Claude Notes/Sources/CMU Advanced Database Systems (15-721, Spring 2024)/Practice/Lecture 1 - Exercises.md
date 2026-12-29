---
title: "Lecture 1 - Exercises"
tags: [practice, exercises, cmu-adb, lecture1]
---

# Lecture 1 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 1 - Exercises - Answers]].

1. **Explain how you would** decide, for a new analytical workload your team is standing up from scratch today, between a shared-nothing cluster you fully control and a shared-disk/object-store-backed design like the lecture describes. Name at least three concrete factors from the lecture (not generic "it depends") that would push the decision each way.

2. **Trace through** what happens, end to end, when a user submits `SELECT customer_id, SUM(amount) FROM orders WHERE region = 'EU' GROUP BY customer_id` against the six-component architecture this lecture describes (parser → binder/optimizer → scheduler → execution engine ↔ I/O service, catalog throughout). Name which component touches the catalog at each step and why.

3. **Design/trace through** what would happen to query correctness and performance if, in a shared-disk system using consistent hashing for data-to-node assignment (§15, §19 of the note), a node were added to the ring but the catalog's reassignment update failed partway through (some keys' ownership updated, others not). What specific symptom would you expect, and why does this tie back to the lecture's point about doing reassignment "in a transactional manner"?

4. **What would happen if** a team built their query planner to inspect raw Parquet files directly to gather statistics, rather than relying on the execution engine's scan path to update the catalog (as the lecture insists it must, §9)? Identify the concrete engineering cost this would introduce, using the lecture's own reasoning about why this duplication is avoided.

5. **Explain how you would** apply the lecture's persistent-data-vs-intermediate-data distinction (§11–12) to a concrete pipeline you've worked with or can imagine (e.g., a Spark ETL job, a dbt run, a Flink streaming job) — identify one output in that pipeline that is genuinely "persistent" and one that is genuinely "intermediate," and describe what would go wrong if you treated them identically (over-protecting the intermediate one, or under-protecting the persistent one).

6. **Design/trace through** a scenario where blanket predicate pushdown to an object store (e.g., always using something like S3 Select on every query touching a file) would actually *increase* total cost or latency for a realistic workload, based on the tradeoff the lecture raises in §13. Be specific about the access pattern that triggers the problem.
