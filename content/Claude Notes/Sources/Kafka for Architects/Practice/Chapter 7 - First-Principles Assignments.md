---
title: "Chapter 7 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 7 — First-Principles Assignments

Source chapter: [[Chapter 7 - Kafka interaction patterns]]
Answers: [[Chapter 7 - First-Principles Assignments - Answers]]

1. **Restate the claim.** The chapter claims Kafka transactions guarantee "exactly-once semantics" for a read-process-write pipeline. Restate this claim in one sentence with no jargon from the book (no "exactly-once," no "read-process-write" as unexplained terms), and be precise about what scope it covers and does not cover.

2. **Name the hidden assumption.** The transactional outbox pattern's safety — "duplicates can be handled downstream" — depends on one specific assumption about the consumers of the published events. Name that assumption explicitly, and describe a realistic downstream consumer for which the assumption would be false.

3. **Ground truths.** What is the more basic, irreducible fact about distributed systems that makes *any* two independent systems (e.g., a database and Kafka) unable to be updated atomically together without a shared coordination protocol like 2PC? Build your answer from first principles of what "atomic" actually requires, not from Kafka's specific feature set.

4. **Rebuild the argument.** Rebuild, from scratch and without the book's own wording, the argument for why producer idempotence (correctness for one producer writing to one partition) is necessary but not sufficient for the OrderService exactly-once example (correctness across four separate writes: three topics plus `__consumer_offsets`). What exactly does idempotence contribute, and what gap remains that only a transaction can close?

5. **Find the boundary.** The chapter frames CQRS as valuable "when the model for querying is much more complex than the model for updating data, or when reads are far more frequent than writes." Identify a realistic situation where a team would adopt CQRS based on this reasoning, and the pattern would nonetheless backfire or be premature. What's the dimension the stated criteria leave out?
