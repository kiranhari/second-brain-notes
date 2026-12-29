---
tags: [book-notes, course-notes, cmu-db, practice, first-principles]
---

# Lecture 24 - First-Principles Assignments

See [[Lecture 24 - Distributed Databases Part 2]] for the full note, including Claude's own first-principles breakdown of the lecture's central claim. Answers: [[Lecture 24 - First-Principles Assignments - Answers]]

These assignments ask you to do the same derivation Claude's "First-principles breakdown" section did in the note — but now it's your turn, before checking the model answers.

## Assignment 1 — Why 2PC can block indefinitely
**Claim to examine**: "Two-phase commit's requirement for unanimous agreement means a single unreachable participant can stall an entire transaction indefinitely, and this is unavoidable given 2PC's design, not a bug to be patched."
1. Restate this claim in one sentence with no jargon.
2. Name one assumption this claim depends on (something that has to be true about failure detection, or about what "unreachable" even means, for the claim to hold).
3. What would have to change about the protocol's rules — not just its implementation — to remove this problem?
4. Identify the ground truths (about distinguishing failure from slowness, and about what unanimity requires) this claim ultimately rests on.
5. Find the boundary: under what condition does even a majority-quorum protocol (Paxos/Raft) start blocking in exactly the same way?

## Assignment 2 — CAP is a forced choice, not a design preference
**Claim to examine**: "A distributed system facing a network partition must choose between consistency and availability — it cannot have both, no matter how cleverly it's engineered."
1. Restate the claim plainly.
2. What assumption about communication during a partition is doing the work here — what, specifically, can't happen once two sides of a partition can't talk to each other?
3. What ground truth about information and physical connectivity (not specific to databases) does this depend on?
4. Rebuild the CAP trade-off from fundamentals, without using the words "consistency," "availability," or "partition" — state it as a general principle about two separated parties each needing to act.
5. Find the boundary: is there a way to "have both" consistency and availability during a partition for some narrow class of operations, even though the general claim holds? (Hint: think about what kind of operation doesn't need agreement with the other side at all.)

## Assignment 3 — Shuffle, not the join, is the real cost
**Claim to examine**: "In a distributed shuffle join, the join algorithm itself (hash join, sort-merge join, etc.) is rarely the actual bottleneck — the data-movement phase that precedes it is."
1. Restate the claim plainly.
2. What assumption about relative costs (network vs. local CPU/memory operations) is doing the work here?
3. What ground truth about where data physically lives, and what it costs to move it, does this depend on?
4. Rebuild the argument in your own words, without referencing "shuffle," "join," or "network" directly — state it as a general principle about moving work vs. moving data.
5. Under what condition would this ranking flip — i.e., when would the local join computation actually become the dominant cost instead of data movement?
