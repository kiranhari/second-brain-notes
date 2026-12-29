---
title: "Chapter 8 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 8 — First-Principles Assignments

Source chapter: [[Chapter 8 - Designing streaming applications]]
Answers: [[Chapter 8 - First-Principles Assignments - Answers]]

1. **Restate the claim.** The chapter claims that for stateful operations, "a state store is a key-value storage mechanism that maintains state for each unique key," backed by a changelog topic. Restate this in your own words, being precise about what the *local* store is for versus what the *changelog topic* is for, and what would go wrong if you had only one of the two.

2. **Name the hidden assumption.** The book's recommendation to use `selectKey` to rekey a stream before a join only produces a correct join if one further assumption holds about the *other* topic in the join. Name that assumption explicitly, and describe what silently goes wrong if it's false (note: Kafka Streams will not raise an error for this).

3. **Ground truths.** What are the two or three irreducible ground truths that force Kafka Streams to treat a "task" (partition assignment + state store + topology instance) as a single atomic, immutable unit for reassignment purposes, rather than, say, reassigning just the partition and letting the new owner start with an empty state store?

4. **Rebuild the argument.** Rebuild, from scratch and without the book's wording, the argument for why the Customer 360 ODS case study rejected a stream-table join between Transactions and Profiles in favor of aggregating Transactions into a table first. What specific guarantee does table-to-table join provide that stream-table join cannot, and why does that guarantee matter for this particular use case?

5. **Find the boundary.** The chapter frames grace periods as the fix for late-arriving data. Identify specifically where this fix breaks down — i.e., under what real-world condition does even a well-chosen grace period fail to prevent silent data loss — and state what would have to change about the system's design (not just the grace period's duration) to handle that condition.
