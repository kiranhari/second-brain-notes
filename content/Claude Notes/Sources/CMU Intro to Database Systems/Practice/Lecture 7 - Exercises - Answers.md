# Lecture 7 — Exercises — Answers

Related note: [[Lecture 7 - Database Hash Tables]] · Questions: [[Lecture 7 - Exercises]]

## 1. Replacing the page directory with `std::unordered_map`

`std::unordered_map` is allocated via `malloc`/the OS heap, not via the buffer pool. Two concrete breakages follow directly:
- **Crash safety**: the page directory maps page IDs to physical locations. If the process crashes (or the machine loses power) with the directory only in an `unordered_map`, the mapping is gone — on restart, the DBMS has no reliable way to find its own pages (short of a full scan-and-reconstruct from self-describing page headers, which the lecture flags elsewhere — Lecture 3 — as a real but *slow* recovery path, not something you'd want to rely on routinely).
- **Memory control**: the OS, not the DBMS, decides when `unordered_map`'s backing memory gets paged out under memory pressure. The whole point of the buffer pool (Lecture 4) is that the DBMS owns eviction policy; an `unordered_map`-backed directory re-introduces exactly the uncontrolled thrashing the buffer pool was built to prevent.

It would be "safe" only for a use that is explicitly ephemeral and disposable on crash — e.g., a transient in-memory cache that's rebuilt cheaply from durable state on restart, which is NOT what a page directory is (it IS the map to durable state).

## 2. Hash join build table and the buffer pool

- **(a) Build side larger than RAM**: without buffer-pool backing, the build phase either OOMs or relies on the OS's own (uncontrolled) swapping, which the lecture explicitly says the DBMS doesn't want. With buffer-pool backing, the hash table's pages simply spill to disk like any other page, and the buffer pool's own eviction policy (LRU-K, etc., from Lecture 4) decides what stays resident — the join still completes, just slower, in a way the DBMS controls and can account for in its cost model.
- **(b) Crash mid-join**: a hash join's build table is explicitly temporary — the lecture says it's "immediately thrown away" after the join. A crash mid-join just means the join's results are lost and the query is retried from scratch; there's no durability requirement on this specific structure (unlike the page directory in Q1), so buffer-pool-backing here is really about *memory control*, not crash recovery.
- **(c) Crash during a simple non-hash-table `SELECT`**: unaffected by this design choice entirely — a plain scan over heap pages doesn't touch the hash join operator at all. This sub-question is a check that the student isn't over-generalizing "crash safety" to every operator; it specifically matters for structures holding state the system needs back (directory, indexes), not transient per-query scratch space.

## 3. Minimal test case exposing the naive-delete bug

Use a 4-slot table (or any size ≥ 4) and three keys, `X`, `Y`, `Z`, chosen (or forced, as in the worked example script) so that `hash(X) == hash(Y) == slot 0`, and `Z` hashes to slot 2 (unrelated). Insert order: `X` (lands slot 0), `Y` (collides with X, linear-probes to slot 1), `Z` (lands slot 2, no collision). Now naively delete `X` by clearing slot 0 to empty. Look up `Y`: the lookup hashes `Y` to slot 0, sees it's truly empty, and — per the scan-until-empty-or-found rule — concludes `Y` doesn't exist, even though it's sitting in slot 1. This is exactly the bug: a **later-inserted key that was pushed past the deleted key's slot becomes silently unfindable**, because the lookup's "stop at empty" rule can no longer distinguish "never occupied" from "occupied once, then vacated." The fix (tombstone) marks slot 0 as "occupied-but-deleted" so the scan keeps going past it to slot 1, correctly finding `Y`.

## 4. Cuckoo hashing vs. linear probing on three axes

- **Worst-case lookup time**: cuckoo hashing wins outright — guaranteed O(1), checking at most k fixed candidate slots (k = number of hash functions, often 2–6). Linear probing's worst case is O(n) if the scan has to traverse a long occupied run (or the whole table).
- **Average-case throughput**: linear probing wins in practice — its sequential-scan access pattern is cache- and prefetcher-friendly (one likely cache miss per lookup), while cuckoo hashing's multiple independent hash functions mean multiple effectively-random memory probes (independently confirmed in the community research: ~20–30% slower than linear probing; see the main note).
- **Insert complexity**: linear probing's insert is a simple forward scan to the first free slot. Cuckoo hashing's insert can trigger a chain of evictions (steal a slot, relocate its previous occupant, repeat), and in the worst case cycles and forces a full table resize/rehash — strictly more complex and occasionally much more expensive per insert.

A system optimizing for **average throughput at scale** (e.g., a hash join build phase processing millions of rows) should pick linear probing — the per-operation constant factor dominates total cost. A system with a **hard per-lookup latency SLA** (e.g., a real-time system that must never blow a tail-latency budget on any single lookup, regardless of average cost) should prefer cuckoo hashing specifically because its worst case is bounded and small, even though its *average* cost is worse — this is precisely the trade-off the lecture names when it says cuckoo hashing "can still be valuable when real-time response rates are required" (per the Wikipedia citation in the community-perspective section).

## 5. Extendible hashing: tracing a split of bucket `10`

Starting state: global depth 2, directory entries `00, 01, 10, 11`, each (in the simplest case) pointing to its own distinct bucket. Bucket `10` overflows.

- **Read from disk**: only bucket `10`'s own page needs to be read in to perform the split (its contents must be examined to redistribute keys).
- **Written back to disk**: bucket `10`'s original page (now holding roughly half its old keys) plus one brand-new page (holding the other half, now reachable via the newly-distinguishable 3-bit address). The directory itself is also rewritten (it's small and typically kept in memory/a dedicated small region), but this is a local, bounded-size operation, not proportional to total data size.
- **Left completely untouched**: buckets `00`, `01`, and `11` — their pages are never read or written during this split, even though the directory's *size* doubles (to address 3 bits instead of 2) and their directory entries now technically have "siblings" pointing at the same unmodified bucket.

This matters for a disk-backed implementation because it means a single overflow event costs **one existing-page read, one existing-page rewrite, and one new-page allocation** — a small, bounded, predictable I/O cost — rather than anything resembling a full-table rehash. This is the direct extension of the same "blast radius stays local" principle Lecture 3 established for slotted pages.

## 6. Why linear hashing's "split the wrong bucket" is still correct

The correctness argument has two parts:
1. **The split pointer's bucket is split correctly regardless of which bucket is split**: wherever the split pointer points, that bucket's keys get rehashed using one more bit (mod 2×N instead of mod N) and redistributed between its original slot and the newly added slot. This is a self-contained, correct operation no matter whether that bucket was "under pressure" or not — it's just proactively growing the table's addressable space in a fixed, round-robin order.
2. **Lookups compensate for the lag between "split has happened" and "a given bucket has been re-addressed"**: a lookup first computes the key's bucket using the *old* (smaller) modulus. If that candidate bucket number is *below* the split pointer's current position, the lookup knows that bucket has already been split, so it re-hashes using the *new* (doubled) modulus to find the key's actual current bucket (which might be the original bucket or the new one it was partially moved into). If the candidate bucket is *at or above* the split pointer, no split has touched it yet, so the first hash's answer is already correct.

Because every bucket eventually gets its turn at the split pointer (it advances deterministically after each split and wraps around once a full doubling round completes), the system never permanently loses track of any key — it's a bookkeeping lag, not a correctness gap, and the "re-hash if you're below the split pointer" rule is exactly what closes that lag at lookup time.
