---
title: "Lecture 7 — Database Hash Tables"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 7
tags: [book-notes, databases, hash-tables, access-methods, course-notes, cmu-db]
status: done
---

# Lecture 7 — Database Hash Tables

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 7: "Database Hash Tables ✸ YugabyteDB Database Talk." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University, covering the core hash-table material (0:00–1:07:55). This lecture is flagged as a **"Database Talk"**: it includes an invited guest segment (1:07:55–1:19:26) from **Karthik Ranganathan**, co-founder of **YugabyteDB** (a distributed, Postgres-compatible database), who presents YugabyteDB's architecture and design philosophy. Video: [YouTube](https://www.youtube.com/watch?v=nuNW8IfgPNU&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=7), published 19 Sept 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:20:31. Fetched via full transcript extraction (YouTube's own auto-generated captions, accessed directly from the page's text-track data) on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A database hash table is really a combination of three independent choices — a fast, low-collision hash function, a collision-resolution scheme (static: linear probing or cuckoo hashing; dynamic: chained, extendible, or linear hashing), and a storage layout backed by the buffer pool — and the "best" combination (usually simple linear probing with tombstones) wins specifically because database systems care about the *constants* hidden inside a textbook's "O(1)", not just the asymptotic complexity.

## Why this matters
Lecture 6 wrapped up the storage-layer arc (files → pages → buffer pool → column stores). Starting here, the course moves up the stack to **access methods** — the data structures that let the execution engine actually find data inside pages, rather than scanning everything. This is the first of two lectures on access methods: hash tables (unordered, this lecture) and trees/B+Trees (ordered, next lecture, Lecture 8). Hash tables aren't just for table indexes — the lecture explicitly calls out that they also back the DBMS's internal catalog/metadata, the page directory, hash joins' temporary build tables (spillable to disk via the buffer pool), and are the reason systems don't just reach for `std::unordered_map`/Java's `HashMap`: off-the-shelf hash tables are backed by `malloc`, not the buffer pool, so they vanish on crash and aren't subject to the system's own memory/eviction control.

## Direct quotes from the source
> [!quote] On why database systems care about constants, not just Big-O
> "In the database world, we do care about these constants. And even though it is O(1), there's going to be a big difference in performance based on how you actually implement these things... in the database world, we care about constants because at the end of the day, that's going to equal money." (8:15–9:09)

> [!quote] On why off-the-shelf hash tables aren't good enough
> "You're a buffer pool manager in project one. You guys are using what? STL unordered map or something, right? Well, again, if you crash, what happens? That map is gone." (17:44–17:56)

> [!quote] On what the DBMS does and doesn't need from a hash function
> "We don't care about any cryptographic properties of this hash function and we don't care about the hash being reversible... This is all for the internals of the database system. We're not leaking any information on the outside." (15:44–16:21)

> [!quote] On why naive physical deletion breaks linear probing
> "If now something wants to do a lookup on D... it's going to see an empty slot right away and think that nothing's there and we're screwed." (31:50–32:17)

> [!quote] On why cuckoo hashing, despite its O(1) worst-case guarantee, loses to linear probing in practice
> "It's slower than a linear pro[be] hash table because linear probing is so simple that you can rip through it quickly. So very few systems do this." (46:43–46:54)

> [!quote] Karthik Ranganathan (YugabyteDB) on the company's core thesis
> "Building cloud-native applications is not about SQL and NoSQL. It's about relaxing constraints and driving value by going faster in certain types of scenarios." (1:12:47–1:13:07)

## The chapter in full (so you never need to go back to the source)

### 1. Where hash tables fit, and why not just use the STL/stdlib (0:00–6:36)
This lecture starts the "access methods" layer — the API the execution engine uses to get data out of buffer-pool pages. Two categories of data structures will be covered over two lectures: **hash tables** (unordered, this week) and **trees** (ordered, next week). The course needs *both*, because it will use these structures for more than table indexes: the **internal catalog/metadata**, the **page directory** (itself a hash table mapping page IDs to physical locations — from Lecture 3), **index-organized storage** (tuples stored directly in a tree's leaf nodes), and **temporary storage during query execution** — specifically, building a hash table for a hash join, populating it, probing it, and throwing it away, where the table may need to spill to disk via the buffer pool if it's larger than available memory.

The reason not to use an off-the-shelf library (STL, Java's `HashMap`, Abseil, Folly) is that none of these are backed by the buffer pool: they're allocated via `malloc`, live in ephemeral OS memory, vanish on crash, and the OS — not the DBMS — decides when they get paged out and thrash. The DBMS wants full control over this, which is exactly the problem the buffer pool (Lecture 4) was built to solve. For today's and next Monday's lecture, concurrency is explicitly set aside — single-threaded access is assumed, with latching covered in a later dedicated lecture — because there's a separate, higher-level correctness question (what should concurrent inserts/deletes/reads even *mean*) the course isn't ready to answer yet.

### 2. What a hash table actually is, as three separable parts (6:36–14:17)
A hash table is an unordered associative array (key → value) with average-case **O(1)** time complexity and **O(n)** space complexity (n = expected number of keys, though systems often over-allocate, e.g. 2n, to delay resizing). Worst case is O(n) — a full linear scan. The lecture is explicit that **O(1) is not good enough information on its own**: a hash function that takes 100ms to compute is still "O(1)," but at a billion lookups, that's a real, compounding cost in money and latency compared to a 1ms hash function — hence the "we care about constants" theme.

A hash table is the composition of three pieces that are each independently swappable:
1. **Hash function** — maps an arbitrary-length key to a fixed-length integer (32- or 64-bit), trading off speed against collision rate.
2. **Hashing scheme** — the protocol for resolving collisions (two keys landing on the same slot).
3. **Storage** — where the slots/buckets actually live (in this course: buffer-pool pages).

### 3. Hash functions: what the DBMS needs, and what it explicitly doesn't (14:17–19:54)
The lecture deliberately narrows the scope: a database hash function needs to be a **fast, low-collision one-way function** from an arbitrary byte array to a fixed-size integer. It explicitly does **not** need cryptographic properties, reversibility, or resistance to adversarial/DoS attack — because these hash values never leave the DBMS's internals; they're not exposed to the outside world the way, say, a password hash would be. The fastest possible hash function (return a constant) has a useless 100% collision rate; a theoretical "perfect hash" (one pass to guarantee zero collisions, then a second hash table just to look up where things ended up) is impractical outside special cases (e.g. a small, fully-known key space where a direct lookup table can substitute for hashing entirely — Pavlo notes no real system does this).

In practice, the choice is purely empirical and has shifted over roughly 20 years: **MurmurHash** (2008, posted by an individual developer, widely adopted afterward) kicked off a resurgence of interest in fast non-cryptographic hashing for data systems; most current systems use **xxHash** or **xxHash3**; the newest state-of-the-art by raw speed is **RapidHash**, but as of this lecture no production data system had adopted it yet (too new — Pavlo notes CMU's own survey of open-source systems' GitHub repos found zero adopters). The takeaway for a practitioner: don't write your own hash function; pick a well-benchmarked off-the-shelf one (xxHash is the safe current default) and move on — the lecture spends almost no time on the internals of *how* these functions work, because that's a different course's problem.

### 4. Static hashing scheme 1 — Linear probe hashing / open addressing (20:06–39:48)
**Static hashing** means the number of slots is fixed at allocation time; the table cannot grow or shrink without a full, expensive resize. **Linear probing** is the simplest and, despite that simplicity (or because of it), the single most widely used scheme in practice — "simple is actually better" here, outperforming fancier alternatives (Robin Hood hashing, hopscotch hashing, cuckoo hashing) covered later or in the advanced course (15-721).

Linear probing is a form of **open addressing**: a key's location is not fixed — the hash function gives only a *starting point*, and the actual slot may be elsewhere after collision resolution, so a lookup may have to scan. Mechanics:
- **Insert**: hash the key mod the number of slots N to get a starting slot. If occupied, scan forward one slot at a time (wrapping around) until a free slot is found; insert there. Track the starting slot to detect/avoid an infinite loop if the table is full.
- **Lookup**: identical scan — start at the hashed slot, compare keys, and keep scanning until either the key is found or a genuinely *empty* slot is hit (which proves the key isn't present, since if it were, it would have been seen during the scan before reaching that empty slot).
- **Fixed-length values** can be stored inline in the slot itself (optionally alongside the key's hash, trading space for faster comparisons). **Variable-length or large values** can't be inlined (doing so would break the slot-array's fixed-stride addressing), so the slot instead stores a fixed-length pointer/record ID to the real data elsewhere (e.g. a temp page for a hash join, or the tuple's actual record ID for a table index). An optimization here is the same **"German strings"** trick from Lecture 3: store a short prefix of a variable-length key inline alongside the pointer, so a prefix-match can often avoid following the pointer at all.
- **Load factor** = occupied slots / total slots. Once it crosses a threshold, the table must halt operations, take a global latch, allocate a table twice the size, and rehash every key into it — "that sucks, that's really slow" — which is exactly why systems typically over-allocate up front, and some let the load factor run close to 100% before paying that cost.

**Deletion is the subtle part.** Naively removing a key (just clearing its slot) is a correctness bug: it can make a *later-inserted* key — one that probed past the deleted key's original slot because that slot was occupied at insert time — invisible to future lookups, because the lookup scan now stops early at the newly-emptied slot, concluding the key isn't present when it actually is. The fix is **tombstones**: mark a deleted slot as "logically empty but keep scanning past it," rather than truly empty. Tombstones are typically tracked as a compact bitmap in the page header (not stored inline per-slot, to preserve alignment), and get periodically reclaimed by a background garbage-collection/rehashing pass, the same mechanism used for resizing. A tombstone slot can also be reused directly by a future insert. Updates are simpler: scan to find the key, and overwrite in place (no relocation needed) — the lecture notes the operations that actually matter here are insert, delete, and get (not update, which it treats as out of scope for this discussion). For non-unique keys, most systems just store duplicate key entries directly in the table (rather than a separate structure above it) and scan until hitting the first truly-free slot to know they've seen every duplicate.

As a real-world aside: ClickHouse is cited as running ~20 different specialized hash table implementations internally, split by key type (strings, integers, large strings, etc.) — specialization pays off enough in a high-performance system that one generic hash table isn't considered good enough.

### 5. Static hashing scheme 2 — Cuckoo hashing (39:48–47:01)
Cuckoo hashing breaks the "one hash function, one candidate slot" model: it uses **two (or more) independent hash functions**, so a key has multiple candidate slots, and which slot it actually ends up in can change over its lifetime. The payoff is **guaranteed O(1) worst-case lookups and deletes** — a lookup checks at most k candidate slots (k = number of hash functions) and is done; it either finds the key in one of those slots or knows for certain it doesn't exist, with no scanning.

Insertion is where the cost shows up, and where the scheme gets its name (after the cuckoo bird's nest-parasitism habit): hash the key with the first function; if that slot is free, done. If occupied, **evict the current occupant** ("steal their location, kick them out"), place the new key there, then take the evicted key and try *its* alternate hash locations the same way — potentially triggering a chain of evictions. If this process cycles (detectable by tracking where the chain started), there's no way out except resizing/rehashing the whole table — "no free lunch." The number of hash functions to use is a studied trade-off (more functions reduce cycling risk but cost more per lookup/insert); the lecture cites CMU's own libcuckoo (by Dave Andersen) as a well-regarded open-source implementation, which defaults to six hash functions.

Despite the attractive worst-case guarantee, **cuckoo hashing is rarely used in practice**, because linear probing's raw simplicity makes it faster in the common case — "very few systems do this." This is a recurring theme of the lecture: asymptotic guarantees don't automatically translate into being the right engineering choice once real constant factors are measured.

### 6. Dynamic hashing scheme 1 — Chained hashing (47:01–51:06)
**Dynamic hashing** schemes can grow and shrink incrementally as the key count changes, instead of requiring an all-or-nothing resize. **Chained hashing** is the scheme behind Java's `HashMap` (and conceptually similar to what many standard libraries provide): a bucket-pointer array, where each bucket points to a chain (linked list, or in a DBMS, a chain of pages) of entries that hashed to it. It's effectively a "partitioned" version of linear probing — collisions still require a scan, but only within that one bucket's chain, not the whole table. A lookup filter (e.g. a **Bloom filter** — covered in depth the following week — placed at the bucket-pointer level) can let the system skip the scan entirely when it can prove a key definitely isn't in that chain, at the cost of occasional false positives (never false negatives).

### 7. Dynamic hashing scheme 2 — Extendible hashing (51:06–1:02:04)
Extendible hashing builds on chained hashing by **capping chain length at one bucket**: when a bucket overflows, instead of letting its chain grow unbounded, the bucket is **split**, redistributing its keys using one additional bit of the hash value. The trick that makes this cheap is a **directory of bucket pointers** where multiple directory slots can point to the *same* physical bucket — so growing the directory (doubling it, to add one more addressing bit) is a small, local operation, not a rehash of the whole table.

Mechanics: each bucket tracks a **local bit count** (how many hash bits were needed to find it); the table has one **global bit count** (how many bits the directory currently uses to route lookups). A lookup takes the global-bit-count-many most-significant bits of the key's hash, follows the directory pointer for that bit pattern, and lands in the right bucket directly — no scanning across buckets. On overflow, only the directory doubles and the *overflowing* bucket is split and rehashed using one more bit; buckets that weren't touched keep multiple directory entries pointing at them until some later split actually separates them. This is a genuinely small, local, buffer-pool-friendly operation — one new page allocated, one existing page read and rewritten — not a global table rebuild. A pathological case the lecture flags explicitly: if a huge fraction of rows share the exact same key value (e.g. a billion-row column where every row = 1), extendible hashing's directory can grow without the actual data ever spreading out, which is "terrible" and must simply be avoided by the schema/workload, not solved by the data structure.

Extendible hashing is comparatively niche in production: the lecture cites GDBM (an embedded key-value store) and AsterixDB (a UC Irvine big-data system whose techniques were absorbed into Couchbase) as real users, but it is not widely used elsewhere.

### 8. Dynamic hashing scheme 3 — Linear hashing (1:02:04–1:07:47)
Linear hashing is the scheme the lecture spends the most time on among the dynamic options, and — confusingly, by name only — is unrelated to "linear **probe** hashing" from §4. It is what Postgres uses internally (Pavlo refers to it as "dyna hash" / "dynamic hash table"); the implementation traces back to Postgres's own creator, Michael Stonebraker's students at Berkeley in the late 1980s, was later reused in Berkeley DB (acquired by Oracle in 2006), and is also used internally by DynamoDB.

The key difference from extendible hashing: on overflow, **the bucket that gets split is not necessarily the bucket that overflowed**. A dedicated **split pointer** tracks which bucket is next in line to be split, independent of where the actual overflow occurred. Mechanics, walked through with a worked example (buckets start as a power of two, here 4):
1. A lookup/insert hashes the key mod the *current* bucket count to find a candidate bucket, then does a normal linear scan within that bucket's chain.
2. When any bucket overflows, the table splits whatever bucket the **split pointer** currently points at (not the overflowing one) — doubling that bucket's addressing by (conceptually) adding one more slot to the bucket-pointer array and rehashing that bucket's keys mod *double* the original bucket count. The split pointer then advances to the next bucket.
3. Because the global modulus has effectively doubled for buckets below the split pointer but not yet for buckets above it, a lookup first checks whether its candidate bucket is *below* the split pointer; if so, the key may have moved during a split, so the lookup must re-hash using the new (doubled) modulus to find its real current location.
4. Over enough splits, every bucket eventually gets split exactly once per doubling round, and the table "evens out" into a balanced structure — the apparent oddness of "split the wrong bucket" washes out because the split pointer will eventually reach (and split) the bucket that actually overflowed, if it hasn't already by the time that happens again.

A student live-questions whether it would be cheaper to just merge/redirect a bucket instead of allocating a wholly new split — Pavlo's answer is the recurring systems-level point of the whole lecture: this isn't an in-memory algorithms exercise; the bucket you'd want to merge may be an out-of-memory disk page, so "just redirect it" still means a real page read + a real page write, and the straightforward split is not meaningfully more expensive than the proposed shortcut.

### 9. YugabyteDB Database Talk — guest speaker Karthik Ranganathan (1:07:55–1:19:26)
**Karthik Ranganathan**, co-founder of **YugabyteDB** (then ~10 years into the company), presented the system's architecture and philosophy. YugabyteDB takes Postgres's actual source code and makes it a **distributed, cloud-native, Apache 2.0 open-source database**, aimed at business-critical, multi-region, resilience/scalability-sensitive workloads (the talk cites India's National Payment Corporation — all Indian mobile payments — as a production user). Ranganathan frames the company's thesis as occupying the intersection of two axes most databases sit on only one side of: how much they reuse/benefit from ongoing **Postgres innovation** (y-axis) versus how **cloud-native** (shared-nothing, horizontally scalable, geo-resilient) their architecture is (x-axis) — most databases are strong on one axis but not both, and YugabyteDB's bet is to be strong on both simultaneously by literally reusing Postgres's query-processing layer.

**Architecturally**: Postgres's query-processing engine (made stateless, able to run on any node) is kept as-is; Postgres's own storage engine is replaced with YugabyteDB's own **distributed, replicated, transactional storage layer**, which must present data back to the Postgres query layer in the exact tuple format Postgres expects. The naive version of this (pull all needed rows to one node, then let Postgres's engine process them) works correctly but performs badly, so the real engineering effort goes into **pushing operations down** to wherever the data actually lives, minimizing what crosses the network. A second deliberate architectural choice: YugabyteDB's storage engine is **log-structured** (good for SSDs, echoing Lecture 5's LSM material), whereas Postgres's own cost-based query optimizer is tightly coupled to Postgres's own B-tree-oriented on-disk assumptions — reconciling the optimizer's assumptions with a different underlying storage engine has been, in Ranganathan's words, "almost a two-year journey."

**The small-query performance trap**: a query that's fast on a single-node Postgres instance (fetch 1,000 rows locally, filter to 1, return — microsecond-scale local disk access) can become dramatically slower once naively distributed, because the same 1,000-row fetch now crosses the network to multiple shards (millisecond-scale per hop instead of microsecond-scale), even though the *logical* query is identical and the user has no visibility into why "a simple query that ran fine on my laptop" is now "100x worse." YugabyteDB's response is an adaptive framework (built using the academic **TACO** framework) that estimates, for a given query, how often YugabyteDB's planner would pick the same plan Postgres's single-node optimizer would — explicitly measuring and tuning for the case where distribution overhead should be avoided, not just the case where it pays off. On strategy, Ranganathan is explicit that **YugabyteDB deliberately avoided inventing a new API**: the market lesson from his prior time at Meta was that cloud-native adoption isn't fundamentally a "SQL vs. NoSQL" API question but a question of relaxing which constraints buy the most speed for a given workload — hence building on existing, well-understood APIs (Postgres-compatible, plus an earlier Cassandra-compatible API) rather than asking developers to learn something unfamiliar. The talk closes noting future work on connection pooling, sharding of vector indexes, and new index types (e.g. BM25), and that several of Pavlo's own CMU students have interned at YugabyteDB.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Hash table (3 parts) | Hash function + hashing/collision-resolution scheme + storage location, independently swappable |
| Static hashing | Number of slots fixed at allocation; growing requires a full, expensive rebuild |
| Dynamic hashing | Hash table structure that grows/shrinks incrementally as key count changes |
| Hash function (DB context) | Fast, low-collision map from arbitrary bytes → fixed-size int; no crypto/reversibility/DoS-resistance needed |
| xxHash / xxHash3 | Current default production hash function family for data systems (successor to 2008's MurmurHash) |
| Open addressing | A key's slot isn't fixed; lookup/insert may probe multiple candidate slots |
| Linear probe hashing | Static, open-addressing scheme: on collision, scan forward to the next free slot; simplest and most widely used |
| Load factor | Occupied slots / total slots; crossing a threshold triggers an expensive full resize |
| Tombstone | Marker left by delete that says "logically empty, keep scanning" — fixes the naive-delete lookup bug |
| Cuckoo hashing | Static, open-addressing, multi-hash-function scheme: O(1) worst-case lookup, but evict-and-relocate on insert can cycle |
| Chained hashing | Dynamic scheme (Java HashMap-style): bucket-pointer array, each bucket points to an unbounded chain |
| Extendible hashing | Dynamic scheme: caps chains at one bucket by splitting on overflow; directory doubles, multiple slots may share one bucket |
| Linear hashing | Dynamic scheme (used by Postgres, Berkeley DB, DynamoDB): split pointer decides which bucket splits next, independent of which bucket overflowed |
| German strings | Storing a short inline prefix of a variable-length value alongside its pointer, to skip following the pointer on prefix mismatches |
| Bloom filter | Probabilistic set-membership structure (no false negatives, possible false positives) used to skip a bucket scan early |
| Record ID (RID) | Fixed-length pointer (page ID + slot/offset) a hash table stores instead of inlining a large/variable-length value |

## Explain it simply (the Feynman test)
Imagine a huge wall of numbered mailboxes (the hash table's slots). To decide which mailbox a letter (your key) goes in, you run its name through a simple formula (the hash function) that spits out a mailbox number. If that mailbox is already stuffed with someone else's letter (a collision), you have two basic choices, and this lecture is really just a tour of those choices:

- **Linear probing**: walk to the very next mailbox, and the next, and the next, until you find an empty one, and stick your letter there. Simple, and because you're always walking in one direction, it's fast to do in bulk. The catch: if you ever *remove* a letter by simply emptying a mailbox, later searchers might stop looking too early and wrongly conclude a letter three mailboxes down doesn't exist — so instead you leave a little "SOMETHING USED TO BE HERE, KEEP WALKING" flag (a tombstone) rather than truly emptying it.
- **Cuckoo hashing**: give every letter *two* possible mailbox numbers (from two different formulas). If both are full, you literally yank the letter out of one mailbox, put your letter there instead, and now the evicted letter has to go find a home at *its* second possible mailbox — which might evict yet another letter, like a chain of people being bumped from musical chairs. You're guaranteed that any letter is in one of exactly two mailboxes (fast to check), but shoving someone else's mail around to make room is more work than just walking to the next empty box.

For a growing wall of mailboxes (dynamic hashing), **extendible hashing** is like a phone book's table of contents that only needs to get slightly more detailed (one more digit) each time a section gets too crowded, instead of reprinting the whole phone book — and multiple table-of-contents entries can point at the same still-small section until it actually needs splitting. **Linear hashing** is similar but quirkier: instead of always expanding whichever section just got crowded, it expands sections in a fixed round-robin order — so sometimes you expand a section that wasn't even the one causing trouble, trusting that its turn will come around soon enough that things stay balanced overall, while avoiding the cost of deciding "which section is the real problem" on every single overflow.

## First-principles breakdown

**Central claim**: "In a database system, Big-O notation alone is insufficient to choose a hash table design — the constant factors inside 'O(1)' are the actual deciding variable, and this is why linear probing (not cuckoo hashing, despite its better worst-case guarantee) dominates in practice."

1. **Plain restatement**: two algorithms can have identical asymptotic complexity (O(1) average lookup) and still differ by a large, economically meaningful multiplier in actual wall-clock cost, because Big-O deliberately discards exactly the information (cache behavior, number of memory accesses, branch complexity) that determines real throughput at scale.
2. **Ground truths this depends on**: (a) at database scale, operation counts are enormous (the lecture's own example: a billion lookups), so even a small per-operation constant-factor difference compounds into real, measurable cost (latency, hardware spend, i.e. "money"); (b) memory/disk access patterns are not uniform-cost in real hardware (this is the same storage-hierarchy argument from Lecture 3) — linear probing's sequential scan pattern is cache- and prefetcher-friendly, while cuckoo hashing's two-hash-function design causes two effectively-random memory probes per lookup, which independent benchmarking (cited in the community-perspective section below) confirms costs real, measurable throughput versus linear probing, not just asymptotic slack.
3. **Empirical vs. asserted**: this is directly testable and, per the community research below, has actually been tested — published benchmarks find cuckoo hashing roughly 20–30% slower than linear probing in common configurations, and only pulls ahead at extreme load factors (≥90%) that are "prohibitively expensive to maintain in practice" for other reasons. So the lecture's claim isn't merely Pavlo's design taste; it's an empirically confirmed trade-off, not an anecdote.
4. **Rebuilt plainly**: choosing a hash table design in a real system is not "which one has the best worst-case Big-O" — it's "which one has the lowest expected cost per operation, measured in actual memory accesses and cache behavior, at the load factors and workload shape I actually expect." Worst-case guarantees matter only when the cost of an occasional bad case (e.g. a long linear-probe scan) is less tolerable than the average-case cost of a fancier scheme — which is why cuckoo hashing is still worth knowing about for latency-SLA-bound real-time systems, even though it loses on raw average throughput.
5. **Boundary conditions this reveals**: the "simple wins" conclusion is itself workload-dependent, not universal — it assumes a reasonably good hash function (low collision rate) and a load factor kept well below saturation; the lecture's own pathological example (a billion identical keys) breaks every scheme discussed, static or dynamic, because the problem is in the *key distribution*, not the data structure. Any claim that one scheme is "better" implicitly assumes a workload where the key distribution is close to uniform — stated or not.

## Visual representation

### Static hashing: chained vs. open-addressing (linear probe + cuckoo)
```mermaid
flowchart TD
    subgraph Chained["Chained hashing (dynamic) — for contrast"]
        CB[Bucket pointer array] --> C0["bucket 0 → A → C (linked chain)"]
        CB --> C1["bucket 1 → B"]
    end

    subgraph LinearProbe["Linear probe hashing (static, open addressing)"]
        LP0["slot 0: A1"] --> LP1["slot 1: B1"]
        LP1 --> LP2["slot 2: C1 (collided with A1, scanned to here)"]
        LP2 --> LP3["slot 3: D1 (collided with C1, scanned to here)"]
        LP3 --> LP4["slot 4: empty"]
    end

    subgraph Cuckoo["Cuckoo hashing (static, open addressing, 2 hash fns)"]
        K1["insert C2: h1(C2)=slot occupied by A2"] --> K2["evict A2, place C2"]
        K2 --> K3["rehash A2 with h2(A2) → free slot"]
        K3 --> K4["done: A2, B2, C2 each in one of 2 candidate slots"]
    end
```

### Extendible hashing: directory doubling on overflow
```mermaid
flowchart TD
    subgraph Before["Before split — global depth 2"]
        D1["dir[00] (local=1)"] --> BA["Bucket A"]
        D2["dir[01] (local=1)"] --> BA
        D3["dir[10] (local=2)"] --> BB["Bucket B (full)"]
        D4["dir[11] (local=2)"] --> BC["Bucket C"]
    end

    Overflow["Insert into Bucket B → overflow"] --> Double["Double directory: global depth 3"]

    subgraph After["After split — global depth 3"]
        E1["dir[000] (local=1)"] --> BA2["Bucket A (untouched)"]
        E2["dir[001] (local=1)"] --> BA2
        E3["dir[010] (local=1)"] --> BA2
        E4["dir[011] (local=1)"] --> BA2
        E5["dir[100] (local=3)"] --> BB1["Bucket B1 (split result)"]
        E6["dir[101] (local=3)"] --> BB2["Bucket B2 (split result)"]
        E7["dir[110] (local=2)"] --> BC2["Bucket C (untouched)"]
        E8["dir[111] (local=2)"] --> BC2
    end

    Double --> After
```
Only the overflowing bucket (B) is actually read, split, and rewritten — Bucket A and Bucket C's *pages* are never touched, even though their directory entries double in count. This is the concrete mechanism behind "the blast radius stays local," the same pattern Lecture 3 showed for slotted pages.

## Worked example — built directly in your vault
Built `Examples/Lecture7-hash-table-collision-traces.py`: a runnable, self-checking (via `assert`) Python trace of (1) linear probe hashing — insert a 6-key collision chain (`A1..F1`), then delete a key two ways, demonstrating concretely that a naive physical delete makes a later-inserted key silently unfindable, and that a tombstone fixes it; and (2) cuckoo hashing — insert 3 keys (`A2,B2,C2`) engineered to force the exact "C evicts B, B evicts A" eviction chain Pavlo draws on the whiteboard, then confirm every key is still reachable in at most 2 probes. Extendible hashing and linear hashing are deliberately left as diagrams rather than toy code — their defining property (incremental, buffer-pool-backed page splits) isn't meaningfully demonstrated by an in-memory Python list, so the Mermaid diagram above is the more honest artifact for those two.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB day to day — you will almost never implement a hash table yourself, but this lecture explains the reasoning behind choices you can observe in the systems you already operate:

1. **Postgres hash indexes**: Postgres's `CREATE INDEX ... USING HASH` is a real, production-usable (crash-safe since Postgres 10) equality-only index — directly the static-hashing idea from §4, minus the dynamic-resize story (Postgres's hash index does support incremental growth internally, closer to §8's linear hashing). Per current community guidance (below), default to a B-tree unless you have a specific, measured reason (very long keys, pure equality, no range/sort/uniqueness needs) to reach for hash.
2. **MongoDB's internal hashed sharding**: MongoDB's "hashed shard key" strategy is a direct, real-world application of §2's "hash function's whole job is to spread keys evenly" — choosing a hashed shard key specifically to avoid the kind of pathological key skew the lecture's "billion identical keys" example warns about.
3. **Oracle's internal metadata/catalog structures and your own JPA caches**: the lecture's "don't use STL/your language's default hash map for anything that must survive a crash" warning maps directly onto any in-process cache (Caffeine, Guava, a raw `HashMap`) you use in front of Oracle/Mongo — know explicitly which caches are allowed to vanish on restart versus which need to be backed by something durable.
4. **Diagnosing "why did my distributed query get so much slower"**: the YugabyteDB talk's small-query-over-the-network trap (§9) is a directly transferable mental model for diagnosing a query that was fast on a single-node Postgres/Oracle instance and became dramatically slower after sharding/distribution — check whether the plan is fetching many rows across a network hop to filter down to few, the exact pattern Ranganathan describes.
5. **Hash joins**: if you ever look at an `EXPLAIN` plan and see a hash join's build/probe phase spilling to disk, that's §1's "hash table backed by the buffer pool so it can spill" mechanism showing up directly in a real execution plan.

Checklist for this week:
- [ ] Find one place in a system you own where an in-memory hash map/cache is standing in for something that should survive a crash (or confirm none exist) — the lecture's buffer-pool-manager warning (§1) applied literally to your own code.
- [ ] If you maintain any Postgres tables, check whether any existing index was created `USING HASH` and verify it's actually equality-only, no-ORDER-BY, no-uniqueness-constraint — the Postgres community research below says this is commonly done by mistake.
- [ ] Run `Examples/Lecture7-hash-table-collision-traces.py` and read through the tombstone-bug assertion failure/success by hand before trusting it as reference.

## What the source doesn't tell you — community perspective (2024–2026)
- **Postgres's own community consensus: hash indexes are a narrow niche, not a default.** Multiple independent 2026 benchmarks and guides agree: Postgres hash indexes have been crash-safe/WAL-logged and replicated since Postgres 10 (removing the old "never use them" caveat), and they can be smaller than an equivalent B-tree for very long keys (UUIDs, tokens, URLs) because they store only a fixed-size hash, not the key itself — but they support equality only (no ranges, no `ORDER BY`, no uniqueness enforcement), and real benchmarks find the raw lookup-speed advantage over a B-tree is single-digit percent at best, "rarely worth it" given B-tree's flexibility. *(Sources: [BigData Boutique — Choosing the Right Index for Every Query](https://bigdataboutique.com/blog/postgresql-indexes-best-practices); [dev.to — Pick the Right Postgres Index in 90 Seconds](https://dev.to/gabrielanhaia/pick-the-right-postgres-index-in-90-seconds-b-tree-gin-gist-brin-hash-2okn))*
- **Cuckoo hashing's real-world slowdown versus linear probing is independently confirmed, and quantified.** Wikipedia's own "Cuckoo hashing" article states it is "about 20–30% slower than linear probing... because cuckoo hashing often causes two cache misses per search... while linear probing usually causes only one cache miss per search" — directly substantiating the lecture's unquantified "it's slower... very few systems do this" claim with a specific number and a specific mechanism (cache misses, not just instruction count). A separate RDMA-focused systems paper found linear probing achieves up to 2.8× the throughput of cuckoo hashing in networked (not just local-memory) settings, and that cuckoo only wins at load factors ≥90% that are themselves "prohibitively expensive to maintain in practice." *(Sources: [Wikipedia — Cuckoo hashing, "Practice"](https://en.wikipedia.org/wiki/Cuckoo_hashing); [Efficient Usage of One-Sided RDMA for Linear Probing, NSF/PAR](https://par.nsf.gov/servlets/purl/10277026))*
- **The lecture doesn't mention Robin Hood hashing's specific niche, which recent surveys call out directly.** Robin Hood hashing (a linear-probing variant that minimizes variance in probe distance by having "richer" entries yield their slot to "poorer" ones) is specifically noted as efficient for write-heavy and high-unsuccessful-lookup workloads — a more targeted claim than the lecture's brief mention of it as one of several "fancier" alternatives — though the same survey notes a direct empirical comparison found plain linear probing still outperforms both Robin Hood and quadratic probing when the load factor is tuned appropriately. *(Source: [Can Learned Models Replace Hash Functions?, VLDB 2023](https://www.vldb.org/pvldb/vol16/p532-sabek.pdf))*

## Deeper commentary — how this applies to your setup specifically
Given your Spring/JPA + Oracle/MongoDB background, the single most transferable idea from this lecture is treating "what's the real constant factor, not just the complexity class" as a standing diagnostic question — the same discipline Lecture 3 taught for storage layout applies here to access methods. The YugabyteDB talk's small-query-over-distribution trap (§9) is worth internalizing specifically if your org is evaluating a distributed-SQL migration (Yugabyte, CockroachDB, Spanner-likes): a query that "ran fine on my laptop" against single-node Postgres/Oracle can regress badly post-sharding for reasons that have nothing to do with the SQL itself, and everything to do with how many network hops the same logical row-fetch now costs — exactly the diagnostic lens the real-world implementation guide above points at. On the hash-index question specifically: if you've ever reached for a Postgres hash index assuming "O(1) must beat a B-tree's O(log n)," the community research above is a direct, concrete correction — worth auditing any such index in your own schemas.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production system you own.
- [ ] Before Lecture 8 (B+Trees), make sure you can explain, from memory, why linear probing beats cuckoo hashing in practice despite a worse worst-case guarantee — this is the lecture's central first-principles lesson and recurs as a design pattern throughout the course.
- [ ] Read `Examples/Lecture7-hash-table-collision-traces.py` and trace the tombstone-bug scenario by hand before relying on it as reference.

## Questions / things to decide for your own vault
- Whether to build a small runnable extendible-hashing/linear-hashing simulator (unlike linear probing/cuckoo, these are genuinely page-/buffer-pool-shaped, so a faithful toy would need at least a mock buffer pool, not just a Python list) once Lecture 8's B+Tree material is also covered, since both are "incremental resize of a disk-backed structure" problems worth comparing side by side.
- Whether to add a cross-link from this note to [[Lecture 3 - Database Storage Files Pages Tuples]] for the German-strings and record-ID concepts, which this lecture directly reuses rather than re-deriving.

## Practice
- Exercises: [[Lecture 7 - Exercises]] · Answers: [[Lecture 7 - Exercises - Answers]]
- Quiz: [[Lecture 7 - Quiz]] · Answers: [[Lecture 7 - Quiz - Answers]]
- First-principles assignments: [[Lecture 7 - First-Principles Assignments]] · Answers: [[Lecture 7 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture7` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [BigData Boutique — Choosing the Right Index for Every Query](https://bigdataboutique.com/blog/postgresql-indexes-best-practices) — Postgres hash index crash-safety history and when it's actually worth using
- [dev.to — Pick the Right Postgres Index in 90 Seconds](https://dev.to/gabrielanhaia/pick-the-right-postgres-index-in-90-seconds-b-tree-gin-gist-brin-hash-2okn) — trade matrix confirming hash indexes are "rarely worth it" versus B-tree
- [Wikipedia — Cuckoo hashing, "Practice" section](https://en.wikipedia.org/wiki/Cuckoo_hashing) — quantified 20–30% real-world slowdown vs. linear probing and the cache-miss mechanism behind it
- [Efficient Usage of One-Sided RDMA for Linear Probing (NSF/PAR)](https://par.nsf.gov/servlets/purl/10277026) — throughput benchmark showing linear probing's advantage over cuckoo hashing extends to networked/RDMA settings
- [Can Learned Models Replace Hash Functions? (VLDB 2023)](https://www.vldb.org/pvldb/vol16/p532-sabek.pdf) — Robin Hood hashing's specific niche and a direct empirical comparison against linear/quadratic probing
- [YugabyteDB](https://www.yugabyte.com) — the guest speaker's company, referenced throughout §9
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects

## Footnotes
[^1]: Fan, Bin; Andersen, David G.; Kaminsky, Michael. "Cuckoo hashing" open-source implementation — referenced by Pavlo at ~46:17–46:33 as the "best open source implementation of a cuckoo hash table," from CMU's own Dave Andersen, defaulting to six hash functions. No specific paper/repo URL was given in the transcript; the underlying academic technique is the original cuckoo hashing paper by Rasmus Pagh and Flemming Friis Rodler (2001/2004).
[^2]: Stonebraker, Michael, and students, UC Berkeley (late 1980s) — original implementation of the linear hashing scheme referenced by Pavlo at ~1:02:04–1:02:22 as Postgres's internal "dynamic hash table," later reused in Berkeley DB (acquired by Oracle, 2006).
[^3]: Fagin, Ronald; Nievergelt, Jurg; Pippenger, Nicholas; Strong, H. Raymond. "Extendible Hashing—A Fast Access Method for Dynamic Files" (1979) — the original academic source for the extendible hashing scheme described in §7; not directly cited by name in the transcript, but the standard reference for the technique as taught.

## Claude's pick — what I'd flag as most important
- The "we care about constants, not just Big-O" framing (§2, and the first-principles breakdown) is the single most reusable idea in this lecture — it directly explains why linear probing beats cuckoo hashing despite a worse asymptotic guarantee, and it's a lens that recurs constantly for the rest of the course (and in real systems work generally).
- The tombstone mechanism (§4) is worth internalizing as a standing pattern, not just a hash-table detail — "mark as logically-but-not-physically deleted, reclaim later" recurs in MVCC version chains (Lecture 20), log-structured compaction (Lecture 5), and B+Tree leaf deletion (Lecture 8).
- The YugabyteDB talk's small-query-over-distribution trap (§9) is the most directly actionable item for anyone evaluating a distributed-SQL migration — it reframes "why did this get so much slower after sharding" from a mystery into a specific, checkable hypothesis about network hops versus local disk access.

## Related
- Previous: [[Lecture 6 - Column-Store Databases]]
- Next: [[Lecture 8 - B+Trees]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
