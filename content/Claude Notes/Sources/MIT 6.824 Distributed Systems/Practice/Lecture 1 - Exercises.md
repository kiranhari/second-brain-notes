---
title: "Lecture 1 - Exercises"
tags: [practice, exercises, mit-6824, lecture1]
---

# Lecture 1 — Exercises

Applied, open-ended questions. No answers here — see [[Lecture 1 - Exercises - Answers]].

1. **Explain how you would** decide, for a brand-new web application expecting 500 users total, whether to build it as a distributed system from day one. Walk through the reasoning the lecture gives you, not just a yes/no.

2. **Trace through** what happens to a `put(key=1, value=21)` request in a 2-replica key/value store if the client crashes immediately *after* replica A acknowledges the write but *before* the request reaches replica B, and a `get(key=1)` arrives moments later. Consider both: (a) a system promising strong consistency, and (b) a system promising only weak consistency. What does each system do differently to handle this case?

3. **Design/trace through** a MapReduce job that computes, for a large collection of server log files, the *maximum* response time recorded for each distinct endpoint path (e.g. `/login`, `/checkout`). Write out what your `Map` function emits for one example log line, and what your `Reduce` function does with the values it receives for one key.

4. **What would happen if** Google's 2004 datacenter network had a single root switch with *unlimited* bandwidth instead of the ~50 Mbps/machine constraint described in the lecture? Which specific design decisions in the MapReduce paper (as described in this lecture) would no longer be necessary, and which would still make sense anyway?

5. **Explain how you would** extend the sequential Go word-count example in `Examples/Lecture1-wordcount-sequential.go` to instead compute, per word, the *set of distinct filenames* it appeared in (rather than a count). What would need to change in `Map`, `Reduce`, and the shuffle/grouping step?

6. **Design/trace through** the sequence of events, server by server, if the master server itself crashes midway through a 1,000-worker MapReduce job, using only what this lecture tells you about the master's role. What does the lecture's model leave unanswered about this scenario? (This is a legitimate gap — the fix is the subject of later lectures.)
