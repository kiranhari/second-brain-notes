# CMU Intro to Database Systems — MOC

Map of contents for the full 15-445/645 "Intro to Database Systems" (Fall 2025) course — 25 lectures, Andy Pavlo, Carnegie Mellon University. Built note-by-note from full lecture transcripts using the book-to-obsidian-notes recipe (quiz, exercises, flashcards, first-principles assignments, cheat sheet, canvas).

## All 25 lectures

**Foundations**
- [[Lecture 1 - Relational Model and Algebra]] — sets of tuples + a small declarative algebra beat "navigate the data structure yourself," and that choice is why SQL works the way it does.
- [[Lecture 2 - Modern SQL]] — SQL-92 is the portable floor, every vendor diverges above it, and dbt turns raw SQL into version-controlled pipelines.

**Storage**
- [[Lecture 3 - Database Storage Files Pages Tuples]] — disks hold fixed-size pages of byte-array tuples addressed by (page, slot); slotted pages and record IDs exist to move tuples cheaply.
- [[Lecture 4 - Memory Management and Buffer Pools]] — a DBMS manages its own buffer pool and eviction policy because the OS's page cache can't know what the database knows.
- [[Lecture 5 - Log-Structured Database Storage]] — LSM trees trade in-place updates for sequential appends, taxed by compaction you can tune toward fast writes or fast reads, never both.
- [[Lecture 6 - Column-Store Databases]] — column-by-column (really PAX hybrid) layout lets OLAP queries pay I/O only for touched columns and compress far harder than a row store.

**Indexes & Auxiliary Structures**
- [[Lecture 7 - Database Hash Tables]] — a hash table is three independent swappable choices (hash function, collision scheme, storage layout), and DBs favor the scheme with the best constants, not the best Big-O.
- [[Lecture 8 - B+Trees]] — scaffolding over a sorted linked list of leaf pages; every design choice turns random I/O into sequential I/O.
- [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] — a buffet of structures (bloom filters, skip lists, tries, inverted/vector indexes) that all trade exactness or determinism for speed/space.
- [[Lecture 10 - Latching in Data Structures]] — latches protect physical correctness (pointers, bytes) cheaply and briefly; latch crabbing lets many threads walk one B+Tree safely.

**Query Processing Algorithms**
- [[Lecture 11 - Sorting and Aggregation Algorithms]] — sorting and aggregation both become the same divide-and-conquer trick once data exceeds memory: split, process, recombine.
- [[Lecture 12 - Hash Joins Sort-Merge Joins and Nested Loop Join Algorithms]] — only three ways to join two tables, and hash join wins unless the data's already sorted or an index exists.
- [[Lecture 13 - Query Execution Part 1]] — two orthogonal axes (how much data moves per call; which direction control flows) decide whether an engine is OLTP-shaped or OLAP-shaped.
- [[Lecture 14 - Parallel Query Engine Architectures]] — the same declarative plan fans out across processes/threads, across queries or within one query, bottlenecked by CPU or by disk/network.

**Query Optimization**
- [[Lecture 15 - Database Query Optimizers Part 1]] — an optimizer is a search problem: apply always-correct heuristic rewrites first, then cost-based search for the NP-hard parts like join ordering.
- [[Lecture 16 - Query Optimization Part 2]] — every cost model rests on uniformity and independence assumptions that are known-false and compound multiplicatively as join count grows.

**Concurrency Control**
- [[Lecture 17 - Concurrency Control Theory]] — a schedule is correct iff it's equivalent to some serial order; conflict serializability is checked mechanically via a precedence-graph cycle test.
- [[Lecture 18 - Transactions with Two-Phase Locking]] — strong strict 2PL guarantees serializable, cascade-free schedules via a growing phase then an all-at-commit shrinking phase.
- [[Lecture 19 - Timestamp Ordering Concurrency Control]] — timestamp ordering and OCC flip 2PL's pessimism around: let transactions run, punish conflicts only at validation/commit time.
- [[Lecture 20 - MVCC Multi-Version Concurrency Control]] — keep multiple versions per tuple so readers never block writers and vice versa, at the cost of a GC problem and a new anomaly (write skew).

**Recovery**
- [[Lecture 21 - Write-Ahead Logging and Shadow Paging]] — durability's one hard rule: the log record must hit disk before the data page it describes does; WAL with steal/no-force is how real systems implement it.
- [[Lecture 22 - Database Crash Recovery]] — ARIES recovers in three fixed passes (analyze, redo everything, undo the losers), made boundable by fuzzy checkpoints.

**Distributed**
- [[Lecture 23 - Distributed Databases Part 1]] — the same single-node architecture split across machines that must now talk over a slow, unreliable network; partitioning and replication schemes are different answers to "where does the data live."
- [[Lecture 24 - Distributed Databases Part 2]] — atomic commit (2PC) and consensus (Paxos/Raft) agree on commit/abort across nodes; CAP/PACELC and distributed-join strategies are the same data-movement trade-off at different scales.

**Industry Capstone**
- [[Lecture 25 - Databricks Yellowbrick and ClickHouse]] — a semester-review-plus-OLAP-performance capstone (branchless code, SIMD, JIT vs. pre-compiled primitives) closing with RelationalAI's argument that SQL itself is underspecified.

## How the units build on each other

```mermaid
flowchart TD
    F["Foundations (L1-L2)\nRelational model, SQL"]
    S["Storage (L3-L6)\nPages, buffer pool, LSM, columnar"]
    I["Indexes & Aux Structures (L7-L10)\nHash tables, B+Trees, filters, latches"]
    QP["Query Processing Algorithms (L11-L14)\nSort, join, execution models, parallelism"]
    QO["Query Optimization (L15-L16)\nHeuristics, cost-based search, cardinality"]
    CC["Concurrency Control (L17-L20)\n2PL, T/O, OCC, MVCC"]
    R["Recovery (L21-L22)\nWAL, shadow paging, ARIES"]
    D["Distributed (L23-L24)\nPartitioning, replication, 2PC, consensus"]
    CAP["Industry Capstone (L25)\nOLAP performance + semester review"]

    F --> S
    S --> I
    I --> QP
    QP --> QO
    S --> CC
    I --> CC
    QP --> CC
    CC --> R
    S --> R
    CC --> D
    R --> D
    QO --> D
    D --> CAP
    QP --> CAP
    R --> CAP
```

Storage decisions (pages, buffer pool, LSM vs. B+Tree) underlie everything downstream: indexing structures are built on pages, query-processing algorithms spill to pages, concurrency control locks/versions pages and tuples, recovery protects pages via logging, and distributed databases replicate and partition the same page/tuple abstractions across machines. The capstone lecture explicitly reprises query execution, concurrency control, and recovery before adding OLAP-performance and SQL-semantics material on top.

## Vault structure built

```text
CMU Intro to Database Systems/
├── CMU Intro to Database Systems - MOC.md          (this file)
├── CMU Intro to Database Systems - Cheat Sheet.md   (dense one-page term reference)
├── CMU Intro to Database Systems - Canvas.canvas    (visual board: 25 lecture gists + trackers)
├── CMU Intro to Database Systems - Links.md         (merged external links, all 25 lectures)
├── Lecture 1 - Relational Model and Algebra.md … Lecture 25 - Databricks Yellowbrick and ClickHouse.md
│                                                     (25 full lecture notes)
├── Practice/                                        (150 files = 6 per lecture × 25 lectures:
│                                                      Exercises, Exercises-Answers, Quiz, Quiz-Answers,
│                                                      First-Principles Assignments, -Answers)
├── Examples/                                        (1 worked-example script per lecture, 25 files)
├── Flashcards/
│   └── CMU Intro to Database Systems - Flashcards.md  (merged deck, #flashcards/cmu-db/lectureN tags)
└── Images/                                          (empty — no diagrams extracted/generated as images)
```

All 25 lectures have exercises, a quiz, and first-principles assignments (with matching answer keys), one flashcard section each in the merged deck, and one worked-example script each in `Examples/`.

- Flashcard deck: [[Flashcards/CMU Intro to Database Systems - Flashcards|CMU Intro to Database Systems - Flashcards]]
- Cheat sheet: [[CMU Intro to Database Systems - Cheat Sheet]]
- Links: [[CMU Intro to Database Systems - Links]]
- Canvas board: [[CMU Intro to Database Systems - Canvas.canvas|CMU Intro to Database Systems - Canvas]] — a skimmable grid of all 25 lecture gists plus a small "Guides & Trackers" group, for visually browsing the whole course without opening each note.

- Study Plan: [[CMU Intro to Database Systems - Study Plan]] — an 8-week, general-mastery schedule (3-5 hrs/week, starting from zero) with spaced review checkpoints at +1/+3/+7/+14/+30 days and a final mastery checkpoint in Week 8.

## Questions / things to decide (consolidated across all 25 lectures)

- Whether to build a standing "sort vs. hash" decision-tree note spanning Lecture 11 (sorting/aggregation) and Lecture 12 (joins), since both lectures independently converge on the identical in-memory-vs-spill trade-off.
- Whether to build a "partitioning scheme decision" quick-reference (hash vs. range vs. consistent vs. rendezvous hashing) now that Lecture 23's and Lecture 24's distributed material are both done.
- Whether to track, in one running note, every "production defaults to check" fact this course surfaced (Postgres `synchronous_commit`, MySQL WAL cleanup behavior, `geqo_threshold`, isolation-level defaults across Oracle/MySQL/Postgres/SQL Server) as a single consolidated checklist — several lectures independently proposed this.
- Whether to compare the three "never overwrite in place, flip a pointer, clean up later" families (LSM trees/Lecture 5, MVCC version chains/Lecture 20, shadow paging/Lecture 21) side by side in one dedicated note, since the course treats them as unrelated topics weeks apart despite sharing one mechanism.
- Whether to build a dedicated "SQL semantics gotchas" reference collecting Lecture 25's `NOT IN`/NULL three-way divergence, `SELECT *` ambiguity, and other cross-vendor divergences flagged since Lecture 2.
- Whether to audit your own production systems' actual isolation levels (Lecture 19's "dirty secret": none of the top four relational databases default to serializable) and actual `synchronous_commit`/fsync settings (Lecture 21) against what you assumed they were.
- Whether to build a "which consensus protocol backs this vendor" table (Spanner/CockroachDB/YugabyteDB/TiDB) now that Lecture 24 covers Paxos/Raft/2PC as one parameterized design space.
- Whether to catalogue real SARGability-breaking patterns (casts, function wraps, implicit coercions) actually seen in your own stack, beyond Lecture 15's single demonstrated case (`col + 0`).

## Recurring themes

- **Indirection now, cleanup later.** The single most-repeated structural pattern in the entire course: slotted-page record IDs (L3), buffer-pool frame indirection (L4), LSM trees' append-and-compact (L5), B+Tree leaf splits/merges and RID pointers (L8), tombstones (L5, L7, L8, L20), MVCC version chains with garbage collection (L20), and shadow paging's atomic master-pointer flip (L21) are all the same idea applied at a different granularity: never mutate the authoritative thing in place — write a new version, point at it, and reclaim the old one asynchronously. Lecture 21 makes this connection explicit across LSM/MVCC/shadow-paging; it recurs independently in nearly every "Claude's pick" across Lectures 3–21.
- **Every design trades exactness, order, or immediate consistency for speed/space, and the right trade is a workload property, not a universal winner.** Bloom filters trade exactness for space (L9); hash join trades order for lower bookkeeping than sort-merge (L11–12); OCC trades early blocking for occasional late aborts versus 2PL's opposite bet (L19); snapshot isolation trades serializability for no reader/writer blocking (L20); asynchronous replication trades durability-on-crash for lower write latency (L23); CAP/PACELC make this trade explicit and unavoidable at the distributed-systems level (L24).
- **The system that has more information should make the decision.** The database should not delegate caching/eviction to the OS's page cache (L4, mmap), or scheduling to the OS's generic thread scheduler (L14) — because the OS's view is necessarily more ignorant of the actual workload than the database's own.

## Most important first-principles insight

The recurring "indirection now, cleanup later" pattern (above) is the single idea with the longest half-life across the whole course: once you see that slotted pages, buffer pools, LSM trees, B+Tree node management, MVCC, and shadow paging/WAL are all the *same* mechanism — write a new version, repoint, reclaim later — the rest of the semester stops being 25 separate data structures and algorithms to memorize and becomes one idea applied at increasingly larger scopes (byte-level, page-level, tuple-level, transaction-level, then across machines in Lectures 23–24).
