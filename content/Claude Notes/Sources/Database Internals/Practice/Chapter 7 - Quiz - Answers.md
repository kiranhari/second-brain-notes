---
title: "Chapter 7 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 7 — Quiz — Answers

Questions in [[Chapter 7 - Quiz]].

## Medium

1. **B.** A memtable is the mutable, in-memory, sorted component that absorbs reads and writes before being flushed to disk as an immutable table.
2. **B.** Since disk tables are never modified, an older on-disk value for the same key can still exist; silently removing the memtable's entry would let that stale on-disk value be served as current again.
3. **B.** Bloom filters guarantee no false negatives (a negative result is always correct) but can produce false positives (a positive result might be wrong).
4. **B.** Leveled compaction explicitly partitions tables at level 1 and above so their key ranges never overlap, letting a read check at most one table per such level.
5. **B.** Bitcask has no sorted structure at all (hashmap keydir, insertion-ordered logfiles), so it cannot support range scans, and its keydir must be fully rebuilt from the logfiles on startup since it isn't persisted.

## Hard

6. **B.** The RUM Conjecture states that reducing two of Read, Update, and Memory overhead necessarily worsens the third — there's no way to minimize all three simultaneously.
7. **B.** B-Tree write amplification comes from repeatedly rewriting the same disk-resident page on subsequent updates; LSM write amplification comes from compaction migrating data between files as it's merged across levels/tiers — different mechanisms that shouldn't be compared as if they were the same quantity.
8. **B.** Table starvation occurs when a compacted table stays small (e.g., because many of its records were tombstone-shadowed and dropped), preventing it from accumulating enough same-size peers to trigger its own next compaction — stranding its tombstones and inflating read cost until compaction is forced.
9. **B.** WiscKey keeps keys sorted in an ordinary LSM Tree (solving the "must rebuild/hold all keys in memory" problem) while storing the larger values separately in unordered vLog files (enabling range scans over keys, even though value retrieval during a scan still needs random I/O).
10. **B.** Before a block containing some live pages can be erased, the FTL must relocate those live pages to a different block that has empty pages available; only then can the original block be safely erased.

## Very Hard

11. **B.** Since each sorted source (iterator) can contribute at most one record per key by construction, three records for the same key appearing together in the queue could only have come from three distinct sources — this is a normal, expected multi-version collision, not a bug.
12. **B.** Generic log-structured GC can only physically rewrite data contiguously; LLAMA's Bw-Tree-aware GC can additionally logically consolidate an entire delta chain into one fresh base node (reducing both space and future read-reconstruction cost) and even cancel out logically-negating operation pairs (e.g., insert immediately followed by delete) during the same pass.
13. **B.** The RUM Conjecture formalizes exactly this: read, write (update), and space (memory) amplification trade off against each other, so any specific compaction/filter/buffering tuning decision moves you along that tradeoff surface rather than escaping it entirely.
14. **B.** Even though each stream is internally sequential, their interleaved arrival at the hardware level causes WAL and data blocks to be physically intermixed within the same erase blocks; discarding or relocating one stream's segment later can then fragment or force relocation of the other stream's now-neighboring data.
15. **B.** Leveled compaction's non-overlapping per-level ranges bound read amplification more tightly but require more frequent cross-level rewrites (higher write amplification); size-tiered compaction compacts less often (lower write amplification) but can leave more overlapping tables to check on read (higher read amplification) — a direct instance of the chapter's amplification tradeoff.
