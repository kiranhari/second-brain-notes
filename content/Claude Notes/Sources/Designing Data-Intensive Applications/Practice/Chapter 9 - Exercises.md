---
title: "Chapter 9 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 9
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 9 - Exercises

Work through these before checking [[Chapter 9 - Exercises - Answers]]. Chapter note: [[Chapter 9 - The Trouble with Distributed Systems]].

1. A junior engineer argues that since TCP "guarantees reliable delivery," a service that receives a TCP acknowledgment for its request can safely assume the remote application successfully processed it. Explain why this reasoning is wrong, using the chapter's own distinction between what TCP actually guarantees and what the application needs.

2. Explain why a short timeout and a long timeout are each individually risky, using the chapter's own vocabulary of false positives and false negatives.

3. A team wants to order events across two datacenters using each machine's time-of-day clock timestamp. Explain, using Figure 9-3's own scenario, why this can silently lose a write under last-write-wins conflict resolution, even when clock skew is under 3 milliseconds.

4. Explain the difference between a monotonic clock and a time-of-day clock, and explain why using the wrong one for measuring a lease's remaining time is dangerous.

5. A distributed lock service hands out leases but does not issue fencing tokens. Explain, using the chapter's own HBase-based example, exactly how a paused client can corrupt data even though the lock service itself behaved correctly.

6. Explain why Byzantine fault tolerance is considered out of scope for most of the systems this book discusses, but why "weak forms of lying" (like corrupted packets or malicious user input) still need defenses even in a trusted datacenter.
