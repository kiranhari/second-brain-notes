---
title: "Chapter 4 — First-Principles Assignments"
tags: [book-notes, kafka, first-principles]
---

# Chapter 4 — First-Principles Assignments

Source chapter: [[Chapter 4 - Creating consumer applications]]
Answers: [[Chapter 4 - First-Principles Assignments - Answers]]

1. **Restate the claim.** The chapter claims: "each partition is exclusively handled by a single consumer instance within a consumer group." Restate this claim in your own words, as precisely as possible, including what it does *not* say (e.g., about consumers in different groups).

2. **Name the hidden assumption.** The ODS team's decision to set `auto.offset.reset=earliest` only avoids data loss *if* one further assumption holds about how the consumer application is written. Name that assumption explicitly, and explain what breaks if it's false.

3. **Ground truths.** What are the two or three irreducible ground truths that force Kafka to need *both* a group coordinator (a broker) and a group leader (a consumer) in the classic rebalance protocol, rather than just one or the other? Build your answer from the actual constraints (where membership info lives, who needs to compute what, who can be trusted to compute it correctly).

4. **Rebuild the argument.** Rebuild, from scratch, the argument for why eager rebalancing must pause message processing for the *entire* group, not just the partitions being reassigned — without referencing the book's own wording. What invariant would be violated if it didn't pause everyone?

5. **Find the boundary.** The chapter frames consumer lag as `latest produced offset − latest committed offset`, calling it "approximate." Identify specifically where this approximation breaks down (what real-world situation makes it inaccurate), and state what a more accurate lag signal would require instead.
