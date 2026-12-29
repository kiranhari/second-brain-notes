---
title: "Chapter 6 - Exercises"
chapter: 6
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/6]
---

See [[Chapter 6 - Aggregate Ad Click Events]] for the chapter note. Answers: [[Chapter 6 - Exercises - Answers]].

1. Sketch the end-to-end data flow for one ad click event, from the user's click to a value readable via `GET /ad/{ad_id}/aggregated_count`. Name every component the event passes through.
2. Explain why the design stores both raw click events and aggregated counts, rather than discarding raw events once they're counted.
3. A colleague proposes writing the aggregation service's output directly to Cassandra, skipping the second Kafka topic. What correctness guarantee does this break, and why?
4. Describe the difference between a tumbling window and a sliding window, and say which one naturally fits the "top 100 ads per minute" query and why.
5. Walk through the four iterations of the offset/duplication problem described in the chapter. For each iteration, give a concrete scenario (a crash at a specific point) that still produces a duplicate or a gap.
6. Why is Kappa architecture chosen over Lambda architecture in this design? What would have to be true about the requirements for Lambda to be the better choice instead?
7. Design the star schema used to support filtering aggregated results by `ip`, `user_id`, and `country`. What are the fact table's columns, and what are the dimension tables?
8. A single ad goes viral and its click volume spikes 100x. Trace through the design and identify every component that could become a bottleneck because of this, and the mitigation for each.
9. Explain how a crashed aggregation node recovers its in-memory counters without losing or double-counting data.
10. The chapter says click-count reconciliation has no external source of truth, unlike banking. Design the end-of-day reconciliation job: what does it read, what does it compute, and what does it compare against what?
