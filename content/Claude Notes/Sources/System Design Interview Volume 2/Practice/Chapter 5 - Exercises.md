---
title: "Chapter 5 — Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 5 — Exercises

Applied, open-ended questions. Answers: [[Chapter 5 - Exercises - Answers]]

1. Explain why the metrics system's write-heavy, read-spiky access pattern specifically disqualifies a general-purpose relational database, beyond just "there's a lot of data."
2. A team wants to add a label to every metric containing the full request UUID. Explain why this would be a problem for the time-series database described in this chapter, and what principle it violates.
3. Design a pull-based collection setup for an environment with heavy auto-scaling (servers added/removed every few minutes). Walk through what breaks with a naive static-endpoint-list approach and how service discovery plus consistent hashing fixes it.
4. Trace through why adding Kafka between the metrics collector and the time-series database improves reliability, and explain the one scenario where the chapter argues you might not need it at all.
5. Explain, using the three aggregation-location options (collection agent, ingestion pipeline, query side), what you would lose and gain by moving aggregation from "query side" to "ingestion pipeline" for a high-volume counter metric.
6. Why does the chapter recommend buying rather than building the alerting and visualization systems, and what would make that recommendation wrong for a specific company?
