---
title: "Lecture 6 - First-Principles Assignments"
tags: [practice, first-principles, mit-6824, lecture6]
---

# Lecture 6 — First-Principles Assignments

No answers here — see [[Lecture 6 - First-Principles Assignments - Answers]].

### Assignment 1 — Majority overlap
1. Restate, in one jargon-free sentence, the claim: "any two majorities of the same server set are guaranteed to share at least one server."
2. Name one assumption this claim depends on.
3. What are the ground truths (more basic facts about counting/arithmetic) that make this true?
4. Rebuild the argument in your own words, without using the words "quorum" or "majority."
5. Find a realistic situation (hint: think about what happens *during* a cluster-membership change) where this guarantee could break down.

### Assignment 2 — Why Raft needs a leader at all
1. Restate the claim: "a designated leader makes the common case roughly twice as fast as a leaderless scheme."
2. Name one assumption this claim depends on (hint: think about what "common case" is doing in that sentence).
3. What are the ground truths about message round-trips that make this true?
4. Rebuild the argument in your own words.
5. Find the boundary: is there a situation where having a leader would NOT be faster, or could even be slower, than a leaderless approach?

### Assignment 3 — Randomized election timeouts
1. Restate the claim: "randomizing election timeouts makes split votes unlikely, not impossible."
2. Name one assumption this claim depends on.
3. What are the ground truths about probability and timing that make this true?
4. Rebuild the argument in your own words, explaining specifically what "unlikely but not impossible" actually means in terms of the random values chosen.
5. Find the boundary: under what conditions would randomization stop being an effective defense against split votes?

### Assignment 4 — The piggybacked commit index
1. Restate the claim: "Raft doesn't need a separate commit message because the commit index can ride on the next AppendEntries RPC."
2. Name one assumption this claim depends on.
3. What are the ground truths (about what information followers actually need, and when) that make this work?
4. Rebuild the argument in your own words.
5. Find the boundary: is there a scenario where piggybacking the commit index could delay a follower's knowledge of a commit by an unacceptably long time, and if so, what would you add to fix it?
