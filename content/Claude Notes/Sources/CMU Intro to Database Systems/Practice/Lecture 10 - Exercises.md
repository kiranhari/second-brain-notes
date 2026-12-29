---
title: "Lecture 10 - Exercises"
tags: [exercises, cmu-db, lecture10]
---

# Lecture 10 — Exercises

1. Explain, in your own words, the difference between a latch and a lock. For each, state what kind of correctness it protects, how long it's typically held, and who is responsible for detecting and resolving a deadlock involving it.

2. Walk through why a single-threaded execution engine (e.g., Redis) never needs any of the machinery covered in this lecture. What does it give up to get that simplicity?

3. Describe the test-and-set spinlock implementation covered in the lecture. Why is it fast when uncontended, and what two specific costs does it incur under contention or on a NUMA machine?

4. Explain what a futex is and why Pavlo argues that `std::mutex` (backed by a futex) is still worse for a DBMS's internal latches than a hand-rolled user-space spinlock, even though a futex also has a fast, spinlock-like path.

5. Define "safe node" precisely for both insert and delete. Then, for a B+Tree node with capacity 4 that currently holds 2 keys, state whether it is safe for an insert, safe for a delete, both, or neither, and justify each answer.

6. Walk through the lecture's B+Tree hazard scenario (deleting key 44, rebalancing, and a second thread's stale pointer into node H). Why is this a "best case" failure mode rather than the worst case, and what would the worst case look like instead?

7. A thread performing a range scan at the leaf level needs to follow a sibling pointer into a leaf currently held in write mode by another thread. List the three resolution options the lecture discusses, and explain specifically why two of them are rejected in favor of the third.

8. Explain why latch crabbing can never deadlock for simple point lookups/inserts/deletes (root-to-leaf only), but range scans across leaf siblings introduce a genuine deadlock risk. What specific structural feature of range scans creates this new risk?

9. Describe the Bayer-Schlonik optimistic latch-crabbing variant. Under what condition does it outperform the pessimistic (write-latch-all-the-way-down) protocol, and what has to happen when its optimism turns out to be wrong?

10. The lecture claims that the order in which ancestor latches are released during crabbing (e.g., releasing A before B, top-down) doesn't affect correctness but does affect performance. Explain why this is true — what, specifically, does releasing the higher-scope latch sooner actually unblock?
