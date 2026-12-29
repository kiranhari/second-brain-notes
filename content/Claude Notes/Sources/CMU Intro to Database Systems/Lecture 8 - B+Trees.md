---
title: "Lecture 8 — B+Trees: The Best Data Structure in the World"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 8
tags: [book-notes, databases, indexes, b-trees, course-notes, cmu-db]
status: done
---

# Lecture 8 — B+Trees: The Best Data Structure in the World

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 8: "B+Trees: The Best Data Structure in the World." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=u7ii_Lvm9rM&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=8), published 23 Sept 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:24:43. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> A B+Tree is just scaffolding on top of a sorted linked list of leaf pages — every design choice (sibling pointers, keeping values only in leaves, half-full occupancy, record IDs instead of raw pointers) exists purely to let a disk-oriented DBMS jump into that sorted list in O(log n) page fetches, do splits/merges only when strictly necessary, and turn what would be random I/O into sequential I/O.

## Why this matters
Lectures 3–5 covered how bytes are laid out on disk (pages, tuples, log-structured storage) and Lecture 7 covered hash tables, the first indexing data structure. This lecture introduces the data structure that backs almost every `CREATE INDEX` in almost every real database system — the B+Tree — and explains why it, not the hash table, is the default: it supports point queries, range scans, and partial/prefix key lookups, none of which an unordered hash table can do. It is also the direct conceptual basis for Project 2 (building a B+Tree index), assigned the following week, and for next week's lecture on latching/concurrency control over tree-structured data.

## Direct quotes from the source
> [!quote] On what B stands for
> "Everyone take a guess what the B means in B+tree. Boeing. ... according to Phil, he said he's like 99% sure... that when he talked to like the dudes that wrote all these other papers that were at Boeing, he said, 'Yeah, they named it after Boeing because they were at Boeing.'" (21:25–21:56)

> [!quote] On the core definition
> "B+tree is going to be a self-balanced ordered M-way tree that is going to support the searches, sequential access, insertion, deletions, all the things that we'd want to do in a data structure in log n time" (22:23–22:38)

> [!quote] On what the tree actually is, underneath
> "all this data structure is and all these tree data structures is just allow us to jump into our link list more efficiently because otherwise without this stuff at the top what do I have to do? I got to scan along linearly on the leaf nodes to find the thing that I want." (29:59–30:16)

> [!quote] On the B-tree vs. B+Tree distinction
> "In the original B tree all the values could exist anywhere in the inner nodes... In the B+ tree, the values... only exist in the leaf nodes. So in order to find whether a key exists, I always got to get down to the leaf node and it's either there or not there." (35:17–36:01)

> [!quote] On why occupancy is relaxed in practice
> "if you follow exactly that protocol then you roughly end up with the occupancy rate of about 69, 70%... if you can delay the the merge process as long as possible, then you can avoid some unnecessary disc I/O... This is why the Postgres B+tree implementation is called a non-balanced [B+]tree." (1:10:09–1:11:09)

> [!quote] On why write-optimized trees (fractal/B-epsilon trees) never caught on
> "Quick question. Yes, go for it. — See, why isn't this more popular? — Because it's hard, right? Because you have to, like I said, if I scan along the leaf nodes, I got to know how to find up above." (1:23:50–1:24:00)

## The chapter in full (so you never need to go back to the source)

### 1. Administrative preamble and hash-table review (0:00–17:00)
Housekeeping: Project 1 due that Sunday, midterm (lectures 1–11) on Wednesday, Oct 8, and an optional seminar series launching that day (Iceberg, then Hudi, then a MotherDuck/DuckLake talk) — unrelated to the technical content but establishes this is Fall 2025's 8th lecture. Pavlo corrects an earlier erratum: the term "OLAP" was coined by Ted Codd (inventor of the relational model), not Jim Gray as he'd said in Lecture 6.

Pavlo then re-covers **dynamic hashing** from the previous lecture in more depth: **extendible hashing** (a global bit-counter tracks how many hash bits to examine; on overflow, double the bucket array, split only the overflowing bucket, and bump the bit-counter) and **linear hashing** (instead of splitting the bucket that overflowed, split whichever bucket a separate **split pointer** currently references, overflow the actual full bucket onto a chained extra page in the meantime, and let the split pointer sweep through all buckets over time so load balances out "eventually"). For deletes in linear hashing, you can either eagerly reverse the split (move the split pointer back) or — his stated preference — leave the emptied slot alone for a while, because immediately reversing risks an insert/delete thrash where you keep re-splitting/re-merging the same bucket. This exact "don't rebalance too eagerly" idea reappears identically for B+Trees later in the lecture.

### 2. Why B+Trees, and the naming confusion (17:02–22:23)
B+Trees are "by far the most common data structure" behind `CREATE INDEX` in virtually every DBMS — Postgres's hash index support is the explicit opt-in exception; the implicit default everywhere is a B+Tree. The reason hash tables lose by default: they only support point lookups (no range scans, since there's no notion of order in an unordered structure) and require *all* columns of a composite key to do any lookup at all (you can't hash just column A and get a meaningful answer without B). B+Trees support point queries, range scans, and (with extra machinery) partial-key lookups.

**Naming history, which Pavlo spends real time on because of persistent confusion**: "B-tree" is an umbrella term for a family of **balanced trees**; a specific member of that family is literally called a **B-tree**, and a *different* member is called a **B+Tree** — they are not the same data structure, even though people (and even source code comments) conflate them. The original B-tree paper is attributed to ~1969–1970, authored at Boeing (its second author, Ed McCreight, did his PhD at CMU in the 1960s before going to Boeing and co-inventing the data structure there). The paper most people actually cite as "the" B-tree/B+Tree definition came nine years later (1979), titled "The Ubiquitous B-Tree." The specific variant covered in depth in this lecture — the **B-link tree**, which adds **sibling pointers** between nodes at the same level — was invented at CMU in 1981 by Philip Lehman (still on CMU's faculty) and S. Bing Yao. Postgres's own source code literally says its B-tree implementation is "a correct implementation of Lehman and Yao's high concurrency B-tree management algorithm" even though it's functionally a B+Tree (Postgres internally and informally calls its variant an "nbtree," for *non-balanced* B-tree, foreshadowing the relaxed-occupancy discussion in §10). As for what "B" itself stands for: Pavlo states, per direct conversation with Lehman, that it's "Boeing" — not "balanced" or "binary," both common guesses.

### 3. Core definition and structure (22:23–34:54)
A B+Tree is a **self-balancing, ordered, M-way tree** supporting search, sequential access, insertion, and deletion in O(log n) time, where **M (the fan-out)** is the number of outbound pointers per node, and each node holds up to **M−1 keys**. "Perfectly balanced" means every leaf is the same distance from the root. The core balance invariant: **every node except the root must stay at least half-full**; falling below that threshold triggers rebalancing (steal from a sibling, or merge).

**Why this data structure matters for disk-based systems specifically**: it is explicitly optimized to turn what would otherwise be random I/O into sequential I/O — maximizing useful I/O per page fetch directly improves the "constant factors" that dominate real system performance, beyond big-O. Fan-out (M) is deliberately large in real systems — e.g. an 8KB Postgres page can hold many key/pointer pairs — so real B+Trees are typically only **4–5 levels deep** even over enormous datasets, meaning a lookup costs only 4–5 page fetches. (Lecture diagrams necessarily shrink M to 3 or 4 to fit on a slide — that's a pedagogical simplification, not a reflection of real fan-outs.)

**Node layout**: three tiers — **root**, **inner/non-leaf nodes**, and **leaf nodes**. Leaf-node keys are sorted (by default low-to-high, per the system's collation order). Root/inner nodes hold alternating **(pointer, discriminating key)** pairs: a pointer to a child node, then a key that tells you whether to go left (less than the key) or right (greater than or equal). These inner keys are **guideposts only** — they tell you where to go during traversal, not whether a value actually exists.

**Sibling pointers** (the 1981 B-link tree contribution): every leaf node points to its left/right sibling. This lets a **range scan** traverse to the right starting leaf once, then walk sideways via sibling pointers without ever backtracking up to a parent to find the "next" leaf — critical for efficient range queries, and also useful machinery for splits/merges (though not needed for a simple point-lookup-then-read pattern, since once you're at the bottom reading data you never need to go back up).

**Nodes map to pages, generally one node per page.** Because pages are fixed-size (the buffer pool always hands back an 8KB chunk regardless of how full a node's contents are), a node's full allocated page capacity exists on disk/in-memory whether or not it's fully used — a direct callback to Lecture 3/4's page/buffer-pool mechanics. Inner-node values are page numbers (looked up via the buffer pool to get the actual in-memory frame); leaf-node values vary by system: **record IDs** (page+offset, fixed-length) in most systems, or the **entire tuple itself** in index-organized-storage systems (MySQL InnoDB, SQLite by default; SQL Server and Oracle require explicitly opting in). Some systems (MySQL) store the **primary key** as the leaf value in secondary indexes, requiring a second lookup into the primary-key index to resolve the actual row. **NULLs** are sorted to one end of the leaf nodes — by default, Postgres places them last.

**Real node internals** differ from the simplified key-value-pair diagrams used for teaching: real nodes carry extra header metadata (tree level, slot count, previous/next sibling pointers, a "high key" = max value storable), and many systems store keys and values as **two separate parallel arrays** (all keys sorted contiguously, then a corresponding values array) rather than interleaved key-value pairs — this lets a lookup binary-search just the compact key array without touching unrelated value bytes, the same "don't read data you don't need" principle from Lecture 3's column-store preview. One node is not always exactly one page — oversized keys force overflow, covered in §9.

**Live Q&A clarifications woven through this section**: sorting a node's keys on every insert is cheap because the node is already pinned/latched in memory and the key count per node is small (fits in cache lines, "I can sort 100 keys pretty quickly"); keys can be variable-length (addressed in §9); a node isn't always exactly one page (addressed later for oversized keys).

### 4. B-Tree vs. B+Tree: the actual distinction (35:08–37:00)
This is the lecture's single most important definitional moment. In the **original B-tree**, values can live in **any** node — root, inner, or leaf — so a lookup can terminate early the moment a matching key is found anywhere in the traversal path. In a **B+Tree**, values exist **only in leaf nodes**; inner-node keys are purely discriminators, so every lookup must descend all the way to a leaf to confirm whether a key actually exists, even if that same key value appears as a guidepost higher up. A direct consequence: **deleting a key from a B+Tree only has to remove it from the leaf** — the same key value can remain floating in an inner node as a guidepost forever, because inner nodes are never checked for "does this key really exist," only "which way do I go." In a classic B-tree (and other structures like red-black trees), a deleted key must be fully removed everywhere it appears. The trade-off: B-trees are more space-efficient (no value duplication risk, fewer total keys stored redundantly) but require potentially jumping up and down the tree (random I/O) to find values stored at arbitrary depths; B+Trees are slightly larger but, once you reach the leaf level, support pure **sequential scanning** via sibling pointers — a decisive advantage for disk-oriented systems, and (foreshadowed, covered in depth next lecture) an even bigger advantage once concurrent multi-threaded access is considered.

### 5. Insertion (37:11–45:28)
**Protocol**: do a normal lookup traversal to find the target leaf node. If it has space, insert and you're done — fast path, no reorganization. If the leaf is full, you must **split**: create a new sibling leaf node, redistribute the keys (take the overflowing node's keys, find the middle key, put the lower half in the original node and the upper half in the new node), then push the **smallest key of the new node** up into the parent as a new discriminator — the parent needs this to route future lookups correctly to the new node. If the parent itself overflows from this insertion, recursively split the parent too, potentially all the way up to the root, which can grow the tree's height by one level. Lehman's live-worked example: inserting 6, 8, 17, then 16 into a small 4-way tree, 16 forces a leaf split, which forces the root (now full) to split and grow a new root level, with 13 pushed up as the new root's discriminator.

**Key invariant on delete-then-reinsert**: because B+Trees only remove keys from leaves (per §4), a key like "4" can be a discriminator in an inner node even though it was deleted and no longer exists at the leaf level — this is correct and expected, not a bug.

**A named optimization mentioned but deliberately deferred for simplicity**: instead of immediately splitting an overflowing node, you could first check whether a sibling has spare capacity and shuffle keys sideways via the sibling pointers (avoiding a split entirely) — Pavlo confirms this is valid and used in some systems' delete-path optimizations, but teaches the "always split on overflow" version first as the baseline correct protocol.

**Why reorganization doesn't cascade unnecessarily**: whenever a split happens at one level, only the nodes actually being split/created change — any part of the tree sitting untouched on disk (not currently in the buffer pool) never needs to be fetched or modified, since reorganization only rewires pointers to page IDs near the affected path. This confines the "blast radius" of any single insert/split to one root-to-leaf path, directly echoing Lecture 3's slotted-page indirection theme.

### 6. Deletion (45:35–52:32)
**Protocol, the mirror image of insertion**: delete the key from its leaf. If the leaf is still at least half-full afterward, done — no further work. If it falls below half-full, first try to **steal** a key from one adjacent sibling (deliberately only the immediate neighbor is checked, not every sibling, to limit how many latches/locks must be acquired — foreshadowing next lecture's concurrency-control topic). If stealing would leave that sibling also under half-full, you cannot steal — you must instead **merge** the two nodes into one, and delete the now-unnecessary discriminator key from the parent. A merge at one level can itself drop the parent below half-full, recursively triggering another steal-or-merge decision one level up, potentially collapsing all the way to the root — if the root (a special case, allowed to go below half-full) ends up needing a merge, you "pull the root down" and merge its two remaining children into a single new root, shrinking the tree's height by one level.

Worked example trace: deleting 6 triggers a successful steal from a sibling (no merge needed, just updating the parent's discriminator from 9 to the sibling's new smallest key). Deleting 15 similarly succeeds via a steal. But deleting 19 fails to find a stealable sibling on either side, forcing a merge of two leaf nodes — which then drops the parent below half-full too, forcing the root to be pulled down and merged, shrinking the tree. Throughout, discriminator keys that no longer correspond to an existing leaf value (like the surviving "19" guidepost) are harmless and don't need cleanup, per §4's invariant.

### 7. Composite indexes and prefix/skip scans (52:33–58:46)
Because B+Tree keys are **sorted, not hashed**, a composite index on multiple columns (e.g. `(A, B, C)`) supports several distinct access patterns without needing all columns present:
- **Full lookup**: values for every indexed column present (A=1 AND B=2 AND C=3) → direct root-to-leaf traversal.
- **Prefix lookup**: only a leading subset present (A=1, no B/C) → traverse using the available leading key(s), land at the first matching leaf entry, then **scan sequentially along the leaf level** (via sibling pointers) until the first entry where the prefix no longer matches, then stop. This works precisely because composite keys are sorted lexicographically by column order, so all "A=1" entries are physically contiguous.
- **Suffix/skip scan** (no leading column, only a trailing one, e.g. only B present, not A): there's "nothing really magical you can do" — you must scan every leaf page, though this can be parallelized across leaves. Oracle (and now Postgres, SQL Server) call this a **skip scan**. Whether column order in a `WHERE` clause matters to the optimizer is a separate question from physical storage order — SQL is declarative, so `A=1 AND B=2` and `B=2 AND A=1` are semantically identical; a good query optimizer reorders predicates to exploit the real index structure regardless of how the SQL was written (bad optimizers, historically including 1980s Oracle's literal "semantic optimizer," just executed in written order, which Pavlo calls out as "all bull").

### 8. Clustered indexes and index-aware scans (1:04:05–1:07:57)
A **clustered index/table** means the table's physical row storage is sorted according to some B+Tree's key order. Index-organized-storage systems (MySQL, SQLite) get this automatically because leaf nodes *are* the sorted tuple storage. Other systems let you declare a heap table but ask the system to keep it sorted by some index going forward (maintained incrementally), or (Postgres's `CLUSTER` command) sort it **once**, with no ongoing maintenance — subsequent updates drift out of sort order until `CLUSTER` is manually re-run.

**Why this matters for scan efficiency**: if table pages are physically sorted to match the index, a range scan via the index reads table pages in the same order they're laid out on disk — efficient. If the index's sort order diverges from the table's physical layout, naively following record IDs **one at a time in index order** can repeatedly re-fetch the same table page non-consecutively (e.g. page 102, then 103, then back to 104 after having already needed it). The fix: scan the **index first**, collect every needed record ID/page ID, **sort by page ID**, then fetch pages in that sorted order — guaranteeing each page is fetched exactly once. This generalizes further: if a query needs two separate indexes (e.g. `WHERE a=1 AND b=2`, each with its own index), scan both indexes, intersect the resulting page-ID sets to find the minimal page set actually needed, then fetch — what Postgres calls a **bitmap heap scan**.

### 9. Handling duplicate keys (58:46–1:04:05)
Even a "unique" index often needs to tolerate duplicate physical key entries in practice (e.g. MVCC keeping multiple tuple versions under one logical primary key, covered later in the course) — and non-unique secondary indexes (e.g. an index on ZIP code, where many people share a ZIP) need this routinely. **Two approaches, only one of which is correct**:
1. **Append the record ID to the key itself** (the right way): store a hidden, user-invisible suffix — the record ID (page+offset) — appended to every key's byte array. Since a record ID is guaranteed physically unique per tuple, this guarantees overall key uniqueness even when the "logical" key (e.g. the ZIP code) repeats. Because B+Trees support prefix lookups (§7), you can still look up purely by the logical key (ZIP code) without knowing any tuple's record ID in advance — the record-ID suffix doesn't block ordinary querying.
2. **Overflow leaf nodes "downward"** (the wrong way, explicitly called out as a don't-do-this anti-pattern): when a leaf fills with entries for the same duplicate key, chain an extra overflow page below it (vertically) the way chained hashing handles bucket overflow — fine for pure appends, but catastrophic the moment a split is needed: inserting a new key that logically belongs between existing duplicate-key entries forces scanning and re-splitting the *entire* overflow chain, potentially producing overflow chains on both resulting halves. Pavlo's framing: "it's all semantics like one is sort of overflowing down versus across — don't do the down one, do the across one" (i.e., prefer approach 1, which effectively "overflows across" by growing the key itself, not approach 2, which overflows pages beneath a single key). Postgres uses approach 1 and must therefore rewrite the full key (including the record-ID suffix) for essentially every key on reorganization.

### 10. B+Tree optimizations (1:07:57–1:24:00)
A rapid-fire tour of implementation-level techniques used by real systems, framed around the existence of two full published books ("Modern B-Tree Techniques," and a newer one) dedicated entirely to optimizing this 1970s-era data structure — written in part by Goetz Graefe, also credited with inventing the Volcano/iterator query-processing model covered later in the course.

- **Node size**: inner nodes are often sized larger than leaf nodes (when leaves store full tuples rather than small record IDs), to maximize inner-node fan-out. Optimal size also depends on hardware: very fast storage (in-memory) favors **small** node sizes (acquire/release a latch quickly, jump out fast); slow storage (spinning disks) favors **large** nodes (up to ~1MB), to amortize the cost of each disk seek. Postgres fixes a single page size system-wide; enterprise systems like DB2 allow per-table, even per-index, page-size tuning, sometimes distinguishing inner-node vs. leaf-node sizes.
- **Merge threshold relaxation**: strictly enforcing "rebalance the instant you drop below half-full" produces roughly **69–70% average occupancy**, and risks thrashing (merge now, immediately need to split again on the next insert). Real systems deliberately delay merging, tolerating temporarily under-full nodes, to absorb more inserts without extra I/O — this is precisely why Postgres calls its B+Tree an "**nbtree**" (non-balanced B-tree): strictly balanced in the aggregate, but locally allowed to relax.
- **Variable-length keys**: four approaches. (a) Store only a **pointer to the actual tuple** instead of the real key value (tried by in-memory systems like Oracle TimesTen in the 1990s on the theory that memory access is cheap — but random access still has real cost even in-memory, so this fell out of favor and even TimesTen defaults back to full B+Trees). (b) **Variable-length nodes** (e.g. a slab allocator with 1KB/2KB/4KB node-size tiers) — theoretically workable but rare outside academic systems, because it requires the buffer pool to manage variably-sized frames, effectively reimplementing `malloc` inside the DBMS. (c) **Padding** every key out to a declared max length — simple but wastes space. (d) **Slotted-page-style indirection** for keys (an offset array pointing into a growing key region, exactly mirroring Lecture 3's tuple-page slotted design) — the approach most real systems actually use; truly oversized keys still overflow horizontally as a last resort.
- **Intra-node search strategies**: (a) **Linear scan** — fine in practice since a single node's key count is small and it's already in memory. (b) **SIMD (Single Instruction, Multiple Data)** vectorized comparison — one CPU instruction compares a small batch of fixed-length keys against a target value simultaneously, producing a match bitmap in one step; supported on x86, ARM, and RISC-V, but only works for fixed-length (not variable-length/string) keys. (c) **Binary search** — the obvious O(log k) choice once keys are sorted. (d) **Interpolation search** — using the key's numeric value plus known min/max to directly compute an expected offset — a potentially huge win, but only valid for **densely packed, gapless** key arrays, which real-world data essentially never is; "no commercial system actually does this."
- **Pointer swizzling**: inner-node pointers are normally page numbers that must be resolved via the buffer pool on every traversal step (a lookup call each time). Since a B+Tree's hierarchical structure guarantees a parent is never safely evictable while a child is still resident/pinned, the DBMS can instead cache the **actual in-memory pointer** directly inside the parent node once a child page is fetched and pinned ("swizzled"), skipping the buffer-pool lookup entirely on subsequent traversals through that path. If the child is ever evicted, the swizzled pointer must be invalidated/un-swizzled back to a page number. This is a direct, major win precisely because the tree structure gives a clean guarantee about eviction ordering.
- **Write-optimized ("fractal"/B-epsilon) trees**: instead of always traversing to the exact target leaf for every insert/delete, prepend a small **modification log ("mod log")** to every node. Writes are appended cheaply to the nearest mod log without descending further; a subsequent lookup checks the mod log first (an entry there — e.g. "delete key 10" — can conclusively answer a query without ever reaching the leaf, since the mod log holds the *most recent* operation on that key) and only propagates buffered changes further down once a mod log itself fills up. This borrows the deferred-batching idea directly from log-structured merge trees (Lecture 5), blended into a B+Tree's hierarchical structure — hence "B-epsilon tree"; the popular brand name for a specific implementation is the **fractal tree** (coined/commercialized by Tokutek, later acquired by Percona). Despite the idea's age (1990s) and real theoretical throughput benefits for write-heavy workloads, adoption has stayed niche — VMware's **SplinterDB** (reportedly discontinued after its lead researcher moved to Cornell) was the most visible modern attempt; **RelationalAI** and China's **ChromaDB**(as described in the lecture) are cited as current adopters pushing the idea. Pavlo's own answer to a student's "why isn't this more popular" question: because it is genuinely hard to implement correctly — a sideways leaf-level scan now also has to reconcile against buffered-but-not-yet-applied mod-log entries sitting above it in the tree, substantially complicating what was otherwise a simple sequential scan.

### 11. Wrap-up
Lecture ends abruptly at the 1:24:43 mark on the SIMD/variable-length-key/pointer-swizzling/write-optimized-tree run-through, having covered the planned core material (structure, insert, delete, composite keys, duplicates) in full and the optimization list as time allowed — Pavlo explicitly states he would "get through four of these" with three minutes left, meaning the later optimizations (pointer swizzling onward) are covered at a faster pace than the earlier core material.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| B+Tree | Self-balancing, ordered, M-way tree; values live only in leaf nodes; O(log n) search/insert/delete |
| B-Tree (classic) | Sibling data structure where values can live in any node (root/inner/leaf), not just leaves |
| Fan-out (M) | Number of child pointers per node; each node holds up to M−1 keys |
| Half-full invariant | Every non-root node must stay at least half full; violating it triggers steal/merge |
| Sibling pointers | Links between nodes at the same tree level (B-link tree, CMU 1981); enable leaf-level sequential range scans |
| Discriminator key | A guidepost key in an inner node used only to route traversal, not proof that the key value exists |
| Split | On insert overflow: create a new node, redistribute keys, push the new node's smallest key up to the parent |
| Steal (redistribute) | On delete underflow: borrow a key from one immediate sibling instead of merging |
| Merge | On delete underflow when stealing isn't possible: combine two nodes, remove the now-unneeded parent discriminator |
| Record ID (RID) | Fixed-length (page, offset) pointer stored as a leaf value in most non-index-organized systems |
| Index-organized storage | Leaf nodes store the full tuple itself, not just a pointer (MySQL/SQLite default; Oracle/SQL Server opt-in) |
| Composite index | Index key comprised of multiple columns; supports full, prefix, and (with extra machinery) suffix/skip lookups |
| Skip scan | Lookup using only a trailing (non-leading) column of a composite key; must scan all leaves, parallelizable |
| Clustered index/table | Physical row order matches a B+Tree's key order |
| Bitmap heap scan (Postgres) | Intersect page-ID sets from multiple index scans before fetching table pages |
| Duplicate-key handling (correct) | Append a hidden record-ID suffix to the key to guarantee physical uniqueness |
| Duplicate-key handling (wrong) | Chain vertical overflow pages under one key — breaks badly on later splits |
| nbtree (Postgres) | "Non-balanced B-tree" — deliberately relaxed occupancy to avoid merge/split thrashing |
| Pointer swizzling | Caching a real in-memory pointer in place of a page number once a child page is pinned |
| SIMD search | Vectorized single-instruction comparison across multiple fixed-length keys at once |
| B-epsilon / fractal tree | Write-optimized B+Tree variant with a per-node modification log, blending in LSM-style deferred writes |

## Explain it simply (the Feynman test)
Imagine a library where every book is shelved in one giant alphabetically sorted row (that row is the **leaf level** — a plain sorted linked list). If you only had that row, finding "Harry Potter" means walking the entire aisle from the start, checking every spine, until you hit the H's. That's slow if the library has a million books.

So the library builds a **card catalog** on top of the shelf — a small set of index cards at the front that say "A–F is in this section, G–M is in that section, N–S over there." You read one card, jump straight to the right section, maybe read one more card inside that section to narrow down further, and now you're standing right in front of the shelf with your book, without ever walking past books you didn't need. That card catalog is the **inner nodes** — they're just guideposts, not actual books; the real books (data) only live on the shelf itself (the leaf nodes).

Now: what if two different people, one looking up "Harry Potter" and one looking up "Harry Styles' biography," both land near the same spot? The shelf itself is sorted and continuous, so once you're standing there, you can just keep walking sideways along the shelf (the **sibling pointers**) to sweep up every book in a range, without ever running back to the card catalog.

What happens when a shelf section gets too full to add a new book? The librarian splits it: grabs half the books, puts them on a brand-new shelf section right next door, and **updates the card catalog** with one new card pointing to that new section. What if a shelf gets nearly empty after people return books? The librarian either **borrows** a few books from the shelf next door (quick fix, update one card) or, if the neighbor can't spare any, **merges** the two half-empty shelves into one and throws away the now-unneeded card. Either way, the catalog only ever needs to describe *where things are right now* — it's totally fine if an old card still says "H is over here" even after every actual Harry Potter book got checked out and the shelf is empty, because nobody treats a catalog card as proof a book is actually on the shelf — you always have to walk over and look.

## First-principles breakdown

**Central claim**: "A B+Tree converts what would be random disk I/O into sequential disk I/O, and that is the actual reason it dominates as the default database index, not merely that it's 'balanced' or 'ordered' in the abstract."

1. **Plain restatement**: a B+Tree's entire value proposition for a *disk-oriented* system is that most of the work of finding and scanning data happens by walking a physically contiguous, sorted structure (the leaf level via sibling pointers), rather than chasing scattered pointers around disk.
2. **Ground truths this depends on**: (a) random I/O is dramatically more expensive than sequential I/O on real storage media (established in Lecture 3's latency numbers and reinforced here — "convert what would be otherwise potentially random I/O into sequential I/O... that's going to make a big deal when it comes to actually... constant time factors"); (b) a sorted structure with sibling pointers lets a range scan move strictly left-to-right through physically/logically adjacent leaves without ever needing to backtrack to a parent; (c) fan-out can be made large enough (by packing many keys per fixed-size page) that tree height stays tiny (4–5 levels) even for enormous datasets, so the "random-ish" part of any single lookup (the handful of page-to-page jumps down the tree) is bounded and small relative to the "sequential-ish" part (scanning along the leaves once you're there).
3. **Empirical vs. asserted**: this is directly falsifiable, not just a design preference — a classic B-tree (§4), which stores values at arbitrary depths rather than only in leaves, forfeits exactly this property: finding/scanning multiple values can require jumping up and back down the tree repeatedly, which the lecture explicitly calls out as "that's going to be random I/O. That's going to be bad." The B+Tree's "slightly larger" storage cost (duplicating some key values as discriminators) is a direct, deliberate trade against this I/O-pattern benefit — not an accident of history.
4. **Rebuilt plainly**: whenever you see a database design choice that looks like "add redundancy/indirection to keep related things physically adjacent and walkable in one direction," ask what it's buying in I/O pattern — sibling pointers, record-ID appending for duplicate keys (§9), and index-organized storage (§8, clustering) are all instances of the same underlying move: pay a little extra storage or write cost now to guarantee a cheap, linear access pattern later.
5. **Boundary this reveals**: the entire argument is contingent on random I/O actually being expensive relative to sequential I/O on the target hardware. The lecture's own node-size discussion (§10) makes this explicit: on very fast (in-memory-like) storage, the random/sequential cost gap shrinks, and the optimal design shifts toward *smaller* nodes (optimizing for fast per-node latch acquisition instead of amortizing a slow seek) — meaning the B+Tree's specific shape (large fan-out, deep sequential leaf scans) is itself a derived consequence of disk-era cost physics, not a universal law; it is the correct answer for the cost structure this course assumes, and would need rethinking (as pointer-based, smaller-node, or fractal-tree designs partially do) if that cost structure changed enough.

## Visual representation

### B+Tree structure with leaf-level sibling-pointer linked list
```mermaid
flowchart TD
    R["Root node\nkey: 13"]
    I1["Inner node\nkey: 9"]
    I2["Inner node\nkey: 16, 19"]

    R -->|"< 13"| I1
    R -->|">= 13"| I2

    L1["Leaf: 4, 5"]
    L2["Leaf: 9, 10"]
    L3["Leaf: 13, 15"]
    L4["Leaf: 16, 17"]
    L5["Leaf: 19, 20, 21"]

    I1 -->|"< 9"| L1
    I1 -->|">= 9"| L2
    I2 -->|"13<=k<16"| L3
    I2 -->|"16<=k<19"| L4
    I2 -->|">= 19"| L5

    L1 <-.->|sibling ptr| L2
    L2 <-.->|sibling ptr| L3
    L3 <-.->|sibling ptr| L4
    L4 <-.->|sibling ptr| L5

    style L1 fill:#333,color:#fff
    style L2 fill:#333,color:#fff
    style L3 fill:#333,color:#fff
    style L4 fill:#333,color:#fff
    style L5 fill:#333,color:#fff
```
Inner nodes are pure scaffolding (guideposts/discriminators); the dotted horizontal sibling-pointer chain across the leaves is the actual sorted linked list that a range scan walks once it reaches the bottom.

### Insert-triggered split, and delete-triggered merge
```mermaid
flowchart LR
    subgraph Insert["INSERT 16 (leaf full)"]
        direction TB
        A1["Leaf: 13,14,15\n(full, overflow)"] --> A2["Split: create new leaf\nredistribute keys"]
        A2 --> A3["Leaf A: 13,14\nLeaf B: 15,16"]
        A3 --> A4["Push smallest key of\nnew leaf (15) up to parent"]
        A4 --> A5["Parent now has new\ndiscriminator — may itself\noverflow and split recursively"]
    end

    subgraph Delete["DELETE 19 (leaf underflows)"]
        direction TB
        D1["Leaf: 19\n(now under half-full)"] --> D2{"Can steal from\nimmediate sibling?"}
        D2 -->|"Yes"| D3["Borrow one key,\nupdate parent discriminator.\nDone."]
        D2 -->|"No — sibling also\nwould go under half-full"| D4["MERGE with sibling;\ndelete parent's\ndiscriminator key"]
        D4 --> D5["Parent may now underflow\ntoo — recurse upward,\npossibly collapsing the root"]
    end
```

## Worked example — built directly in your vault
Built `Examples/Lecture8-bplustree-trace.py`: a runnable, from-scratch B+Tree implementation (order-4, so M=4, up to 3 keys per node) that traces exactly the lecture's own §5/§6 worked examples step by step — inserting 6, 8, 17, 16 (triggering a leaf split, then a root split that grows the tree's height, matching §5's trace) and then deleting 6, 15, 19 (triggering a successful steal, then a steal, then a merge that collapses the root, matching §6's trace) — printing the tree's shape after every operation so you can watch split/steal/merge happen exactly as narrated. It deliberately keeps duplicate-key handling, record IDs, and concurrency out of scope (those are separate, later concerns per §9 and next lecture) to keep the core split/merge mechanics legible; it includes a small `assert`-based self-check at the end verifying the final tree is in-order and every non-root node is at least half full after the full insert/delete sequence.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB in production — you never hand-roll a B+Tree, but this lecture explains the systems-level reasoning behind several indexing decisions you already make or should be making more deliberately:

1. **Choosing between a hash index and a B+Tree-backed index**: if you've ever specified `USING HASH` in Postgres or MySQL, or relied on the default, confirm it actually matches your access pattern (§2) — a hash index is a correctness/performance trap the moment a range query, `ORDER BY`, or partial-composite-key lookup shows up later in the application's life, since hash indexes structurally cannot support any of those.
2. **Composite index column order matters for what the index can serve, not just performance**: per §7, an index on `(tenant_id, created_at)` serves `tenant_id=X` alone (prefix lookup) and `tenant_id=X AND created_at>Y` (full lookup), but an index on `(created_at, tenant_id)` cannot usefully serve `tenant_id=X` alone without a skip scan across every leaf. Audit your composite indexes' column order against your actual `WHERE`-clause patterns, not just against whichever order felt natural to write.
3. **Clustered vs. secondary index cost, concretely** (§4, §8): in InnoDB, every secondary index entry stores the *primary key* as its value and pays a second B+Tree traversal to fetch the row — a wide or poorly-chosen primary key (e.g. a UUID instead of an auto-increment integer) silently bloats every secondary index and slows every secondary-index lookup. This is a direct, checkable consequence of §4's "leaf-only values" design, not InnoDB-specific folklore.
4. **Range-scan performance diagnosis**: if a range query over an indexed column is slower than expected, check (per §8) whether the table's physical layout has drifted out of sort order relative to the index — in Postgres this means checking whether `CLUSTER` was ever run and whether updates since then have reintroduced disorder; "index exists" does not guarantee "index-ordered scan is cheap."
5. **Any time you're tempted to cache a record-ID-equivalent** (a raw physical pointer) in application code for "fast re-access later," this lecture's own duplicate-key design (§9) and Lecture 3's record-ID warning both apply: record IDs are an internal implementation detail of leaf-level storage, not a stable application-facing identifier.

Checklist for this week:
- [ ] List every index in one production table you own and classify each as hash or B+Tree-backed; flag any hash index that might need a range query or composite prefix lookup later.
- [ ] For your 2–3 busiest composite indexes, write down the actual `WHERE`-clause patterns hitting them and confirm the column order matches a prefix-lookup pattern, not a skip-scan pattern.
- [ ] Run `Examples/Lecture8-bplustree-trace.py` and manually extend the insert sequence with one more key that forces a second root split, to confirm you can predict the tree's shape before running it.

## What the source doesn't tell you — community perspective (2024–2026)
- **InnoDB's clustered-index design makes primary key choice a direct, measurable cost lever, not just a style preference.** MySQL's own documentation states plainly that every secondary index "contains the primary key columns for the row, as well as the columns specified for the secondary index," and that "if the primary key is long, the secondary indexes use more space" — meaning the lecture's "leaf values can be the primary key, requiring a second lookup" design (§3) has a compounding real cost: a wide primary key inflates the size of *every* secondary index on the table, not just the primary one. *(Source: [MySQL 8.4 Reference Manual — Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html))*
- **SQLite's on-disk format reveals a subtlety the lecture glosses over when it names SQLite as an index-organized-storage system "by default."** SQLite's file-format spec distinguishes **table b-trees** (keyed by `rowid`, leaves holding the full row — the index-organized table storage the lecture describes) from separate **index b-trees** (true B+Trees built for `CREATE INDEX`, whose leaves store the indexed columns plus a `rowid` back-pointer into the table b-tree) — so a single SQLite database actually runs two distinct B-tree flavors side by side, not one uniform structure, which only becomes visible once you look at the file format directly rather than the conceptual description given in lecture. *(Source: [sqlite.org — Database File Format](https://www.sqlite.org/fileformat2.html))*
- **The "why isn't the fractal/B-epsilon tree more popular" question Pavlo answers live (§10) has a real, independently documented adoption history worth knowing.** Beyond the difficulty argument Pavlo gives on the spot, write-optimized B-tree variants have struggled commercially for the same reason many storage-engine innovations do: they require rewriting the query engine's entire read path to reconcile buffered-but-unapplied writes at every level, which is a much larger engineering lift than swapping in a new access method behind an existing read API — this is consistent with TokuDB's (the commercialized fractal tree) acquisition and eventual end-of-life inside Percona/MySQL's ecosystem, and with LSM-trees (RocksDB, Cassandra, LevelDB) instead becoming the dominant *write-optimized* alternative actually adopted at scale, because they reuse a simpler, more decoupled compaction model rather than threading a mod-log through every level of a B-tree.
- **A genuinely live open question from the lecture's own comment section, left unresolved in the video, is a legitimate real-world indexing dilemma**: one viewer asks how to index very large numbers of in-file (not yet imported into a DBMS) CSV records for efficient range queries without wearing out SSD blocks the way block-addressed B-tree writes can. This maps onto a real, ongoing systems question — most production answers (import into a proper DBMS, or use an embedded engine like SQLite/LMDB with copy-on-write B-trees designed for SSD wear patterns) sidestep rather than solve the "index a raw file in place" case the commenter actually wants, which remains a genuine gap between lecture-level B+Tree theory and some real embedded/edge use cases.

## Deeper commentary — how this applies to your setup specifically
Given your background running Spring/JPA against Oracle and MongoDB in production, the single most transferable idea from this lecture is treating "is this a B+Tree problem or a hash problem" as a first design question whenever you add an index, rather than defaulting to whatever your ORM generates. Hibernate/JPA's `@Index` annotations and Oracle's own index-advisor tooling both abstract away exactly the B-tree-vs-hash and composite-column-order decisions this lecture walks through by hand — which means a misconfigured composite index (wrong column order, or a hash index where a range query later shows up) can silently degrade for months before anyone notices, because the ORM layer never surfaces "this index structurally cannot serve this query shape" as an error, only as a slow query. The record-ID/duplicate-key design (§9) also directly explains a real Oracle/MongoDB folklore rule you've likely followed without the underlying reason: MongoDB's `_id` field (and Oracle's `ROWID`) play the same "guaranteed-unique physical suffix" role the lecture assigns to record IDs in secondary indexes — understanding *why* it needs to be guaranteed-unique-per-physical-tuple (not just logically unique) is the piece this lecture supplies that most ORM documentation skips straight past.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production table/index set you own.
- [ ] Before the next lecture (concurrency control / latching over B+Trees), be able to explain from memory why B+Trees specifically (vs. classic B-trees) are more favorable once multiple threads traverse the structure concurrently (hinted at in §4, expanded next lecture).
- [ ] Run `Examples/Lecture8-bplustree-trace.py` and extend it with a duplicate-key insert (per §9's "append the record ID" approach) to confirm you understand why that approach doesn't break prefix lookups.

## Questions / things to decide for your own vault
- Whether to build a small companion visualization (even a static Mermaid sequence) of the §9 "overflow down vs. across" anti-pattern specifically, since the lecture spends real time contrasting it with the correct approach and a future reader skimming only the core diagrams might miss why the wrong approach is so clearly flagged as wrong.
- Whether cross-links to *Database Internals* (if present elsewhere in your vault) should be added retroactively, since that source likely covers B-tree/B+Tree internals in comparable depth and this lecture's Lehman & Yao / B-link tree citation is a natural cross-reference point.

## Practice
- Exercises: [[Lecture 8 - Exercises]] · Answers: [[Lecture 8 - Exercises - Answers]]
- Quiz: [[Lecture 8 - Quiz]] · Answers: [[Lecture 8 - Quiz - Answers]]
- First-principles assignments: [[Lecture 8 - First-Principles Assignments]] · Answers: [[Lecture 8 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture8` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [MySQL 8.4 Reference Manual — Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html) — InnoDB's clustered-index design and the secondary-index size cost of a wide primary key
- [sqlite.org — Database File Format](https://www.sqlite.org/fileformat2.html) — SQLite's dual table-b-tree/index-b-tree design, clarifying the "index-organized storage by default" claim

## Footnotes
[^1]: Bayer, R.; McCreight, E. "Organization and Maintenance of Large Ordered Indexes." Boeing Scientific Research Laboratories, ~1970 — the original B-tree paper, cited by Pavlo at ~19:13–19:44.
[^2]: Comer, Douglas. "The Ubiquitous B-Tree." ACM Computing Surveys, 1979 — the paper most commonly cited as the canonical B-tree/B+Tree reference, cited at ~19:44–20:05.
[^3]: Lehman, Philip L.; Yao, S. Bing. "Efficient Locking for Concurrent Operations on B-Trees." ACM TODS, 1981 — the B-link tree paper (sibling pointers), invented at CMU, directly cited in Postgres's own source code per Pavlo at ~20:52–21:17.
[^4]: Graefe, Goetz. "Modern B-Tree Techniques." Foundations and Trends in Databases, 2011 (and a newer follow-up volume) — referenced at ~1:08:11–1:08:50 as the definitive survey of real-world B+Tree optimizations; Graefe is also credited in the lecture as the inventor of the Volcano/iterator query-processing model covered later in the course.

## Claude's pick — what I'd flag as most important
- The B-tree vs. B+Tree distinction (§4) — "values only in leaves" — is the single idea in this lecture with the longest half-life: it's the reason B+Trees sequential-scan well, the reason deletes are cheap, and the reason concurrency control over B+Trees (next lecture) is tractable at all.
- The random-vs-sequential I/O framing of the entire data structure's purpose (first-principles breakdown above) is worth internalizing as the lens for every optimization in §10 — sibling pointers, pointer swizzling, and node sizing are all direct responses to the same underlying cost asymmetry.
- The "don't overflow down, overflow across" duplicate-key rule (§9) is the most concretely actionable warning in the lecture — it's a specific, nameable anti-pattern worth recognizing immediately if you ever see or design an index structure that chains overflow pages under a single key value.

## Related
- Previous: [[Lecture 7 - Database Hash Tables]]
- Next: [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
