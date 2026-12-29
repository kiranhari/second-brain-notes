# Lecture 7 — Quiz

Related note: [[Lecture 7 - Database Hash Tables]] · Answers: [[Lecture 7 - Quiz - Answers]]

## Medium

**M1.** Why does the lecture say a DBMS shouldn't just use an off-the-shelf hash table like `std::unordered_map` for its internal structures?
A) Off-the-shelf hash tables have a worse average-case time complexity
B) Off-the-shelf hash tables are backed by OS memory (malloc), not the buffer pool, so their contents don't survive a crash and aren't under the DBMS's own memory control
C) Off-the-shelf hash tables cannot store variable-length keys
D) Off-the-shelf hash tables require a license incompatible with most DBMS codebases

**M2.** What two properties does a database hash function specifically need, per the lecture?
A) Cryptographic security and reversibility
B) Resistance to denial-of-service attacks and low memory usage
C) Speed and a low collision rate
D) Determinism across programming languages and support for Unicode

**M3.** In linear probe hashing, what happens when an insert hashes to an already-occupied slot?
A) The insert fails and the key is discarded
B) The system scans forward one slot at a time until it finds a free slot
C) The table immediately doubles in size
D) The key is stored in a separate overflow table reserved just for collisions

**M4.** Why does naively clearing a slot on delete break linear probe hashing?
A) It corrupts the hash function's internal state
B) A later lookup may stop scanning early at the now-empty slot and wrongly conclude a key further along doesn't exist
C) It causes the load factor to be miscalculated
D) It prevents the table from ever being resized again

**M5.** What is the defining feature of cuckoo hashing?
A) It uses a single hash function with a larger output range
B) It uses multiple hash functions, so a key has several candidate slots and may be relocated on insert
C) It never requires resizing, no matter the load factor
D) It stores keys in sorted order within each bucket

**M6.** What does the "load factor" of a hash table measure?
A) The number of hash functions in use
B) The ratio of occupied slots to total slots
C) The average key length in bytes
D) The number of distinct collision chains

## Hard

**H1.** A system stores large JSON values as hash table entries by storing the first 8 characters inline and a record ID pointing to the full value elsewhere. What is this specific optimization called in the lecture, and what earlier lecture's concept does it directly reuse?
A) Bloom filtering; reused from Lecture 4 (buffer pools)
B) German strings; reused from Lecture 3 (overflow pages)
C) Tombstoning; reused from Lecture 5 (log-structured storage)
D) Perfect hashing; reused from Lecture 2 (SQL)

**H2.** Extendible hashing and linear hashing both resize incrementally rather than rehashing the whole table. What is the key structural difference between them regarding which bucket gets split on overflow?
A) Extendible hashing never splits buckets; linear hashing always does
B) In extendible hashing, the overflowing bucket itself is split; in linear hashing, a separate split pointer decides which bucket splits, independent of which one overflowed
C) Both always split the first bucket in the directory
D) Linear hashing splits all buckets simultaneously on every overflow

**H3.** Why is cuckoo hashing, despite guaranteeing O(1) worst-case lookups, used in "very few systems" per the lecture?
A) It cannot support deletions at all
B) Its two-hash-function design causes more effectively-random memory probes per lookup than linear probing's single sequential scan, making it slower in the common case
C) It requires a cryptographically secure hash function
D) It only works for integer keys

**H4.** In extendible hashing, what does it mean for two directory entries to point to the same bucket?
A) The bucket has been corrupted and needs rehashing
B) That bucket hasn't yet been split to the directory's current global addressing depth, so multiple hash prefixes still resolve to it
C) The hash function produced a collision that could not be resolved
D) The table has exceeded its maximum allowed size

**H5.** A hash table is being used as a table index. Why must the slot store the original key (not just rely on its hash) when resolving a lookup?
A) To support case-insensitive string comparison
B) Because two different keys can hash to the same value, or a probing/relocation scheme can place a key away from its "home" slot, so the key itself must be compared to confirm an actual match
C) Because the hash function is not deterministic
D) Because record IDs are always larger than the original key

**H6.** Why does the lecture say a hash join's build-side hash table should be backed by the buffer pool rather than plain process memory?
A) Because hash joins require durability guarantees identical to the base tables
B) Because the build table may be larger than available memory and needs the system's own (not the OS's) control over spilling to disk
C) Because the buffer pool is required for concurrency control
D) Because hash joins cannot use any memory outside the buffer pool by SQL standard

## Very Hard

**VH1.** A table has a billion rows where a column being hash-indexed has the exact same value in every row. Which structures from this lecture degrade badly as a direct result, and why does the problem originate in the data rather than the data structure?
A) Only cuckoo hashing degrades; all others handle this case gracefully
B) Every scheme discussed (linear probing, cuckoo hashing, chained/extendible/linear hashing) degrades, because a hash function cannot spread out values that are already identical — the key distribution, not the collision-resolution algorithm, is the root cause
C) Only chained hashing degrades; open-addressing schemes are immune
D) None of the schemes are affected because hash functions guarantee uniform output regardless of input distribution

**VH2.** In linear hashing, a lookup computes a candidate bucket using the pre-split modulus and finds that candidate bucket number is *below* the current split pointer's position. What must the lookup do next, and why?
A) Nothing — the bucket is guaranteed correct since splits only affect buckets above the split pointer
B) Re-hash the key using the doubled modulus, because a bucket at or below the split pointer has already been split and the key may have moved to a newly created slot
C) Immediately trigger a full table resize
D) Report the key as not found, since buckets below the split pointer are always empty

**VH3.** Combine two ideas from the lecture: (a) cuckoo hashing's insert can trigger a cycle of evictions, and (b) the lecture's "no free lunch" comment about what happens when a cycle is detected. What must a correct cuckoo hashing implementation do when it detects a cycle, and why can't it just keep evicting forever?
A) Keep evicting indefinitely until the cycle breaks on its own
B) Give up and discard the key being inserted
C) Resize/rehash the entire table with new hash functions or more slots, because a cycle proves the current configuration cannot place every key in its bounded number of candidate slots, no matter how many more evictions are attempted
D) Switch to cryptographic hashing to eliminate the cycle

**VH4.** A system uses linear probe hashing with tombstones and supports non-unique keys by storing duplicates directly in the table (not in a separate chain). What must a delete-all-matching-key operation do differently from a single-key delete, and why does this connect to the same scanning rule used for lookups?
A) Nothing different — a single scan-and-remove-first-match suffices for both
B) It must continue scanning (tombstoning each match) until it reaches a truly empty slot, not just the first free-looking slot, because duplicates can be scattered across the whole probe sequence and a truly empty slot is the only reliable signal that no more instances exist
C) It must rehash the entire table before deleting any instance
D) It must convert all duplicates into a cuckoo-hashed sub-table first

**VH5.** The YugabyteDB talk describes a query that is fast on single-node Postgres but up to "100 times worse" after naive distribution, even though the SQL and row counts are identical. Using this lecture's own storage-hierarchy reasoning (not the talk's wording), explain the root cause.
A) Distributed systems always have slower CPUs than single-node systems
B) Fetching rows over a network has a latency cost roughly analogous to random disk I/O versus the near-memory-speed cost of a local sequential fetch — the same order-of-magnitude access-cost gap this course has used since Lecture 3, just moved up one level from disk-vs-memory to network-vs-local-disk
C) SQL queries are parsed more slowly on distributed systems
D) Postgres's query planner cannot run at all on a distributed cluster
