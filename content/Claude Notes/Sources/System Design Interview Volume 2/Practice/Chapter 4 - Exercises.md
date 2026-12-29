---
title: "Chapter 4 — Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 4 — Exercises

Applied, open-ended questions. Answers: [[Chapter 4 - Exercises - Answers]]

1. Explain why a general-purpose relational database is a poor fit for storing message queue data at scale, using the chapter's own traffic-pattern reasoning.
2. A consumer group has 3 consumers and a topic has 8 partitions. Another consumer group has 10 consumers subscribed to the same topic. Explain what happens in each group and why the second group's extra consumers don't help.
3. Trace through what happens, step by step, when an existing consumer crashes mid-processing, from the coordinator's perspective to the final rebalanced state.
4. Design the ACK/commit configuration you would choose for (a) a financial transaction log, and (b) a high-volume clickstream analytics pipeline. Justify each choice using the delivery-semantics mechanics from the chapter.
5. Why does decreasing the number of partitions in a topic require waiting out the retention period, while increasing partitions can happen immediately with no data migration?
6. Explain why the chapter recommends filtering messages by metadata tags on the broker, rather than filtering by payload content, even though payload-based filtering would be more flexible.
