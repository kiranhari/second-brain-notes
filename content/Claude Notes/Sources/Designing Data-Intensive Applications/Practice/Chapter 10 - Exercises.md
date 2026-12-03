---
title: "Chapter 10 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 10
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 10 - Exercises

Work through these before checking [[Chapter 10 - Exercises - Answers]]. Chapter note: [[Chapter 10 - Consistency and Consensus]].

1. Explain the difference between linearizability and serializability, and give one concrete example of behavior that serializability allows but linearizability forbids.

2. A team believes that using w + r > n quorum reads and writes on a leaderless database gives them "strong consistency." Using Figure 10-6's own scenario, explain exactly why this belief is false.

3. Explain why even a modern multi-core CPU's own RAM is not linearizable, and explain why this has nothing to do with fault tolerance.

4. A junior engineer summarizes the CAP theorem as "pick two of consistency, availability, and partition tolerance." Explain, using the chapter's own critique, what is misleading about this framing.

5. Explain why Lamport timestamps are not sufficient to implement a fault-tolerant distributed lock, even though they provide a total ordering consistent with causality.

6. Explain why fetch-and-add is said to have "a consensus number of 2," while CAS and shared logs have "a consensus number of infinity."
