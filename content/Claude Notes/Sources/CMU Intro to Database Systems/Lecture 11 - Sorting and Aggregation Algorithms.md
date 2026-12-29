---
title: "Lecture 11 — Sorting & Aggregation Algorithms ✸ MotherDuck Database Talk"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 11
tags: [book-notes, databases, query-execution, sorting, aggregation, course-notes, cmu-db]
status: done
---

# Lecture 11 — Sorting & Aggregation Algorithms ✸ MotherDuck Database Talk

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 11: "Sorting & Aggregation Algorithms." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University, for the main lecture (0:00–1:04:23). Followed by a ~14-minute guest "Database Flash Talk" from **Boaz Leskes**, Engineering Tech Lead at **MotherDuck** ([motherduck.com](https://motherduck.com/)), on building a cloud data warehouse on top of single-node DuckDB (1:04:23–1:19:12). Video: [YouTube](https://www.youtube.com/watch?v=LzyKTpeIgts&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=11), published 2 Oct 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:20:09 (stated); video's own counter reads 1:20:08. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> When data won't fit in memory, sorting and aggregation both become the same divide-and-conquer trick — split into pieces small enough to process in RAM (sorted runs or hash partitions), process each piece, then recombine — and the choice between sorting-based and hashing-based execution for a given operator is really a bet about whether you can reuse an ordering you already need, or whether you're better off paying hashing's lower bookkeeping cost and giving up order entirely.

## Why this matters
Lecture 10 finished the storage/indexing arc of the course (B+Trees, latching) — everything below the query-execution line. This lecture is the pivot: with Lectures 11–14 the course moves to *how a query actually runs* once it's been parsed into an operator tree. Sorting is covered first because it's the simplest non-trivial disk-spilling algorithm (a clean case study in turning random I/O into sequential I/O via "runs") and because the exact same partitioning idea — generate pieces that fit in memory, process each piece, recombine — reappears unchanged as the backbone of hash-based aggregation this lecture, and of hash joins and sort-merge joins next lecture (Lecture 12). This lecture is explicitly covered on the midterm (one week out at recording time); the MotherDuck talk is not. The MotherDuck talk also functions as the course's running "industry update" thread — a concrete argument for why a disk-oriented, single-node-at-heart system (DuckDB) still matters in a cloud-warehouse world otherwise dominated by horizontally-scaled MPP architectures.

## Direct quotes from the source
> [!quote] On why you'd sort even when the query didn't ask for it
> "even if the query is not asking for the data to be sorted in a certain way that we may end up still actually want to sort it because therefore we can choose different algorithms uh in our query plan that'll be more efficient" (8:43–9:01)

> [!quote] On SQL Server's "spooling index"
> "they will recognize that hey, it'd be really nice if I had a B+ tree on this table that you don't have. So they'll sort the data first, then build a B+ tree on top of that sorted data, do whatever it is they need to do in the query, and then immediately throw it away once the query is done... They call it a spooling index." (9:39–10:04)

> [!quote] On why sorting is still an active research topic
> "sorting isn't a solved problem in databases even though the topic is really really old. Same thing we talk about transactions. Transactions go back to the 1970s. ... but it's it's an unsolved problem." (17:03–17:10)

> [!quote] On the number of passes in external merge sort
> "the number of passes we're gonna have to do is one plus log 2 n ... the one is for the pass zero because I have to pass through the data once and the log two is because I'm generating uh passes of that double the size of the previous one." (35:14–35:29)

> [!quote] On sorting vs. hashing, the fifty-year debate
> "this is like the age-old debate goes back to the 1970s... originally sorting was faster in the 70s then hardware got better and hashing got faster and then uh the sorting algorithms got better... but now in general today's hardware in today's landscape hashing is always is going to be the better approach... except when... the data needs to be sorted... because there's an order by clause then I can just piggyback off of that sorting." (50:38–51:18)

> [!quote] MotherDuck's Boaz Leskes on the single-node bet
> "if you use single nodes and you use them to the maximum... it will be simpler because you will not have a distributed system [and] it will be efficient because you will not pay a kind of overhead of network, CPU allocation, these type of things — and if you believe it's efficient then this actually works wonderfully." (1:08:09–1:08:34)

## The chapter in full (so you never need to go back to the source)

### 1. Where this fits, and query-plan preliminaries (0:51–7:53)
Housekeeping: homework 3 due Sunday, midterm (covers lectures 1–11, including this one) the following week, Databricks' acquisition of Moonlink (Postgres-with-embedded-DuckDB) announced hours before class, following Databricks' earlier $2B Iceberg acquisition. Pavlo frames the course's remaining arc: having built the disk manager, buffer pool, and indexes (B+Trees, hash tables) in earlier lectures, the next four lectures cover *query execution* — how a parsed query plan (a tree of relational operators, leaves = tables, internal nodes = filter/join/projection/etc., root = final result sent to the client) actually runs. Because the course assumes a **disk-oriented DBMS** — tables and even intermediate results may not fit in memory — algorithm choice is driven by maximizing *sequential* I/O over asymptotically-optimal-but-random-I/O alternatives: in-memory sorting favors quicksort/Timsort/etc., but once you must spill to disk, those algorithms stop being the right choice and external algorithms (this lecture's actual topic) take over. This is also why the DBMS, not the OS, must manage this memory explicitly — the OS has no idea what the query plan's future access pattern looks like, so OS-level paging can't make the same informed prefetch/eviction decisions the DBMS can.

### 2. Why sorting matters at all (7:53–10:20)
Four concrete reasons, beyond the obvious `ORDER BY`:
1. **The relational/SQL model is inherently unordered** (set algebra for pure relational model, bag algebra for SQL — duplicates allowed, but no order) — so any user-visible ordering must be produced explicitly via `ORDER BY`.
2. **`DISTINCT` becomes nearly free once data is sorted**: scan once, and any tuple whose key differs from the immediately preceding tuple's key is new — no auxiliary hash table needed.
3. **Sort-merge join** (next lecture): sorting both join inputs on the join key first makes the actual join a linear merge.
4. **"Spooling index"** (SQL Server's term): if a query would benefit from an index that doesn't exist, some systems sort the data, build a *disposable* B+Tree directly over the now-sorted leaf level (cheaper than incremental insert-by-insert construction), use it for the query, then throw it away.

### 3. In-memory sorting (10:20–12:41)
If the data entirely fits in memory, this lecture's material is irrelevant — pick any standard algorithm (quicksort, Timsort, "powersort," which replaced Timsort in recent CPython). A relevant optimization exists for *nearly-sorted* data: algorithms like "vergesort" detect existing order and run near-linearly, falling back to quicksort if the data turns out not to be sorted after all. The practical trigger for needing *external* algorithms is strictly a memory-budget calculation the DBMS already has: if a query is assigned, say, 800MB of working memory but the data to sort is 1GB, external sorting is required. The unit being sorted/produced throughout is called a **run** — not a raw list of scalars, but **key–value pairs**, where the value is either the full tuple (**early materialization**, standard for row stores — you already fetched the whole tuple's page, so just carry it along) or a record ID/pointer back to the tuple (**late materialization**, common in column stores — avoids copying data you may end up discarding; notably Vertica dropped late materialization as a design mistake, while ClickHouse added it in a 2025 blog post).

### 4. Top-N heap sort — the special case (17:17–24:14)
When a query has `ORDER BY ... LIMIT n` (optionally `WITH TIES` to keep ties at the boundary), you don't need a general sort at all: maintain a bounded **priority queue/heap of size n** and do a single sequential scan. For each incoming key: if the heap isn't full, insert; if the heap is full and the new key is worse than the current worst, skip it outright (O(1) rejection — the worked example literally skips values greater than the current max without any heap operation); otherwise insert and evict the worst. This is **O(n)** in the input size (one scan) and the heap itself is tiny and essentially always fits in memory, since the query's `LIMIT` value is known in advance from the declarative SQL — letting the optimizer size the heap confidently (with the usual practice of deliberately over-estimating size, the same philosophy used for hash-table sizing, since underestimating forces an expensive resize/rebuild).

### 5. External merge sort — the general case (24:17–41:15)
When data must spill to disk, use a **divide-and-conquer, two-phase, multi-pass** algorithm. Phase 1 ("pass zero"): bring in chunks that fit in the buffer budget, sort each with any in-memory algorithm, write each sorted chunk back out as a **run**. Phase 2 (repeated merge passes): read multiple existing sorted runs, merge-compare their fronts with simple iterators, write a larger combined sorted run; repeat, doubling run size each pass, until one fully sorted run remains.

**Two-way merge sort worked mechanically**: with buffer budget B=3 pages (2 for input, 1 for output), pass zero produces N single-page sorted runs; each subsequent pass merges pairs of runs by walking two iterators and always writing out whichever iterator currently points at the smaller key, advancing that iterator, and refilling input buffers one page at a time from disk as each page is exhausted — crucially, you never need to re-visit a page once its content has been fully consumed, because within a sorted run nothing later can be smaller than what you've already emitted. This is why only 1 page per run-in-progress is ever needed in memory, regardless of total run size.

**Cost formula**: for N total pages, buffer budget B, the number of passes is **1 + ⌈log₂(N)⌉** when B=3 (two-way merge); in general with a B-page buffer, pass zero produces runs of size B, and every subsequent merge pass can combine up to **B−1** input runs at a time (because 1 page is always reserved for output) into runs of progressively larger size — this is the **K-way merge** generalization (merge K runs at once instead of just 2, where K ≤ B−1), which directly shrinks the number of passes needed for the same N. Every pass, regardless of K, costs exactly **2N** total I/Os (read all N pages once, write all N pages once) — so total I/O cost is **2N × (number of passes)**. Worked numeric example: N=108 pages, B=5 → pass zero yields 22 runs of 5 pages (last one 3 pages, via ceiling division); subsequent passes progressively double run size (5→20→80→…) until finished in **4 total passes**.

**Double buffering** (39:14–41:15): the naive algorithm above fully blocks — read, sort, write, fetch next, repeat — stalling the CPU on every disk access (slow spinning disks: 10–50ms per stall; SSDs are much faster but only *if* enough requests are queued in parallel). The fix: split the available buffer pool into two halves, and pipeline — one half is actively being filled from disk while the other half is being merged/sorted and written out, ping-ponging between the two so I/O waits overlap with useful CPU work instead of blocking it. This costs some maximum-run-size (fewer buffers available at once per stage), but modern SSDs and schedulers handle the read/write balancing well enough that it's a clear net win.

### 6. Low-level comparison optimizations (41:22–46:02)
Naive key comparison (the `a < b` your algorithms class hand-waves over) gets genuinely expensive at scale, especially for strings/composite keys, so real systems invest heavily here:
- **Code specialization**: instead of an indirect function-pointer call per comparison (expensive — a CPU jump plus runtime type dispatch via the catalog), pre-generate or inline type-specific comparison code. Techniques used in practice: **JIT codegen** (SingleStore compiles a bespoke comparator via LLVM per query), and **Postgres's Perl-script-based build-time code duplication** (a compile-time hack generating multiple typed copies of the comparator in C, since C lacks C++ templates).
- **Suffix truncation**: precompute a short fixed-length prefix of a variable-length key (e.g., first 32 bits of a varchar); compare prefixes first (fast), and only fall back to the full slow byte-by-byte comparison if prefixes tie.
- **Normalized/binary-comparable key encoding**: an older (1970s) technique, recently revisited in a DuckDB blog post — transform arbitrary-typed keys (including varchars with inconsistent dictionary encodings across files) into a padded, fixed-length binary representation that supports fast direct comparison, avoiding per-comparison type interpretation entirely.

### 7. When you can skip sorting entirely: using an existing index (46:02–48:35)
If a sorted data structure (a B+Tree on the desired key) already exists, you may be able to skip external sort altogether by scanning its leaf level directly — but only if the table is **clustered** on that index (physical tuple storage order matches the index's key order), because otherwise fetching actual tuples in leaf-key order means chasing record IDs scattered across arbitrary table pages — pure random I/O, which defeats the entire point. Exception: if you only need a *small, bounded* number of tuples (e.g., Top-N with a small N), the random-I/O cost may be small enough to tolerate; for anything larger, fall back to external merge sort even when an unclustered index technically exists on the sort key. Decision rule stated directly: in-memory sort if it fits; Top-N heap sort if there's an `ORDER BY ... LIMIT`; external merge sort otherwise.

### 8. Aggregation via sorting (48:51–55:13)
Aggregation (computing `DISTINCT`, `GROUP BY` aggregates, `MIN`/`MAX`/`COUNT`/`AVG`, etc.) faces the same fundamental choice as joins (preview of Lecture 12): **sorting-based** or **hashing-based** execution. If the query plan already needs the data sorted (e.g., an explicit `ORDER BY` elsewhere in the same query), piggybacking aggregation onto that existing sort is essentially free. Mechanically: scan the sorted data, track the previous key seen; while the key matches, update a running aggregate state (increment a count, extend a running sum for `AVG`'s numerator, track running min/max); the moment the key changes, you know you'll never see the old key again (because the data is sorted), so flush the completed aggregate for that group and start a fresh accumulator for the new key. Window functions (mentioned but deferred to the next lecture) are a messier variant of this same idea.

### 9. Aggregation via hashing (55:22–1:03:51)
When sorting isn't otherwise needed, **hashing is generally the faster choice on modern hardware** — building and probing a hash table avoids the full comparison-and-ordering overhead sorting requires. If the hash table fits entirely in memory, this is trivially fast: scan, hash each key, update the matching bucket's running aggregate state. If it doesn't fit, use **external hashing aggregation**, which mirrors external sort's two-phase structure exactly but inverted in shape:
- **Phase 1 (partition)**: scan the (already filtered/projected) data once; hash each key with hash function h1 to decide which of B−1 output partition buckets it belongs to, writing pages into each bucket as they fill. Unlike external sort's "many small inputs → one big output," here it's "one input → many smaller outputs" (fan-out, not fan-in).
- **Phase 2 (aggregate per partition)**: bring in each partition one at a time (sequential I/O), build a small in-memory hash table over just that partition's keys using a **second, different hash function h2** (deliberately different from h1 — reusing h1 would just preserve h1's exact collision groupings instead of spreading them further), compute the aggregate per key, flush the finished hash table's results to a final output buffer, then clear/reset it (no need to physically delete anything — just mark the slots reusable) and move to the next partition. Because every key with a given h1 value lands in exactly one partition, once a partition is finished its keys are guaranteed never to reappear in any other partition — the same "never revisit" invariant external sort relies on. If a single partition's hash table still doesn't fit in memory, this partitioning step can recurse (repartition the oversized partition with yet another hash function) — the same escape hatch extendible/linear hashing used in Lecture 7.

**Bottom line stated directly by Pavlo**: in-memory sort when data fits; external merge sort when it must spill and you need genuine order; hashing-based aggregation is the generally-preferred default for aggregation/joins on modern hardware, *except* when you can reuse sorting you already need for another reason (an explicit `ORDER BY`). The throughline across both approaches, and across the whole disk-oriented-systems arc of the course: convert work into sequential I/O wherever possible, and use double buffering/pipelining to hide the I/O stalls that remain.

### 10. MotherDuck Database Talk — single-node cloud data warehousing (1:04:23–1:19:12)
Guest speaker **Boaz Leskes** (Engineering Tech Lead, MotherDuck, based in Amsterdam) argued for a contrarian cloud-warehouse architecture: instead of horizontally scaling many machines (the standard Snowflake/Redshift/BigQuery-style MPP approach), build on **single-node DuckDB**, scaled *up* rather than out. Two supporting observations: (1) empirical query logs (cited via a George Fraser/Fivetran tweet analyzing real Snowflake/Redshift workloads) show the vast majority of queries scan well under a terabyte, even when the underlying data lake holds petabytes — most work is on recent, bounded-size data; (2) commodity single-machine hardware has grown enormously (2006: ~1 core/2GB RAM commodity cloud instance; 2025: off-the-shelf EC2 instances with ~400 cores and 24TB RAM available directly, no special access needed). Combining these: if most real workloads fit comfortably on one sufficiently large machine, a single-node architecture avoids the complexity and overhead (network shuffling, distributed coordination, cross-node CPU allocation) that distributed systems pay for, unconditionally, on every query — "simpler... and efficient."

**MotherDuck's architecture**: a standard local DuckDB client connects to a second DuckDB instance running in the cloud (sized as large as needed), and the two run a query together via **"dual execution"** — the query optimizer decides, piece by piece, which parts run locally (e.g., post-aggregation joins with local data, zero network cost) versus which parts must run against cloud-resident data, splitting at parse/bind/optimize/execute, all via DuckDB's extension mechanism. Demonstrated use cases: in-browser DuckDB (via WASM) powering a real-time linked-chart visualization (built at CMU by Dominic Moritz) with zero network latency per interaction, and a live SQL editor with instant local preview against a cached data sample. Leskes maps workloads onto a 2×2 grid of (data size) × (compute size): small-data/small-compute is DuckDB's original sweet spot (embedded, like SQLite); large-data/small-compute benefits from running the scan/aggregation near the cloud data and returning only the summary; small-data/large-compute (heavy recursive CTEs, big joins, latency-critical in-memory work) benefits from spinning up a large machine on demand (including spinning up one lightweight, isolated "**duckling**" DuckDB instance per concurrent end user, torn down the moment it's idle); and large-data/large-compute is addressed via DuckDB's **DuckLake** lake-format/architecture (mentioned only in passing — a separate talk on DuckLake was flagged for the following Monday). On infrastructure specifics: MotherDuck targets a ~100ms cold-start time to first query result, leverages DuckDB's own startup speed and single-node efficiency, and offloads the "how much resource does each tenant get" multi-tenancy problem entirely to the container orchestration layer rather than building custom distributed resource scheduling — each DuckDB instance is fully isolated. On their relationship to DuckDB upstream: MotherDuck engineers contribute mostly through sponsorship/collaboration on DuckDB Labs' own roadmap, opening PRs directly for small fixes and co-developing larger features jointly.

## Core concepts (quick-scan version)

| Concept | One-line definition | Where it recurs later in the course |
|---|---|---|
| Run | A sorted (or to-be-sorted) chunk of key–value pairs, the basic unit external sort operates on | External merge sort, Lecture 12 sort-merge join |
| Early vs. late materialization | Carry the full tuple vs. carry only a record ID/pointer in a sorted run or hash entry | Column-store query execution, Lecture 12 joins |
| Top-N heap sort | Bounded priority queue sized to a known `LIMIT`, single O(n) scan | Query optimizer's special-case plan selection |
| External merge sort | Multi-pass divide-and-conquer sort: sort small runs, then repeatedly merge | Any disk-spilling `ORDER BY`/`GROUP BY` |
| K-way merge | Merging K runs at once (K ≤ B−1) instead of 2, to cut total passes | General external-sort implementations |
| Double buffering | Splitting buffer budget in two to overlap I/O wait with CPU work | Buffer pool management (Lecture 4), any pipelined disk algorithm |
| Code specialization / suffix truncation | Low-level tricks (JIT comparators, prefix compare, normalized binary keys) to cut per-comparison cost | Query compilation (later lectures) |
| Sorting-based aggregation | Piggyback `GROUP BY`/`DISTINCT` onto an existing sort via a running-total scan | Lecture 12 sort-merge join |
| External hashing aggregation | Partition by hash, then aggregate per partition with a second hash function | Lecture 12 hash join |
| Dual execution (MotherDuck) | Splitting one query's operators between a local and a cloud DuckDB instance | — (industry case study) |

## Explain it simply (the Feynman test)
Imagine you have a warehouse full of unsorted invoices and you need them in order by date, but you only have one small desk (your RAM) big enough to sort a handful of stacks at a time.

**External merge sort**: you grab the first few boxes that fit on your desk, sort each one into a neat pile, and set each sorted pile back on a shelf. Now you have many small sorted piles instead of one giant unsorted mess. Next, you take two sorted piles off the shelf, and — because each pile is already in order — you can merge them by just always taking whichever pile's *top card* is earliest, over and over, producing one bigger sorted pile. You keep pairing up piles and merging, and each round the piles get twice as big, until there's only one pile left: fully sorted. You never had to hold more than a few piles on your desk at once, no matter how huge the warehouse was.

**Hash-based aggregation**, by contrast, doesn't care about order at all. Imagine instead you want to count how many invoices came from each city. Rather than sorting anything, you throw each invoice into one of several buckets based on a quick calculation on the city name (the hash). Now "Pittsburgh" invoices are *guaranteed* to all be in the same bucket (never split across two). Then you tackle one bucket at a time: dump it onto your desk, and since it's small enough to fit now, just tally up counts per city directly in a notepad (an in-memory hash table). When a bucket's done, write down its final tallies and clear the notepad for the next bucket. You never needed anything sorted — you just needed the buckets to reliably keep the same city together.

Why hashing usually "wins" today: sorting does extra work establishing a *global* order you often don't actually need, just to group matching keys together. Hashing gets the grouping for nearly free, as long as you accept no particular output order — which is exactly what `GROUP BY` without `ORDER BY` needs.

## First-principles breakdown

**Claim 1: "External merge sort needs 1 + ⌈log₂ N⌉ passes, and this is fundamentally bounded by how much buffer memory you have."**
1. *Plain restatement*: the number of times you have to read-and-rewrite the entire dataset during sorting depends on how large a sorted "run" you can produce in a single pass, which depends directly on how many pages of RAM (buffer budget B) you're allowed to use at once.
2. *Ground truth it depends on*: pass zero can only produce runs as large as your buffer budget allows (you must hold the whole run's pages in RAM simultaneously to sort them in-place before writing out) — this is a hard physical constraint, not a design choice. Every subsequent merge pass can only combine as many existing runs at once as you have free input buffer slots (B−1, reserving one for output) — again a hard constraint from needing at least one page of each run resident to compare their fronts.
3. *Why this bounds total passes logarithmically*: because run size *doubles* (two-way merge) or multiplies by K (K-way merge) each pass, the number of passes needed to merge N/B initial runs down to 1 final run is logarithmic in (N/B), not linear — exactly analogous to why merging two already-sorted lists is linear but merge sort overall is O(n log n): the "doubling" structure is what buys you the log factor.
4. *Boundary condition*: if B is large enough that pass zero alone produces a single run covering the entire dataset (B ≥ N), the number of passes collapses to 1 — i.e., it degenerates into ordinary in-memory sorting. This is exactly the lecture's own stated first decision rule ("if it fits in memory, just sort it") — external merge sort's formula contains in-memory sort as its own limiting case, it isn't a separate algorithm bolted on beside it.

**Claim 2: "Hashing-based aggregation wins over sorting-based aggregation on modern hardware except when you already need the sort for another reason."**
1. *Plain restatement*: hashing groups matching keys together without establishing any global order; sorting groups matching keys together *as a side effect of* establishing a full global order. If you don't need the order, sorting is doing strictly more work than necessary.
2. *Ground truth*: a comparison-based sort is fundamentally Θ(n log n) comparisons in the general case; a hash table insert/lookup is amortized O(1). The "more work" sorting does isn't incidental — it's intrinsic to the comparison-sort lower bound.
3. *Why the historical back-and-forth happened anyway* (from the lecture's own framing): this isn't a fixed law — it shifted with hardware generations (sorting favored in the 1970s, then hashing pulled ahead as hardware and hash-table techniques improved, then sorting algorithms themselves improved). The claim "hashing wins today" is therefore an empirical, hardware-contingent fact restated as received wisdom for *current* commodity hardware — not a provable asymptotic law that will hold forever.
4. *Boundary condition*: the moment a sort is already mandatory for an unrelated reason (an explicit `ORDER BY` in the same query, or a downstream sort-merge join), the marginal cost of reusing that sort for aggregation is ~0 — at which point sorting-based aggregation is strictly cheaper than paying for a *second*, separate hash-table build. The decision is therefore never "sorting vs. hashing" in the abstract; it's "is a sort already being paid for elsewhere in this specific query plan."

## Visual representation

### External merge sort pass structure (two-way merge, N=8 pages, B=3)
```mermaid
flowchart TD
    subgraph P0["Pass 0 — sort runs of size 1 (read N, write N)"]
        A1[page] --> R1["run size 1"]
        A2[page] --> R2["run size 1"]
        A3[page] --> R3["run size 1"]
        A4[page] --> R4["run size 1"]
        A5[page] --> R5["run size 1"]
        A6[page] --> R6["run size 1"]
        A7[page] --> R7["run size 1"]
        A8[page] --> R8["run size 1"]
    end
    subgraph P1["Pass 1 — merge pairs → runs of size 2"]
        R1 & R2 --> M1["run size 2"]
        R3 & R4 --> M2["run size 2"]
        R5 & R6 --> M3["run size 2"]
        R7 & R8 --> M4["run size 2"]
    end
    subgraph P2["Pass 2 — merge pairs → runs of size 4"]
        M1 & M2 --> N1["run size 4"]
        M3 & M4 --> N2["run size 4"]
    end
    subgraph P3["Pass 3 — merge pairs → fully sorted, size 8"]
        N1 & N2 --> FIN["fully sorted output"]
    end
    P0 --> P1 --> P2 --> P3
```
Total passes = 1 + ⌈log₂ 8⌉ = 1 + 3 = 4. Every pass costs 2N I/Os (read all pages once, write all pages once) regardless of pass number.

### Hash-based aggregation flow (external, two phases)
```mermaid
flowchart LR
    IN[("Filtered/projected\ninput data")] -->|"scan once,\nhash each key with h1"| PART{"Partition\nby h1(key)"}
    PART -->|bucket 0| B0[("Partition 0\n(pages on disk)")]
    PART -->|bucket 1| B1[("Partition 1")]
    PART -->|bucket k| BK[("Partition K-1")]

    B0 -->|"bring in,\nbuild in-mem\nhash table with h2"| HT0["Hash table\n(running aggregate\nper key)"]
    HT0 -->|flush, then clear| OUT[("Final aggregated\nresult")]
    B1 -->|"bring in,\nbuild in-mem\nhash table with h2"| HT1["Hash table"]
    HT1 -->|flush, then clear| OUT
    BK -->|"bring in,\nbuild in-mem\nhash table with h2"| HTK["Hash table"]
    HTK -->|flush, then clear| OUT

    style B0 fill:#333,color:#fff
    style B1 fill:#333,color:#fff
    style BK fill:#333,color:#fff
```
Phase 1 fans one input out into many partitions (opposite shape from external sort's many-runs-merge-to-one); Phase 2 processes each partition independently and completely, because h1 guarantees a key never crosses partitions.

## Worked example — external merge sort trace
Built `Examples/Lecture11-external-merge-sort.py`: a runnable, from-scratch simulation of two-way external merge sort over an in-memory list of integers, deliberately modeling pages (fixed-size chunks) and a bounded buffer budget B=3 (2 input buffers + 1 output buffer) exactly as walked through in §5 above. It prints every pass (pass 0's single-page sorted runs, then each successive merge pass) along with a running I/O counter, and asserts the final output is correctly sorted and that the measured pass count matches the lecture's own `1 + ⌈log₂ N⌉` formula for the chosen input size. Run with `python3 Lecture11-external-merge-sort.py`.

## Real-world implementation guide
1. **Decide which sort tier you're in before writing any sort code**: (a) fits in memory → use your language/runtime's built-in sort (Timsort/powersort/introsort — don't hand-roll this); (b) bounded output via `LIMIT`/`TOP N` → maintain a bounded heap, one scan, no full sort; (c) everything else, too large for memory → external merge sort.
2. **Size your buffer budget deliberately and pick K (fan-in) accordingly**: more buffer pages per merge pass directly cuts total passes (fewer re-reads/re-writes of the whole dataset) — this is the single highest-leverage knob in external sort performance.
3. **Never block fully on I/O in a hand-rolled version** — split your buffer budget and pipeline fetch/merge/write stages (double buffering) so the CPU isn't idle while waiting on disk; most production sort implementations do this by default via async I/O.
4. **For aggregation, ask first whether a sort is already mandatory elsewhere in the same query plan** (explicit `ORDER BY`, a downstream sort-merge join) — if so, reuse it for `GROUP BY`/`DISTINCT` instead of building a separate hash table. Otherwise default to hashing.
5. **For hash-based aggregation that might not fit memory, always use two different hash functions** for the partition pass vs. the in-memory aggregation pass within each partition — reusing the same function just preserves whatever collisions the first pass already created.
6. **Don't ignore comparison cost at scale** — if you're sorting large volumes of strings/composite keys, prefix/suffix-truncation comparisons or precomputed binary-comparable encodings are not premature optimization; they are standard practice in every serious engine.

Checklist for this week:
- [ ] Run `Examples/Lecture11-external-merge-sort.py` and confirm the pass count it reports matches `1 + ⌈log₂ N⌉` for your chosen N and B.
- [ ] Pick one query you've written recently with a `GROUP BY` and ask: did the engine (Postgres/DuckDB/etc.) have any other reason to sort the data in that same query? Use `EXPLAIN` to check whether it chose a sort-based or hash-based aggregate plan.
- [ ] Before Lecture 12 (hash joins / sort-merge joins), reread §9 of this note (external hashing aggregation) — the join algorithms next lecture reuse this exact partition-then-build structure almost unchanged.

## What the source doesn't tell you — community perspective
- **DuckDB's own 2025 sort rewrite** (referenced only obliquely in the lecture as "a blog article last week" — the lecture was recorded 2 Oct 2025): DuckDB's engineering blog post "Redesigning DuckDB's Sort, Again" (published 23 Sept 2025, days before this lecture) describes a complete rewrite of DuckDB's sort implementation shipped in version 1.4.0, switching to a k-way merge sort specifically to reduce data movement, and making the new sort adaptive to pre-sorted input (combining Vergesort, radix/Ska Sort on the first 64 bits of a key, and pattern-defeating quicksort as a fallback) — a direct, dated confirmation that the lecture's K-way-merge and prefix/suffix-comparison material (§5–§6) describes current production engineering, not textbook trivia. (DuckDB blog, "Redesigning DuckDB's Sort, Again," 23 Sept 2025 — https://duckdb.org/2025/09/24/sorting-again.html)
- **Postgres's `work_mem` is the real-world knob behind this entire lecture's "does it fit in memory" decision**: Postgres documents `work_mem` as the per-operation memory budget for sorts and hash tables before spilling to temporary disk files, and explicitly warns that a single complex query can use several multiples of `work_mem` simultaneously (one allocation per sort/hash node in the plan) — a direct, practical instance of the lecture's abstract "query is allocated a certain amount of memory for sorting" (PostgreSQL documentation, "Resource Consumption" — https://www.postgresql.org/docs/current/runtime-config-resource.html).
- **The sorting-vs-hashing debate for aggregation/joins remains genuinely unsettled across real engines**, not a fully-closed question even today: various engine engineering blogs and conference talks (e.g., CMU's own 15-721 advanced course, and vendor engineering blogs from ClickHouse/DuckDB) continue publishing comparative benchmarks and hybrid approaches (adaptive hashing that falls back to sort-merge under memory pressure), consistent with Pavlo's framing that this is a live, hardware-contingent tradeoff rather than settled science.

## Deeper commentary — how this applies to your setup specifically
The sort/hash tradeoff described here maps directly onto decisions you've likely already made (perhaps without naming them this way) in any Java/Spring + Oracle/Mongo backend work: an Oracle `ORDER BY` with no matching index silently triggers exactly this external-sort machinery server-side (visible in an execution plan as a "Sort" operator with a `TempSpc` column if it spills), while a `GROUP BY` without an `ORDER BY` is free to choose a hash aggregate instead — and Oracle's own optimizer picks between `HASH GROUP BY` and `SORT GROUP BY` using essentially the same reasoning Pavlo describes (is a sort already needed elsewhere in the plan). The MotherDuck talk's "single powerful node beats a distributed cluster for most real workloads" argument is also worth holding onto as a recurring architecture-review heuristic: before reaching for a distributed/sharded design for an analytics workload, it's worth first checking (per the Fivetran/Snowflake query-size data cited in the talk) whether the actual working set is small enough that a single sufficiently large machine — or DuckDB/MotherDuck specifically — would be simpler and cheaper, rather than defaulting to distributed-by-assumption.

## In your own words
<!-- Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting. -->

## Practical / actionable takeaways
- [ ] Run `EXPLAIN` on a real `GROUP BY` query in whatever database you use day-to-day and identify whether it chose a hash or sort-based aggregate plan, and why.
- [ ] Check your production database's equivalent of `work_mem`/per-query sort memory setting and confirm you understand what happens when a sort/aggregate exceeds it (spill to temp disk files) — this is the exact mechanism this lecture describes in the abstract.
- [ ] Read the DuckDB "Sorting in DuckDB" (2025) blog post referenced above to see the lecture's low-level comparison-optimization techniques (§6) described from the implementer's side.
- [ ] Try `Examples/Lecture11-external-merge-sort.py` with a few different B values and observe the pass count drop as B grows, to build intuition for why "more buffer memory" is the single biggest lever in external sort performance.

## Questions / things to decide
- Whether to build a matching external-hashing-aggregation runnable example alongside the sort one, given that Lecture 12 (hash joins) will reuse the same partitioning idea — may be more efficient to build one shared "disk-spill partitioning" example once Lecture 12 is written instead of duplicating it here.
- Whether your own vault wants a standing "sort vs. hash" decision-tree note that spans this lecture and Lecture 12's join-algorithm chapter, since both lectures independently converge on the same underlying tradeoff.

## Practice
- Exercises: [[Lecture 11 - Exercises]] · Answers: [[Lecture 11 - Exercises - Answers]]
- Quiz: [[Lecture 11 - Quiz]] · Answers: [[Lecture 11 - Quiz - Answers]]
- First-principles assignments: [[Lecture 11 - First-Principles Assignments]] · Answers: [[Lecture 11 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture11` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources
- [CMU 15-445/645 Fall 2025 course site](https://15445.courses.cs.cmu.edu/fall2025/) — official syllabus, slides, notes, projects
- [Andy Pavlo's homepage](https://www.cs.cmu.edu/~pavlo/) — instructor bio/research page
- [MotherDuck](https://motherduck.com/) — cloud data warehouse built on DuckDB, subject of this lecture's guest talk
- [DuckDB — "Redesigning DuckDB's Sort, Again" (2025)](https://duckdb.org/2025/09/24/sorting-again.html) — the sort-algorithm rewrite referenced obliquely in the lecture as "a blog article last week"
- [PostgreSQL documentation — Resource Consumption (`work_mem`)](https://www.postgresql.org/docs/current/runtime-config-resource.html) — real-world analogue of the lecture's per-query sort/hash memory budget

## Footnotes
[^1]: Fraser, George (CEO, Fivetran). Tweet analyzing Snowflake/Redshift query-size distributions, cited by Boaz Leskes at ~1:06:00 to motivate MotherDuck's single-node architecture.
[^2]: Kuiper, Laurens (DuckDB Labs). "Redesigning DuckDB's Sort, Again." DuckDB blog, 23 Sept 2025 — referenced in the lecture (17:03) only as "a blog article last week" describing a rewritten sort implementation.

## Claude's pick — what I'd flag as most important
- The external-merge-sort pass formula (1 + ⌈log₂ N⌉, with each pass costing 2N I/Os) is the single most reusable quantitative tool from this lecture — it's the same cost-accounting pattern you'll reapply almost unchanged to hash joins and sort-merge joins next lecture.
- The "never revisit a page once consumed" invariant, true both for merge-sort runs and for hash-aggregation partitions, is worth internalizing as a general pattern: any algorithm that guarantees a key/value can only appear in one place after a partitioning step gets to process that place in total isolation — this single property is what makes both algorithms safely operate with tiny, bounded memory regardless of total dataset size.
- The MotherDuck talk's empirical framing (most real queries touch far less data than the total stored) is a useful sanity check against reflexively distributed-by-default system design, directly echoing the same lesson from MIT 6.824 Lecture 1's "could this run on one machine?" first question.

## Related
- Previous: [[Lecture 10 - Latching in Data Structures]]
- Next: [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built)*
