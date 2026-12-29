---
title: "Chapter 12 - Exercises"
chapter: 12
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/12]
---

See [[Chapter 12 - Digital Wallet]]. Answers: [[Chapter 12 - Exercises - Answers]].

1. Explain why "1 million TPS" actually requires provisioning for roughly 2 million TPS of database capacity.
2. Why does the naive in-memory Redis sharding solution fail to meet the correctness requirement?
3. Compare 2PC and TC/C: what is the key structural difference in when each phase's local transactions are considered "done"?
4. Explain why, in TC/C, only "deduct first, NOP second" (Choice 1) is a valid Try-phase ordering, while the other two choices are flawed.
5. Describe the out-of-order execution hazard in TC/C and how the out-of-order flag fixes it.
6. Define Command, Event, State, and State Machine, and explain why Events (not Commands) are the thing that must be made durable.
7. Explain how reproducibility answers each of the three auditor questions raised in the chapter.
8. What is CQRS, and why does it publish events rather than a single current-state view?
9. Walk through the reliability analysis that concludes only the Event list needs a strong replication guarantee, not Commands, State, or Snapshots.
10. Describe how the final design evolves the client's experience from "pull" to "push," and why that evolution was necessary.
