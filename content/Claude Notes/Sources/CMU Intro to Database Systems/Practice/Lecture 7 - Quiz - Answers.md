# Lecture 7 — Quiz — Answers

Related note: [[Lecture 7 - Database Hash Tables]] · Questions: [[Lecture 7 - Quiz]]

## Medium

**M1. B** — Off-the-shelf hash tables are backed by OS memory (malloc), not the buffer pool, so their contents don't survive a crash and aren't under the DBMS's own memory control.
- A is wrong: time complexity isn't the issue the lecture raises.
- C is wrong: variable-length keys can be handled (e.g., via pointers/record IDs) regardless of library.
- D is wrong: licensing is never mentioned in the lecture.

**M2. C** — Speed and a low collision rate.
- A is wrong: the lecture explicitly says cryptographic properties and reversibility are *not* needed.
- B is wrong: DoS-resistance is explicitly called out as unnecessary since these hashes stay internal.
- D is wrong: cross-language determinism/Unicode support are never raised as requirements.

**M3. B** — The system scans forward one slot at a time until it finds a free slot.
- A is wrong: failing/discarding isn't how linear probing works.
- C is wrong: resizing only happens once the load factor crosses a threshold, not on every collision.
- D is wrong: there's no separate overflow table in linear probing — everything lives in the one array.

**M4. B** — A later lookup may stop scanning early at the now-empty slot and wrongly conclude a key further along doesn't exist.
- A, C, D describe plausible-sounding but fictional failure modes not discussed in the lecture.

**M5. B** — It uses multiple hash functions, so a key has several candidate slots and may be relocated on insert.
- A is wrong: that describes a single-hash-function scheme, the opposite of cuckoo hashing.
- C is wrong: cuckoo hashing can still require resizing if an insert cycles.
- D is wrong: no scheme discussed stores keys in sorted order within a bucket.

**M6. B** — The ratio of occupied slots to total slots.
- A, C, D describe unrelated metrics never defined this way in the lecture.

## Hard

**H1. B** — German strings; reused from Lecture 3 (overflow pages).
- A, C, D pair the wrong technique with the wrong lecture — Bloom filters are a different optimization (used for bucket-chain skipping, §6) and tombstones/perfect hashing are unrelated concepts.

**H2. B** — In extendible hashing, the overflowing bucket itself is split; in linear hashing, a separate split pointer decides which bucket splits, independent of which one overflowed.
- A is wrong: extendible hashing does split buckets, just not following linear hashing's rule.
- C, D describe behaviors neither scheme actually has.

**H3. B** — Its two-hash-function design causes more effectively-random memory probes per lookup than linear probing's single sequential scan, making it slower in the common case.
- A is wrong: cuckoo hashing does support deletion (lookup one of the candidate slots and clear it).
- C is wrong: no cryptographic requirement exists for cuckoo hashing's hash functions.
- D is wrong: cuckoo hashing works for any hashable key type, not just integers.

**H4. B** — That bucket hasn't yet been split to the directory's current global addressing depth, so multiple hash prefixes still resolve to it.
- A, C, D describe error conditions; shared directory entries are a normal, expected state in extendible hashing, not a fault.

**H5. B** — Because two different keys can hash to the same value, or a probing/relocation scheme can place a key away from its "home" slot, so the key itself must be compared to confirm an actual match.
- A, C, D are plausible-sounding distractors with no basis in the lecture's reasoning.

**H6. B** — Because the build table may be larger than available memory and needs the system's own (not the OS's) control over spilling to disk.
- A is wrong: the lecture explicitly treats the hash join's build table as disposable/temporary, not durable.
- C, D are fabricated constraints not discussed in the lecture.

## Very Hard

**VH1. B** — Every scheme discussed (linear probing, cuckoo hashing, chained/extendible/linear hashing) degrades, because a hash function cannot spread out values that are already identical — the key distribution, not the collision-resolution algorithm, is the root cause.
- A, C are wrong: the lecture explicitly uses this exact billion-identical-keys example to show the problem is universal across schemes, not scheme-specific.
- D is wrong: a hash function reflects input distribution; identical inputs always produce identical outputs, so "uniform output" doesn't apply here.

**VH2. B** — Re-hash the key using the doubled modulus, because a bucket at or below the split pointer has already been split and the key may have moved to a newly created slot.
- A is wrong: that's the rule for buckets *above* the split pointer, not below.
- C, D describe behaviors the lecture never attributes to a single lookup.

**VH3. C** — Resize/rehash the entire table with new hash functions or more slots, because a cycle proves the current configuration cannot place every key in its bounded number of candidate slots, no matter how many more evictions are attempted.
- A is wrong: infinite eviction is exactly the failure mode cycle-detection prevents.
- B is wrong: discarding user data silently would be a correctness violation, not a valid resolution.
- D is wrong: cryptographic hashing addresses a different problem (security) and doesn't structurally prevent cycles.

**VH4. B** — It must continue scanning (tombstoning each match) until it reaches a truly empty slot, not just the first free-looking slot, because duplicates can be scattered across the whole probe sequence and a truly empty slot is the only reliable signal that no more instances exist.
- A is wrong: stopping at the first match would silently leave other duplicates in place.
- C, D describe unnecessary, unsupported extra machinery not implied by the lecture's design.

**VH5. B** — Fetching rows over a network has a latency cost roughly analogous to random disk I/O versus the near-memory-speed cost of a local sequential fetch — the same order-of-magnitude access-cost gap this course has used since Lecture 3, just moved up one level from disk-vs-memory to network-vs-local-disk.
- A, C, D are fabricated mechanisms; the real cause (per both the talk and this course's recurring storage-hierarchy argument) is the latency gap between a local and a networked fetch of the same data volume, not CPU speed, parsing speed, or planner availability.
