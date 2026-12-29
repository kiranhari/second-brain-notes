---
title: "Lecture 10 - Quiz"
tags: [quiz, cmu-db, lecture10]
---

# Lecture 10 — Quiz

## Medium

1. What kind of correctness does a latch protect?
   A. Logical correctness of query results
   B. Physical correctness of a data structure's internal representation
   C. Durability of committed transactions
   D. Isolation between concurrent transactions

2. How many modes does a latch have?
   A. One — exclusive only
   B. Two — read and write
   C. Three — read, write, and intention
   D. Four — shared, exclusive, intention-shared, intention-exclusive

3. Who is responsible for detecting and breaking a latch deadlock?
   A. A centralized deadlock-detection thread built into every DBMS
   B. The operating system's scheduler
   C. There is no centralized detector; it's prevented through implementer coding discipline
   D. The transaction manager, using a wait-for graph

4. What CPU primitive do test-and-set spinlocks and compare-and-swap-based latches rely on?
   A. A hardware interrupt
   B. An atomic compare-and-swap (or equivalent atomic read-modify-write) instruction
   C. A memory-mapped I/O register
   D. A dedicated latch-management coprocessor

5. What is a futex?
   A. A latch that only ever runs in kernel space
   B. A two-level mutex with a user-space spin fast path and an OS-managed sleep/wake fallback
   C. A lock-free queue used only for leaf-node scans
   D. A latch implementation that never requires any atomic instruction

6. Why does the lecture keep the terms "latch" and "lock" strictly separate, even though OS literature calls both "locks"?
   A. Because latches are always slower than locks
   B. Because latches protect physical/internal structures while locks protect logical/transactional entities, and conflating them would blur two different correctness concerns
   C. Because only locks can be implemented with compare-and-swap
   D. Because latches are a deprecated technique no longer used in modern systems

## Hard

1. In latch crabbing, what specifically makes a B+Tree node "safe" for an insert operation?
   A. The node is the root of the tree
   B. The node currently has at least one free slot, so it cannot be forced to split by an insert bubbling up from below
   C. The node is a leaf
   D. The node's latch is currently held in read mode

2. Why can simple root-to-leaf point lookups/inserts/deletes in a B+Tree never deadlock under latch crabbing, while leaf-level range scans can?
   A. Point operations use read latches exclusively, which are always compatible
   B. Point operations only ever move downward through the tree, so no two threads can be waiting on each other in a cycle; range scans can move sideways via sibling pointers in either direction, creating that possibility
   C. Range scans are single-threaded by design, so the comparison doesn't apply
   D. Point operations never acquire more than one latch at a time

3. A thread cannot acquire a latch it needs during a range scan because another thread holds it in write mode. Why does the lecture reject "identify and kill the holding thread" as a resolution strategy?
   A. Killing threads is always slower than waiting, regardless of context
   B. Latch management is decentralized by design, so there's no table mapping latches to holder threads, and even if there were, forcibly killing a thread mid-operation could leave the structure in an unrecoverable half-modified state
   C. The OS does not provide any API for terminating threads
   D. Because the holder thread is always the one with lower priority

4. What is the key difference between the pessimistic latch-crabbing protocol and the Bayer-Schlonik optimistic variant?
   A. The optimistic variant never acquires any latches at all
   B. The pessimistic variant takes write latches all the way down from the root; the optimistic variant takes read latches down to one level above the leaf, attempts a write latch only on the leaf, and restarts pessimistically only if that assumption was wrong
   C. The optimistic variant is used only for range scans, never for point operations
   D. The pessimistic variant only works on hash tables, not B+Trees

5. In hash table latching, why is deadlock structurally impossible for simple lookups/inserts under linear probing, independent of which latch granularity (global, page, or slot) is chosen?
   A. Because hash tables never use latches at all
   B. Because every thread always scans in the same direction from its hashed starting slot, so no thread ever needs something held by a thread "behind" it
   C. Because hash tables are always single-threaded
   D. Because slot-level latches are always deadlock-free by definition, regardless of traversal direction

6. Why does the lecture describe latch management as needing to be "completely decentralized," and what specific cost does a centralized alternative incur?
   A. Decentralization is required because latches cannot be stored inside pages; centralization would need more disk space
   B. A centralized latch table/coordinator becomes a hot spot every thread must contend for, exactly as a centralized buffer-pool page table can become a bottleneck
   C. Centralization is impossible because latches must be exactly one bit in size
   D. Decentralization is only relevant for NUMA machines; on a single-socket machine centralization has no downside

## Very Hard

1. During a delete that does NOT require a merge, the lecture's worked trace shows latches released in the order "release A's latch, then release B's latch" (top-down, in the same order they were acquired) rather than the reverse. Why does the lecture say this release order affects performance but never correctness?
   A. Because releasing B first would actually be incorrect, not just slower
   B. Because releasing the higher-scope ancestor (A) first unblocks access to other, unrelated subtrees sooner, whereas B is already inaccessible to anyone else as long as A is held — so release order changes how soon other threads can proceed, not whether the current operation is correct
   C. Because B's latch is always released automatically when A's latch is released
   D. Because the order only matters for read latches, never for write latches

2. A thread optimistically descends a B+Tree (Bayer-Schlonik) planning an insert, reaches the level above the target leaf holding only read latches, then discovers the leaf is full and a split is required. What must it do, and why can't it simply "patch in" a write latch on the needed ancestor at that point instead of restarting fully from the root?
   A. It can always safely upgrade its read latch to a write latch in place, with no restart needed
   B. It must release all its latches and restart from the root taking write latches the whole way down, because by the time it tries to patch in an ancestor latch, another thread could already have changed that ancestor's structure since the optimistic read latches were released on the way down
   C. It must terminate the operation entirely and never retry, since once an optimistic assumption fails the operation is invalid forever
   D. It must acquire a global lock on the entire database to proceed safely

3. Why does the lecture argue that undoing a failed/aborted split is sometimes deliberately skipped in favor of leaving the B+Tree "slightly unbalanced but still structurally valid," rather than always fully reversing the split?
   A. Because splits can never be undone under any circumstances
   B. Because fully reversing a completed structural change (split/merge) is comparatively expensive, whereas leaving the tree slightly unbalanced is cheap and still correct (pointers still resolve correctly), and later inserts/deletes naturally re-balance things over time
   C. Because an unbalanced B+Tree is actually faster to query than a balanced one
   D. Because the DBMS is required by its logical-correctness guarantees to never undo any change once latched

4. The lecture's "no-wait" (kill-yourself) latch policy is explicitly acknowledged to risk starvation under extreme contention (e.g., every thread targeting the exact same single key). Why does the lecture conclude that no latching scheme at all — not just no-wait — can fix this specific case, and what must actually change to address it?
   A. A better latch granularity (e.g., per-key instead of per-page) would fully solve it
   B. The contention is on a single logical resource (one key), so there is fundamentally only one thing to contend over regardless of synchronization scheme; a higher-level mechanism (detecting repeated failures and pausing other workers) is needed, not a different latch implementation
   C. Switching to OS-level mutexes instead of spinlocks would solve it
   D. Using read latches instead of write latches for all operations would solve it

5. In the lecture's range-scan contention example, T1 holds a write latch on a leaf (deleting a key) while T2 (a read-only scan) wants a read latch on that same leaf. The lecture establishes this is NOT a deadlock. What specific fact about T1's operation makes that true, and what would need to be different for it to become one?
   A. It's never a deadlock because read and write latches are always compatible — this is false in the scenario as stated
   B. T1's delete doesn't require any latch that T2 currently holds (T1 only needs the leaf and possibly its own ancestors, never anything downstream of T2's position); it would become a deadlock only if T1 also needed to acquire a latch that T2 was simultaneously holding, forming a genuine cycle
   C. It's not a deadlock because T2 is read-only, and read-only threads can never participate in deadlocks under any circumstances
   D. It's not a deadlock because the lecture defines deadlocks as only possible between two write operations
