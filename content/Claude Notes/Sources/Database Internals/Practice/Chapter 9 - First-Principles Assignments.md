---
title: "Chapter 9 - First-Principles Assignments"
tags: [book-notes, practice, first-principles]
---

# Chapter 9 — First-Principles Assignments

No answers here — see [[Chapter 9 - First-Principles Assignments - Answers]].

### Assignment 1 — "Gossip-based failure detection is more reliable than direct pinging because it uses more information"
1. Restate this claim in one sentence, without using the word "gossip."
2. Name the assumption about network topology (how many independent paths typically exist between processes) this claim depends on.
3. What are the ground truths about transitive propagation that let gossip route around single-link failures?
4. Rebuild the argument for why more corroborating information reduces false positives specifically (not just "more data is always better" in the abstract).
5. Find the boundary: describe a network topology or failure pattern where gossip-based detection would NOT actually outperform direct pinging.

### Assignment 2 — "FUSE's approach (propagate failure via silence) is more reliable than propagating an explicit failure message"
1. Restate this claim plainly, in one sentence.
2. Name the assumption about the reliability of "doing nothing" versus "sending something" this claim depends on.
3. What are the ground truths about message delivery (from Chapter 8's link hierarchy) that make an explicit failure announcement itself an unreliable mechanism?
4. Rebuild the argument for why silence propagates more reliably than an explicit message would.
5. Find the boundary: describe a scenario where FUSE's silence-based propagation produces a worse outcome than an explicit (even if imperfect) failure announcement would have.
