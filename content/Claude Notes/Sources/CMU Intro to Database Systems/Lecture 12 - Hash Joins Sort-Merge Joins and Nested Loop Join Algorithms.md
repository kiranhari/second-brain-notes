---
title: "Lecture 12 — Hash Joins, Sort-Merge Joins, Nested Loop Join Algorithms"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 12
tags: [book-notes, databases, joins, query-execution, course-notes, cmu-db]
status: done
---

# Lecture 12 — Hash Joins, Sort-Merge Joins, Nested Loop Join Algorithms

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 12: "Hash Joins, Sort-Merge Joins, Nested Loop Join Algorithms." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=YIdIaPopfpk&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=12), published 7 Oct 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Stated runtime 1:19:13. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> There are only three ways to join two tables — nested loops, sorting, or hashing — and because disk I/O (not CPU comparisons) is the cost that matters, the right choice is almost always a hash join unless the data is already sorted or an index already exists, with every variant covered here being a different answer to the same question: how much of the smaller table can I keep in memory at once?

## Why this matters
Lectures 10–11 covered latching over tree structures and external merge sort/aggregation. This lecture is the payoff: joins are, per Pavlo, "the most expensive thing" a single-node OLAP/analytical database spends its time on, and every algorithm here (nested loop, sort-merge, hash) is a direct application of the same external-sort-era "divide and conquer" idea — break a problem too big for memory into pieces that do fit. This is also the last lecture before the midterm (covering lectures 1–11, explicitly *not* this one) and sets up query optimization (after the fall break), where the system has to choose among these algorithms automatically.

## Direct quotes from the source
> [!quote] On why joins matter on a single node
> "today's lecture is awesome because it's about joins and this is going to be for single node systems like duckdb — this is where most of the time is going to be spent running your queries. When you go distributed, I mean the shuffle operator... but on single node systems, joins is the most expensive thing." (4:30–4:45)

> [!quote] On the naive nested loop join
> "this is like stupidly naive, right? This is just saying for every single tuple in R just scan S in its entirety... it's naively stupid and it's super expensive." (21:50–22:16)

> [!quote] On why block nested loop join isn't asymptotically better, just practically better
> "it's not asymptotically better. It's just in practice the constants are better... I said this earlier, constants matter in database world." (26:00–26:17)

> [!quote] On the historical sorting-vs-hashing back-and-forth
> "since the 1970s it was this back and forth between... whether sorting algorithms were better than hash-based algorithms, and originally sorting was faster because the computers were really slow and hashing was really expensive. And then hashing algorithms got better, but then the hardware got better and sorting got better. It keeps going back and forth." (35:05–35:34)

> [!quote] On why hash join wins by default
> "the main takeaway from right here: hashing is almost always preferable to sorting unless the data needs to be sorted as part of the output... these are the general three algorithms you can do. You can either [do] nested for loops, hash things, or sort things. There isn't anything else." (1:15:55–1:16:29)

> [!quote] On the honest limits of query optimization
> "estimations are always going to be really bad, so the hash join is usually the fallback." (1:14:49–1:14:59)

## The chapter in full (so you never need to go back to the source)

### 1. Framing: why joins, and what we're optimizing for (0:00–19:29)
Administrative content: midterm covers lectures 1–11 only (not this lecture); Project 2 is out; guest talks that week include MotherDuck's co-founder (a single-node-efficiency pitch Pavlo says he partly agrees with), followed later by SpiralDB (Vortex, a Parquet replacement) and ClickHouse-adjacent Arrow contributors.

**Why joins exist at all**: real schemas are normalized (broken out of "first normal form" — one giant universal table — into smaller tables like `students`, `enrolled`, `courses`) to avoid duplicating data. Pavlo explicitly says this is the only time all semester normal forms/Armstrong's axioms get mentioned — in practice, whatever ORM you use (Rails, Django) lands you around third normal form "and that's good enough." Because data is split up, a join operator is needed to reconstruct the original combined view without losing anything.

**Scope for this lecture**: binary **equijoins** (inner joins) on two tables — the overwhelmingly common case. The algorithms taught generalize to left/right/full outer joins, anti-joins, and other **theta joins** with small tweaks. **Multi-way joins** (joining 3+ tables in one specialized operator) are historically unreliable — SQL Server shipped one in 1998 and removed it in 2001 because performance was inconsistent; virtually all commercial systems (Postgres, Oracle, MySQL) stick to binary joins and let the optimizer pick pairwise order. A separate, modern line of work called **worst-case optimal joins** can do efficient multi-way joins (useful for graph traversals/self-joins where intermediate join results blow up) — RelationalAI and some "German" systems (per Pavlo) support this, but it's out of scope ("most systems don't actually support this").

**Vocabulary**: every algorithm here uses an **outer table** and an **inner table** (terms borrowed from nested for-loops even when the algorithm isn't literally nested loops — e.g., people still say "outer"/"inner" for hash joins). Convention: put the **smaller table as the outer table** — this is a query-optimizer decision (covered after the break), not something decided here.

### 2. Join cost analysis: materialization and the cost model (11:00–19:29)
**Early vs. late materialization** (callback to Lecture 11's column-store framing, now applied to joins): with **early materialization**, every tuple fed up from the leaves already carries all the columns it might ever need, so the join's output is a direct concatenation of every attribute from R and every attribute from S — no need to ever go back to the base tables. With **late materialization**, only the bare-minimum columns needed for the join predicate (the join keys) plus **record IDs** are passed up; if a later operator in the query plan needs another column, it must go fetch it from the base table. Late materialization is the win in **column-store** systems, especially for **OLAP** workloads (which join more tables than OLTP workloads typically do) and especially when the join is **highly selective** — if a billion-tuple scan collapses to two output tuples, it's cheap to go fetch the few remaining columns needed for just those two, rather than having carried all columns the whole way through.

**The cost model for this entire lecture**: unlike a typical algorithms class (which counts operations), the cost here is **disk I/O only** — reads and any spill-to-disk writes. Explicitly **ignored**: the cost of the join computation itself (hash table build/probe, key comparisons — all assumed cheap relative to I/O), network cost (everything assumed single-machine; distributed joins/shuffle are a later topic), and the cost of producing the output tuples (every algorithm produces the logically same set of output tuples — possibly in different order, which is fine since the relational model is unordered — so that cost is a wash across algorithms and is dropped from comparisons).

**Notation used throughout**: table **R** has **M** pages and **m** tuples; table **S** has **N** pages and **n** tuples. **B** is the number of buffer pool pages available. All cost formulas below are stated in terms of page I/Os.

**Cross joins** are explicitly called out as a lost cause: "there's not really much you can do to make these things work efficiently because it's just two stupid for loops" — no index or hash table helps, since every tuple must pair with every other tuple regardless.

### 3. Nested loop joins — three variants (19:29–34:57)
All three variants scan R (outer) and S (inner); they differ only in how much work happens per page fetched.

**(a) Naive nested loop join.** For every single *tuple* in R, scan all of S in its entirety. Cost: **M + (m × N)** — M to scan R's pages once, then for every one of R's m tuples, re-scan all N pages of S. Worked numeric example: R has 1,000 pages/100,000 tuples, S has 500 pages/40,000 tuples → ~50 million I/Os, ≈1.3 hours at 100ms/IO (a representative SSD number used for illustration). Simply swapping which table is outer (put the smaller S as outer) only gets this down to ≈1.1 hours — still terrible. Note: the actual dataset here is tiny (6MB at 4KB pages — it would sit in L3 cache), so in-memory this join would be instant; the 1+ hour cost is purely the tax of treating the inner table as if it must be re-fetched from disk on every single outer tuple.

**(b) Block nested loop join.** Key insight: tuples aren't stored in isolation — they live on pages with "friends." So do as much work as possible per page fetched rather than per tuple. Mechanically: for every **block** (not tuple) of the outer table held in memory, fetch each page of the inner table once and join it against *every* tuple currently held from the outer block, before moving to the next inner page. With a minimal 2-buffer-page setup, cost becomes **M + (M × N)** — still asymptotically the same big-O shape (M×N-ish), explicitly **not asymptotically better** than naive — "it's just in practice the constants are better... constants matter in database world." With a more realistic buffer allocation (reserve **B−2** pages to hold as much of the outer table as possible at once, 1 page to stream in the inner table, 1 page for output), the cost becomes **M + ⌈M / (B−2)⌉ × N**. Plugging the same example numbers: with everything fitting in memory, this collapses to ≈150ms (down from 1.1 hours); with a more conservative B=102, ≈600ms, or ≈550ms with outer/inner swapped correctly. **Takeaway Pavlo stresses**: if everything fits in memory, even the "dumb" nested loop join is fast — this matters later because hybrid hash join (§6) deliberately uses an in-memory nested-loop-style pass for data that's already resident.

**(c) Index nested loop join.** If an index already exists on the inner table's join key, skip scanning S entirely: for every outer tuple, extract the join key and **probe the index** directly. Cost: **M + (m × C)**, where **C** (the per-probe cost) is left undefined because it depends entirely on the index's data structure (B+Tree, hash table, skip list, trie) and the data's actual distribution/selectivity — "it's going to depend on a bunch of different factors that can vary from one index to the next." Some systems (SQL Server is cited) will speculatively build a throwaway index mid-query if the optimizer thinks it would help, then warn the human that it keeps doing this and ask whether to persist it. Conceptually, this is the direct ancestor of the hash join: "the hash join basically says I don't have an index, so let me build a hash table now... and then throw it away when the query is done."

**Overall nested-loop-join takeaway**: if everything fits in memory, nested loop join is genuinely fast and can be preferable. If you must go to disk, it's terrible unless batched (block NLJ) or backed by an index. Always put the smaller table outer, and batch outer-table reads into the buffer pool as aggressively as possible.

### 4. Sort-merge join (34:57–48:25)
Built directly on **external merge sort** from Lecture 11 — "we can use external merge sort as the sort phase in our join algorithm" — but the *merge* phase here is a **different operation** from external merge sort's own merge phase (potential naming confusion Pavlo flags explicitly). Preferable over hash joins specifically when the data is **already sorted** on the join key, or when the query also has an `ORDER BY` on that same key — sort-merge joins "kill two birds with one stone" in that case. Historically, sorting vs. hashing has swapped leadership repeatedly since the 1970s as hardware and algorithms both improved (§ "Direct quotes").

**Phase 1 — Sort**: sort both R and S on the join key (using external merge sort if they don't fit in memory).

**Phase 2 — Merge**: walk two cursors, one per sorted table, comparing join keys.
- If the cursors' keys match, emit the joined output, then advance the **inner table's** cursor only (not the outer's) — because there might be more matching tuples on the inner side for the same outer key.
- If the outer key is **larger**, advance the outer cursor (nothing earlier on the sorted inner side can ever match it again).
- If the outer key is **smaller** than what the inner cursor currently sees (detected via a tracked "**last value**" the inner cursor most recently emitted a match on), **backtrack** the inner cursor back to that earlier position — this handles the case where the *same* outer-side value needs to re-match a run of duplicate values on the inner side.
- The moment the outer cursor's current key exceeds everything remaining to be seen (sorted order guarantees no future match), the algorithm can short-circuit and stop.

Worked trace in the lecture (IDs: R = 100,100,200,400,200,300,400,500,600 style walk against a similarly sorted S) demonstrates exactly this match → advance-inner → (optional) backtrack-on-duplicate cycle. **Backtracking only matters when the inner table's join key isn't unique** — if it's a primary key or otherwise guaranteed unique, no backtracking is ever needed, because there's only ever at most one match per outer tuple. For non-equality join predicates, this logic becomes "way more complicated" but is still theoretically doable for any join condition.

**Cost**: sort-phase cost = whatever the external-merge-sort cost is for each table (same formula as Lecture 11, roughly 2×M×(passes) per table); merge-phase cost (assuming **no backtracking**) = one scan each of the sorted R and S, i.e. **M + N**. Backtracking's extra cost can't be put in a clean formula because it depends on how many duplicate keys exist and how they're distributed — this limitation is itself one of the lecture's recurring themes ("query optimizers make a bunch of assumptions about what your data looks like... otherwise how could you know?"). Worked numeric example with 100 buffer pages: sort cost for R ≈ 4,000 I/Os, sort cost for S ≈ 2,000 I/Os, merge cost ≈ 1,500 I/Os → **7,500 I/Os total** ≈ 750ms (versus 150ms for the fully in-memory block nested loop join case, or ≈450ms for hash join in the same scenario — see §6).

**Universal worst case for every join algorithm covered this lecture**: if one join key value is shared by effectively every tuple in both tables (extreme skew — "everyone has the same birthday"), there is no algorithmic trick that avoids an enormous output and enormous comparison cost; this is called out once and treated as out of scope since it rarely dominates in practice at realistic scale.

### 5. Basic hash join (48:25–55:15)
The centerpiece algorithm — "hash joins are going to be the most important join operator you can have in your system... this will be what you want to build first before sort [merge] join."

**Two phases, now unnested (no longer actual for-loops nested inside each other)**:
1. **Build phase**: sequentially scan the **outer/build table** (R), and for each tuple, insert it into a hash table keyed on the join key. Most real systems use a **linear-probe hash table** specifically because it's simple and fast (even in distributed settings).
2. **Probe phase**: sequentially scan the **inner/probe table** (S); for each tuple, hash its join key and look up the hash table. Because hash functions aren't guaranteed collision-free, a direct **key comparison** is still required on any slot that's found (the hash alone doesn't prove equality) to confirm a real match before emitting it.

This is the direct generalization of index nested loop join (§3c) — same probe-driven mechanic, except the "index" here is a hash table built fresh for just this query and discarded afterward, exactly how SQL Server's throwaway-index trick works.

**Optimization — Bloom filter ("sideways information passing"/"bloom join")**: while building the hash table on R, also populate a Bloom filter over the same join keys. During the probe phase, check the Bloom filter *before* doing the (comparatively expensive) real hash-table probe + key comparison; only probe the hash table on a Bloom-filter hit. This wins specifically when the join is **highly selective** (most probe-side tuples won't match) — Pavlo cites roughly a **2× performance improvement** in selective cases, at the cost of violating the usual "data only flows upward" query-plan shape, since the Bloom filter is passed sideways from the build side to the probe side as a side channel.

**Why not just always use a B+Tree index instead of a hash table?** Because a B+Tree gives O(log n) traversal per lookup, whereas a correctly-sized hash table gives O(1) — "for a billion tuples that's a big deal."

**Memory limitation**: the basic version above assumes the entire build-side hash table fits in memory. If it doesn't, building one giant hash table forces random I/O across disk-resident slots during probing — "that's going to be terrible for us for performance." This motivates partitioning (§6).

### 6. Partitioned (Grace) and hybrid hash join (55:15–1:11:55)
**Grace hash join** — named after a 1980s Japanese "Grace" database machine research project (one of many historical specialized-hardware efforts for databases, alongside later commercial "database appliances" like Oracle Exadata and Teradata — Pavlo notes a single Exadata rack can cost ~$5M plus ~$1M/year support, and that specialized database hardware has repeatedly struggled to outpace general-purpose hardware improvements under Moore's-law-style generational jumps; current GPU-database efforts are the modern analog, out of scope for this course).

**Two phases**:
1. **Partition phase**: scan both R and S; for each tuple, hash the join key and write it into one of **k** partitions/buckets (implemented simply as pages you append to, spilling additional pages to disk as a bucket fills). Because the same deterministic hash function with the same modulus is applied to both tables, any two tuples whose join keys match are *guaranteed* to land in the same partition number on both sides — a matching pair can never split across two different partition levels (exactly analogous to how external merge sort's sortedness guarantees no backtracking is needed past a certain point).
2. **Probe phase**: process one partition at a time. Since each partition is sized to fit in memory, build an in-memory hash table for that partition's R-side bucket, then probe it with that same partition's S-side bucket (i.e., this phase is just the basic hash join from §5, run once per partition) — produce matches, then discard the hash table before moving to the next partition, since no future partition can ever contain a match for keys already processed.

**Recursive partitioning**: if a given partition still doesn't fit in memory after the first partitioning pass, apply a *second* hash function (a different seed) to re-partition just that overflowing bucket further, while partitions that were already small enough pass through untouched. In the degenerate case where every key is identical, no amount of repartitioning helps — "there's no algorithm magic to make that go away" — but in practice, real systems rarely need more than **one extra level** of recursive partitioning; a common fallback when a partition is known to have heavily skewed/duplicate keys is to drop back to block nested loop join for just that partition.

**Cost**: because recursive-partition depth (like index-probe cost) depends on the data's actual key distribution, the lecture gives a simplified standard formula: **3 × (M + N)** — one full read-and-write pass to partition both tables (counted as 2×), plus one more read pass to bring partitions back in for the in-memory hash join. Worked example: same R/S numbers as before → **450ms**, versus 750ms for sort-merge join and 150ms for the (unrealistic) fully-in-memory nested loop join case.

**Hybrid hash join**: invented in the early 1980s (credited to Jim Gray and Setrag Khoshafian/the lineage behind Patel's advisor, as recounted by Pavlo) as an extension to Grace hash join. If the partitioning phase detects that one partition is unusually "hot" (receiving a disproportionate share of tuples due to skew) and that partition is small enough to fit in memory, **keep that one partition's hash table resident in memory directly** (skip writing it to disk and re-reading it) while every other partition still spills to disk and gets processed the normal Grace way. The hot partition can be joined immediately via an in-memory hash join (or even an in-memory nested loop join, since §3's analysis showed that's fast once everything is resident — this dual-algorithm mixing is where the "hybrid" name comes from). Challenging to implement correctly because identifying which partition will actually be hot ahead of time, and deciding whether the memory is better spent on the hot partition's hash table versus simply giving more buffer pages to every partition, are both hard calls — Postgres and "a bunch of different commercial systems" implement some version of this, though terminology in the literature is inconsistent about what counts as "hybrid" vs. plain Grace.

**Sizing guidance**: the hash table used for probing should ideally fit entirely in memory to avoid random I/O; if the system can't predict the probe-side table's size in advance, it could fall back to resizable structures like extendible/linear hashing (Lecture 7), but most real systems avoid this extra machinery in favor of the simpler, faster linear-probe hash table. Estimating the right hash-table size ahead of time is explicitly called a hard problem the query optimizer routinely gets wrong, especially after multiple joins have already distorted intermediate result sizes — the standard mitigation is to **over-allocate** memory for the hash table rather than risk a mid-query resize/spill, at the cost of using memory that could have gone elsewhere.

### 7. Summary, system comparison, and wrap-up (1:11:55–1:16:38)
**Which real systems implement which algorithms**: Postgres, Oracle, DB2, and DuckDB implement the full menu (nested loop, sort-merge, hash join, plus many hash-table variants — ClickHouse alone reportedly has ~20 different hash table implementations tuned for different data shapes). MySQL did **not** add hash joins until **2019** (roughly 25 years after the others) and still has no sort-merge join — acceptable for MySQL specifically because it targets OLTP workloads where joins matter less. **Recommended build order for a new database system**: block nested loop join first (easiest to implement correctly), then hash join (biggest efficiency win), with sort-merge join as a lower-priority addition mainly useful when sortedness is already needed elsewhere.

**General decision rule** (the lecture's single clearest piece of actionable guidance, restated in the pulled quote above): hash join is almost always the right default unless (a) the data is already sorted on the join key or an `ORDER BY` needs that same sortedness anyway (favor sort-merge), or (b) a usable index already exists on the join key (favor index nested loop join). Deciding *which* algorithm to actually use for a given query, automatically, is query optimization — covered after the fall break; the cost formulas from this lecture are exactly the inputs that optimizer will plug real numbers into, once it has cardinality/selectivity estimates for the actual query. Those estimates, per Pavlo, are "always going to be really bad," which is part of why hash join is the conservative fallback.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Outer / inner table | Vernacular from nested for-loops; smaller table conventionally placed as the outer table |
| Early materialization | Full tuples (all attributes) passed up through the query plan from the leaves |
| Late materialization | Only join keys + record IDs passed up; remaining columns fetched later, favors column stores and selective joins |
| Join cost model | Counts disk I/O only; computation, network, and output cost are explicitly ignored/equal across algorithms |
| Naive nested loop join | For every outer tuple, rescan all of inner table; cost ≈ M + m·N |
| Block nested loop join | Batch outer-table tuples per page/buffer block before rescanning inner table; same asymptotic cost, smaller constants |
| Index nested loop join | Probe an existing index instead of rescanning the inner table; cost = M + m·C, C undefined (index-dependent) |
| Sort-merge join | Sort both tables on join key, then merge with two cursors; backtracking needed only with duplicate inner-side keys |
| Backtracking (sort-merge) | Rewinding the inner cursor to re-match a repeated outer-side key against a run of inner duplicates |
| Basic hash join | Build a hash table on the (smaller) build side, probe it with the probe side; O(1) lookups if well-sized |
| Bloom join / sideways information passing | Pass a Bloom filter built during the build phase to cheaply pre-filter probe-side tuples before hash-table lookup |
| Grace / partitioned hash join | Partition both tables by hash of join key into buckets that each fit in memory, then hash-join bucket by bucket |
| Recursive partitioning | Re-partition an overflowing bucket with a second hash function; typically only one extra level needed in practice |
| Hybrid hash join | Keep one unusually hot/small partition's hash table resident in memory while others spill to disk normally |
| Database machine / appliance | Specialized hardware built/tuned specifically to run database workloads (Grace, Oracle Exadata, Teradata) |
| Worst-case optimal join | Efficient native multi-way join algorithm (e.g. for graph workloads); supported by few commercial systems (e.g. RelationalAI) |
| Theta join | Any join predicate beyond simple equality (e.g. anti-joins, range joins); handled via tweaks to the same core algorithms |
| General decision rule | Hash join by default; sort-merge if sortedness is already needed; index nested loop if a usable index already exists |

## Explain it simply (the Feynman test)
Imagine you have two decks of playing cards and you want to pair up cards with matching numbers across the two decks.

The dumbest way (**naive nested loop**): pick up card 1 from deck A, then flip through the *entire* deck B looking for a match, put it back, pick up card 2 from deck A, flip through all of deck B again... You're re-flipping through all of deck B once for every single card in deck A. If both decks are large, this takes forever — exactly as bad as it sounds.

A slightly smarter way (**block nested loop**): instead of holding one card from deck A at a time, hold a whole handful (as many as fit in your hands/your "buffer"). Now flip through deck B once per handful, checking every card in your handful against each card you flip. You still flip through deck B about as many times, but each flip-through now does much more useful work, so you finish a lot faster even though the underlying math didn't actually get asymptotically better — the "constants" improved, which matters a lot in practice.

A different approach (**sort-merge**): first, sort both decks by number. Now walk two fingers, one down each sorted deck, side by side. If the numbers under your fingers match, that's a pair — write it down, then move the finger on the deck that might have more cards with that same number (to catch duplicates) before moving on. If your fingers get out of sync (you passed a number without matching it because the other deck had a repeated value), slide that finger back. Because both decks are sorted, you never have to flip back more than a little bit, and once one finger passes the other's highest remaining number, you're done — no more possible matches exist.

The best approach for most cases (**hash join**): instead of sorting, build a "filing cabinet" (hash table) for the smaller deck, filing each card by its number into a labeled slot. Then walk through the *other* deck one card at a time, and for each card, go directly to the matching slot in the filing cabinet — no scanning needed, nearly instant. If the filing cabinet itself is too big to build at once, first sort cards into smaller labeled bins (**partitioning**) so that each bin's worth of cards *can* fit in a filing cabinet, then build/use a small filing cabinet one bin at a time.

## First-principles breakdown

**Central claim**: "Hash join is almost always the right default algorithm, because it converts an O(M×N)-shaped disk-I/O problem into something closer to O(M+N), and disk I/O — not computation — is the dominant real-world cost."

1. **Plain restatement**: every join algorithm in this lecture is solving the same underlying problem — given two unsorted, possibly disk-resident sets of tuples, find matching pairs — while minimizing *page fetches*, not comparisons.
2. **Ground truths this depends on**: (a) a hash function applied to the same key value deterministically produces the same output, so matching tuples are guaranteed to land in the same hash-table slot or the same partition bucket, regardless of which table they came from or what order they're scanned in; (b) once a working set fits in memory, further algorithmic cleverness buys little, because the dominant cost (disk I/O) has already been eliminated — this is why block nested loop join collapses to milliseconds once its buffer allocation covers both tables, and why hybrid hash join deliberately keeps one partition in memory to borrow this same effect; (c) a correctly-sized hash table gives O(1) expected lookup cost versus O(log n) for a tree index, which compounds significantly at the "billion tuple" scale the lecture explicitly invokes.
3. **Empirical vs. asserted**: the claim that hash join "wins by default" is directly falsifiable against the lecture's own worked numbers — in the single example used throughout (1,000/500-page tables), hash join's I/O formula (3×(M+N) ≈ 450ms) beats sort-merge join's (M+N plus sort cost ≈ 750ms) for this specific data shape, and this is consistent, not cherry-picked, precisely because sort-merge must pay a sort cost hash join never pays. But this is conditional, not universal: the lecture is explicit that if the data is *already* sorted, or the query needs sorted output anyway, sort-merge's sort cost disappears and it can win instead — the "almost always" qualifier is load-bearing, not throwaway.
4. **Rebuilt plainly**: the three algorithms are really just three different strategies for the same sub-problem ("how do I avoid comparing every tuple in R against every tuple in S") — nested loop brute-forces it with better batching, sort-merge exploits order to prune comparisons for free, and hashing exploits a deterministic function to jump directly to candidate matches. None of them changes the fundamental output size or correctness; they only change how cheaply, in I/O terms, the matching set is discovered.
5. **Boundary this reveals**: the entire cost model — and therefore every one of the lecture's conclusions — assumes disk I/O dominates and CPU/comparison cost is comparatively free ("we're going to ignore the cost of actually doing the actual join itself"). On hardware where this assumption weakens (e.g., everything already resident in a large in-memory buffer pool, or extremely fast NVMe/persistent memory where random and sequential I/O costs converge), the gap between these algorithms narrows, and factors the lecture explicitly ignores (comparison cost, cache locality, SIMD-friendliness of hash probing vs. sorted merging) would need to re-enter the comparison. The lecture's own aside about database-specific hardware (Grace machines, Exadata) failing to outpace commodity hardware improvements is itself an instance of this same boundary: a design optimized for one era's cost structure doesn't automatically stay optimal once that structure shifts.

## Visual representation

### Hash join: build phase and probe phase
```mermaid
flowchart TD
    subgraph Build["BUILD PHASE — scan R (smaller / outer table)"]
        direction TB
        R1["Tuple r1, key=5"] --> HT
        R2["Tuple r2, key=12"] --> HT
        R3["Tuple r3, key=7"] --> HT
        HT["Hash table\nslot(5)->r1\nslot(12)->r2\nslot(7)->r3"]
        BF["Bloom filter\n(optional, built alongside)"]
        HT -.->|populate alongside| BF
    end

    subgraph Probe["PROBE PHASE — scan S (inner table)"]
        direction TB
        S1["Tuple s1, key=12"] --> CheckBF{"Bloom filter\nhit?"}
        CheckBF -->|"No"| Skip["Discard — no probe needed"]
        CheckBF -->|"Yes"| Lookup["Hash key, probe table,\ncompare keys to confirm"]
        Lookup -->|"Match"| Emit["Emit joined output (r2, s1)"]
        Lookup -->|"No match\n(collision)"| Skip
    end

    BF -.->|passed sideways| CheckBF
```
The build side populates a disposable hash table (and optionally a Bloom filter passed sideways as a cheap pre-filter); the probe side never re-scans anything — each probe tuple does one hash lookup instead of a linear scan.

### I/O access pattern: naive vs. block nested loop join
```mermaid
flowchart LR
    subgraph Naive["NAIVE NESTED LOOP — cost = M + m*N"]
        direction TB
        N1["Outer tuple 1"] --> N2["Rescan ALL N pages of S"]
        N3["Outer tuple 2"] --> N4["Rescan ALL N pages of S AGAIN"]
        N5["...for every one of m tuples"] --> N6["N pages re-fetched m times total"]
    end

    subgraph Block["BLOCK NESTED LOOP — cost = M + ceil(M/(B-2))*N"]
        direction TB
        B1["Outer block\n(B-2 pages held in memory)"] --> B2["Scan S's N pages ONCE\nper block, not per tuple"]
        B2 --> B3["Join every tuple in block\nagainst current S page\nbefore advancing"]
        B3 --> B4["Next outer block ->\nrescan S again"]
    end
```
Both variants are the same asymptotic shape (M times N-ish), but block nested loop join re-fetches the inner table only once per *block* of the outer table rather than once per *tuple* — the same I/O pattern, paid far fewer times.

## Worked example — built directly in your vault
Built `Examples/Lecture12-hash-join-trace.py`: a runnable, from-scratch simple + Grace (partitioned) hash join implementation that traces the lecture's own §5/§6 algorithms step by step on small in-memory tables. It (1) builds a hash table on a "build" table and probes it with a "probe" table, printing every build-insert and every probe-lookup (including simulated hash collisions requiring a real key comparison, matching §5's "hash functions aren't guaranteed collision-free" point); (2) re-runs the same join using **partitioned hashing** with an artificially tiny in-memory-partition capacity, printing the partition phase (which bucket each key lands in, confirming matching keys always land in the same bucket number on both sides) and then the per-partition probe phase; and (3) includes an `assert`-based self-check that both approaches (basic hash join and partitioned hash join) produce the exact same set of joined pairs, regardless of partition count — directly verifying the lecture's correctness argument in §6 that partitioning can never split a true match across two partitions. It deliberately keeps sort-merge join and the full recursive-partitioning/hybrid-hash-join cases out of scope (those are separate, more elaborate concerns per §4 and §6) to keep the core build/probe and partition/probe mechanics legible.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB in production — you never hand-write a join algorithm, but this lecture explains exactly what your query planner is deciding behind an `EXPLAIN` plan, and gives you a vocabulary for diagnosing slow joins:

1. **Reading `EXPLAIN`/`EXPLAIN ANALYZE` output with intent**: when Postgres or Oracle's plan shows `Hash Join`, `Merge Join`, or `Nested Loop`, you now know exactly what each implies about I/O pattern and when each is the *right* choice (§7's decision rule) — a `Nested Loop` on two large, unindexed tables is a red flag in a way a `Hash Join` on the same tables usually isn't.
2. **Diagnosing a slow join that chose Nested Loop**: per §3c, this usually means the optimizer believed an index was available and selective enough to be cheap, or one side was estimated to be tiny. If the actual row counts are much larger than estimated (stale statistics, per §6/§7's "estimations are always going to be really bad"), the optimizer may be stuck choosing nested loop when a hash join would be far cheaper — this is a direct, checkable consequence of this lecture's cost model, not vendor-specific folklore.
3. **Work memory tuning**: Postgres's `work_mem` setting is literally the human-controlled "how many buffer pages do you get" parameter from §5/§6 — too small, and a hash join that should stay in-memory is forced into Grace-style disk partitioning (slower, but still correct); check `work_mem` before assuming a join is "just slow."
4. **Sort-merge join is a hint, not just an algorithm choice**: if your query already has an `ORDER BY` on the join key, or you're joining two tables you already keep clustered/sorted on that key (Lecture 8's clustered-index concept), check whether the optimizer is choosing `Merge Join` — if it isn't and should be, that's a concrete, explainable optimizer miss per §4.
5. **MongoDB's `$lookup` (its join-equivalent) has no cost-based optimizer choosing among these strategies the way Postgres/Oracle do** — worth knowing explicitly, since the "the database will pick the best join algorithm for me" assumption from relational systems doesn't transfer there the same way.

Checklist for this week:
- [ ] Run `EXPLAIN ANALYZE` on your 2–3 most expensive production joins and identify which algorithm each one actually chose; confirm it matches §7's decision rule given what you know about the data's size/sortedness/indexing.
- [ ] Check `work_mem` (Postgres) or the equivalent sort/join memory setting for your system, and confirm it's sized to keep your largest routine joins' hash tables in memory rather than spilling.
- [ ] Run `Examples/Lecture12-hash-join-trace.py` and shrink the simulated partition capacity further to force a second (recursive) partitioning level; confirm the self-check still passes.

## What the source doesn't tell you — community perspective (2024–2026)
- **Postgres's actual hash join implementation is a hybrid design very close to §6's "hybrid hash join," and its own documentation confirms it falls back exactly the way the lecture predicts.** Postgres's hash join uses an in-memory hash table sized by `work_mem`/`hash_mem_multiplier`, and spills to disk via batches (its own term for Grace-style partitions) when the build side doesn't fit — the official docs and source comments describe adaptively growing the number of batches, which is a direct real-world instance of §6's "recursive partitioning." *(Source: [PostgreSQL documentation — Resource Consumption / work_mem](https://www.postgresql.org/docs/current/runtime-config-resource.html))*
- **MySQL's genuinely late (2019, version 8.0.18) addition of hash join is independently documented and matches the lecture's framing almost exactly** — MySQL's own release notes describe it as being used specifically as a fallback when no usable index exists for a join condition, replacing what would otherwise have been a block nested loop join; this corroborates Pavlo's "MySQL didn't have hash joins until 25 years later... because they were focused on OLTP" claim with a primary source rather than lecture color. *(Source: [MySQL 8.0 Reference Manual — Hash Join Optimization](https://dev.mysql.com/doc/refman/8.0/en/hash-joins.html))*
- **A live, practical join-tuning debate the lecture doesn't touch**: Postgres users and consultants frequently report that `work_mem` is one of the single highest-leverage settings for join-heavy analytical workloads, and that the *default* value is deliberately conservative (to protect against many concurrent connections each allocating it) — meaning a production Postgres instance can be silently running Grace-style multi-batch hash joins that would collapse to a single in-memory pass with a higher `work_mem`, exactly the §6 "over-allocate to avoid spilling" trade-off the lecture describes in the abstract. This is consistently raised in Postgres performance-tuning community discussions (e.g., on the pgsql-performance mailing list and in third-party tuning guides) as a common, checkable win. *(Discussed widely across Postgres community tuning resources; see the official docs above for the parameter semantics.)*

## Deeper commentary — how this applies to your setup specifically
Given your background running Spring/JPA against Oracle and MongoDB, the most transferable idea here is that `EXPLAIN`/`EXPLAIN ANALYZE` output stops being a black box the moment you map its join-method label back to this lecture's cost model: a `NESTED LOOPS` step in an Oracle plan against two large tables isn't inherently wrong, but it's only cheap if Oracle is actually using an **index** nested loop (§3c) rather than a block nested loop — and the way to tell is checking whether the inner side of that step shows an index access path or a full table scan in the plan. JPA/Hibernate's generated joins give you essentially no control over *which* algorithm the database ultimately picks (that's entirely the optimizer's call, per §7), but you have significant indirect control: ensuring join columns are indexed (favors index nested loop or at least informs the optimizer's cost model), ensuring statistics are fresh (directly addresses the "estimations are always really bad" problem flagged repeatedly in §6/§7, which is exactly what causes an optimizer to wrongly pick nested loop over hash join), and sizing memory settings generously for your heaviest batch/reporting joins (directly §6's hybrid hash join trade-off). MongoDB's aggregation-pipeline `$lookup`, by contrast, doesn't give you this same cost-based choice at all — worth being explicit with your team about that difference in guarantees when a MongoDB "join" underperforms compared to an equivalent relational one.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production join you own.
- [ ] Before the next lecture (query execution), be able to explain from memory why hash join's I/O formula (≈3×(M+N)) tends to beat sort-merge join's (sort cost + M+N) whenever the data isn't already sorted.
- [ ] Run `Examples/Lecture12-hash-join-trace.py` and extend it with a third table/join to confirm you understand why multi-way joins are normally decomposed into a sequence of binary joins rather than solved natively.

## Questions / things to decide for your own vault
- Whether to build a small companion Mermaid sequence specifically for the sort-merge join's backtracking logic (the two-cursor + "last value" tracking in §4), since it's the single most procedurally fiddly part of this lecture and a future skim of only the diagrams above might miss exactly how backtracking is triggered.
- Whether to cross-link this note to Lecture 7 (hash tables) and Lecture 11 (external merge sort) more explicitly, since this lecture leans on both as prerequisites almost line-for-line ("we can use external merge sort as the sort phase," "most systems are going to use linear probe hash table").

## Practice
- Exercises: [[Lecture 12 - Exercises]] · Answers: [[Lecture 12 - Exercises - Answers]]
- Quiz: [[Lecture 12 - Quiz]] · Answers: [[Lecture 12 - Quiz - Answers]]
- First-principles assignments: [[Lecture 12 - First-Principles Assignments]] · Answers: [[Lecture 12 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture12` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [PostgreSQL documentation — Resource Consumption / work_mem](https://www.postgresql.org/docs/current/runtime-config-resource.html) — confirms Postgres's hash join batching/spill behavior matches the lecture's Grace/hybrid hash join description
- [MySQL 8.0 Reference Manual — Hash Join Optimization](https://dev.mysql.com/doc/refman/8.0/en/hash-joins.html) — confirms MySQL's 2019 hash join addition and its fallback role, corroborating the lecture's "25 years later" claim

## Footnotes
[^1]: Fushimi, S.; Kitsuregawa, M.; Tanaka, H. "An Overview of the System Software of a Parallel Relational Database Machine, GRACE." VLDB, 1986 — the Grace database machine project the partitioned hash join is named after, referenced by Pavlo at ~55:39–55:55.
[^2]: DeWitt, D. J.; Katz, R. H.; Olken, F.; Shapiro, L. D.; Stonebraker, M. R.; Wood, D. "Implementation Techniques for Main Memory Database Systems." SIGMOD, 1984 — the lineage Pavlo attributes the hybrid hash join's early-1980s invention to (via Jim Gray and collaborators), referenced at ~1:07:47–1:08:04.

## Claude's pick — what I'd flag as most important
- The single clearest, most durable sentence in the lecture is the closing decision rule: hash join by default, sort-merge if sortedness is already needed, index nested loop if an index already exists — "there isn't anything else." Every other detail in this lecture is elaboration on making one of those three options cheaper.
- The I/O-only cost model (§2) is worth internalizing as a lens, not just a formula set — it's the same reasoning that explains why block nested loop join isn't asymptotically better yet is dramatically faster in practice, and why query optimizers (next topic) are forced to guess at cardinalities rather than compute them exactly.
- The hybrid hash join (§6) is the most quietly important real-world detail: it's the concrete bridge between "textbook Grace hash join" and what Postgres/Oracle actually ship, and it directly reuses §3's "nested loop join is fast once everything's in memory" result rather than treating that as a separate, lesser algorithm.

## Related
- Previous: [[Lecture 11 - Sorting and Aggregation Algorithms]]
- Next: [[Lecture 13 - Query Execution Part 1]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built)*
