---
title: "Lecture 9 — Parallel Hash Join Algorithms"
book: "[[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|CMU Advanced Database Systems (15-721, Spring 2024)]]"
chapter: 9
tags: [book-notes, database-systems, joins, parallelism, course-notes]
status: done
---

# Lecture 9 — Parallel Hash Join Algorithms

> [!cite] Source reference
> *CMU Advanced Database Systems (15-721, Spring 2024)*, Lecture S2024 #09: "Parallel Hash Join Algorithms." Instructor: Andy Pavlo, Carnegie Mellon University ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)). Video: [S2024 #09 - Parallel Hash Join Algorithms](https://www.youtube.com/watch?v=S40K8iGa8Ek), CMU Database Group channel, published 2 years ago, 5.1k+ views, 1:25:37 runtime. Slides/Notes: linked from [15721.courses.cs.cmu.edu/spring2024](https://15721.courses.cs.cmu.edu/spring2024/). Fetched (full transcript extracted) 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A parallel hash join is three phases — optional partition, build, probe — and almost every design decision in this lecture (radix partitioning, which hashing scheme, whether to partition at all) is really the same underlying tradeoff in different clothes: spend extra instructions and engineering complexity up front to buy better cache/NUMA locality and less cross-thread synchronization later, and the lecture's own benchmarks show that for most real workloads the "do nothing fancy" linear-probing hash table is good enough, because hash join is rarely more than 10-15% of total query time anyway.

## Why this matters
[[Lecture 8 - Query Scheduling and Coordination]] built the vocabulary this lecture assumes without re-explaining it: morsels, the pool-based (pull) task queue, and work stealing. That lecture's closing minutes (recapped here in Section 1) filled a gap it ran out of time for — dynamic scaling and work stealing as two independent, combinable mechanisms for handling stragglers — before this lecture pivots to the concrete operator that actually gets scheduled using those primitives: the **join**. Every "task" or "morsel" from Lecture 8 is, in this lecture, a chunk of a relation being partitioned, built into a hash table, or probed against one; the scheduler's job of deciding "what task runs where" is meaningless without an operator like hash join underneath it that can actually be split into independent, schedulable units. This lecture is also the direct technical foundation for the semester's hash-join paper assignment, and it sets up [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]] by explicitly scoping itself to **binary** joins (two relations at a time) and flagging multi-way joins — joining three or more relations in one pass — as next lecture's topic, useful specifically for graph workloads where it can beat a sequence of binary joins.

## Direct quotes from the source
> [!quote] On why hash join dominates over sort-merge and nested-loop join
> "hash join is almost always going to be preferable to everything else... nine times out of 10 or 99 times out of 100 you're going to want the hash join."

> [!quote] On hardware-oblivious vs. hardware-conscious design
> "Harbor oblivious... meaning like the algorithm doesn't know doesn't care about what the cache size is, the number of threads are, what the tlb size is... Harbor conscious is the opposite... I'm going to try to look at all the low-level... specifications about the hardware that I'm running on... and then have my algorithm make decisions."

> [!quote] On a real-world reversal of a Robin Hood hashing adoption
> "they're all happy, have this nice hash table, it's better than the chain hash table... but then there's this little blurb at the bottom... someone on Reddit told him, hey, you should try Robin Hood hashing... but then it turns out Robin Hood hashing made things worse... so they end up turning it off, reversing it."

> [!quote] On hash join's actual share of total query time
> "how much time in a real query is actually being spent on the hash join... it's basically 10% or less... and everything else is the rest of the query — like getting the data, reading the data in, doing any filtering, materializing the output."

> [!quote] On why the simplest hashing scheme often wins anyway
> "here's our vanilla off-the-shelf linear probing hash table and their thing is squeaking out a little bit better... why is [linear probing] better than literally Robin Hood and cuckoo? ...because it's so simple, right? That's the whole point of it — simple is better."

## The chapter in full (so you never need to go back to the source)

### 1. Recap: dynamic scaling and work stealing as independent mechanisms (0:00–3:58)
Pavlo closes out unfinished business from [[Lecture 8 - Query Scheduling and Coordination]]. Both single-node and distributed scheduling reduce to the same problem — the only new wrinkle distributed scheduling adds is network latency between nodes instead of assuming everything sits in one box, plus a choice of whether a scheduler pushes whole task bundles to a node and lets that node subdivide them internally (hierarchical) versus scheduling individual tasks directly. Two **independent, combinable** mechanisms for handling stragglers, not previously distinguished in Lecture 8:
- **Dynamic scaling**: recognizing, before a query starts, that it may need more tasks than available workers, and temporarily provisioning additional resources (horizontal scale-out) so the query finishes faster. Only practical in elastic (cloud) deployments — a single fixed on-prem box (as HyPer assumes) cannot do this, since hardware must be provisioned ahead of time. Snowflake's "flexible compute" is named as a concrete instance: a shared side-cluster all customers can occasionally borrow from at no extra charge.
- **Work stealing** (already covered in Lecture 8): a worker takes work from a peer rather than idling. The specific wrinkle added here is *where the stolen data comes from* — a worker could pull it directly from the peer it's stealing from, or go back to shared/distributed storage. Snowflake always goes back to remote storage specifically to avoid slowing down the straggler further; HyPer (everything in memory, single node) pulls directly from the peer's CPU/memory, since there's no separate remote store to fall back to.
Snowflake is explicitly named as doing *both* dynamic scaling and work stealing — they are not mutually exclusive.

### 2. Parallel joins: scope and binary vs. multi-way (3:58–6:05)
Today's focus: joins, "the most important... operator you would have in a relational database system," specifically how to run joins **in parallel** on a **single node**, assuming the data to be joined has already been placed where it's needed (a problem deliberately pushed up a layer, to the scheduler/placement logic already covered). The intro-course treatment of joins only analyzed page-read/write complexity for disk-resident data with no threads; this lecture adds two things the intro course didn't have: multiple cores, and the assumption that everything fits in memory. Scope is explicitly **binary joins** (two relations at a time) — multi-way joins (three or more relations joined in a single pass) are deferred to next lecture, with the lecture noting binary joins are typically faster for most queries, while multi-way joins would be the better choice specifically for graph workloads.

### 3. Hash join vs. sort-merge join: why hash wins (6:05–9:24)
Two algorithm families matter: hash join and sort-merge join (nested-loop join is dismissed outright as "almost always the worst thing to possibly do in an OLAP system," useful only for tables with roughly 10 tuples). Sort-merge join is explicitly **not taught this year** because most systems don't implement it — hash join wins 99% of the time, *unless* the data is already sorted on the join key, in which case sort-merge wins trivially. In a lakehouse/data-lake setting where files are written by some other, uncoordinated process, data is almost never pre-sorted *or* pre-partitioned on the join key, which is why the lecture treats hash join as the default to optimize. The semester's assigned paper on sort-merge-with-SIMD speedups is explicitly not emphasized; the lecture's focus is squarely on how to make hash join faster. The chapter's stated three-part plan: (1) the historical background of high-performance join algorithms over the last 30-40 years, (2) the basic building blocks of a parallel hash join, (3) hashing schemes and a high-level read of the assigned paper's evaluation.

### 4. The historical arc of join algorithm research, 1970s-2020s (9:24–14:30)
A compressed literature history, explicitly given to make an "inscrutable" assigned paper legible:
- **1970s**: early database systems ran on primitive hardware (megabyte-scale memory). Tables larger than memory needed **external merge sort** to join; grace hash join (spilling buckets to disk) hadn't been invented yet.
- **1980s**: hardware improved. The **Grace** database machine project (Japan) invented **grace hash join** — recursively spilling buckets to disk to bring chunks down to in-memory size — the direct precursor to today's partitioned hash join, just done on disk instead of in memory. A parallel "database machines" movement built custom silicon specifically to accelerate hash joins.
- **1990s**: Goetz Graefe (inventor of the Volcano/iterator model, the exchange operator, and Cascades — all covered later in the course) published a paper arguing sort and hash joins were roughly equivalent given the hardware of that era.
- **Since ~2000**: hashing has been shown to be generally preferable. The open research question since then has been *whether to partition the data before hashing, or not* — this lecture's actual central technical question.
- **2009** (Intel/Oracle paper, cited in the assigned reading): sort-merge join would beat hash join *if* you had 512-bit SIMD registers — a claim made before AVX-512 existed. Once AVX-512 became available, hashing was still generally considered preferable; when the join key happens to already be sorted, sort-merge trivially wins regardless of SIMD width.
- **~2011** (University of Wisconsin, Jignesh Patel's group): empirically showed partitioned hashing beat non-partitioned hashing.
- **2012** (TUM/HyPer group's first paper that year): claimed sort-merge join, done their way, was actually faster than hash join — without even needing AVX-512.
- **2013** (same HyPer group, a year later): reversed their own 2012 conclusion, arguing hashing (done correctly) is faster after all.
- **2013** (ETH Zürich / "Swiss Germans"): a paper on additional optimizations to make **radix hash join** (this lecture's main partitioned-hashing technique) go faster.
- **The assigned paper** (Saarland University / "Starland Germans," per the lecture's phonetic rendering): the motivating observation is that cross-paper comparisons in this literature are essentially apples-to-oranges, because every group measures different implementations on different hardware with different workloads; this paper builds a single, consistent (if simplified, tuple-materializing but not fully production-grade) test-bed to compare all known approaches fairly. Its own conclusion: hash join matters, but it is not where most query time actually goes (see Section 17 below).
- **Most recent** (same TUM/HyPer-lineage group, now working on Umbra, paper not assigned): radix hash join is faster in a full system like Umbra, but *knowing when to use it* is itself hard, because the right choice depends on workload shape, data characteristics, and hardware — and in the lecture's assessment, most production systems don't bother implementing multiple competing hash-table/partitioning strategies at all (ClickHouse is named as the explicit exception, covered in Section 17).
A personal anecdote is offered as a caution against over-investing engineering time here: a former PhD student (now at Databricks, working on Photon) spent roughly half a year shaving a hash join down from about 12 CPU cycles per tuple to about 11 — a result the lecture says was never worth publishing, reinforcing the "there's no single biggest bottleneck" theme repeated through the semester.

### 5. Hardware-conscious vs. hardware-oblivious design philosophy (14:30–16:05)
A framing axis for every implementation choice in the rest of the lecture: a **hardware-oblivious** algorithm ignores concrete hardware specifics (cache sizes, thread counts, TLB size) and aims to be "good enough everywhere," written once; a **hardware-conscious** algorithm explicitly inspects low-level hardware specifications (cache sizes, NUMA region layout) and tunes its behavior to them. Tradeoff: hardware-oblivious code is portable and low-maintenance; hardware-conscious code can be meaningfully faster but risks losing that advantage, or needing a rewrite, as hardware evolves or as the target architecture changes (e.g., moving from x86/Xeon to ARM).

### 6. Two design goals: minimize synchronization, minimize memory-access cost (16:05–21:04)
Within the hardware-conscious framing, two concrete goals shape every algorithm choice that follows:
1. **Minimize synchronization.** With multiple threads/workers running concurrently, reduce communication between them so one thread isn't blocked waiting on another (e.g., waiting for a hash table buffer to free up). This does *not* require the implementation to be fully lock-free or latch-free — it means being deliberate about *when* latches are actually acquired, so threads aren't constantly contending with each other.
2. **Minimize the cost of accessing memory.** Keep a thread's working data as local to it as possible: ideally in its own L1/L2 cache, failing that in a shared L3 (shared across cores within a single socket in a Xeon-class machine), failing that in local (same-NUMA-region) memory rather than crossing the interconnect to a remote NUMA region. The design philosophy explicitly echoes the intro course's disk-I/O lesson (do as much work as possible on a page before evicting it) and Lecture 7's JIT/compiled-execution lesson (do as much work as possible on a tuple while it's in a CPU register) — reused here one memory tier down. A **cache miss** wastes the cache's limited capacity on data that won't be reused; polluting the cache with random cache lines also pollutes the **TLB** (translation lookaside buffer), so a single "bad" lookup can cost *two* cache misses (data cache miss and TLB miss) rather than one. The resulting rule of thumb: avoid random access where possible by scanning sequentially, and when random access is unavoidable, keep it as local as possible. This sets up the lecture's central partitioning tradeoff: spending extra instructions to pre-sort data into small, thread-local chunks costs more total work, but pays for itself by eliminating cross-interconnect traffic during the (more expensive, more frequent) build and probe phases that follow.

### 7. The three phases of hash join: partition, build, probe (21:04–23:40)
At a high level, hash join has three phases, the first of which is optional:
1. **Partition** (optional): break the build-side and probe-side relations into shards/partitions by hashing the join key, so each resulting chunk can later be handled by a single thread without cross-thread communication.
2. **Build**: construct a hash table from the (possibly already-partitioned) build-side relation. The lecture explicitly frames this as logically **one single hash table** (even if physically implemented as several partition-local tables behind one interface) specifically to avoid **false negatives** — a probe incorrectly missing a match because the record it needed was shunted into a different, unchecked shard.
3. **Probe**: for each probe-side tuple, look up the join key in the hash table; on a match, combine the matching build-side and probe-side tuples and push the combined result up the query pipeline as output.
The assigned paper (and the lecture, following it) insists this final **materialization** step is not free and matters a lot — a real memory copy combining two tuples' worth of data, adding real CPU cache pressure — and criticizes earlier join-algorithm papers for skipping it entirely when reporting "how fast is my hash join," since a real system always has to pay this cost. (A SIMD-focused paper from Columbia, not covered in this course, is cited as an example of a paper that discarded matches immediately after finding them specifically to keep working sets inside L3 cache — useful for isolating the SIMD speedup itself, but not representative of what a production system must actually do with a match.) Early vs. late materialization tradeoffs are deferred to a later point in the lecture (Section 8) and to a future lecture.

### 8. Non-blocking partitioning: shared vs. private partitions (23:40–37:50)
The partition phase takes the outer and inner relations and writes them into partition buffers keyed by the hash of the join key, then redistributes those buffers across cores so that the subsequent build/probe phases only ever touch local, already-partitioned data — paying extra partitioning-step instructions up front to buy fewer total cycles later by avoiding scattered cross-core/cross-NUMA memory access. (In the rare case where data is already partitioned on the join key, this step can be skipped entirely — e.g., literally "first N tuples go here, next N go there.") This traces back to grace hash join's disk-spilling idea (Section 4), now performed entirely in memory.

Two high-level partitioning strategies:
- **Non-blocking (latch-based) partitioning.** All threads write concurrently into the output buffers at the same time, without any pre-computation of where data should go.
  - **Shared/global partitions**: every thread can write to any of the *N* output partitions (conceptually a chained hash table — each partition is a linked list of buffers). Because any thread could be writing to any partition at any time, every write requires taking a **latch** on that partition's buffer to prevent corruption. Benefit: no cleanup/consolidation step is needed afterward — once population finishes, core 1 can simply claim partition 1, core 2 partition 2, and so on. Cost: constant latch contention during the write phase itself.
  - **Private/thread-local partitions**: each core maintains its own *N* mini-partitions (if the target is 10 final partitions distributed to 10 cores, every core builds 10 mini-partitions of its own). No latches are needed during this phase, since each core only ever touches its own thread-local storage — but a second consolidation pass is now required, where (typically) one core per final partition walks across every other core's corresponding mini-partition and copies the data into one unified buffer. This consolidation pass is expensive specifically because it crosses NUMA regions: during the first pass, a core's chunk of input data and its own mini-partitions can both fit in its local L3 cache, with zero interconnect traffic; during consolidation, the core responsible for assembling final partition 1 must reach across to every other core's (likely different-NUMA-region) mini-partition and pull that data back into its own region — the exact cross-interconnect cost Section 6's goals are trying to avoid.
  - This consolidation cost directly interacts with **early vs. late materialization**: if only the join key and a tuple ID are being moved (late materialization), the consolidation pass moves little data; if 20 full columns are being carried along (early materialization), the same pass moves substantially more data across NUMA regions, making the cost asymmetry worse.
  - **Classroom-discussion clarifications on this design**: the number of partitions is *not* required to equal the number of cores — it depends on data skew; a heavily skewed key (e.g., a billion rows landing in one partition, a thousand in every other) forces re-partitioning that one oversized partition again, yielding more partitions than cores. The final consolidation copy is "literally sequential scanning through memory and just appending" (plain memcpy) — SIMD offers no benefit here, since there's no computation to vectorize, only data movement. A larger number of partitions reduces the odds that any two threads contend for the same shared-partition latch (directly trading off against the shared-partition approach's weakness above), at the cost of wasted/underutilized memory if buckets end up oversized relative to actual data volume.

### 9. Radix (blocking) partitioning: histogram, prefix sum, single-pass write (38:00–44:44)
**Radix partitioning** (the "blocking" approach, and what people actually mean whenever they say "radix hash join" or "radix join") trades more pre-processing for writing each tuple to its final destination exactly once, versus non-blocking private partitioning's two writes (once to the thread-local mini-partition, again during consolidation — not counting any further recursive partitioning, which any approach may need). The algorithm scans the input multiple times:
1. **Pass 1 — histogram.** For each tuple, extract the **radix**: conceptually, one digit of the hashed join key (e.g., hash the key to get 19, then the radix is the single digit "9" — extracted via bit-shifting and multiplication). Tally, for every possible radix value, how many tuples carry it, producing a histogram (e.g., radix 0 → 2 tuples, radix 1 → 3 tuples, radix 2 → 1 tuple).
2. **Compute the prefix sum** over that histogram: a running cumulative total (e.g., inputs 1,2,3,... produce prefix sums 1,3,6,...) that tells every thread exactly which memory offset its radix's data region starts at inside one shared output buffer, computed once and distributed to every thread before any writing begins. (A historical aside: a ~1994-95 paper by Guy Blelloch, CMU, envisioned a vectorized/SIMD implementation of prefix sum decades before suitable SIMD instructions existed — Pavlo cites this as "just shows how awesome Guy is... thinking about this problem for like 30 years.")
3. **Pass 2 — write.** Scan the input again and write each tuple directly into its precomputed offset in the shared output buffer. Because every thread already knows, from the prefix sum, exactly which disjoint memory range it owns, **no synchronization is required at all** during this write pass — unlike the shared-partition non-blocking approach's constant latching.
A **worked numeric example** walked through in class: given hashed values whose first radix digits are (0,1,1,0) split across 2 CPUs, the histogram for radix 0 is 2 and radix 1 is 2; the prefix sum tells CPU 0's radix-0 tuples to start at output position 0, and radix-1 tuples to start at output position 2 (0 + 2) — so every CPU can write its share directly into the right slot without ever touching another CPU's region. If one partition ends up badly imbalanced (heavy skew), the fix is **recursive partitioning**: apply the same histogram/prefix-sum procedure again using the *next* radix digit, subdividing the oversized partition further.

### 10. Partitioning optimizations: software write-combine buffers and non-temporal streaming writes (44:44–47:16)
A naive implementation of either partitioning scheme above is "super slow" because it reads/writes scattered random memory locations, polluting CPU caches as it runs. Two concrete optimizations from the assigned paper:
- **Software write-combine buffers.** Rather than writing each tuple directly out to its (possibly remote) destination the instant it's produced during the scan, accumulate a small batch in a small, thread-local buffer (smaller than a full private partition from Section 8) and flush that buffer to the remote destination only once it fills. Because radix partitioning has already guaranteed no other thread will ever write into this thread's destination range, batching/delaying the flush introduces no correctness risk — only an amortization benefit (fewer, larger remote writes instead of many small ones). Crucially, this does *not* reintroduce Section 8's two-pass private-partition problem: the write-combine buffer still produces one final placement per tuple, just batched for efficiency, not a separate consolidation pass.
- **Non-temporal (streaming) writes.** Special CPU instructions that write to a memory location *without* first pulling that cache line into the CPU's own caches — effectively bypassing the normal read-modify-write-through-cache path, closer to a direct memory write. Useful specifically because partitioning output is write-once data the writing thread has no intention of reading back soon, so caching it would only evict other, more useful data. The lecture notes ordinary CPU registers (not just SIMD registers) can issue this kind of write. Combining write-combining and non-temporal writes is what makes radix partitioning actually fast on modern hardware, versus the "super slow" naive version.

### 11. Build phase: hash functions and the speed/collision tradeoff (47:16–53:16)
Once (optionally) partitioned, the build phase takes the build-side relation (assumed to carry the join-key columns needed), hashes the key, and stores the result in a hash table; the probe phase then follows. "Having a hash table" really means having two separate things: (a) a **hash function** mapping an arbitrary-length key to a smaller fixed-size integer domain (typically 32 or 64 bits), and (b) a **data structure** plus a collision-resolution policy, since no practical hash function guarantees distinct hashes for distinct keys. The lecture explicitly treats hash function choice as the highest-leverage, cheapest-to-get-right design decision — "we probably want to spend most of our time mak[ing] sure we get that right" — framed as a continuum:
- The fastest possible "hash function" simply returns a constant (e.g., always 1) — a register-to-register copy the CPU can inline — but has maximal collisions, since every key lands in the same place.
- A true **perfect hash function** (zero collisions for a known key set) exists mainly in theoretical literature; a practical approximation is cited as active research (Jignesh Patel's group, Wisconsin) but not covered further.
- Real systems instead pick an off-the-shelf general-purpose hash function and benchmark it. The **SMHasher** project (a GitHub benchmark suite one specific person maintains, described as being as singularly obsessed with hash functions as Pavlo is with databases) tracks collision rate, throughput, and overall performance across essentially every known hash function. Named candidates with real production usage: **CRC32** (1970s-era, still relevant because modern CPUs have dedicated instructions for it — used by ClickHouse and, per the lecture, HyPer, for integer keys, trading slightly higher collision rate for raw speed); **MurmurHash** (2008, now at version 3, the lecture credits it with starting "the new era" of modern non-cryptographic hash functions, noting it can be vectorized for hash-table lookups per one of the course's papers); **CityHash** (Google's fork of Murmur) and its follow-up **FarmHash** (better collision behavior for longer strings); and **xxHash** (Facebook/Meta, now at version 3, described as a strong combination of performance and collision rate alongside Murmur and CRC32). Classroom discussion flagged that any fixed hash function's collision behavior is necessarily workload-dependent (adversarial key distributions can be constructed to defeat any specific function), which is exactly why some systems use separate hash functions tuned for integer versus string keys rather than one universal choice.

### 12. Hashing schemes I: chaining and open addressing / linear probing (53:16–59:59)
Two baseline collision-resolution schemes (the assigned paper is described as focusing mainly on linear probing):
- **Chained hashing**: the scheme behind `std::unordered_map`, Java's `HashMap`, and most people's mental model of "a hash table." An array of bucket pointers, each pointing to a linked list; collisions are resolved by walking the chain to the next free slot. Chain length per bucket varies with how many keys land there. **HyPer's specific optimization**: on x86-64, a 64-bit pointer's hardware-addressable range only actually uses 48 bits, leaving 16 bits unused by the hardware. HyPer repurposes those spare 16 bits to store an inline **Bloom filter** for that bucket's chain — since the pointer already has to be read into cache for the lookup anyway, checking this embedded Bloom filter first (with no extra cache-line fetch) can rule out "definitely not present" lookups without ever walking the chain.
- **Open addressing (linear probing)**: described as more common than chaining specifically for joins. A single flat array of slots; a key hashes (modulo slot count) to a starting location, and if that slot is occupied, the algorithm scans forward sequentially until it finds a free slot (insert) or the sought key (lookup) or wraps all the way back to the start (in which case the table must be resized — doubling the table relative to the expected key count is the standard rule of thumb, doubling again on any future resize). **Quadratic probing** is a named variant that jumps by exponentially growing hops instead of scanning sequentially, specifically to avoid clustering (different keys repeatedly piling onto the same neighborhood of slots) — at the cost of more scattered, less cache-friendly random access. Most real systems use plain linear scanning rather than quadratic probing. The core downside of linear probing as a hash table fills up: a key can end up stored far from its ideal slot, making lookups progressively more expensive (in the worst case scanning nearly the entire table).

### 13. Hashing schemes II: Robin Hood hashing and its real-world track record (59:59–1:03:28)
Motivation: for a join specifically (build then probe, in that fixed order, with the smaller relation always chosen for the build side to keep the hash table small), it can be worth spending a little extra work *during the build phase* to reorganize the table so that *probe-phase* lookups are shorter on average. Two schemes do this: **Robin Hood hashing** (1980s) and **Hopscotch hashing** (2000s, Section 14).

**Robin Hood hashing**: still an open-addressing table, but every entry additionally stores how many slots away it currently sits from where it would have hashed directly (its "distance"). On insert, if the slot a new key wants is occupied, compare distances: the *incoming* key steals the slot only if its own distance-so-far already exceeds the resident key's distance — "stealing from the rich [low-distance, already-comfortable keys] to give to the poor [high-distance keys]," hence the name. A bumped-out key is itself re-inserted using the same rule, cascading as needed. Net effect: minimizes the *average* distance any key sits from its ideal slot (not necessarily the worst case), at the cost of noticeably more expensive, branch-heavy inserts (constant distance comparisons and potential swaps/cascades) in exchange for shorter, more uniform lookups.

**Published vs. real-world track record** — the lecture is unusually blunt about contested empirical evidence:
- The assigned (Saarland) paper reports Robin Hood hashing outperforming linear probing.
- The Umbra team's own 2021 paper also adopts Robin Hood hashing, citing the same Saarland paper as justification.
- But "every so often you see various database companies try out Robin Hood hashing and it actually doesn't pan out in the real world." **QuestDB**'s own blog (November, with a documented reversal by the following January, per the lecture) is the concrete example given: they initially reported good early numbers after a Reddit suggestion to try Robin Hood hashing, then ultimately found it made things *worse* and reverted the change. A similar story is recounted for **InfluxDB**, where engineers reportedly adopted Robin Hood hashing because "someone on Hacker News" suggested it, and it likewise turned out to make things slower.
- The lecture's own explicit conclusion: this is "still an open question... I don't know what's the best one to use at this point" — a rare moment of the instructor flagging genuine unresolved disagreement between published benchmark papers and production engineering experience, rather than presenting a settled answer.
- A related correctness note from class discussion: Robin Hood hashing does *not* reduce the worst-case false-negative risk relative to plain linear probing — a lookup still must scan until it finds either the key or an empty slot, exactly as linear probing requires, to avoid mistakenly concluding a key isn't present. And the *total* sum of all keys' distances-from-ideal is mathematically unchanged by the rebalancing (confirmed via classroom Q&A) — Robin Hood hashing redistributes *which* keys are farther from home, not the aggregate amount of "farness" in the table, so whether it helps in practice depends on which specific keys get looked up most often, which cannot be proven in the abstract and depends entirely on the real workload's access pattern.

### 14. Hashing schemes III: Hopscotch hashing and cuckoo hashing (1:03:28–1:16:20)
**Hopscotch hashing**: an extension of Robin Hood hashing's idea (still open addressing, still allows moving entries), but artificially bounds how far any entry may ever be moved from its ideal slot by defining fixed, overlapping **neighborhoods** of slots (e.g., neighborhoods of size 3). An entry may only ever live within its own ideal neighborhood; if no room exists within that neighborhood even after cascading other entries out to adjacent neighborhoods with free slots, the table is declared "full" and must be resized — even if, globally, free slots exist elsewhere in the table. The payoff: because a neighborhood's size can be tuned to fit inside one cache line, a lookup's cost is uniform regardless of whether the target key sits at the first or last position in its neighborhood, since the whole neighborhood arrives in cache together. Explicitly **more complex and slower to build** than Robin Hood or plain linear probing (confirmed directly in class: "this seems very complicated compared to... Robin Hood and linear probing" / "yes, absolutely... it'll take longer... to actually put data in") — the lecture's own later benchmark graph (Section 17) shows Robin Hood beating Hopscotch in ClickHouse's own measurements, i.e. the extra complexity did not translate into a win for ClickHouse's workload.

**Cuckoo hashing** (a.k.a. double hashing): uses **two independent hash functions** (the same underlying algorithm, e.g. Murmur or xxHash, with two different seeds) rather than one. On insert, a key is tried at both of its two candidate slots; if both are occupied, one resident key is forcibly evicted and the new key takes its place (rather than probing elsewhere, as Robin Hood does), and the evicted key is then re-inserted using its *other* hash function's candidate slot, potentially cascading further. The guarantee this buys: **lookups are always O(1)** — exactly two locations to check, full stop, since a key can only ever be at one of its two hash-determined slots — at the cost of potentially expensive or even infinite-looping inserts (the implementation must track visited slots to detect and break cycles). Cuckoo hashing is used in production in at least DB2 BLU, per the lecture. Classroom discussion raised a sharp critique: because Robin Hood, Hopscotch, and cuckoo hashing all sacrifice insert/build-phase cost specifically to make lookups cheaper, they implicitly optimize for **read-heavy, write-once (or write-rarely) workloads** — closer to a hash *index* than a from-scratch join-time hash table — which the lecture affirms as "a fair trade-off" specifically for databases, where probes typically vastly outnumber the one-time build.

### 15. What actually goes in the hash table: tuples vs. pointers, keys vs. hashes (1:16:20–1:18:11)
The assigned paper leaves several storage-layout decisions under-specified, which the lecture makes explicit as genuine, consequential design choices:
- **Storing full tuples vs. pointers/offsets.** QuestDB's approach (named as a concrete example) stores tuples in a separate heap and keeps only offsets into that heap inside the hash table itself — so a table resize only has to move offsets, not the underlying data, at the cost of an extra pointer-dereference on every lookup to retrieve the actual tuple. Buffering input and keeping only offsets into those pre-existing buffers is a related variant. A hard constraint tying this to earlier sections: variable-length data (e.g., strings) cannot be stored inline in an open-addressing table, since every slot must be a fixed size — forcing an offset/pointer-based layout whenever keys or payloads are variable-length.
- **Storing the original join key vs. the computed hash.** Because collisions are possible, a lookup eventually needs to compare actual join keys, not just hash values, to confirm a true match. Storing the precomputed hash alongside the key (not just the key alone) lets most comparisons short-circuit on a cheap integer-hash mismatch before ever touching the (potentially expensive, e.g. string) actual key comparison — a classic time/space tradeoff: storing only the key keeps the structure smaller but makes comparisons more expensive; storing the hash too grows the structure but speeds up the common case.

### 16. Probe phase and sideways information passing via Bloom filters (1:18:11–1:19:31)
The probe phase itself has little room for cleverness beyond scanning the input vector and probing the hash table for matches. The one significant optimization: build a **Bloom filter** alongside the hash table during the build phase, then pass that Bloom filter over to the probe side. Before every real hash-table probe, first check the (much cheaper) Bloom filter; since Bloom filters guarantee no false negatives (only possible false positives), a Bloom-filter miss definitively proves the key cannot exist in the hash table, letting the probe skip the (comparatively expensive) real lookup entirely. This technique is called **sideways information passing**, cited (per the lecture) in a Vectorwise paper and a roughly decade-old Vertica paper, and used by both HyPer and Umbra — Umbra additionally layers a *second*, smaller Bloom filter to decide whether it's even worth following a given hash-chain at all (a refinement of the same idea described in Section 12's HyPer pointer-tagging trick).

### 17. Benchmarks: partitioning wins on paper, hash join is a small slice of total query time, and ClickHouse's string hash table (1:19:31–1:24:04)
Returning to the assigned paper's own evaluation, plus one additional paper the lecture brings in independently:
- **Partitioning helps, broadly.** Across combinations of radix partitioning with chained hashing, linear probing, open addressing, or a plain array, radix-partitioned variants are consistently the fastest in the assigned paper's results. A "concise hash table" design from IBM DB2 BLU (a packed array fronted by a Bloom filter) is mentioned only to be dismissed — no system besides DB2 BLU is reported using it. Doing *none* of this specialization (no radix partitioning, no hardware-specific tuning) is explicitly framed as "pretty good for most things... and requires less engineering overhead than all these other ones," foreshadowing the next finding.
- **But hash join is a small fraction of total query time.** A second chart from the same paper, measured on TPC-H Query 19, shows hash join itself consuming roughly 10-13% or less of total query execution time across every implementation variant tested — the rest goes to scanning/reading data, filtering, materializing output, and everything else in the plan above the join. This is the lecture's explicit justification for recommending the simplest (non-partitioned, linear-probing) implementation as "good enough for most things": the potential upside of an exotic, highly-tuned join implementation is capped by the join's own small share of the total time budget.
- **ClickHouse's specialized string hash table** (from a separate, informally-sourced paper/workshop result, not the assigned reading): ClickHouse implements one *logical* hash table for strings that is actually four separate underlying hash tables internally, bucketed by string length (the lecture mentions length ranges; independent verification in the "community perspective" section below gives the real published ranges: 0-8, 9-16, 17-24, and >24 bytes), each with its own tuned implementation. Benchmarked head-to-head on real join/group-by workloads against a radix trie (from the HyPer/TUM group's **ART** index, not actually designed for join hash tables), chained hashing, Hopscotch hashing, cuckoo hashing, Robin Hood hashing, Facebook's **F14** table, Google/Abseil's **Swiss table**, and a plain linear-probing table: ClickHouse's specialized string table is reported as fastest, with "vanilla off-the-shelf linear probing" close behind — explicitly beating Robin Hood and cuckoo hashing in this specific benchmark, reinforcing the "simple is better" framing quoted at the top of this note.

### 18. Closing and transition to multi-way joins (1:24:04–1:25:37)
The lecture's closing framing, repeated as this note's one-line takeaway: partitioning is faster than not partitioning, but *getting it right* is genuinely hard — "not just me, the Germans [i.e., the HyPer/Umbra lineage of papers] say the same thing" — and as a result most real systems pick one implementation and don't try to be clever about switching strategies dynamically. A final audience question ("given these benchmark results, does it make sense to build a specialized variable-length-string hash table?") gets a pragmatic answer: yes, *if* you can get someone to actually write and maintain it, but a team just starting out should default to plain linear probing. Housekeeping: next lecture covers **multi-way joins and worst-case-optimal joins** ([[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]]), followed later by a lecture on profiling/performance counters; project status-update presentations are reminded for the following Wednesday.

> **Editorial note on transcript quality**: the auto-generated transcript's final ~32 seconds (approximately 1:24:57–1:25:29, after the lecture's substantive close, "got to bounce... status update presentations... okay") shifts abruptly into unrelated song lyrics about a bottle and drinking — almost certainly outro/background music misrecognized as speech by YouTube's captioning, matching the same pattern documented in [[Lecture 8 - Query Scheduling and Coordination]]'s transcript. It contains no instruction-like text directed at a reader or at an AI system, and nothing from it was acted on; it is omitted from the summary above.

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| Three phases of hash join | (1) Partition (optional), (2) Build — hash build-side relation into a hash table, (3) Probe — look up probe-side tuples, materialize matches. |
| Hardware-oblivious vs. hardware-conscious | Ignoring vs. explicitly tuning to concrete cache sizes, NUMA layout, thread counts; portability/maintainability vs. raw speed. |
| Two parallel-join design goals | Minimize cross-thread synchronization; minimize memory-access cost (keep data in cache/local NUMA region, avoid random access). |
| Non-blocking partitioning (shared) | All threads write to any of N global partitions concurrently; requires latches per write; no consolidation pass needed after. |
| Non-blocking partitioning (private) | Each core builds its own N mini-partitions, no latches needed; requires a second, NUMA-crossing consolidation pass to merge into final partitions. |
| Radix (blocking) partitioning | Histogram pass + prefix-sum pass precompute every tuple's final offset, so the actual write pass needs zero synchronization and writes each tuple exactly once. |
| Software write-combine buffers | Batch several tuples in a small local buffer before flushing to a (possibly remote) partition, amortizing the cost of each remote write. |
| Non-temporal streaming writes | CPU instructions that write to memory without polluting the CPU's own cache — ideal for write-once partitioning output. |
| Hash function choice | The highest-leverage, cheapest design decision; real systems use off-the-shelf benchmarked functions (CRC32, MurmurHash, xxHash, CityHash/FarmHash) rather than inventing their own. |
| Chained hashing | Array of bucket pointers to linked lists; HyPer repurposes 16 unused pointer bits for an inline per-chain Bloom filter. |
| Open addressing / linear probing | Flat slot array, scan forward on collision; simplest scheme, frequently wins in practice despite no cleverness. |
| Robin Hood hashing | Open addressing variant that swaps entries to minimize average distance-from-ideal-slot; faster lookups, slower/more complex inserts; mixed real-world track record (QuestDB, InfluxDB both reportedly reversed adopting it). |
| Hopscotch hashing | Bounds how far an entry can move using fixed overlapping neighborhoods sized to fit a cache line; more complex and slower to build than Robin Hood. |
| Cuckoo hashing | Two hash functions, guaranteed O(1) lookups (exactly 2 candidate slots), but potentially expensive/cycle-prone inserts; used in DB2 BLU. |
| Sideways information passing | Passing a Bloom filter built during the build phase over to the probe phase to cheaply rule out non-matches before a real hash-table lookup. |
| Hash join's real share of query time | ~10-15% or less of total TPC-H query time in the assigned paper's own benchmark — most time goes elsewhere in the plan. |
| ClickHouse's string hash table | One logical hash table implemented as four length-bucketed internal tables; benchmarks faster than Robin Hood/cuckoo/Hopscotch/F14/Swiss table for ClickHouse's workload. |

## Explain it simply (the Feynman test)
Imagine sorting a huge pile of mixed mail into mailboxes, then matching each letter to its intended recipient. The dumbest approach — dump every letter into one giant bin and have everyone dig through it together — means people are constantly bumping into each other (that's the "latches" problem). So instead, you presort: give every letter a numbered bin based on the first letter of the recipient's name. You can do this presorting two ways. The sloppy-but-safe way: everyone grabs a stack of mail and sorts into *their own personal* set of 26 bins, then at the end, one person per letter walks around collecting everyone's "A" bin into one final "A" box, everyone's "B" bin into one final "B" box, and so on — no bumping into each other while sorting, but a slow final collection lap. The clever way (radix partitioning): before anyone touches a single letter, you first *count* how many letters start with each letter of the alphabet, figure out exactly where each letter's section should start in one shared row of boxes, and only then does everyone walk through and drop each letter directly into its final slot — one pass, no collisions, no re-collection lap, because everyone already knows exactly where their letters go. Once everything's sorted, you build a lookup table of "who lives where" (the build phase) from the smaller stack of addresses, then walk through the bigger stack of letters and look each one up (the probe phase). The fanciest lookup tables (Robin Hood, Hopscotch, cuckoo) rearrange entries cleverly so that checking "does this exist" is always fast — at the cost of making it slower to *build* the lookup table in the first place. And the punchline this whole lecture builds to: for most real mail rooms, none of that cleverness is actually worth it, because sorting the mail is rarely the slow part of the whole mail-delivery job anyway.

## First-principles breakdown
**Claim**: partitioning data before a hash join should make it faster, even though partitioning itself requires strictly more total work (extra instructions, an extra full pass over the data) than just hashing directly.

**Decomposition into more basic truths**:
1. *Not all instructions cost the same number of CPU cycles.* An instruction that hits L1 cache costs vastly fewer cycles than one that misses all caches and must cross a NUMA interconnect to remote memory. "More instructions" is not the same question as "more cycles" — this is the load-bearing distinction the whole lecture rests on.
2. *Unpartitioned, parallel hashing forces random, cross-thread memory access by construction.* If every thread can write to or read from any part of a shared hash table, then by definition some fraction of those accesses will land in another thread's cache or another NUMA region, and some will require a latch that another thread is currently holding. This is not a tuning problem to be optimized away; it is a structural consequence of sharing one data structure across uncoordinated threads.
3. *Partitioning converts cross-thread random access into local sequential access, once.* After partitioning, each thread's build and probe work touches only its own partition — which, if sized correctly, fits in that thread's own cache/NUMA region. The random-access, cross-thread cost that was previously paid repeatedly (on every single build/probe memory access) is instead paid once, up front, during partitioning itself.
4. *Therefore, partitioning is a cost-shifting trade, not a cost-elimination trade — and its payoff depends on relative frequency.* Partitioning only wins when the number of subsequent build/probe accesses (which it makes cheap) vastly outnumbers the one-time partitioning cost (which it pays once). This is exactly why the lecture's own benchmark (Section 17) shows partitioning winning in isolated microbenchmarks of the join itself, yet contributing a comparatively small overall win in a real query — because the *join* is only ~10-15% of total query time, so even a large relative improvement to the join is a small absolute improvement to the query.

**What's empirically grounded vs. anecdotal**: the historical claim that hashing overtook sorting as the generally preferred join strategy since roughly 2000, and that radix partitioning reliably wins in controlled, paper-level microbenchmarks, rests on a chain of independently replicated academic papers across multiple research groups (Wisconsin, TUM/HyPer, ETH Zürich, Saarland) spanning more than a decade — convergent, not merely asserted. The Robin Hood hashing real-world reversal claims (QuestDB, InfluxDB) are the lecture's own anecdotal account of specific companies' blog posts and conference-hallway conversations, not a controlled study — independently verified for QuestDB in the "community perspective" section below, where the original blog post is confirmed real but shows Robin Hood hashing only as an *in-progress experiment* at the time the lecture was given, not a confirmed-and-reversed production decision; treat the "it made things worse" framing as the lecture's own characterization of a later, unverified-in-this-note outcome.

**Where the rebuild reveals a boundary condition**: the lecture's closing benchmark (hash join is only ~10-15% of total query time) is itself a boundary condition on the entire lecture's premise — it does not claim partitioning or fancy hashing schemes don't work; it claims their *maximum possible benefit to overall query performance* is capped by how small a slice of the total time budget the join itself occupies. A system where joins dominate total query time (e.g., a workload with unusually expensive join predicates, or one running almost nothing but joins) would sit outside this boundary condition, and the lecture's own "simple is good enough" conclusion would need re-examination for that workload specifically.

## Visual representation
```mermaid
flowchart TD
    R1[Build-side relation] --> P{Partition?<br/>optional phase}
    R2[Probe-side relation] --> P

    P -->|skip: already sorted/<br/>partitioned on join key| BUILD
    P -->|non-blocking, shared partitions<br/>latch per write, no consolidation| NB1[N shared partition buffers]
    P -->|non-blocking, private partitions<br/>no latches, needs consolidation pass| NB2[Per-core mini-partitions] --> CONS[Consolidation pass:<br/>crosses NUMA regions] --> BUILD
    P -->|radix / blocking<br/>histogram + prefix sum, 1 write pass, 0 sync| RX[Histogram] --> PS[Prefix sum: offsets] --> WR[Single write pass<br/>+ write-combine buffers<br/>+ non-temporal stores] --> BUILD
    NB1 --> BUILD

    BUILD[Build phase:<br/>hash function + hashing scheme<br/>chain / linear probe / Robin Hood /<br/>Hopscotch / cuckoo] --> BF[Optional: build Bloom filter<br/>sideways information passing]
    BF --> PROBE[Probe phase:<br/>check Bloom filter first,<br/>then hash table lookup]
    PROBE --> MATCH[Materialize matched tuples<br/>— real memory-copy cost]
    MATCH --> OUT[Output: joined tuples up the pipeline]

    classDef note fill:#eef,stroke:#446;
    N1[Hash join is ~10-15% of<br/>total query time — TPC-H Q19]:::note
    MATCH -.context.-> N1
```

## Worked example — built directly in your vault
A full NUMA-aware, cache-conscious radix join is out of scope for a vault example, but the *algorithmic core* of radix partitioning — histogram, prefix sum, single-pass write, then independent per-partition build/probe with zero cross-partition synchronization — is small enough to demonstrate directly and verify for correctness, which is exactly the property Section 9 depends on (partitioning must never change *what* the join returns, only *how fast* it runs).

`Examples/Lecture9-radix_hash_join.py` implements:
1. `radix_partition()` — a two-pass radix partitioner: pass 1 builds a histogram of tuples per radix value; pass 2 computes the prefix sum (each partition's starting offset) and then performs a single write pass placing every tuple directly into its final partition.
2. `build_and_probe()` — treats each partition independently: builds a small per-partition hash table from the build-side partition, then probes it with the matching probe-side partition, exactly mirroring the lecture's claim that once partitioned, build and probe never need to communicate across partitions.
3. `naive_nested_loop_join()` — an unpartitioned reference join, used purely to validate that radix partitioning is a pure performance optimization that never changes query semantics.

```python
"""
Lecture 9 — Radix-partitioned hash join demo: histogram + prefix-sum
partitioning, then per-partition build/probe, reproducing the lecture's
"single-pass, no-synchronization" radix partitioning idea at toy scale.

shortcut: everything fits in a Python list (no real NUMA regions, no CPU
cache simulation, no software write-combine buffers or non-temporal
stores) — this isolates just the *algorithmic* shape (histogram -> prefix
sum -> single write pass -> per-partition build/probe), not the hardware-
conscious tricks (Section 10 of the note) that make it fast for real.
Upgrade: swap the Python dict "hash table" for an open-addressing array
with linear probing if you want to also demonstrate Section 12/13's
build-phase tradeoffs.
"""
import random


def radix_of(key: int, num_partitions: int) -> int:
    """Radix = key's hash mod num_partitions (stand-in for a bit-shifted digit)."""
    return hash(key) % num_partitions


def radix_partition(relation, num_partitions):
    """Two-pass radix partitioning: (1) histogram per radix, (2) prefix sum
    to get each partition's starting offset, (3) one write pass placing each
    tuple directly at its slot — no locks, because every tuple's destination
    offset is already known before any writing happens."""
    radices = [radix_of(key, num_partitions) for key, _ in relation]

    # Pass 1: histogram — count of tuples per radix value.
    histogram = [0] * num_partitions
    for r in radices:
        histogram[r] += 1

    # Prefix sum: partition p's output region starts right after partition p-1's.
    prefix_sum = [0] * num_partitions
    running = 0
    for p in range(num_partitions):
        prefix_sum[p] = running
        running += histogram[p]

    # Pass 2: single write pass. Each partition gets its own list (equivalent
    # to writing into disjoint offset ranges of one big output buffer).
    partitions = [[] for _ in range(num_partitions)]
    for (key, val), r in zip(relation, radices):
        partitions[r].append((key, val))
    return partitions, histogram, prefix_sum


def build_and_probe(build_partitions, probe_partitions):
    """Per-partition build (small relation -> hash table) then probe (large
    relation scans, looks up match) — partitions are disjoint, so no
    cross-partition synchronization is ever needed during build or probe."""
    results = []
    for build_part, probe_part in zip(build_partitions, probe_partitions):
        hash_table = {}
        for key, val in build_part:
            hash_table.setdefault(key, []).append(val)
        for key, val in probe_part:
            if key in hash_table:
                for build_val in hash_table[key]:
                    results.append((key, build_val, val))
    return results


def naive_nested_loop_join(build_relation, probe_relation):
    """Reference join (no partitioning) to validate radix-join correctness."""
    results = []
    build_index = {}
    for key, val in build_relation:
        build_index.setdefault(key, []).append(val)
    for key, val in probe_relation:
        if key in build_index:
            for build_val in build_index[key]:
                results.append((key, build_val, val))
    return results


def self_check():
    random.seed(42)
    num_partitions = 8
    build_relation = [(k, f"b{k}") for k in random.choices(range(50), k=200)]
    probe_relation = [(k, f"p{k}") for k in random.choices(range(50), k=500)]

    build_partitions, histogram, prefix_sum = radix_partition(build_relation, num_partitions)
    probe_partitions, _, _ = radix_partition(probe_relation, num_partitions)

    for key, _ in build_relation:
        assert radix_of(key, num_partitions) < num_partitions
    radix_join_result = build_and_probe(build_partitions, probe_partitions)
    reference_result = naive_nested_loop_join(build_relation, probe_relation)

    assert sorted(radix_join_result) == sorted(reference_result), (
        "Radix-partitioned join result diverged from the unpartitioned "
        "reference join — partitioning must be a pure optimization, never "
        "a change in query semantics."
    )
    assert sum(histogram) == len(build_relation)
    assert prefix_sum[-1] + histogram[-1] == len(build_relation)
    print(f"Partitioned {len(build_relation)} build tuples into {num_partitions} "
          f"partitions (sizes: {histogram}).")
    print(f"Radix join produced {len(radix_join_result)} matches, "
          f"identical to the unpartitioned reference join.")
    print("Self-check passed: radix partitioning preserves join correctness.")


if __name__ == "__main__":
    self_check()
```

Run it with `python3 Examples/Lecture9-radix_hash_join.py`. Expected output reports the per-partition tuple distribution, the number of matches found, and confirms the radix-partitioned result is identical to an unpartitioned nested-loop reference join — demonstrating Section 9's central correctness claim (partitioning must never introduce a false negative) rather than its performance claim, which is not meaningfully measurable at this toy scale.

## Real-world implementation guide
1. **Default to no partitioning and plain linear-probing open addressing** unless profiling shows the join itself is a dominant cost — per Section 17's own benchmark, hash join is typically only ~10-15% of total query time, so the upside of exotic partitioning/hashing schemes is capped by how small a slice of the budget the join occupies in the first place.
2. **Pick your hash function from a benchmarked, off-the-shelf library** (xxHash, MurmurHash, CRC32 for integers on hardware with CRC instructions) rather than inventing one — this is the cheapest, highest-leverage decision in the whole join, and real systems treat it as a solved problem.
3. **Always put the smaller relation on the build side.** This single choice (reiterated from the intro course, re-emphasized here as the lever that makes Robin Hood/Hopscotch-style build-time investment worthwhile at all) minimizes hash table size and therefore every subsequent probe's cost.
4. **If you do partition, prefer radix (histogram + prefix sum) over private-partition consolidation** when NUMA crossing is a real cost on your target hardware — radix partitioning pays its cross-thread-communication cost once (the prefix sum handoff) instead of twice (private partition write, then consolidation copy).
5. **Before adopting Robin Hood, Hopscotch, or cuckoo hashing because a paper reported wins, validate on your own workload first** — this lecture's own account of QuestDB's and InfluxDB's reported real-world reversals, independently checked in the "community perspective" section below, is a direct warning that published microbenchmark wins for these schemes have not reliably reproduced in at least some production systems.
6. **Always materialize the actual output in any benchmark you trust**, including your own — the lecture flags that skipping materialization (as some older join papers did) understates real cost and risks optimizing for a workload your system will never actually run.

## What the source doesn't tell you — community perspective
- **MurmurHash's real-world reputation is more mixed than the lecture's casual endorsement suggests.** The lecture lists Murmur alongside xxHash and CRC32 as solid general-purpose choices. Checking SMHasher — the exact benchmark project the lecture names and credits — directly: SMHasher's own published results flag nearly every MurmurHash variant (Murmur1, Murmur2, Murmur3A, Murmur3C) with concrete quality problems (undefined behavior, documented "bad seeds," measurable bias and collision rates, or failed distribution/bit-independence tests), while xxHash's newer variants (e.g., xxh3low) are explicitly listed among SMHasher's recommended "fastest hash functions without quality problems." In other words, the same benchmark project the lecture cites as validating Murmur actually ranks it below xxHash on quality, not merely on an equal footing — worth knowing before defaulting to Murmur purely on the strength of this lecture's framing. Source: [rurban/smhasher — GitHub](https://github.com/rurban/smhasher).
- **QuestDB's Robin Hood hashing story, checked against the original blog post, is less settled than the lecture's "they turned it off, reversing it" framing implies.** QuestDB's own engineering blog post on their custom FastMap hash table (dated November 23, 2023) reports a 20-30% improvement in GROUP BY/SAMPLE BY query times from the new table design overall, and mentions that *after* publishing that post, community (Reddit) feedback led them to begin *experimenting* with Robin Hood hashing as a further optimization — the post itself gives no benchmark numbers, conclusion, or confirmation that the experiment was adopted or reverted. The lecture's claim that this specific attempt was later reversed may be accurate (Pavlo may be drawing on a later PR or conversation not reflected in this specific post), but it is not independently confirmed by the cited source as checked here — treat the "reversed in January" detail as the lecture's own account, not something this note independently verified. Source: [QuestDB — Building a faster hash table for high-performance SQL joins](https://questdb.com/blog/building-faster-hash-table-high-performance-sql-joins/).
- **ClickHouse's actual published comparison of hash table designs is narrower than the lecture's benchmark chart implies.** ClickHouse's own engineering blog on hash tables confirms the four-length-bucket string hash table design the lecture describes (0-8, 9-16, 17-24, and >24-byte buckets, each with its own tuned internal table) and makes a strong, data-backed case that open addressing beats chaining for GROUP BY/JOIN workloads (reporting roughly 1.9 billion cache misses for `std::unordered_map` versus 330-415 million for open-addressing designs on a 20-million-row aggregation benchmark) — but this specific ClickHouse post does not itself benchmark Robin Hood, Hopscotch, cuckoo hashing, F14, or Swiss tables head-to-head; that specific multi-scheme comparison chart the lecture describes appears to come from a different, less-identified source the lecture calls "some random workshop or conference." Readers wanting the open-addressing-vs-chaining case specifically, independent of the multi-scheme comparison, can rely on this ClickHouse post directly. Source: [ClickHouse — Hash tables in ClickHouse and zero-cost abstractions](https://clickhouse.com/blog/hash-tables-in-clickhouse-and-zero-cost-abstractions).

## Deeper commentary — how this applies to your setup specifically
No specific user project or system context is available for this note, so this stays general for a working data engineer rather than tailored advice. The most transferable diagnostic lesson from this lecture, for anyone operating (rather than building) an analytical database, is Section 17's benchmark result: before spending engineering time tuning a join — whether that means choosing a different join algorithm, a different hash table implementation, or micro-optimizing partitioning — profile first to confirm the join is actually a meaningful fraction of the query's total time. If a production query is slow and the instinct is "the join must be inefficient," this lecture's own numbers (hash join at ~10-15% of TPC-H Q19's total time) are a concrete reason to check scan, filter, and materialization costs first, since they are very likely to dominate instead. Separately, the Robin Hood hashing "published paper says X, several real production systems report the opposite" pattern documented in Section 13 (and partially corroborated in the community-perspective section above) is itself a transferable lesson independent of hash joins specifically: when evaluating any data-structure or algorithm claim sourced from an academic microbenchmark, the right default posture is "validate on your own workload before committing," not "trust the paper's reported win," especially for techniques (like Robin Hood hashing) whose benefit is explicitly workload-distribution-dependent rather than universally guaranteed.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Default to an unpartitioned, linear-probing hash join unless profiling proves the join itself is a meaningful fraction of query time — don't assume it is.
- [ ] Use a benchmarked, off-the-shelf hash function (xxHash, MurmurHash, or CRC32-for-integers-on-supporting-hardware) rather than writing your own.
- [ ] Always put the smaller relation on the build side of any hash join you design or configure.
- [ ] If partitioning, prefer radix (histogram + prefix sum, single write pass) over private-partition-plus-consolidation when cross-NUMA cost matters on your target hardware.
- [ ] Before adopting Robin Hood, Hopscotch, or cuckoo hashing on the strength of a published benchmark, validate against your own real workload — this lecture documents multiple real companies reporting the opposite of the published result.
- [ ] Always materialize real output tuples in any join benchmark you run or trust, not just build/probe timings in isolation.

## Questions / things to decide for your own vault
- Should the worked Python example in `Examples/` eventually be extended with an open-addressing/linear-probing array (replacing the current Python `dict` build phase) to make Section 12's build-phase tradeoffs directly measurable, once a lecture on performance profiling/counters exists to give this vault a way to actually measure the difference?

## Practice
- Exercises: [[Lecture 9 - Exercises]] / Answers: [[Lecture 9 - Exercises - Answers]]
- Quiz: [[Lecture 9 - Quiz]] / Answers: [[Lecture 9 - Quiz - Answers]]
- First-Principles Assignments: [[Lecture 9 - First-Principles Assignments]] / Answers: [[Lecture 9 - First-Principles Assignments - Answers]]

Flashcards for this course are in the source-wide deck, tagged `#flashcards/cmu-adb/lec9` — see [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]].

## Sources (external, beyond the original material)
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/)
- [rurban/smhasher — GitHub (hash function quality/speed benchmark suite)](https://github.com/rurban/smhasher)
- [QuestDB — Building a faster hash table for high-performance SQL joins](https://questdb.com/blog/building-faster-hash-table-high-performance-sql-joins/)
- [ClickHouse — Hash tables in ClickHouse and zero-cost abstractions](https://clickhouse.com/blog/hash-tables-in-clickhouse-and-zero-cost-abstractions)

## Footnotes
Key papers named or clearly referenced in the lecture (titles given where independently confirmed; the lecture's own phrasing is noted where a title could not be independently confirmed in this note):
1. Blanas, S., Li, Y., Patel, J. M. — "Design and Evaluation of Main Memory Hash Join Algorithms for Multi-Core CPUs" (SIGMOD 2011) — the "Wisconsin" paper in Section 4, showing partitioned hashing beating non-partitioned hashing.
2. Balkesen, C., Teubner, J., Alonso, G., Özsu, M. T. — "Main-Memory Hash Joins on Multi-Core CPUs: Tuning to the Underlying Hardware" (ICDE 2013) — the "Swiss Germans" radix-join optimization paper in Section 4; this is the paper lineage the task brief names explicitly.
3. The HyPer/TUM group's 2012 and 2013 papers on sort-merge vs. hash join (titles not independently confirmed in this note — the lecture describes their content directly in Section 4, including the 2012→2013 self-reversal).
4. The assigned Saarland University paper benchmarking multiple hash-join implementations in one consistent test-bed (exact title not independently confirmed in this note; referred to throughout as "the paper you guys read" / "the Saarland/Starland paper").
5. Wagner, Kohn, Neumann — the Umbra self-tuning scheduler paper, already cited in [[Lecture 8 - Query Scheduling and Coordination]]'s footnotes; the *radix-join-specific* follow-up Umbra paper mentioned in this lecture's Section 4 (on when radix join is worth using) was not independently identified or confirmed in this note — treat that specific attribution as the lecture's own account only.
6. Blelloch, G. — the ~1994-95 vectorized prefix-sum paper referenced in Section 9 (exact title not independently confirmed in this note).

## Claude's pick — what I'd flag as most important
- Section 6's two design goals (minimize synchronization, minimize memory-access cost) are the real engine driving every other design choice in this lecture — partitioning, write-combine buffers, non-temporal writes, even which hashing scheme to pick are all just different applications of these same two goals, not independent ideas to memorize separately.
- Section 13's Robin Hood hashing story is the single most valuable "don't just trust the paper" moment in this lecture — a clean example of published academic benchmark results and real production engineering experience disagreeing, with the instructor explicitly declining to resolve it rather than papering over the disagreement.
- Section 17's benchmark (hash join is ~10-15% of total query time) is the lecture's actual payoff and the one number worth remembering above all the hashing-scheme trivia — it reframes everything that came before it as "here's how to optimize a thing that's rarely your actual bottleneck," which is itself the more important lesson.

## Related
- Previous: [[Lecture 8 - Query Scheduling and Coordination]]
- Next: [[Lecture 10 - Multi-Way Join Algorithms and Worst-Case Optimal Joins]]
- MOC: not yet built — this course's MOC note does not exist yet in this vault as of this unit's creation.
- Links note: [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]]
- Flashcards: [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
