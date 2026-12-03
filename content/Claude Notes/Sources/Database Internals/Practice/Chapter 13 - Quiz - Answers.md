---
title: "Chapter 13 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 13 — Quiz — Answers

Questions in [[Chapter 13 - Quiz]].

## Medium

1. **B.** Atomic commitment only agrees on accepting or rejecting one fixed, externally-proposed value; consensus agrees on what the value itself should actually be, among possibly competing candidates.
2. **B.** 2PC consists of a prepare phase (collecting votes) and a commit/abort phase (finalizing based on whether all votes were positive).
3. **B.** A coordinator that permanently fails after collecting all votes but before broadcasting any decision leaves cohorts with no way to learn the outcome, blocking them indefinitely.
4. **B.** 3PC adds a prepare phase broadcasting the vote outcome itself, which gives cohorts enough shared state to safely default to commit or abort on timeout rather than waiting indefinitely for the coordinator.
5. **B.** Calvin pre-agrees on a deterministic global transaction order before execution begins, so every replica, given the same inputs in that same order, independently produces equivalent results without needing to coordinate during execution.

## Hard

6. **B.** A partition can let cohorts still connected to the coordinator correctly reach prepared and commit after timeout, while cohorts cut off never reach prepared and correctly abort after timeout — both following the protocol correctly but reaching contradictory outcomes, which an ordinary node crash (without a partition) would not produce.
7. **B.** TrueTime returns a timestamp along with an explicit uncertainty bound, letting the system deliberately wait out that bound (commit-wait) before exposing a transaction's results, guaranteeing real-time ordering.
8. **B.** Running 2PC over Paxos groups means a single node's failure within a group doesn't block the transaction, since the group's Paxos-elected leader can still represent the group even with some members down.
9. **B.** Percolator stores data, write metadata, and locks in extra columns within the same Bigtable rows, using Bigtable's conditional-mutation API to perform atomic read-modify-write operations in a single RPC.
10. **B.** I-Confluence specifically guarantees that any two independently-diverged, individually valid states can always be merged back into a single valid state — ruling out the possibility of an invalid merge, which is what makes coordination unnecessary for such operations.

## Very Hard

11. **B.** RAMP's prepare phase doesn't require unanimous cross-partition agreement before proceeding the way 2PC's single-coordinator-driven vote does; combined with MVCC and in-flight metadata letting readers detect and fetch newer versions instead of blocking on locks, this avoids the single point of dependency that causes 2PC's indefinite blocking.
12. **B.** The sequencer must know a transaction's participants (its read/write sets) before it can establish a global order, and every replica must be able to determine its own role without any mid-execution communication — both of these deterministic-ordering requirements structurally break if the write set can only be discovered after performing a read during execution.
13. **B.** The book explicitly notes Spanner's extra 2PC round makes multipartition transactions costlier than Calvin's approach, which instead pays for its efficiency with the restriction that read/write sets must be declared upfront rather than discovered dynamically.
14. **B.** Snapshot isolation's conflict detection is scoped to same-cell write-write conflicts and a fixed-snapshot read view — read skew (an inconsistent cross-time view) is prevented because the snapshot fixes what's visible, but write skew (two transactions writing disjoint cells, each respecting its own invariant) involves no same-cell conflict at all, so the same-cell check simply never fires.
15. **B.** Naive modulo hashing changes nearly every key's target node when N changes, forcing widespread relocation; consistent hashing confines the disturbance to roughly K/n keys on average, affecting only the ring neighbors of the joining or leaving node.
