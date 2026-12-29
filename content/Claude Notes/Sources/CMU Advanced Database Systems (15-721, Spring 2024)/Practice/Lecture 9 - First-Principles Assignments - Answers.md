---
title: "Lecture 9 - First-Principles Assignments - Answers"
tags: [first-principles, database-systems, joins, course-notes]
---

# Lecture 9 — First-Principles Assignments — Answers

Model answers for [[Lecture 9 - First-Principles Assignments]].

## 1. The condition under which an extra "wasteful" pass still wins

Let the partitioning pass cost `P_cycles` total cycles (the extra, seemingly wasteful work). Let the join have `A` total memory accesses during build and probe combined, each of which, *without* partitioning, costs `C_remote` cycles on average (because threads are scattered across NUMA regions / contending on shared structures), and, *with* partitioning, costs `C_local` cycles on average (because each thread's partition is local to its cache/NUMA region). By construction `C_local < C_remote`.

Total cost without partitioning: `A × C_remote`.
Total cost with partitioning: `P_cycles + A × C_local`.

Partitioning wins exactly when:

`P_cycles + A × C_local < A × C_remote`

Rearranging: `P_cycles < A × (C_remote − C_local)`.

In words: the one-time partitioning cost must be smaller than the *total savings* accumulated across every subsequent build/probe memory access — which is the number of such accesses (`A`) multiplied by the per-access savings (`C_remote − C_local`). This derives, without naming any system, exactly why the lecture's framing ("spend extra instructions up front for better locality later") is not a universal law but a condition on relative magnitudes — large `A` (many subsequent accesses) or a large locality gap (`C_remote` much bigger than `C_local`, i.e. heavy NUMA/cache-miss penalties) makes partitioning worth it; small `A` or a small locality gap (e.g., a single-socket machine with no real NUMA penalty) makes the extra pass a pure loss. This is the same derivation underlying Exercise 1's answer in [[Lecture 9 - Exercises - Answers]].

## 2. Shared vs. private partitioning as two allocations of the same two costs

The two fundamental costs: **(a) synchronization cost paid during the write phase** (every write to a potentially-shared location must coordinate with any other thread that might write there at the same time) and **(b) consolidation cost paid after the write phase** (if each thread wrote to fully private storage, someone must later merge all those private copies into the shared final structure the build/probe phases expect).

- **Shared partitioning** allocates all of its cost to (a) and none to (b): every write takes a latch (cost (a) paid continuously, proportional to contention), but once writing finishes, the partitions are already in their final, shared location — no consolidation (cost (b) is zero).
- **Private partitioning** allocates all of its cost to (b) and (nearly) none to (a): no latches are ever needed during writing (cost (a) is zero, since each thread only touches its own storage), but a full consolidation pass is required afterward to merge every thread's private data into the shared final structure (cost (b) is paid once, as a lump sum, potentially crossing NUMA regions).

Neither allocation eliminates the underlying need to both (i) get data into partitions and (ii) ensure all partitions are visible, shared, final structures one thread can own — it only changes *when* and *how* that unavoidable total cost is paid: spread thin across every write (shared), or concentrated into one expensive final pass (private). This is structurally identical to [[Lecture 8 - Query Scheduling and Coordination]]'s push/pool tradeoff, where the same total "who does what" bookkeeping cost is either concentrated in a central dispatcher (push) or distributed across workers polling a queue (pool) — in both cases, the question is never "can we eliminate this cost" but "where in the system should it be paid."

## 3. The false-negative-avoidance property, derived from the definition alone

Definition given: a false negative is a probe that should have found a match but didn't.

A probe fails to find an existing match under one specific condition: the matching build-side tuple was never examined during the probe's search, because it was *not reachable* from wherever the probe looked. In a partitioned join, a probe for key `k` only examines the partition that `k` itself was routed to. Therefore, a false negative occurs if and only if some build-side tuple with the *same* key `k` was routed to a *different* partition than `k` itself would be routed to during probing.

This derives the required property directly: **the partitioning function must be a pure function of the join key, applied identically and deterministically to both the build-side and probe-side relations, using the same partition count on both sides** — any build-side tuple with key `k` and any probe-side tuple with key `k` must be guaranteed to land in the same partition number, with no exceptions.

Critically, this property is about the *partitioning function's consistency*, not about how many physical hash tables exist underneath. Whether the system implements one giant shared hash table, or one hash table per partition, or even one hash table per core with a later merge, is irrelevant to false-negative avoidance as long as the partitioning function that routed data to each physical structure is consistent across both relations. This is why the lecture frames "a single logical hash table" as the real requirement (Section 7) even when multiple physical tables are used underneath — the logical/physical distinction maps exactly onto "consistent partitioning function" vs. "number of underlying structures," which this derivation shows are genuinely independent concerns.

## 4. Why no hashing scheme minimizes both insert and lookup cost

Model: information about "where key `k` lives" must be established somewhere along the timeline between insert and lookup. There are exactly two places this information can be produced: (a) at insert time, by actively arranging the data structure's layout (e.g., moving other keys around, as Robin Hood/Hopscotch/cuckoo hashing all do), or (b) at lookup time, by searching — scanning, chaining, or probing until the key (or proof of its absence) is found.

If a scheme does *no* extra work at insert time (e.g., plain linear probing: just place the key at the first free slot found by simple forward scanning), then at lookup time, nothing has been arranged to shorten the search — the lookup must do whatever scanning is needed to find the key, bounded only by how collision-heavy the table happens to be. Conversely, if a scheme does extra work at insert time to *guarantee* a lookup will be cheap (cuckoo hashing's two-candidate-slot guarantee is the extreme case), that guarantee can only be purchased by spending more work during insert — swapping, evicting, and re-placing keys, potentially cascading, exactly because the insert step must actively enforce the structural property (e.g., "every key is at one of exactly two possible locations") that makes the later lookup cheap.

This is a conservation argument, not an incidental one: the *total* information needed to answer "where is key `k`" has to be produced by *some* combination of insert-time arrangement and lookup-time search; spending less at insert time necessarily means spending more, on average, at lookup time, and vice versa — there is no way to reduce the total amount of "where is `k`" work to zero at both ends simultaneously, for an arbitrary workload. This directly explains why chaining, linear probing, Robin Hood, Hopscotch, and cuckoo hashing can all be "correct" choices depending on context: a workload with few lookups per insert (write-heavy) wants insert-cheap schemes (chaining, linear probing); a workload with many lookups per insert (join probe phases, read-heavy indexes) wants lookup-cheap schemes (Robin Hood, Hopscotch, cuckoo) and can afford to pay more at build time to get there — exactly the lecture's Section 14 observation that smarter schemes are optimized for read-heavy, "write-once" workloads.

## 5. Why skipping materialization overstates certain optimizations' relative benefit

Given: materialization cost = copying matched tuple data from two separate memory locations (build-side match, probe-side tuple) into one combined output location. This cost is **constant per matched output row**, regardless of which partitioning scheme or hashing scheme produced that match — it depends only on the number of matches and the width of the tuples being combined, not on how the match was *found*.

Any join-algorithm optimization (partitioning scheme, hashing scheme, or both) only affects the cost of *finding* matches, not the cost of *materializing* them. If a benchmark measures only find-cost and omits materialize-cost, then the measured total time for every implementation is systematically too low by exactly the same constant-per-match amount — but because that omitted cost is a *larger fraction of total time* for implementations whose find-cost is already small (fast implementations), and a *smaller fraction* for implementations whose find-cost is large (slow implementations), omitting it **compresses the apparent gap between fast and slow implementations less than proportionally** — more precisely, it **inflates the *relative* speedup** that fast implementations appear to offer, because their already-small find-cost is being compared without the materialization cost that both implementations would have to pay equally in a real system. 

Concretely: suppose implementation X has find-cost 10 and implementation Y has find-cost 100 (Y is 10x slower to find matches), and both would pay materialization cost 50 in a real system. Omitting materialization reports X at 10 and Y at 100 — a 10x gap. Including it reports X at 60 and Y at 150 — only a 2.5x gap. The *optimization that only affects find-cost* (whatever made X faster at finding matches) looks far more impactful in the no-materialization benchmark than it actually is once the (optimization-independent) materialization cost both implementations must pay is included. This is exactly the mechanism behind the lecture's complaint (Section 7) that early join papers which skipped materialization overstated their own algorithms' real-world benefit — both partitioning-related and hashing-related optimizations are susceptible to this same inflation, since both only affect find-cost, never materialize-cost.
