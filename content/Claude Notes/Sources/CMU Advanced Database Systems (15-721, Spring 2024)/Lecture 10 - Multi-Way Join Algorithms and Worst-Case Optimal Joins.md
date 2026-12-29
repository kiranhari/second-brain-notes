---
title: "Lecture 10 — Multi-Way Join Algorithms and Worst-Case Optimal Joins"
book: "[[CMU Advanced Database Systems (15-721, Spring 2024) - MOC|CMU Advanced Database Systems (15-721, Spring 2024)]]"
chapter: 10
tags: [book-notes, database-systems, joins, query-optimization, course-notes]
status: done
---

# Lecture 10 — Multi-Way Join Algorithms and Worst-Case Optimal Joins

> [!cite] Source reference
> *CMU Advanced Database Systems (15-721, Spring 2024)*, Lecture S2024 #10: "Multi-Way Join Algorithms / Worst-Case Optimal Joins." Instructor: Andy Pavlo, Carnegie Mellon University ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)). Video: [S2024 #10 - Multi-Way Join Algorithms / Worst-Case Optimal Joins](https://www.youtube.com/watch?v=1aHT3KitTYo), CMU Database Group channel, published 2 years ago, 4k+ views, 1:09:42 runtime. Slides/Notes: linked from [15721.courses.cs.cmu.edu/spring2024](https://15721.courses.cs.cmu.edu/spring2024/). Fetched (full transcript extracted) 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.
>
> **A note on scope vs. the title.** The lecture's last ~22 minutes (from roughly 54:00 to the end at 1:09:42) are not about joins at all — Pavlo explicitly pivots to a bonus topic, "how to do system profiling in a database system," covering `gdb` sampling, Amdahl's Law, Valgrind/callgrind/cachegrind, and `perf`/flame graphs, to answer a question a student had asked weeks earlier about hardware performance counters. This note documents that section too (§14 below) since it is real lecture content, but flags it as a separate, un-related-to-joins topic rather than folding it into the join material.

> [!summary] One-line takeaway
> A binary (pairwise) join tree can force materializing an intermediate result far larger than either the inputs or the final output — the "worst case" that worst-case-optimal multi-way join algorithms (Leapfrog Triejoin, Umbra's hash-trie variant) are specifically built to avoid, by joining on one attribute across all tables at once instead of one whole table against another at a time, at the cost of being no better (and often worse) than an ordinary binary join when the data doesn't actually blow up that way.

## Why this matters
[[Lecture 9 - Parallel Hash Join Algorithms|Lecture 9]] (not yet built in this vault as of this note's creation, but referenced directly in this lecture's opening recap) spent its entire session on making **binary** hash joins — joining exactly two tables at a time — as fast as possible on a single multi-core node: partitioned vs. non-partitioned builds, NUMA-aware data placement, squeezing cycles per tuple down to the metal. This lecture explicitly opens by contrasting itself against that one: binary joins are the right tool when the join's output is smaller than its inputs, but they have a structural failure mode when the output is *larger* — no matter which pairwise order you pick, some intermediate join result balloons, and you pay for materializing and then mostly discarding it. Multi-way join algorithms generalize beyond the two-table case built in Lecture 9, solving exactly this blowup problem for queries like graph-pattern/cyclic joins (the kind SQL:2023's new SQL/PGQ graph-query extension needs). The lecture closes by promising project presentations next class, then pivots to [[Lecture 11 - User-Defined Function Optimizations|Lecture 11]] (not yet built in this vault) at the start of the following session, per the course's own playlist ordering.

## Direct quotes from the source
> [!quote] On the core problem binary joins have
> "no matter what order that I choose to join my tables... this intermediate result is going to get ballooned up and get bigger... so again the reason why this is going to be a problem for us is... wasted storage because now again we have to materialize these results... and then if it gets too big we end up having to spill to disc... worst case scenario we spill to... S3."

> [!quote] On what a multi-way / worst-case optimal join actually changes
> "rather than taking the entire tuple from one table and the entire tuple from another table and then comparing all the attributes in our join key, we're instead going to grab a single attribute for our join key... and only proceed with doing additional comparisons for a given attribute for a given tuple if we know that the subset of the values on our join key are actually matching already."

> [!quote] On defining "worst-case optimal," after rejecting the circular definition floating around online
> "an alternative would be something like this: where a worst-case optimal join is one where the run time of the join algorithm is better than all other join algorithms where the query and the data represent the worst possible scenario... [so] we want to choose an algorithm where it's not going to be magically log(n), but it's still going to be better than just doing all other approaches with a binary join, no matter what ordering you have."

> [!quote] On when multi-way joins are *not* the better choice
> "they had a bunch of experiments where they showed that... for workloads like TPC-H... if you're just doing binary joins, even when it's not [pre-]filtered, the multi-way join is actually not going to be as good... it's only [in] the cases when the intermediate result size is going to blow up [that] you want to use the worst-case optimal join... what you really want is a system that can support both."

> [!quote] On factorization, the DuckDB/CWI closing idea
> "rather than materializing [a] duplicate tuple over and over again for a join or whatever operator you're trying to generate, you just figure out here's all the actual unique values and maintain a column... [that says] how many times have I seen this tuple... it's a simple trick, nobody does this — but I think this is something that the relational [database] guys will eventually have to add."

## The chapter in full (so you never need to go back to the source)

### 1. Recap: why binary joins aren't always enough (0:00–4:51)
Pavlo opens by tying this lecture to [[Lecture 9 - Parallel Hash Join Algorithms|Lecture 9]]'s hash-join material: that lecture was entirely about making a **binary join** (joining exactly two tables) run as fast as possible on one multi-core box — minimizing cycles per instruction, minimizing remote-NUMA memory access — getting down to the point where a PhD student's optimization effort was measured in going from 12 cycles/tuple to 11. Binary joins are the right, preferred approach **when the join's output is smaller than its inputs** (e.g., joining R, S, T where each intermediate step shrinks the result). The problem this lecture addresses is the opposite case: when a join's output is **larger than its inputs**. Using a toy cyclic 3-way join between R, S, and T: no matter which pairwise order you pick (R⋈S then ⋈T; R⋈T then ⋈S; S⋈T then ⋈R), *some* intermediate step balloons in size. Consequences: wasted storage (the oversized intermediate must be materialized somewhere — local disk if memory is exceeded, or worse, S3/object storage if local disk is also exceeded) and wasted computation (tuples get materialized, passed along, and then mostly thrown away once the final join doesn't match). The multi-way join's fix is a reframe: instead of thinking "join this whole table against that whole table," think in terms of **attributes** — compare values of a given attribute across all participating tables at once, regardless of which table they came from, and only synthesize output once you know you have cross-table matches.

### 2. Multi-way joins vs. worst-case optimal joins: terminology and history (4:51–17:22)
- **Multi-way join**: the general idea of joining three or more tables in one algorithm rather than as a cascade of binary joins; this idea dates to the 1980s in the literature.
- **Worst-case optimal join (WCOJ)**: the specific category of multi-way join *implementations* that emerged in the late 2000s with a runtime complexity guarantee. The two terms are used interchangeably in practice, but WCOJ is technically the implementation class, multi-way join the general idea.
- **Why the terminology is confusing**: a commonly-cited online definition ("worst-case optimal" = "the worst-case runtime meets a known lower bound for the worst-case runtime of any join algorithm") is circular — it defines the term using the term. Pavlo offers a cleaner alternative: a WCOJ is one whose runtime, under the worst possible query-and-data scenario (e.g., something that behaves like a Cartesian product), still beats *every* binary join plan, regardless of how that binary plan orders its tables — it won't be magically logarithmic, but it will never be asymptotically worse than any binary alternative on the worst-case input. Pavlo flags a blog anecdote (the Kuzu author's) about meeting Don Knuth and being asked, essentially, "are these algorithms so good that they're optimal even in the worst case? Yes."
- **Complexity framing is fundamentally different from binary joins**: a WCOJ's performance is bounded by the **size of the output** and the **number of attributes compared**, not primarily by input size — and this is hard to estimate precisely without real selectivity information. By contrast, a hash join's cost (build + probe) is largely independent of selectivity — you pay to build and probe the hash table regardless of how selective the join predicate turns out to be. WCOJs can short-circuit: the instant an attribute comparison fails to match, that branch of work is abandoned, so performance actually does vary with selectivity. A related property: the **more tables** thrown at a WCOJ, the *better* its relative performance gets, because it compares across all of them at once rather than paying for sequential cascading stages the way a binary join tree must.
- **Join ordering generalizes to attribute ordering**: just as binary joins need the optimizer to pick a good table join order, WCOJs need a good **attribute** evaluation order (which attribute to compare first, second, etc.) — chosen to filter out non-matches (throw away unselective candidates) as early as possible. A student asks whether all of this still holds for a join on just one attribute; Pavlo's answer: you lose the benefit of short-circuiting across multiple attributes and the deeper data-structure tricks (singleton/fast-path optimizations, discussed in §10), but the WCOJ should still outperform a binary-join cascade whenever the intermediate results would otherwise balloon, since you're never materializing that intermediate at all.
- **History and systems**: the theoretical breakthrough proving multi-way joins *can* be worst-case optimal came from (per Pavlo, with some uncertainty about exact attribution) a 2008-era paper, likely by Thomas Neumann's academic lineage. The first two real implementations were **EmptyHeaded** (an academic prototype from Stanford) and **LogicBlox**, a commercial Datalog-based system (Datalog instead of SQL) used for reasoning/graph workloads. LogicBlox was eventually acquired, its key people left, and founded **RelationalAI** — a Julia-based relational system doing graph representations on top of relational storage, using a newer variant of Leapfrog Triejoin. **Kuzu** (University of Waterloo) is cited as a modern embedded graph database — "think DuckDB or SQLite, but for graphs" — built around these same techniques.
- **Why this matters going forward**: the SQL standard added **SQL/PGQ** (Property Graph Queries) in early 2024, letting users define property graphs over relational tables and do graph pattern-matching/traversal queries directly in SQL, with syntax influenced by Neo4j's Cypher and TigerGraph's query language. As of this lecture, **Oracle** is the only major system supporting it in production (Oracle was on the SQL standards committee); DuckDB has an experimental development branch with partial support. Pavlo's prediction: within five years, most major OLAP systems will support SQL/PGQ, and running it efficiently will require a worst-case optimal join — this is the practical reason the course covers WCOJs at all, not purely historical interest.

### 3. Leapfrog Triejoin: the core mechanism, one attribute at a time (17:22–20:59)
Leapfrog Triejoin (from the LogicBlox lineage, "2013 or 2014 paper") assumes the data is either **pre-sorted** or that an index-like data structure is built on the join keys before the join runs. In this course's own setting (scanning Parquet/ORC files on S3, which aren't pre-sorted and can't embed extra index structures), this means building the structure on the fly during the scan, with lazy-evaluation tricks to minimize that cost (the same approach Umbra's hash-trie variant takes, covered in §6 onward).

**The mechanical idea, for a single shared attribute across tables X, Y, Z**: give each table a sorted iterator over its values for that attribute. At each step, compare what all iterators currently point to. If one iterator's value is strictly less than the maximum value any other iterator is currently pointing at, that iterator cannot possibly match yet — so it **leapfrogs** forward (not a linear scan, but a jump) to the next value in its own sorted list that is ≥ the current maximum across all iterators. Repeat across all iterators in round-robin until every iterator points at the same value — a match — then advance all of them and continue. Walked through live with a 3-way single-attribute example (values 0,2,3,6,8 scattered across X, Y, Z): several rounds of "iterator X points to 0, but Y/Z point higher, so leapfrog X forward" eventually converge on all three iterators landing on 8 simultaneously. Pavlo notes the real implementation challenge is *how* to jump efficiently (a naive linear scan would be "stupid and slow"), and that this single-attribute illustration doesn't yet show how multiple join attributes interact — that requires the **trie** structure covered next.

### 4. Building a trie per table, one level per join attribute (20:59–23:03)
A **trie** (credited to Edward Fredkin, noted in-lecture as having died the previous year) is built **per table being joined**, structured so that **each level of the trie corresponds to one attribute in the join key** — different from the string/radix tries used elsewhere in databases (e.g., as an alternative to B+-trees), where levels correspond to character/digit positions rather than whole attribute values. Each trie node stores a full attribute value (not a partial digit), de-duplicated — if the same value for a given attribute level recurs, the trie has exactly one node for it, with multiple child pointers fanning out to the different sub-values possible for the next attribute. Worked example with attributes A and B: building a trie for three incoming tuples (0,0), (1,0), (2,0) produces a root → three distinct A-value children (0,1,2) → each with its own B-value children below, in sorted order — because siblings sharing a parent are always kept sorted.

### 5. Joining with tries: a full worked R ⋈ S ⋈ T example, attributes a, b, c (23:03–30:47)
Setup: join R.a = T.a, R.b = S.b, S.c = T.c, where no single table holds every attribute needed for the overall join. **The query optimizer must first fix a single, global attribute evaluation order** (here: a, then b, then c) — exactly analogous to binary-join ordering, but for attributes, not tables.

**Execution walkthrough**:
1. Start at R's trie root, traverse down to the first (lowest) `a` value — say `a=0`.
2. Probe T's trie with `a=0` (since R.a = T.a). A match exists → descend one level in both R's and T's tries.
3. R's next level (per the fixed global order) is `b`. Take R's first `b` value, probe S's trie with it (R.b = S.b). A match → now both R/S-side and T-side have committed to specific `a`/`b` values.
4. The only remaining unresolved comparison is S.c = T.c. Since both S's and T's tries are now positioned below their respective `a`/`b` matches, simply **iterate/intersect the sorted lists of `c` values** from each side's leaf-level linked list. Every value appearing on *both* sides is a genuine output tuple — and because the earlier `a`/`b` matches are already pinned, those values fill in the rest of each output row automatically.
5. Repeat for the next `b` value under the same `a`, then the next `a` value, and so on, until all of R's trie is exhausted.

**A student's question about attribute order correctness**: could `c` be compared before `b`? No — the attribute order is fixed globally by the optimizer before execution starts, exactly as join table order is fixed for binary joins; a given table's trie must respect that global order even for attributes it doesn't have (it just gets skipped at that level).

**A second student's question, on precomputing tries for every possible join ordering**: both the EmptyHeaded and the original Leapfrog Triejoin papers reportedly precompute a trie for every possible attribute/join ordering ahead of time. The Umbra authors (covered next) argue this is wasteful — the set of relevant orderings depends on which WHERE-clause predicates and filters are applied, which is query-specific and can't be enumerated once for all queries — so building the trie **on the fly**, per query, is strictly better than exhaustive precomputation.

### 6. Why Umbra's authors rejected EmptyHeaded's nested-hash-table approach (30:47–32:28)
EmptyHeaded's alternative to the trie structure is **nested hash tables**. The Umbra team's counterargument: hash tables, despite working beautifully for binary hash joins (per Lecture 9), are comparatively expensive here because a multi-way join does vastly more hash lookups than a single binary join ever would. Specific costs: (a) at minimum one key comparison per lookup just to detect a hash collision; (b) you must still store the actual keys or tuple pointers to resolve collisions; (c) random-access jumps across many separate nested hash tables thrash the CPU cache far worse than one binary join's single (possibly large, but more cache-local) hash table; (d) variable-length keys/strings still require dictionary encoding to keep things aligned, adding further dictionary-lookup indirection for deeper comparisons. These flaws in both EmptyHeaded and the original Leapfrog Triejoin's naive implementation motivate Umbra's redesign, covered next.

### 7. Umbra's hash trie: storing hashes instead of raw values (32:28–34:51)
Umbra's variant (from Thomas Neumann's group, same lineage covered for the scheduler in [[Lecture 8 - Query Scheduling and Coordination|Lecture 8]]) keeps Leapfrog Triejoin's high-level algorithm but changes the **data structure**: instead of storing actual attribute values in the trie, each node stores **64-bit hashes** of those values. The idea: a cheap hash comparison is enough to rule out most non-matches quickly ("first peek" to see if two attributes *could* match), since most comparisons end up being thrown away anyway. Mechanically, each trie node is itself a small hash table mapping a hash value to a pointer — either to a child node (next attribute level) or directly to the matching tuple. Because every key is now uniformly a 64-bit integer, there is no per-data-type branching or indirection in lookups/insertions (the same "code specialization" philosophy as JIT compilation in [[Lecture 7 - JIT Query Compilation and Code Generation|Lecture 7]], but achieved by normalizing the *data* rather than generating specialized *code*). Hash collisions are possible (Umbra reportedly uses a fast hash like MurmurHash, or possibly xxHash — Pavlo wasn't fully certain which) but rare enough that a tuple-level equality check at the very end, only on an actual hash match, suffices to catch false positives.

### 8. Tagged pointers: packing metadata into unused address bits (34:51–37:52)
Umbra's real "magic," per Pavlo, is in how it stores pointers to enable **lazy materialization** (§9) cheaply. Root buckets are 16 bytes: 8 bytes (64 bits) for the hash, 8 bytes (64 bits) for a pointer to either the next trie level or the actual tuple. Reusing a trick already seen elsewhere in the course ("Germans love sticking things in pointers where they have unused bits"): x86-64 hardware only actually uses 48 bits for real memory addresses and ignores the rest, so the remaining 16 bits of a 64-bit pointer are repurposed to store:
1. A **single-bit "singleton" flag** — set when there's a direct path straight to the leaf/bottom level with nothing of interest in between (see §9).
2. A **single-bit "expansion" flag** — records whether the levels below this pointer have actually been allocated/materialized yet, supporting lazy materialization (§10).
3. **14 bits for a "chain length" counter** — since trie-level entries are fixed-size (16 bytes), this counter alone tells you how many elements to expect when traversing the bottom-level leaf list, with no separate length field needed.

### 9. The "singleton" optimization: skipping single-entry trie levels (37:52–40:21)
As you descend a trie, hash-table node sizes tend to shrink — deeper levels increasingly often hold only a single entry (little duplication for a specific combination of upper-level values). Rather than allocating and traversing a full hash-table node for a level that has exactly one entry, Umbra stores a **fast-path pointer** straight down to the bottom, skipping the intermediate single-entry node entirely, flagged by the **singleton bit** from §8. A student confirms this bit can fire at *any* depth in the trie, not just near the root — any time a traversal step would otherwise land on a one-entry node, the singleton flag lets it bypass straight to the leaf.

### 10. Lazy trie expansion: building only what the join actually touches (40:21–47:28)
Unlike LogicBlox's/EmptyHeaded's earlier approach of populating the **entire** trie before any join work begins, Umbra populates only the root level and the bottom (leaf) level up front, leaving everything in between **unexpanded** until a lookup actually needs to traverse that path. A student explicitly questions this (shouldn't you front-load build-side work to make probes faster?) — Pavlo's answer: when joining three or more tables simultaneously, the memory pressure of fully materializing a complete nested data structure for *every* table at once (imagine each input table being 10+ terabytes) would be prohibitive; lazy expansion trades some probe-time cost for avoiding that blowup. Mechanically: when a traversal reaches a not-yet-expanded point (expansion bit = 0), it fast-passes straight to the bottom leaf list, scans along it using the chain-length counter to know how many entries to expect, *then* allocates and populates the missing intermediate node, updates pointers to the relevant sub-ranges of the leaf list, and flips the expansion bit to 1 so any future traversal down that same path sees the fully expanded structure directly.

**Benchmark cited from the paper**: comparing EmptyHeaded, LogicBlox's original Leapfrog Triejoin, Umbra-with-Leapfrog-Triejoin, and Umbra-with-hash-trie, computing a 3-clique (triangle) subgraph query over three real graph datasets — Google+, Orkut, and Twitter. On the most highly-connected dataset (Twitter), the eagerly-materializing approaches (EmptyHeaded, original Leapfrog Triejoin) **timed out** entirely, because fully building the nested trie/hash-table structure up front was too expensive; Umbra's lazily-materializing hash trie completed, demonstrating the real, practical benefit of lazy materialization specifically under memory pressure, even though it isn't as fast as a fully-prebuilt structure would be on smaller, less-connected data.

### 11. The honest limitation: multi-way joins still need binary joins too (47:28–48:48)
The Umbra paper's own experiments (on TPC-H-style benchmarks) show that for ordinary, non-blowup-prone binary joins — even unfiltered — a multi-way/WCOJ approach is **not** as performant as a standard binary join. The benefit only appears when intermediate results would otherwise balloon (the worst-case scenario this lecture opened with). The practical implication: a real system needs **both** algorithms available, and an optimizer capable of deciding, per join in a query plan, which to use — directly analogous to choosing sort-merge vs. hash vs. nested-loop join (binary join algorithm selection, covered earlier in the intro course). Umbra extends its optimizer with **heuristics** based on collected statistics to make this choice on the fly. Class discussion flags concrete heuristics: joins on primary/foreign keys are a strong "safe to use binary join" signal (known not to blow up); self-joins on edge tables for graph traversals, or joins on non-key attributes, are the cases where results are likely to blow up and a WCOJ should be preferred. Pavlo's caveat: primary-key/foreign-key joins are the most common case in practice, but the blow-up-prone cases "still exist enough" to matter.

### 12. Factorization: DuckDB/CWI's orthogonal optimization (48:48–50:40)
As a closing optimization — not itself a WCOJ technique, and explicitly **not useful for ordinary binary joins** — Pavlo covers **factorization**, drawn from work by the CWI (the Fast Lanes paper's authors) on an experimental DuckDB branch adding SQL/PGQ support. Their broader argument: dedicated graph databases (Neo4j and similar) are "fundamentally flawed" because they store edges/vertices in inefficient dedicated data structures that ignore decades of relational-engine optimization (vectorization, compression, better optimizers — all covered earlier in this course) that a modern analytical relational engine already has. **Factorization's core idea**: rather than materializing the same duplicated tuple over and over when a join (or any operator) produces repeats, store only the **unique values** plus a **counter column** recording how many times that tuple would have appeared. This directly targets the exact intermediate-blowup problem from §1 — a factorized representation can represent a massive, repetitive intermediate result compactly. The catch: every operator in the engine must be made aware it may be operating on factorized tuples and account for the counter correctly (e.g., a `COUNT` query must read and respect the counter column, not just count rows naively) — this can't be bolted on as an invisible internal detail. Pavlo's assessment: "simple trick, nobody does this" in production relational engines yet, but he expects it will eventually be necessary.

### 13. Benchmark: DuckDB+PGQ+WCOJ vs. Neo4j (50:40–54:07)
Graphs from the CWI paper comparing Neo4j against an extended DuckDB (with SQL/PGQ support, vectorized execution, and compression, though apparently only the WCOJ piece, not full factorization, in this particular benchmark) and against Umbra with its hash trie, on the **LDBC Social Network Benchmark** (a graph-pattern-matching workload created with the involvement of CWI researchers). Result, at multiple scale factors, on a log scale: **Neo4j is crushed** by both DuckDB-with-WCOJ and Umbra — despite Neo4j being, per Pavlo, the most heavily-funded (~$200M raised) and most recognized graph database brand. His explanation: Neo4j's dedicated-but-inefficient separate vertex/edge data structures with pointer-chasing lose to relational engines that bring 10-20 years of orthogonal optimizations (vectorization, compression, join algorithms) to bear on the same problem. A student asks why Umbra is *slower* at scale factor 100 than at scale factor 30 in one of the benchmark's queries; Pavlo doesn't have a confident answer and flags both this result and the broader comparison as evidence both for why you'd want a WCOJ for these query shapes, and for why a specialized graph database isn't obviously the right answer either.

### 14. Bonus topic, unrelated to joins: database system profiling (54:07–1:09:42)
Explicitly flagged by Pavlo as a change of subject, prompted by a student's earlier (weeks-old) question about hardware performance counters, and presented using slides he notes are a few years old (from a prior system he worked on, referencing an engine named after his dog, "NoisePage").
- **The crudest method**: attach a debugger (GDB), pause the running program repeatedly, record the stack trace each time, and tally which function appears most often — "ghetto," but it works; this is conceptually what `perf`'s sampling does, just manual.
- **Amdahl's Law** as the reason to target the right function: if a function consumes 60% of runtime and you make it 2x faster, overall speedup is given by 1 / (fraction-sped-up/speedup + fraction-unchanged) — worked numerically to 1.4x overall, a reminder to think about where optimization effort actually pays off before diving in.
- **Valgrind** (specifically its **callgrind** sub-tool): heavyweight instrumentation that times every function call while your program runs in user space, visualized afterward with KCachegrind — shows call graphs, time percentages, invocation counts; **massif** is Valgrind's companion tool for tracking memory allocation over time; **memcheck** finds leaks. Major caveat: because Valgrind instruments everything, the program runs substantially slower under it, which can distort timing-sensitive behavior (notably, may hide or alter race conditions you'd see at real speed) and gives the real-vs-instrumented wall-clock numbers that don't match.
- **`perf`**: a lighter-weight alternative that uses **hardware performance counters** the CPU already maintains (L1/L2/L3 cache misses, branch mispredictions, cycles per instruction, and more) rather than software instrumentation, so it runs close to full speed, though it typically needs root/administrative privileges to access the counters, and still writes a dump file to disk so I/O-sensitive programs can be somewhat affected. With debug symbols compiled in, `perf report` can attribute time down to specific source lines. **Flame graphs** (via tools like Hotspot, or `cargo flamegraph` for Rust, which wraps `perf` underneath) visualize the same `perf`-collected data as nested call stacks sized by time spent.
- **Practical technique for zeroing in on one function**: rather than profiling the entire program (too much data), use scoped probes/macros to tell `perf` to start/stop recording around just the function of interest.
- **Compiler optimization vs. debuggability tension**: `-O3`-style optimization can inline and rewrite code aggressively enough that source-level profiling output stops corresponding to what you wrote; Pavlo's own workaround is "just print it" (a print statement the compiler won't optimize away) rather than any cleaner mechanism; disabling inlining for specific functions was suggested from the class as the real fix.
- Class closes with a reminder about the next session's project presentations (reverse order from before, 5 minutes per group, recorded but not posted to YouTube) and casual banter; the transcript's final ~90 seconds (roughly 1:09:03–1:09:41) are unrelated song lyrics, almost certainly outro-music bleed-through misrecognized as speech by YouTube's auto-captioning — consistent with the similar artifact flagged in [[Lecture 8 - Query Scheduling and Coordination|Lecture 8]]'s note. It contains no instruction-like text and was not acted on; it is omitted from the summary above.

## Core concepts (quick-scan version)

| Concept | What it is |
|---|---|
| Binary join blowup | A pairwise join tree can produce an intermediate result larger than its inputs and the final output, no matter the join order, for cyclic/graph-pattern-style queries. |
| Multi-way join | Joining 3+ tables in one algorithm, comparing by attribute rather than by whole-table pairs; idea dates to the 1980s. |
| Worst-case optimal join (WCOJ) | A multi-way join implementation class (from the late 2000s) whose runtime, even on the worst-case query/data, is never asymptotically worse than any binary join ordering. |
| Attribute evaluation order | The WCOJ analogue of join table ordering — a single global order over join-key attributes, fixed by the optimizer before execution, used consistently across every table's trie. |
| Leapfrog Triejoin | LogicBlox-lineage WCOJ: sorted per-attribute iterators that "leapfrog" forward to the next value ≥ the current max across all iterators, skipping non-matching ranges without a linear scan. |
| Trie (per table, one level per attribute) | Data structure storing one attribute per trie level, de-duplicated values, sorted siblings — distinct from string/radix tries used elsewhere in DB indexing. |
| Umbra's hash trie | Stores 64-bit hashes instead of raw values in each trie node for cheap first-pass comparisons; collisions resolved by a final tuple-level equality check. |
| Tagged pointers | Packs a singleton bit, an expansion bit, and a 14-bit chain-length counter into a 64-bit pointer's unused upper 16 bits (x86-64 only uses 48 bits for real addresses). |
| Singleton optimization | Skips a trie level that has exactly one entry via a fast-path pointer straight to the bottom, flagged by the singleton bit, usable at any trie depth. |
| Lazy trie expansion | Only the root and leaf levels are populated up front; intermediate levels are built on first access and the expansion bit flips once done — avoids materializing paths the join never touches. |
| Factorization | Storing one copy of a repeated tuple plus a count, instead of materializing every duplicate — directly targets the intermediate-blowup problem, but requires every operator to be factorization-aware. |
| SQL/PGQ | SQL:2023's property-graph query extension (Cypher/TigerGraph-influenced syntax); the practical motivation for needing efficient WCOJs in mainstream relational engines. |
| perf vs. Valgrind/callgrind | perf uses low-overhead hardware performance counters (needs root); Valgrind/callgrind is heavyweight software instrumentation that slows the program but needs no special privileges. |

## Explain it simply (the Feynman test)
Imagine you're trying to find every trio of mutual friends in a giant group (a "friend triangle"). The clumsy way: pick two people, write down every pair of friends between them (a big list), then go through that whole list checking which pairs also both know a third specific person — most of what you wrote down gets thrown away once you check the third person, but you still had to write it all down first. That's a binary join: it builds a full intermediate list before it can filter it, and if the group is highly connected, that intermediate list can be enormous even though hardly any of it survives to the final answer.

The multi-way join's trick: instead of listing pairs first, line up three fingers — one per friend-list — all starting at the smallest name alphabetically. Compare where all three fingers are pointing. If one finger is behind the others, don't crawl forward one name at a time — jump it straight to the next name that's at least as far along as the others ("leapfrog"). Keep leapfrogging until all three fingers land on the exact same name at the same time — that's a real triangle, found without ever writing down any of the "almost but not quite" partial matches. You only ever write down real triangles, never discarded almost-matches.

The "hash trie" refinement is just: instead of writing out people's actual names on your scratch paper (slow to compare), write a short numeric code for each name first. Comparing two short codes is much faster than comparing two full names — you only bother looking at the real name if two codes happen to match, which is rare. And "lazy expansion" just means: don't bother writing out the detailed notes for a friend group you never end up checking — only write them the first time you actually need them.

## First-principles breakdown
**Claim examined**: "Worst-case optimal join algorithms are asymptotically better than any binary join plan for queries whose intermediate results would otherwise blow up."

1. **Plain restatement, stripped of branding**: for certain join query shapes (cyclic/graph-pattern joins, where no acyclic join tree exists that avoids an oversized intermediate), any algorithm that insists on fully materializing a complete pairwise intermediate result before moving to the next join step is bounded below by the size of that intermediate — and that intermediate can be provably larger (per the AGM/Ngo-Porat-Ré-Rudra theoretical results this lecture doesn't name but the algorithms it covers are built on) than the query's actual final output. An algorithm that *never* materializes that intermediate at all cannot be bounded by its size.
2. **The more basic truth underneath**: a binary join tree's intermediate-result size is a structural consequence of committing to an *order* over pairs of tables before knowing which partial combinations will ultimately survive to the final join. Committing to an order throws away information (which other tables' constraints exist) that a simultaneous, all-attributes-at-once comparison retains. WCOJs are not "smarter" in some vague sense — they specifically avoid this premature commitment by deferring materialization until every relevant attribute comparison across every participating table has had a chance to prune a candidate.
3. **What's empirically grounded here vs. what's the lecture's own framing**: the lecture's definition of "worst-case optimal" (never asymptotically worse than the best binary ordering, on the worst input) is Pavlo's own simplified restatement of a circular definition he found online, not a direct quote of the peer-reviewed theoretical result (Ngo, Porat, Ré, Rudra 2012/2018; Veldhuizen's Leapfrog Triejoin paper, 2012/2013) — the underlying AGM-bound-based optimality proofs are real and published, but this lecture's verbal gloss on "worst-case optimal" is a simplification, not the formal theorem statement itself.
4. **Where the rebuild reveals a boundary condition**: §11 is the clearest place the lecture itself overturns its own framing — on ordinary TPC-H-style, non-blowup-prone binary joins, the WCOJ approach loses to a plain binary join, even unfiltered. This means "worst-case optimal" is a guarantee about the *worst case*, not a claim that the algorithm is uniformly faster — exactly analogous to how an O(n log n) sort can lose to an O(n²) sort on small, already-nearly-sorted inputs due to constant-factor overhead. The practical consequence (explicit in the lecture) is that no single algorithm choice is correct for all queries; the optimizer must decide per-join, the same structural problem as binary join-algorithm selection (hash vs. sort-merge vs. nested-loop) covered earlier in the broader CMU database curriculum.
5. **A second, narrower claim worth separating out**: "hash tables are worse than tries for multi-way joins" (§6) rests on Umbra's own stated reasoning (cache-locality loss from many nested random-access hash tables, collision bookkeeping overhead) rather than on an independent, cited benchmark in this lecture — it's the Umbra authors' design justification, reported secondhand by Pavlo, not a result this lecture itself demonstrates numerically against EmptyHeaded's actual hash-table implementation.

## Visual representation
```mermaid
flowchart TD
    subgraph Binary["Binary join tree — R ⋈ S ⋈ T (cyclic/triangle query)"]
        direction TB
        B1["Pick a join order, e.g. (R ⋈ S) ⋈ T"] --> B2["Materialize FULL R ⋈ S intermediate"]
        B2 -->|"intermediate can be\nmuch larger than inputs\nAND final output"| B3["Join intermediate against T"]
        B3 --> B4["Most of the materialized\nintermediate gets thrown away"]
    end

    subgraph WCOJ["Worst-case optimal join — same query"]
        direction TB
        W1["Fix ONE global attribute order: a, then b, then c"] --> W2["Build/traverse per-table tries,\none level per attribute"]
        W2 --> W3["Leapfrog iterators across tables\non attribute a — skip non-matches"]
        W3 --> W4["Descend only on confirmed matches\n(attribute b, then c)"]
        W4 --> W5["Only REAL output tuples\nare ever materialized"]
    end

    Binary -.->|"loses when output >> input\n(graph-pattern / cyclic joins)"| Decision{"Optimizer picks\nper join in the plan"}
    WCOJ -.->|"loses on ordinary\nTPC-H-style acyclic joins"| Decision
    Decision --> Pick["Use binary join OR WCOJ\nbased on statistics / heuristics\n(e.g. PK/FK join → binary;\nself-join on edge table → WCOJ)"]

    classDef opt fill:#eef,stroke:#446;
    class WCOJ opt
```

## Worked example — built directly in your vault
A full production-grade hash trie with tagged pointers and lazy expansion is out of scope for a vault demo, but the *core algorithmic idea* — generic join / leapfrog-style multi-way join avoiding the intermediate blowup a pairwise join tree hits — is small enough to implement directly and measure, which is exactly what the lecture's own triangle-query example (R ⋈ S ⋈ T on a graph-like dataset) calls for.

`Examples/Lecture10-generic_join_triangle.py` implements:
1. A **triangle query** over a small, deliberately densely-connected toy graph (edges table `E(src, dst)`, self-joined three ways to find triangles `E(a,b), E(b,c), E(a,c)`) — exactly the "self-join on an edge table" scenario §11 flags as a case where binary joins blow up.
2. A **binary join tree** baseline: joins `E ⋈ E` first (on the shared middle vertex), fully materializing that intermediate, then joins the result against `E` again for the final triangle check — reproducing the §1 blowup (the `E ⋈ E` intermediate contains every 2-hop path in the graph, most of which are not part of any triangle).
3. A **generic join / leapfrog-style multi-way join**: for each candidate vertex `a`, intersects `a`'s out-neighbors with the set of vertices that have an edge back from some out-neighbor, attribute by attribute, never materializing anything except confirmed triangles.
4. A self-check comparing both algorithms' final triangle sets (must be identical) and counting how many intermediate tuples each approach actually materializes, asserting the multi-way join materializes strictly fewer.

```python
"""
Lecture 10 - Worst-case optimal join demo: a toy "generic join" / leapfrog-style
multi-way join for a triangle query, contrasted against a binary join tree that
pays for the full intermediate-result blowup the lecture describes.

shortcut: uses Python dicts/sets instead of real sorted tries with leapfrog
iterators or tagged pointers - this isolates the ASYMPTOTIC behavior (how many
intermediate tuples get materialized), not the low-level data-structure tricks
(hashing, singleton bit, lazy expansion) Umbra actually uses for speed.
Upgrade: replace the dict-based adjacency lookups with real sorted lists plus
an explicit leapfrog-seek function if you want to demo the iterator mechanics
from Section 3, not just the materialization-count difference.
"""
import itertools
import random


def make_dense_graph(num_vertices: int, edge_prob: float, seed: int = 42):
    """A graph with real triangles, dense enough that 2-hop paths vastly
    outnumber actual triangles - the exact shape that makes binary joins
    blow up."""
    random.seed(seed)
    edges = set()
    for u, v in itertools.permutations(range(num_vertices), 2):
        if random.random() < edge_prob:
            edges.add((u, v))
    return edges


def binary_join_triangles(edges):
    """Binary join tree: (E JOIN E) JOIN E, materializing the FULL 2-hop
    intermediate before checking the closing edge."""
    # Step 1: E(a,b) JOIN E(b,c) on shared middle vertex b -> all 2-hop paths.
    by_src = {}
    for (u, v) in edges:
        by_src.setdefault(u, []).append(v)

    two_hop_intermediate = []  # (a, b, c) for every path a->b->c
    for (a, b) in edges:
        for c in by_src.get(b, []):
            two_hop_intermediate.append((a, b, c))

    # Step 2: join the (a,b,c) intermediate against E(a,c) to close the triangle.
    triangles = set()
    for (a, b, c) in two_hop_intermediate:
        if a != c and (a, c) in edges:
            triangles.add(tuple(sorted((a, b, c))))

    return triangles, len(two_hop_intermediate)


def generic_join_triangles(edges):
    """Multi-way / leapfrog-style join: for each vertex a, intersect its
    out-neighbors (candidates for b) directly against the set of vertices
    that close the triangle via edge (a, c), never materializing a full
    2-hop intermediate. Mirrors binary_join_triangles' exact match condition
    -- edges (a,b), (b,c), (a,c) all present -- just computed attribute-by-
    attribute instead of via a full pairwise intermediate."""
    by_src = {}
    for (u, v) in edges:
        by_src.setdefault(u, set()).add(v)

    triangles = set()
    materialized = 0  # count of candidate tuples ever produced, for comparison
    vertices = sorted(set(u for u, v in edges) | set(v for u, v in edges))

    for a in vertices:
        a_out = by_src.get(a, set())          # candidates for b: a -> b
        for b in a_out:
            # leapfrog-style attribute-at-a-time intersection: b's
            # out-neighbors intersected with a's out-neighbors gives exactly
            # the c's for which both (b,c) and (a,c) hold.
            c_candidates = by_src.get(b, set()) & a_out
            for c in c_candidates:
                materialized += 1
                if a != b and b != c and a != c:
                    triangles.add(tuple(sorted((a, b, c))))

    return triangles, materialized


def self_check():
    edges = make_dense_graph(num_vertices=14, edge_prob=0.35)

    binary_triangles, binary_intermediate_count = binary_join_triangles(edges)
    generic_triangles, generic_intermediate_count = generic_join_triangles(edges)

    print(f"Graph: {len(edges)} edges")
    print(f"Binary join tree:   {binary_intermediate_count} intermediate tuples materialized, "
          f"{len(binary_triangles)} triangles found")
    print(f"Generic/WCOJ join:  {generic_intermediate_count} intermediate tuples materialized, "
          f"{len(generic_triangles)} triangles found")

    assert binary_triangles == generic_triangles, (
        "Both algorithms must find the exact same set of triangles."
    )
    assert generic_intermediate_count < binary_intermediate_count, (
        "Expected the multi-way join to materialize strictly fewer intermediate "
        "tuples than the binary join tree's full 2-hop intermediate - if this "
        "fails, the graph may not be dense enough to show the blowup; try a "
        "higher edge_prob."
    )
    print("Self-check passed: multi-way join avoided the binary join's intermediate blowup.")


if __name__ == "__main__":
    self_check()
```

Run it with `python3 Examples/Lecture10-generic_join_triangle.py`. Expected output: both algorithms agree on the exact same triangles, but the binary join tree's `E ⋈ E` intermediate (every 2-hop path in the graph) is substantially larger than the number of candidate tuples the multi-way join ever has to produce — on a graph with ~35% edge density and 14 vertices, the 2-hop intermediate typically runs several times larger than the number of real triangles, mirroring the lecture's own claim that a cyclic/triangle join's binary intermediate can balloon regardless of join order.

## Real-world implementation guide
1. **Default to binary joins; reach for a multi-way/WCOJ approach only when you can identify a specific blow-up-prone join shape** — self-joins on an edge/adjacency table, graph-pattern/path queries, or joins on non-key (non-PK/FK) attributes where selectivity is unknown or low. The lecture's own TPC-H benchmark result (§11) is a direct warning against defaulting to WCOJ everywhere.
2. **If you're evaluating or building support for graph-pattern queries (SQL/PGQ, Cypher-like syntax, recursive traversals), check whether the engine actually implements a worst-case optimal join underneath**, rather than translating the pattern into a cascade of ordinary binary self-joins — per §13's benchmark, this is the single biggest differentiator between an analytical relational engine with WCOJ support and a dedicated graph database without comparable relational-engine optimizations.
3. **Treat attribute evaluation order as a real optimizer decision, not an afterthought**, if implementing or tuning a WCOJ-capable system — exactly as join table order matters for binary joins, the lecture is explicit that attribute order is fixed once, globally, before execution, and a bad choice forfeits the early-pruning benefit the whole approach depends on.
4. **If you need both algorithms in one engine, build (or demand from a vendor) heuristics that key off known safe signals** — primary-key/foreign-key joins as a strong "use binary join" signal, self-joins/non-key joins as a "consider WCOJ" signal — rather than trying to derive a perfect cost model, since §11 notes even Umbra only uses heuristics, not a precise cost estimate, to choose.
5. **Treat factorization as a forward-looking idea, not yet a mainstream production feature** (per §12's "nobody does this" framing) — if you're designing new query-execution internals from scratch, consider whether a counter-augmented, deduplicated intermediate representation is feasible for your operators; if you're just operating an existing engine, don't expect to find it, and don't assume today's intermediate-result sizes already account for it.
6. **When profiling a database system's own performance (§14), start with `perf` for anything hardware-counter-related (cache misses, branch mispredictions, cycles/instruction) and reach for Valgrind/callgrind only when you specifically need call-graph/invocation-count detail and can tolerate a much slower run** — and compile with debug symbols either way, or you'll only see library names/addresses rather than actual source lines.

## What the source doesn't tell you — community perspective
- **The theoretical foundation this lecture gestures at but doesn't name precisely is real, peer-reviewed, and predates the lecture's framing.** The AGM bound (Atserias, Grohe, Marx, 2008) and the Ngo-Porat-Ré-Rudra (NPRR) worst-case-optimal join algorithm (PODS 2012, extended journal version in *Journal of the ACM* 2018) are the actual theoretical results underlying "worst-case optimal." Mihalis Yannakakis-style acyclic query processing predates all of this for the *acyclic* special case — WCOJs specifically matter for *cyclic* queries like the triangle query this lecture uses throughout. Source: Ngo, Porat, Ré, Rudra, ["Worst-case Optimal Join Algorithms," Journal of the ACM 65(3), 2018](https://dl.acm.org/doi/10.1145/3180143) (originally PODS 2012, [arXiv:1203.1952](https://arxiv.org/abs/1203.1952)).
- **Leapfrog Triejoin's own paper is more precise about its optimality claim than this lecture's verbal gloss.** Veldhuizen's paper (the actual LogicBlox paper this lecture discusses without naming the author) proves Leapfrog Triejoin is worst-case optimal "up to a log factor" in the NPRR sense, and specifically demonstrates it is worst-case optimal for *finer-grained* instance classes (defined by projection-cardinality constraints) where NPRR itself is provably **not** optimal — with a concrete counterexample where Leapfrog Triejoin runs in O(n log n) while NPRR takes Θ(n^1.375). This nuance (one WCOJ algorithm can dominate another on specific instance classes) isn't mentioned in the lecture. Source: Veldhuizen, ["Leapfrog Triejoin: A Simple, Worst-Case Optimal Join Algorithm," ICDT 2014 / arXiv:1210.0481](https://arxiv.org/abs/1210.0481).
- **Whether WCOJs have made real practical impact outside niche graph/Datalog systems is a live, contested question in the database community, not a settled "yes."** A 2025 Hacker News discussion directly asking "have worst-case optimal join algorithms made a practical impact" surfaces exactly the caveat this lecture's own §11 demonstrates empirically: getting the benefit in practice depends heavily on knowing the right attribute/variable ordering, which in turn depends on conditional-cardinality statistics most production databases don't actually track — meaning a "worst-case optimal" algorithm can still underperform a well-chosen alternative (e.g., Yannakakis's algorithm for acyclic queries) in realistic settings. The same thread points to "instance-optimal" joins as an actively-researched successor framing. Source: ["Have worst case optimal join algorithms made a practical impact?" — Hacker News discussion](https://news.ycombinator.com/item?id=45112012).
- **A 2025 academic survey specifically on *why* WCOJs haven't been widely adopted into mature RDBMSs independently confirms this lecture's §11 finding** — that WCOJs can beat binary joins by orders of magnitude on densely cyclic patterns (e.g., clique-finding) but frequently *underperform* traditional binary join plans on standard acyclic analytical workloads like TPC-H and the Join Order Benchmark — and adds that suboptimal attribute-ordering choices are a specific, named failure mode degrading WCOJ performance in practice, not just a theoretical footnote. Source: ["On Practical Considerations for the Adoption of Worst-Case Optimal Joins in RDBMSs," International Journal of Advanced Computer Science and Applications, 2026](https://thesai.org/Downloads/Volume17No7/Paper_82-On_Practical_Considerations_for_the_Adoption_of_Worst_Case.pdf).
- **The factorization idea this lecture calls "nobody does this" is, as of shortly after this lecture, actively being built into DuckDB by the same CWI group the lecture credits for the SQL/PGQ benchmark.** A 2024/2025 CWI paper, "Adaptive Factorization Using Linear-Chained Hash Tables," describes integrating factorized aggregations and worst-case optimal joins directly into DuckDB with an *adaptive* mechanism that only applies them when they actually help — built on a new "Linear-Chained" hash table design — explicitly targeting all SQL queries in DuckDB, not only SQL/PGQ-phrased graph queries. This means the lecture's framing of factorization as a forward-looking, unimplemented idea was accurate at lecture time but is actively being closed as a gap by the same research group. Source: Groß, Boncz, ["Adaptive Factorization Using Linear-Chained Hash Tables," CIDR 2025](https://vldb.org/cidrdb/papers/2025/p21-gro.pdf).

## Deeper commentary — how this applies to your setup specifically
No specific user project or system context is available for this note, so this stays general. The practical lesson for a working data engineer or architect evaluating systems is a diagnostic one, in the same spirit as [[Lecture 8 - Query Scheduling and Coordination|Lecture 8]]'s scheduling lens: if you're choosing or building a system that needs to run graph-pattern, recursive, or many-way self-join queries (social graphs, fraud-ring detection, bill-of-materials explosions, dependency-graph traversals), the concrete question this lecture equips you to ask a vendor or an open-source project's documentation is not "does it support graph queries" but "does its join engine do anything different when the query is cyclic, or does every graph-pattern query get translated into a cascade of ordinary binary self-joins under the hood?" If the latter, expect exactly the intermediate-blowup behavior this lecture opens with, regardless of how good the system's binary-join engine otherwise is. Conversely, if you're building a system yourself and your workload is predominantly star-schema, primary-key/foreign-key joins (the common case the lecture itself names), investing in a WCOJ implementation is very likely not worth the complexity — the lecture's own TPC-H result argues against defaulting to it.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Identify whether any join in your own workload is a self-join on an adjacency/edge-style table, or a cyclic join pattern — that is the specific shape this lecture's WCOJ material targets, not joins in general.
- [ ] Before adopting or building a worst-case optimal join, confirm your optimizer (or your own heuristics) can actually choose between binary and multi-way algorithms per-join — a WCOJ-only system will lose on ordinary acyclic workloads per §11.
- [ ] If evaluating a graph-query feature (SQL/PGQ or otherwise) in any relational engine, ask specifically whether cyclic patterns get a dedicated multi-way join path or fall back to binary self-joins.
- [ ] Treat "worst-case optimal" as a guarantee about the worst case only, not a universal speed claim — the community-research links above (HN discussion, 2025/2026 survey) show this is a live debate, not settled.
- [ ] If profiling your own system's performance, default to `perf` (hardware counters, lower overhead) over Valgrind/callgrind, reserving the latter for cases needing detailed call-graph/invocation data and tolerant of a much slower run.

## Questions / things to decide for your own vault
- Should this vault eventually add a note on the Ngo-Porat-Ré-Rudra / AGM-bound theoretical foundation directly (as a primary-source deep-dive), given this lecture only gestures at it secondhand and with some hedging ("I think it was Thomas Neumann's PhD advisor, but I might be wrong")?
- Does the toy `Examples/Lecture10-generic_join_triangle.py` demo warrant a follow-up upgrade to real sorted-list leapfrog iterators (per its own shortcut comment) once a lecture more directly covering iterator-based query execution internals exists in this vault?

## Practice
- Exercises: [[Lecture 10 - Exercises]] / Answers: [[Lecture 10 - Exercises - Answers]]
- Quiz: [[Lecture 10 - Quiz]] / Answers: [[Lecture 10 - Quiz - Answers]]
- First-Principles Assignments: [[Lecture 10 - First-Principles Assignments]] / Answers: [[Lecture 10 - First-Principles Assignments - Answers]]

Flashcards for this course are in the source-wide deck, tagged `#flashcards/cmu-adb/lec10` — see [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]].

## Sources (external, beyond the original material)
- [15-721 Course Site, Spring 2024](https://15721.courses.cs.cmu.edu/spring2024/)
- [Ngo, Porat, Ré, Rudra — Worst-case Optimal Join Algorithms (Journal of the ACM 65(3), 2018; originally PODS 2012)](https://dl.acm.org/doi/10.1145/3180143) / [arXiv:1203.1952](https://arxiv.org/abs/1203.1952)
- [Veldhuizen — Leapfrog Triejoin: A Simple, Worst-Case Optimal Join Algorithm (arXiv:1210.0481)](https://arxiv.org/abs/1210.0481)
- [Have worst case optimal join algorithms made a practical impact? — Hacker News discussion](https://news.ycombinator.com/item?id=45112012)
- [On Practical Considerations for the Adoption of Worst-Case Optimal Joins in RDBMSs (IJACSA, 2026)](https://thesai.org/Downloads/Volume17No7/Paper_82-On_Practical_Considerations_for_the_Adoption_of_Worst_Case.pdf)
- [ten Wolde, Singh, Szárnyas, Boncz — DuckPGQ: Bringing SQL/PGQ to DuckDB (VLDB 2023)](https://ir.cwi.nl/pub/33317/33317.pdf)
- [Groß, Boncz — Adaptive Factorization Using Linear-Chained Hash Tables (CIDR 2025)](https://vldb.org/cidrdb/papers/2025/p21-gro.pdf)

## Footnotes
[^1]: Ngo, H. Q., Porat, E., Ré, C., and Rudra, A. "Worst-case Optimal Join Algorithms." *Journal of the ACM* 65(3), Article 16, 2018 (originally presented at PODS 2012). The theoretical result (building on Atserias, Grohe, and Marx's 2008 AGM bound) that this lecture's "worst-case optimal" definition is a simplified, verbal restatement of — cited directly rather than invented, since the lecture itself discusses this lineage without precisely naming the paper.
[^2]: Veldhuizen, T. L. "Leapfrog Triejoin: A Simple, Worst-Case Optimal Join Algorithm." ICDT 2014 / arXiv:1210.0481. The LogicBlox paper this lecture's §3-5 describes (the lecture discusses its content and 2013/2014 publication without naming the author directly).
[^3]: No separate citation available in this session for the specific Umbra hash-trie paper (Umbra's own multi-way join implementation, §6-10) — the lecture describes it from its own slides/paper reading rather than a citation this note could independently verify via web search in this session; treat the Umbra-specific implementation details in this note as sourced only from the lecture's transcript, not cross-checked against Umbra's original publication.

## Claude's pick — what I'd flag as most important
- The single most transferable idea in this lecture is the reframing in §1-2: a binary join's intermediate-result size is a *consequence of committing to an order before all constraints are known*, not an unavoidable cost of joining — that's the one sentence worth carrying into any discussion of query optimization generally, not just WCOJs specifically.
- Section 11 (multi-way joins losing to binary joins on ordinary TPC-H-style workloads) deserves outsized attention precisely because it's the lecture undercutting its own headline technique with real evidence — the practical lesson is "know when NOT to use this," which is easy to skip past when a lecture's main thrust is explaining a cool algorithm.
- The lazy-materialization benchmark in §10 (EmptyHeaded/original Leapfrog Triejoin timing out on the Twitter graph while Umbra's lazy hash trie completes) is the one piece of concrete, numeric evidence in the lecture that memory pressure, not just asymptotic complexity, is a first-order concern for these algorithms in practice.

## Related
- Previous: [[Lecture 9 - Parallel Hash Join Algorithms]]
- Next: [[Lecture 11 - User-Defined Function Optimizations]]
- MOC: not yet built — this course's MOC note does not exist yet in this vault as of this unit's creation.
- Links note: [[CMU Advanced Database Systems (15-721, Spring 2024) - Links]]
- Flashcards: [[CMU Advanced Database Systems (15-721, Spring 2024) - Flashcards]]
