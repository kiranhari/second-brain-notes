---
title: "Chapter 11 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 11 — First-Principles Assignments

Source chapter: [[Chapter 11 - Operating Kafka]]
Answers: [[Chapter 11 - First-Principles Assignments - Answers]]

1. **Restate the claim.** The chapter claims that "none of these approaches [external sink copies, passive replication, filesystem snapshots] offers a true point-in-time snapshot with a clearly defined and foolproof restore path." Restate this in your own words, being precise about what specific failure scenario (not generic "data loss") each of the three approaches fails to protect against.

2. **Name the hidden assumption.** The partition reassignment tool's two listed capabilities — generating a distribution plan, and executing a plan — are described in 11.1.1 as covering "adding capacity." Name the assumption the book is implicitly making about who/what decides whether a given reassignment plan is actually *safe* to execute, and describe what could silently go wrong if that assumption is false.

3. **Ground truths.** What are the two or three irreducible ground truths that force a stretched cluster to require at least three data centers for RTO = 0 / RPO = 0, rather than just needing "more than one"? Trace the argument back to the KRaft quorum mechanism specifically, not just "more is safer."

4. **Rebuild the argument.** Rebuild, from scratch and without the book's wording, the argument for why `acks=all` improves durability but can reduce availability. Be explicit about the causal chain: what exactly has to happen (or fail to happen) between a producer's send call and a broker's acknowledgment for this trade-off to materialize as actual downtime.

5. **Find the boundary.** The chapter frames `broker.rack` as the mechanism that prevents all replicas of a partition from landing in the same data center. Identify specifically where this protection breaks down — i.e., under what real-world condition does setting `broker.rack` correctly still fail to prevent correlated data loss across "racks" — and state what would have to change about the deployment (not just the `broker.rack` values) to close that gap.
