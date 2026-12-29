---
tags: [book-notes, course-notes, cmu-db, practice]
---

# Lecture 24 - Exercises

See [[Lecture 24 - Distributed Databases Part 2]] for the full note. Answers: [[Lecture 24 - Exercises - Answers]]

1. **Trace a 2PC abort.** A coordinator sends `PREPARE` to three participants P1, P2, P3 for transaction T. P1 votes `OK`. P2 votes `ABORT` (an integrity violation). P3 has not yet voted. Walk through exactly what the coordinator does next, in what order, and explain why it does not wait for P3's vote.

2. **Degenerate case.** Explain, in your own words, the precise sense in which "two-phase commit is a degenerate case of Paxos." What single parameter, if changed, turns Paxos into 2PC?

3. **Design under constraints.** You're deploying a 5-node Raft-replicated cluster for a service where losing 1 node to routine maintenance is common, but losing 2 simultaneously has never happened in three years of operation. Would you choose a quorum size of 3 (majority of 5) or insist on all 5 responding? Justify using the blocking-vs-resilience trade-off from the lecture.

4. **CAP, worked by hand.** A primary and a replica, each with their own application server, are separated by a network partition. Write out, step by step, how a split-brain scenario forms — what does each side believe about its own role, and what has to happen for the two sides to reconcile once the partition heals?

5. **Pick the right join strategy.** You have table `Orders` (500M rows, partitioned by `order_id` hash) and table `Countries` (195 rows, not partitioned on any particular key). A query joins them on `country_code`. Which distributed join strategy from the lecture would you use, and why is it specifically *not* a shuffle join?

6. **Find the real bottleneck.** A teammate says, "our distributed join query is slow because hash joins are slow." Using the lecture's own correction (§12 of the main note), explain what's likely actually wrong and how you'd confirm it by looking at the query plan.
