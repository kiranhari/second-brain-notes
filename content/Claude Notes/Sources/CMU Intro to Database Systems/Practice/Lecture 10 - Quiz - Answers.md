---
title: "Lecture 10 - Quiz - Answers"
tags: [quiz, cmu-db, lecture10, answers]
---

# Lecture 10 — Quiz — Answers

## Medium
1. B — Latches protect the physical soundness of a data structure's internal representation (pointers resolving correctly), not logical query correctness.
2. B — Latches have exactly two modes: read and write. Intention/shared-mode distinctions belong to locks, covered later.
3. C — There is no centralized latch-deadlock detector; avoiding latch deadlocks is entirely the implementer's responsibility via coding discipline.
4. B — All the latching schemes shown build on an atomic compare-and-swap (or equivalent) CPU instruction.
5. B — A futex is a two-level mutex: a user-space spin fast path, falling back to OS-managed sleep/wake if that fails.
6. B — Latches protect physical/internal structures; locks protect logical/transactional entities — keeping the terms separate keeps these two correctness concerns from being conflated.

## Hard
1. B — A node is safe for insert if it has a free slot, so it can't be forced to split by a key bubbling up from below.
2. B — Point operations move strictly downward, so no cyclic wait is possible; range scans can move sideways via sibling pointers in either direction, creating that possibility.
3. B — Latch management is decentralized (no holder-tracking table), and even if a holder could be identified, killing it mid-operation could leave the structure in an unrecoverable half-modified state.
4. B — Pessimistic takes write latches the whole way down; optimistic takes read latches down to one level above the leaf and only write-latches the leaf, restarting pessimistically if that assumption fails.
5. B — Every thread scans in the same direction from its hashed slot, so no thread ever needs something held by a thread "behind" it in the scan order.
6. B — A centralized latch table/coordinator becomes a contention hot spot every thread must go through, the same failure mode as a centralized buffer-pool page table.

## Very Hard
1. B — Releasing the higher-scope ancestor (A) first frees up access to other, unrelated parts of the tree sooner; B was already inaccessible to anyone else while A was held, so its release timing doesn't matter for others. This affects how soon other threads can proceed, not the correctness of the current operation.
2. B — It must release everything and restart from the root taking write latches throughout, because another thread could have modified the ancestor's structure in the time since the optimistic read latches on it were released.
3. B — Fully undoing a completed split/merge is comparatively expensive; leaving the tree slightly unbalanced is cheap and still structurally valid (pointers still resolve correctly), and subsequent inserts/deletes naturally rebalance it over time.
4. B — When every thread contends for the exact same single key, there's fundamentally only one resource to share no matter the synchronization scheme; fixing it requires a higher-level mechanism (detect repeated failures, pause other workers) rather than a different latch implementation.
5. B — T1's delete never needs any latch T2 currently holds — there's no cycle. It would only become a deadlock if T1 also needed something T2 was holding at the same time, creating mutual dependency.
