---
title: "Lecture 9 — Vector Indexes + Inverted Indexes + Skip Lists + Bloom Filters"
book: "[[CMU Intro to Database Systems - MOC|CMU Intro to Database Systems]]"
chapter: 9
tags: [book-notes, databases, indexes, filters, vector-search, course-notes, cmu-db]
status: done
---

# Lecture 9 — Vector Indexes + Inverted Indexes + Skip Lists + Bloom Filters

> [!cite] Source reference
> *CMU Intro to Database Systems (15-445/645, Fall 2025)*, Lecture 9: "Vector Indexes + Inverted Indexes + Skip Lists + Bloom Filters." Instructor: Andy Pavlo ([cs.cmu.edu/~pavlo](https://www.cs.cmu.edu/~pavlo/)), Carnegie Mellon University. Video: [YouTube](https://www.youtube.com/watch?v=PjST2n7abAY&list=PLSE8ODhjZXjYMAgsGH-GtY5rJYZ6zjsd5&index=9), published 25 Sept 2025. Course site: https://15445.courses.cs.cmu.edu/fall2025/. Full runtime 1:23:29. Fetched via full transcript extraction on 2026-12-28. This note is built from the lecture's complete transcript, not a secondhand summary.

> [!summary] One-line takeaway
> This lecture is a "buffet" of four auxiliary data structures (bloom filters, skip lists, tries/radix trees, inverted indexes) plus vector indexes, and the throughline across all of them is the same trade: give up either exactness (filters' false positives, vector search's approximate nearest neighbor) or deterministic structure (skip lists' coin flips, HNSW's layered graph) in exchange for speed and/or space that a strict B+Tree can't offer for that particular access pattern.

## Why this matters
Lectures 3–8 built the single, canonical "table index" data structure — the B+Tree (and, before it, hash tables) — as the default way to answer point and range queries. This lecture is explicitly a detour: it shows that a real system's toolbox is much bigger than "one tree to rule them all." Bloom filters sit in front of other structures to cheaply answer "does this exist at all" before paying for an expensive probe (this pays off directly in Lecture 11's hash joins, where some systems build a bloom filter in front of the hash table — a "bloom join"). Skip lists and tries/radix trees are genuine B+Tree alternatives for in-memory and large-key workloads respectively, and both already appeared under the hood of systems covered earlier (SingleStore's row store, RocksDB/WiredTiger's memtables, DuckDB's string handling). Inverted indexes and vector indexes solve a problem B+Trees fundamentally cannot: searching *inside* a value (full-text keyword search) or by *meaning* (semantic/embedding similarity) rather than by exact or ranged key match — the foundation for modern full-text search engines and the AI-era "RAG" (retrieval-augmented generation) pattern. Next lecture (10) returns to the mainline by making all of these structures thread-safe under concurrent access.

## Direct quotes from the source
> [!quote] On what makes bloom filters probabilistic
> "The term probabilistic means that like there'll be some bit of randomness to it where it could tell you something exists even though it doesn't. But it's guaranteed to never tell you something exists... when it actually does [not]." (4:42–4:58)

> [!quote] On why you can never delete from a plain bloom filter
> "If I delete one of these bits for one key, then I don't know what are the keys I have in here... now I'm going to get false negatives... don't delete keys [from a plain bloom filter]. The way you want to delete keys [is to] use a counting bloom filter." (10:50–11:31)

> [!quote] On the skip list / HNSW connection (asked by a student, confirmed by Pavlo)
> "What does it smell like? ... Skip list. Exactly right. Same idea. When I build these [HNSW layers], I have... my graph at the bottom. When I add the layers at the top, I'll flip a coin, decide whether I want to keep a node there or not... A lot of stuff's not new even though it's AI. They're borrowing ideas from skip list from the 1990s." (1:12:27–1:13:01)

> [!quote] On why B+Trees/tries can't do full-text search
> "What they're not good at are sort of keyword searches... think about how would you do that in your B+Tree, because the key has to be the entire... value for a given column... the B+Tree doesn't know how to pick apart the individual words." (48:57–49:56)

> [!quote] On the fundamental limit of inverted indexes vs. vector search
> "What you can't do [with a full-text/inverted index] is do searches based on the meaning of what the actual data actually represents... because it's just trying to match bits in the index — it [doesn't] have any deeper meaning about what's actually in your data." (1:02:12–1:02:55)

> [!quote] On Pavlo's opinion of graph databases
> "I'm of the opinion that graph databases are a bad idea, and the better way to store graph classes is in a relational database system... usually the graph databases, they'll get — if a relational data system natively supports graph [queries]... they'll crush any graph database. Don't use a graph database." (1:14:05–1:16:23)

## The chapter in full (so you never need to go back to the source)

### 0. Framing: index vs. filter (1:42–3:44)
Pavlo opens by drawing a hard distinction the rest of the lecture depends on. An **index** (hash table, B+Tree, the structures from Lectures 7–8) maps a key to an *exact location* — it tells you not just whether something exists but *where* to go get it. A **filter** only answers **set membership**: does this key exist, yes or no — it cannot tell you where. Filters covered today are specifically **probabilistic**: they may return a **false positive** (says "yes" when the key was never inserted) but are *guaranteed* to never return a **false negative** (if it says "no," the key definitely was not inserted). Filters are frequently embedded *inside* other data structures (e.g., in front of a hash table) to cheaply short-circuit an expensive lookup.

### 1. Bloom filters (3:44–13:54)
The single most important, most widely-used filter in this lecture — "pretty much use in almost every single database system."

- **Structure**: a fixed-size **bit vector/bitmap** (e.g., 8 bits in the lecture's toy example), all initialized to 0, plus **k independent hash functions** (same hash algorithm — e.g., MurmurHash, CityHash — just seeded differently per invocation, which is cheaper than implementing k genuinely different algorithms).
- **Insert(key)**: hash the key with all k hash functions, mod each result into the bit vector's range, set each of those k bit positions to 1.
- **Lookup(key)**: hash the key the same way, check all k resulting bit positions. If **any** bit is 0 → the key is **definitely not present** (no false negatives possible, because inserting a key always sets all its bits to 1 — if a bit it needs is 0, it was never inserted). If **all** bits are 1 → report "**exists**" — but this can be a **false positive** if those bits happen to have been set to 1 by *other* keys' hashes colliding at the same positions.
- **API is deliberately minimal**: only `insert(key)` and `lookup(key)`. **No delete.** Deleting a key means clearing bits — but those same bits may be shared with other still-live keys, so clearing them silently introduces false negatives, which breaks the filter's one hard guarantee.
- **Tuning the false-positive rate**: trades off bit-vector size (m) against number of hash functions (k) against number of inserted keys (n). Too few hash functions relative to vector size → more false positives. Too many hash functions relative to a small vector → nearly all bits end up set to 1, making the filter useless (near-100% false positive rate). In practice these structures are tiny — "kilobytes" — relative to the datasets they protect.
- **Where they're used**: in-memory caches, join processing (a bloom filter placed in front of a hash table — probe the filter first; a negative means you can skip probing the hash table entirely; a positive means you still probe to confirm — sometimes called a "**bloom join**" or "bloom hash join," covered further in Lecture 11), inside hash tables, inside B+Trees — "really compact," so they get embedded everywhere.
- **Performance framing**: a bloom filter lookup is "much faster than doing a probe [and scan] of a hash table" because it's comparing fixed-size hashes/bits rather than full keys.

### 2. Other filter types (9:37–13:54)
Four named alternatives/variants, each trading something against plain bloom filters:
- **Counting bloom filter**: replace each single bit with a small **counter** (multiple "levels" of bitmaps). Incrementing on insert and **decrementing on delete** restores delete support — if a count hits zero, that slot is genuinely empty again — while keeping the no-false-negatives guarantee. Cost: more space than a 1-bit-per-slot plain bloom filter.
- **Count-min sketch** (mentioned as already seen in Project 0): a *different* probabilistic structure that tracks **approximate cardinality** (how many times has this key been seen) rather than simple membership. Distinguished explicitly from counting bloom filters in the Q&A: a counting bloom filter only answers "does this key exist" (with delete support); count-min sketch answers "approximately how many times has this key occurred."
- **Cuckoo filter** (invented at CMU by Dave Andersen and students): like a cuckoo hash table, but instead of storing the full key, stores a small **fingerprint** of the key. Supports deletion (remove the fingerprint) while keeping the false-positive/no-false-negative guarantee. Notably, Redis has a native built-in type for cuckoo filters.
- **SuRF — Succinct Range Filter** (also from CMU, by a student of Dave Andersen, now faculty at Tsinghua): a compact form of a radix tree (see §4) that *additionally* supports **range membership queries** ("does any key exist within this range"), which none of the other filters above can do.
- Takeaway on all four "other" filters: real and useful, but **less common than plain bloom filters because they're slower** — bloom filters remain the default choice unless you specifically need delete support or range queries.

### 3. Skip lists (13:54–23:25)
Motivated as a simpler, probabilistic alternative to the B+Tree, specifically for **in-memory** indexes.

- **The problem**: a plain sorted linked list gives O(n) average-case search — you may have to walk the whole list.
- **B+Tree's fix**: build a tree of guidepost keys above the sorted leaf list, maintained deterministically via splits/merges as data is inserted.
- **Skip list's fix**: instead of deterministic guideposts, **flip a coin** for each key being inserted to decide, level by level, whether that key also gets a pointer at the next level up — a "**tower**." The bottom level always contains *all* keys (every key must exist there); each level above holds roughly half the keys of the level below it (probability a key reaches level i is ~1/2^i). This yields **O(log n) search on average** (not guaranteed, like a balanced B+Tree, but "it usually works out to be just fine").
- **Skip lists are from the 1990s**; B+Trees are from the 1970s — Pavlo notes "if you squint at them, they're basically the same" idea rotated 90 degrees: B+Tree guideposts come from explicit rebalancing logic; skip list "guideposts" come from a coin flip.
- **Lookup algorithm**: start at the top-level entry point. At each level, compare the target key to the next key the current pointer references. If the target is **greater**, follow the pointer across (same level). If the target is **less**, drop down one level and repeat. Reaching the bottom level, scan the local linked list to find (or fail to find) the key — standard linked-list behavior at that point.
- **Insert algorithm**: (1) create the new key's full "tower" of (key, pointer) records *without yet linking it into the structure* — the top levels store pointers down the tower; the bottom level stores the real value/pointer-to-value. (2) Link it in **bottom-up**: first rewire the bottom-level predecessor's pointer to point to the new key (this alone makes the key safely findable even if no upper-level guidepost ever points at it), then walk upward rewiring each level the coin flips decided this key should appear at.
- **Delete algorithm**: the opposite order — **top-down**. First flip the topmost level's pointer away from the key being deleted (visible readers stop finding it from the top), then work down level by level, finally unlinking the bottom-level entry. In a concurrent (multi-threaded, covered next lecture) setting, deletes are usually implemented as a **tombstone bit** per key ("is this deleted, yes/no") rather than a physical unlink, exactly like log-structured merge trees' compaction pattern — a background worker later does the real physical removal.
- **No rebalancing needed**: unlike a B+Tree, inserting/deleting a skip list key never requires splits or merges elsewhere in the structure — you only add/remove that one key's tower, leaving every other key's layout untouched.
- **Directionality caveat**: the lecture's toy example only showed single-direction (forward) pointers; a B+Tree's leaf level commonly has bidirectional pointers. Adding bidirectional pointers to a skip list is possible but complicates making concurrent operations thread-safe (next lecture's topic).
- **Where they're used**: almost exclusively **in-memory** structures — SingleStore uses skip lists as their primary in-memory row-store data structure; RocksDB's and (per Pavlo) WiredTiger's **memtable** (the in-memory buffer ahead of an LSM-tree's on-disk sorted runs, from Lecture 5) is a skip list. Rarely used for on-disk structures because there's "a lot more movement" (pointer rewiring) than a B+Tree would need when things have to be read back from pages.

### 4. Tries and radix trees (23:25–47:23)
Introduced as yet another alternative, motivated by a B+Tree limitation: even inner-node guidepost keys in a B+Tree can be **stale** (a deleted key kept around purely as a useful discriminator), so you must always walk all the way to a leaf to confirm existence — there's no shortcut to say "definitely not here" early, except in special cases like the Bε-tree's mod log (Lecture 8).

- **Core idea of a trie**: instead of storing a *whole key* at each tree node, store just **one digit/bit/character** of the key per level. The path taken while traversing the tree **is** the key — you reconstruct it from the path, not from node contents. This gives an immediate early-exit: if the digit you need isn't present at the current node, the key **cannot** exist anywhere below, and you stop immediately — no guaranteed-full-depth traversal the way a B+Tree requires.
- **History**: tries date to **1958–1959** (invented by a French researcher); the *term* "trie" was coined at CMU in the 1960s by a professor who died "last year" (per Pavlo, i.e. relative to Fall 2025).
- **Properties**: tries require **no rebalancing**, and critically, the resulting tree's *shape* depends only on the set of keys stored, **not** the order they were inserted or deleted in — unlike a B+Tree, whose shape depends on insertion history. Lookup/search is **O(k)**, where k is the length of the key being searched (not O(log n) in the number of keys) — looking up a 5-character key always costs exactly 5 steps of traversal, whether that key exists or not.
- **Terminology (M-way analog)**: a trie's **span** is the number of bits/digits represented per level (how wide each node's "alphabet" is); the **fan-out** at a node is how many children it actually has present, which determines the tree's physical height.
- **Naive (uncompressed) trie cost**: representing e.g. three integer keys (10, 25, 31) bit-by-bit (span = 1 bit) wastes enormous space on levels where every stored key shares the same bit value — long runs of single-child nodes carrying zero differentiating information.
- **Horizontal compression**: at any level, only store the digit/bit values that actually differentiate real keys present in the data set — skip representing values no key actually has at that position.
- **Vertical compression → radix tree**: where a run of nodes forms a straight, undifferentiated path down to one leaf, **truncate** it — stop storing the individual digits and jump straight to a pointer to the record. This compressed form is called a **radix tree** (also seen in the literature as a "Patricia tree" — from "**P**ractical **A**lgorithm **T**o **R**etrieve **I**nformation **C**oded **I**n **A**lphanumeric," a Knuth-era 1970s term). **"When systems say they're using tries, 99% of the time they're actually using a radix tree."**
- **The cost of vertical compression — a new source of false positives**: because a radix tree throws away some of the original key's bits to compress a path, matching down to a leaf only tells you the key **might** exist — you must then follow the leaf's pointer to the actual record/tuple to confirm the full key truly matches (exactly analogous to checking a key after a hash-table probe lands you in an occupied slot — landing somewhere isn't the same as confirming a match). This makes compressed radix trees themselves a kind of probabilistic filter if used that way, though "most systems will use this as an actual index, not a filter."
- **Modification (insert/delete)**: each trie/radix-tree node can hold multiple keys (handled with the same slotted-page-style variable-length-entry machinery from Lecture 3). Deleting down to a single remaining entry in a node can trigger an **adaptive** re-compression (collapsing a now-single-child straight path back upward) — this is what **Adaptive Radix Trees (ART)** do; Pavlo explicitly "glosses over the details" of exactly when/how this re-balancing happens.
- **Real implementations**: **ART** (Adaptive Radix Tree), invented by the HyPer team in Germany; DuckDB adopted the same idea after reading HyPer's papers; the HyPer team's commercial system was sold to Tableau (later Salesforce), and the same authors later built **Umbra**, which also uses a trie-style index — Umbra was itself forked into the commercial product **CedarDB**. Redis and SQLite also use trie/radix structures internally. **Judy arrays** (from HP) were the first adaptive radix tree with movable/resizable nodes, but a long-standing patent discouraged open-source adoption for years (the patent expired roughly two years before this lecture, i.e. ~2023, but by then ART had already become the de facto standard).
- **Trie vs. B+Tree trade-off (from the Q&A)**: B+Trees win for **range scans**. Tries/radix trees win for **large keys** (more compact representation) and for **point lookups on keys that don't exist** (a trie fails fast at the first missing digit; a B+Tree must still traverse to a leaf). Most systems implement **one or the other** for table indexes, not both — in contrast to sometimes offering both a hash index and a B+Tree index side by side.

### 5. Inverted indexes / full-text search (47:23–1:02:12)
Motivated directly by a hard limitation: a B+Tree or radix tree's key must be the **entire column value** — neither structure can "pick apart" individual words inside a text column, so a query like "find all records where `content` contains the word Pavlo" degrades to a full sequential scan, and even that scan can be semantically wrong (a trailing wildcard match could incorrectly also match "Pavlov").

- **Core idea**: tokenize the target column's text into individual **terms** (words), and build an index keyed on *terms*, not on whole-column values. For each term, maintain a **posting list** — the record IDs of every row whose column contains that term — plus metadata like term frequency.
- **History**: the underlying idea predates computers — medieval monks in the 1200s built hand-made "**concordances**" of the Bible (a glossary of every word and which pages it appeared on) — the exact same concept as a modern inverted index.
- **Specialized engines vs. embedded features**: dedicated inverted-index engines focus *only* on this job and are not meant to be a database's primary storage: **Lucene** (Java, the most famous), **Zoekt**/other C++ engines, and the newer **Tantivy** (Rust, "basically Lucene... written in Rust"). Larger systems (Elasticsearch — a public company, though its license change pushed Amazon to fork **OpenSearch**; Splunk, bought by Cisco then quickly re-sold/absorbed; Datadog) build user-facing search products on top of these engines, exposing SQL-like or custom APIs. Mainstream relational systems (Postgres and others) have *built-in* full-text search but it is "not going to be as sophisticated" as the specialized engines.
- **Lucene's actual data structure — the Finite State Transducer (FST)**: a trie-like structure over the sorted dictionary of terms, but instead of pointing directly to a record, each **edge carries a weight**; summing the weights along the traversal path for a target term gives you that term's **offset** into a separately-stored sorted dictionary (e.g., looking up "PAV" sums edge weights 2 + 1 + 0 = offset 3). This is compact because shared-prefix terms share path/edges.
- **FSTs are immutable by construction**: inserting a new key (e.g. "jelly," alphabetically between existing entries) would shift every subsequent term's offset and require recomputing all downstream edge weights — so Lucene instead does **batch inserts**: build a dictionary, freeze it as an immutable FST, and let new keys accumulate into a *new* FST; a background job periodically **merges** multiple frozen FSTs into larger ones, removing duplicate term storage across generations. The same bit-packing/delta-encoding compression techniques covered earlier in the course (for e.g. column-store dictionaries) apply here too.
- **PostgreSQL's GIN (Generalized Inverted Index)**: reuses Postgres's existing B+Tree as the term dictionary; each leaf's posting list is either a flat **array** of record IDs (when small) or, once past a size threshold, itself converted into **another B+Tree** — yielding a "forest of trees" (a dictionary B+Tree whose leaves point into per-term posting-list B+Trees). To avoid the cost of maintaining this structure on every single insert/update/delete, GIN buffers changes into a **mod log** (the same deferred-maintenance pattern seen repeatedly this semester, e.g. Bε-trees, LSM trees) that a background job later compacts/merges into the main structure.
- **Ranking**: beyond plain "does this term exist," real search needs to rank matches by importance. **TF (term frequency)** — how often the term appears in a given record relative to its frequency across all records — is the baseline (what Postgres supports natively). **BM25** is an enhanced scoring function (used by Lucene and specialized engines, not natively by Postgres without extensions) that explicitly **decays** the weight of a term the more times it's repeated within one document, preventing a document stuffed with one keyword from always ranking highest.
- **Tokenizer tricks beyond plain whitespace-splitting**: **n-gram tokenization** (e.g., splitting "Wuang" into all contiguous 3-character substrings — trigrams) enables fuzzy/typo-tolerant matching (searching "Muan" can still match "Wuang" via shared trigrams) at the cost of only supporting exact-substring matching if n-grams aren't used. Other tokenizer tricks: stripping hyphens, normalizing abbreviations (e.g. "US" ≈ "U.S." ≈ "USA" without periods) — all designed to widen recall beyond brittle exact-term matching, which is the structural limit of inverted indexes: they can only match *tokens*, never *meaning*.

### 6. Vector indexes (1:02:12–1:17:35)
The lecture's explicit bridge to modern AI-era search: "the similarity search that people are doing or the RAG stuff people are doing in modern AI systems... you can just build this directly in your data system... it's just another index."

- **Setup**: run a text (or other) column through a **transformer/embedding model** (OpenAI's, a HuggingFace model, the original word2vec, etc.) to produce a **fixed-length array of floating-point numbers** — an **embedding**. Every embedding for a given model is the same fixed length. The floats themselves are not human-interpretable; only the transformer's training imbues them with semantic structure, such that "similar meaning" ends up as "nearby points in that high-dimensional space."
- **Query path**: run the search text through the *same* transformer to get a query embedding, then perform an **approximate nearest neighbor (ANN)** search in the vector index against stored embeddings — returning a ranked list of record IDs whose embeddings are geometrically close to the query embedding (interpreted as "semantically similar"). Additional non-vector metadata/qualifiers (e.g. `year > 2005`) can be stored and filtered alongside the embedding inside the same index, avoiding a separate sequential scan — though the lecture flags an open, unresolved question: whether to apply that scalar filter *before* or *after* the ANN search has no universally correct answer.
- **Why "approximate"**: unlike an index/filter lookup, there is **no ground-truth correct answer** for "what's semantically similar" — the transformer's embedding is itself an opaque, learned approximation of meaning, so vector search inherently accepts "good enough" results rather than guaranteed-exact ones.
- **Ecosystem**: dedicated vector databases (**Pinecone**, **Weaviate** are named as the leading ones) versus every actively-maintained general-purpose relational system now shipping its own vector index/extension (Postgres's **pgvector**, Oracle, MySQL, SQL Server).
- **Two main underlying data-structure families**:
  1. **Inverted-index-style (IVF — Inverted File Index)**: run a **K-means clustering** pass over existing embeddings ahead of time (K chosen heuristically — "black magic," per Pavlo), compute each cluster's **centroid**, and build an inverted-index mapping from centroid → the record IDs of points in that cluster. A new query embedding is assigned to its nearest centroid the same way, and the posting list for that centroid gives the candidate record set. **Maintenance problem**: as new embeddings are inserted, clusters can drift out of balance, degrading accuracy over time — handled the same way Lucene handles FST immutability: build new partitioned clusters for new data, periodically merge/recompute.
  2. **Graph-based (HNSW — Hierarchical Navigable Small World)**: build a graph connecting each embedding to its approximate nearest neighbors (an edge = "these two are close in the high-dimensional space"). A single-layer version requires an **entry point** and then greedily walks edges toward whichever neighbor is closest to the query vector until no closer neighbor exists — correct in spirit but expensive to traverse at scale (e.g. trillions of records). **HNSW's optimization**: stack **multiple graph layers**; the top layer has the fewest nodes (coin-flip-selected, exactly like a skip list's tower construction — explicitly confirmed in the Q&A as "the same idea" borrowed from 1990s skip lists), so initial traversal at the top covers large distances in the embedding space cheaply; once the top layer's search is exhausted, drop down a layer and repeat with a denser graph, narrowing in on the true nearest neighbors by the time you reach the bottom (densest) layer.
- **Graph storage, an aside on Pavlo's opinion**: asked how a graph would be stored in a relational system, Pavlo states real vector-index implementations use specialized in-memory/on-disk graph structures, **not** a generic nodes-table + edges-table representation — and takes the opportunity to assert that "graph databases are a bad idea," that relational systems with the right query-processing techniques (and, since the **SQL:2023 standard**, native **property graph queries** — SQL syntax resembling Cypher-style graph traversal, so far implemented mainline only by Oracle, with a DuckDB extension that hasn't reached mainline) "crush any graph database," and names Neo4j specifically as, in his view, "a poorly written system."
- **pgvector in practice**: written originally by a single developer; started with IVFFlat, added HNSW roughly a year before this lecture; described as "pretty good... for 90% of the use cases," analogous to how Postgres's built-in full-text search is good enough for most people even though specialized engines (Elasticsearch, Vespa) and specialized vector databases (Pinecone, Weaviate) offer more sophisticated algorithms for the remaining use cases that need them.

### 7. Advanced index features, orthogonal to which structure you pick (1:18:25–1:21:51)
Two SQL-level index enhancements that apply "regardless of whether you're using skip list, trie, whatever":
- **Partial indexes**: add a `WHERE`-style qualifier to `CREATE INDEX` so the index is only built over the subset of rows matching that predicate, rather than the whole table. Benefits: (a) the optimizer can skip re-checking that predicate at query time once it knows a matching index was used — "I only have to [verify that predicate] once, in the catalog"; (b) the index is physically smaller and faster to maintain. Common real-world pattern: a separate partial index **per time period** (e.g., one index per month) for time-partitioned event/order data.
- **Include columns / covering indexes**: add non-key columns into an index's leaf nodes purely for read efficiency, without them being part of the index's actual sort/search key. If a query's filter and projected columns are all covered by the index's key *plus* include-columns, the query becomes an **index-only scan** — it never has to follow a pointer back to the original tuple at all. Pavlo calls out this (along with partial indexes) as one of the concrete reasons Postgres can credibly claim to be "the best open source enterprise database" relative to MySQL.

### 8. Wrap-up and signposting (1:21:51–1:22:57)
Explicit closing summary: this lecture was "a buffet of cool data structures." Filters resurface in Lecture 11 (joins). **B+Trees remain the default table-index choice** overall, despite everything else covered today. Two topics are explicitly flagged as *not* covered, with pointers elsewhere: deeper inverted-index/full-text-search theory has "a whole course on this in LTI" (CMU's Language Technologies Institute), and **R-trees / KD-trees** — described as "low-dimensional vector indexes" for geospatial bounding-box queries (e.g., "find the bounding region of zip code 15217") — are covered in CMU's 15-826 course, not here. Next lecture (10) removes the single-threaded assumption used throughout today's lecture and makes these structures thread-safe.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Index vs. filter | Index gives exact location for a key; filter only answers set membership (yes/maybe/no) |
| Bloom filter | Bit vector + k hash functions; no false negatives, tunable false positives; insert/lookup only, no delete |
| Counting bloom filter | Bloom filter with per-slot counters instead of bits, enabling delete |
| Count-min sketch | Probabilistic structure for approximate frequency/cardinality, not membership |
| Cuckoo filter (CMU) | Stores key fingerprints in a cuckoo hash table; supports delete |
| SuRF / Succinct Range Filter (CMU) | Compressed radix-tree-based filter supporting range membership queries |
| Bloom join | Probe a bloom filter before a hash table during a join to skip unnecessary probes |
| Skip list | Multi-level linked list; coin-flip-determined "towers" give ~O(log n) average search; mainly in-memory (memtables) |
| Trie | Tree where each level stores one digit/bit of a key; path reconstructs the key; O(k) lookup, k = key length |
| Radix tree | Vertically (and horizontally) compressed trie; truncated paths risk false positives, needs pointer-chase to confirm |
| Adaptive Radix Tree (ART) | Radix tree with dynamically resizable node layouts; used by HyPer/DuckDB/Umbra/CedarDB |
| Inverted index | Maps individual terms (not whole column values) to posting lists of matching record IDs |
| Posting list | List of record IDs (plus frequency/metadata) associated with one term in an inverted index |
| Finite State Transducer (FST) | Lucene's immutable, weighted trie-like structure mapping terms to dictionary offsets |
| PostgreSQL GIN | Generalized Inverted Index: B+Tree dictionary of terms, leaves pointing to array or B+Tree posting lists |
| TF / BM25 | Term-frequency ranking (Postgres-native) vs. BM25's frequency-decay-aware ranking (Lucene-class engines) |
| N-gram tokenization | Splitting terms into overlapping substrings to support fuzzy/typo-tolerant matching |
| Embedding | Fixed-length float array produced by a transformer, representing a value's semantic meaning |
| Vector index | Specialized structure for approximate nearest neighbor (ANN) search over embeddings |
| IVF (Inverted File Index) | Vector index variant: K-means clusters embeddings; query maps to nearest centroid's posting list |
| HNSW (Hierarchical Navigable Small World) | Vector index variant: multi-layer proximity graph, coin-flip layer assignment, same idea as skip lists |
| Partial index | Index built only over rows matching a WHERE-style predicate |
| Covering index / index-only scan | Index leaf nodes carry extra "include" columns so a query never touches the base tuple |

## Explain it simply (the Feynman test)
**Bloom filter**: imagine a bouncer at a club who, instead of a guest list, has a punch card with a few holes already poked in specific spots for everyone who's RSVP'd. To check if you're on the list, the bouncer looks at a few spots tied to your name — if even one of those spots isn't punched, you're definitely not on the list. But because many different names can share the same punched spots, sometimes someone *not* actually invited will have all their spots already punched by coincidence, and the bouncer wrongly lets them in. The bouncer will never wrongly turn away someone who's actually on the list — only sometimes let in someone who isn't.

**Skip list**: imagine a bookshelf with regular books in order, but some books also happen to have a sticky note on top saying "skip ahead 4 books" — and whether a book gets a sticky note was decided by literally flipping a coin when it was shelved. To find a book, you start at the highest sticky-note "expressway," jump as far as you can without overshooting, then drop down to a slower lane, and so on until you're walking book-by-book at the very bottom. It's less tidy than a perfectly organized card catalog (a B+Tree), but on average it's nearly as fast and much easier to build.

**Trie / radix tree**: imagine a game of 20-questions-by-spelling: instead of guessing the whole word at once, you guess it one letter at a time, and the moment your guessed letter doesn't match any branch, you know instantly the word isn't in the dictionary — you don't have to keep guessing the rest. A radix tree is the same game, except whenever there's only one possible word down a branch, the dictionary skips straight to "it's probably this one" and just double-checks at the end.

**Inverted index**: imagine the index at the back of a textbook — instead of a table of contents organized by chapter (the whole-column approach), it lists every important *word* alphabetically with every page number it appears on. You can instantly find every page mentioning "mitochondria" without reading the whole book, which a table of contents could never do.

**Vector index / embeddings**: imagine every song, photo, or sentence gets converted into a point on an enormous, invisible map, where "similar meaning" literally means "nearby on the map" — a magic translator (the transformer) decides where each thing goes. Searching means dropping your query onto the same map and asking "what's closest to me?" — HNSW is like being given a series of progressively more detailed local maps (start with a map of just major highways/cities, then zoom into neighborhoods, then streets) so you don't have to scan the entire globe to find what's nearby.

## First-principles breakdown

**Central claim**: "Every structure in this lecture (bloom filters, skip lists, radix trees, HNSW) achieves a speed or space win specifically by *discarding exactness or determinism that a B+Tree insists on keeping*."

1. **Plain restatement**: a B+Tree guarantees two strong things — exact answers (no false positives/negatives) and a deterministically balanced shape (guaranteed O(log n), rebuilt via explicit splits/merges). Every structure in this lecture relaxes at least one of those two guarantees, and gets something valuable back in return.
2. **Ground truths this depends on**: (a) maintaining perfect determinism/balance (B+Tree splits and merges, exact key storage) costs real CPU and I/O on every write; (b) many real queries don't actually need a perfect answer — set-membership checks before a more expensive operation (bloom filters), approximate semantic similarity (vector search), or "good enough" balance for an in-memory structure (skip lists) are all situations where "mostly right, much cheaper" beats "always right, more expensive." (c) Randomness (coin flips in skip lists and HNSW layer assignment) is a legitimate, cheap substitute for the bookkeeping a deterministic rebalancing algorithm would otherwise require, *because* on average, across many keys, a random process converges to roughly the same structural balance a deterministic one would — this is a probabilistic argument, not a per-key guarantee.
3. **Empirical vs. asserted**: the "randomness ≈ determinism on average" claim is a textbook result for skip lists (this is literally why skip lists were invented and formally analyzed as O(log n) expected time) — not merely Pavlo's assertion. The "bloom filters save real I/O" claim is directly evidenced by production systems (Cassandra/Bigtable using them to skip disk reads of SSTables that don't contain a key — see community-perspective section below) rather than only a classroom argument. The claim that HNSW is "the same idea" as skip lists is explicitly confirmed by Pavlo in response to a student's own observation in the lecture itself — it is a real structural analogy, not a loose metaphor.
4. **Rebuilt plainly**: whenever a system is willing to accept "probably right" or "right most of the time, but definitely-no when it says no," it can trade that slack for a structure that's cheaper to build, update, or query than a strict exact/deterministic one. The pattern recurs at every layer of this lecture: bloom filters trade false positives for O(1)-ish membership tests; radix-tree compression trades occasional false positives for massively reduced storage; vector search trades "the" correct answer (which doesn't even exist for "semantic similarity") for a fast approximate one; skip lists and HNSW trade guaranteed balance for average-case balance achieved via randomness instead of bookkeeping.
5. **Boundary conditions this reveals**: this trade only pays off when the "cost of being occasionally wrong" is genuinely cheap to absorb downstream — a bloom-filter false positive costs one extra real lookup (cheap); a vector-search miss costs a possibly-irrelevant result shown to a user (usually tolerable, sometimes not — e.g. legal/medical retrieval where missing a true match is a real problem, not just an inconvenience); a radix tree's compression-induced false positive costs one pointer-chase. If the downstream cost of a wrong answer is *not* cheap (e.g., a security allow-list where a false positive means admitting an attacker), these probabilistic structures are the wrong tool regardless of their speed/space wins — the lecture doesn't say this explicitly, but it's the direct boundary condition the first-principles reasoning above surfaces.

## Visual representation

### Bloom filter: insert and lookup with two hash functions
```mermaid
flowchart LR
    subgraph Insert["Insert('Riza')"]
        A1["hash1('Riza') -> bit 6"] --> B1["set bit 6 = 1"]
        A2["hash2('Riza') -> bit 4"] --> B2["set bit 4 = 1"]
    end
    subgraph Lookup1["Lookup('Riza') -> true, correct"]
        C1["bit 6 = 1"] --> D1["all bits set -> 'exists'"]
        C2["bit 4 = 1"] --> D1
    end
    subgraph Lookup2["Lookup('ODB') -> true, FALSE POSITIVE"]
        E1["bit 2 = 1 (set by another key)"] --> F1["all bits happen to be set -> 'exists' (wrong!)"]
        E2["bit 7 = 1 (set by another key)"] --> F1
    end
```

### Inverted index: terms to posting lists
```mermaid
flowchart LR
    Doc1["Record 1: 'databases are fun'"] --> Tok["Tokenizer"]
    Doc2["Record 2: 'fun with databases'"] --> Tok
    Tok --> T1["term: databases"]
    Tok --> T2["term: fun"]
    Tok --> T3["term: are / with"]
    T1 --> P1["posting list: [1, 2]"]
    T2 --> P2["posting list: [1, 2]"]
    T3 --> P3["posting list: [1] / [2]"]
```

### Skip list levels (coin-flip towers) vs. HNSW layers
```mermaid
flowchart TD
    L3["Level 3 (fewest keys/nodes) -- entry point"] --> L2["Level 2"]
    L2 --> L1["Level 1"]
    L1 --> L0["Level 0 -- ALL keys/nodes, full linked list / full graph"]
    L3 -. "coin flip decided\nwhich keys/nodes\nreach each level" .-> L2
    L2 -. "same randomness,\nskip list <-> HNSW" .-> L1
```

## Worked example — built directly in your vault
Built `Examples/Lecture9-bloom-filter-sim.py`: a small, dependency-free, runnable Python simulation that (1) implements a bloom filter from scratch with configurable bit-vector size and hash-function count, (2) reproduces the lecture's own Riza / Jiza / Raycon / ODB insert-and-lookup trace step by step so you can watch the exact false positive the lecture describes (§1) occur, and (3) sweeps false-positive rate vs. number of hash functions for a fixed bit-vector size, so you can see the "too few vs. too many hash functions" trade-off (§1) numerically rather than just conceptually. A self-check asserts zero false negatives across a randomized insert/lookup trial, matching the filter's one hard guarantee.

## Real-world implementation guide
You work with Spring/JPA over Oracle and MongoDB, plus whatever RAG/AI-adjacent work touches vector search — this lecture maps onto several things you can act on directly:

1. **Bloom filters in your own stack**: if you're doing hash joins or existence-checks against a large remote/disk-backed data set (e.g., "has this user ID ever been seen"), a small in-process bloom filter in front of a real lookup (DB query, cache call, S3 HEAD request) is a cheap, well-understood win — exactly the "bloom join" pattern from §1. Libraries exist for most languages (Guava's `BloomFilter` for Java/Spring).
2. **Postgres GIN for full-text search**: if a JPA/Hibernate entity needs "contains this keyword" search today without standing up Elasticsearch, Postgres's built-in `tsvector`/GIN index (§5) is directly usable via a native query or a Hibernate `@Formula`/custom type — know that you only get TF ranking natively; BM25 needs the `pg_search`/other extensions.
3. **pgvector for embeddings**: if you're adding RAG-style retrieval to an existing Postgres-backed Spring app, `pgvector` (§6) avoids standing up a dedicated vector database for small-to-medium corpora — confirmed "good enough for 90% of use cases" directly in the lecture. Decide HNSW vs. IVFFlat per the trade-offs in the community-perspective section below, based on your corpus size and write patterns.
4. **Oracle `ROWID`/index design**: the covering-index / index-only-scan pattern (§7) applies directly to Oracle and Postgres alike — check whether a hot, read-heavy query path could be served entirely from an index via `INCLUDE` columns (Postgres) or a function-based/covering index (Oracle), avoiding the extra heap fetch.
5. **Avoid being tempted by a graph database**: per Pavlo's explicit opinion (§6), if a "graph" requirement shows up (e.g., modeling relationships/traversals), default first to doing it in your existing relational system (recursive CTEs, or native property-graph extensions where available) rather than introducing a separate graph database as a new piece of infrastructure to operate.

Checklist for this week:
- [ ] Identify one existence-check in your stack that currently does a real lookup every time (DB query, cache miss, network call) and evaluate whether a bloom filter in front of it would cut load meaningfully.
- [ ] If you have any full-text or `LIKE '%term%'` queries running as sequential scans in Postgres today, check whether a GIN index on a `tsvector` column would convert them into inverted-index lookups.
- [ ] If you're prototyping any RAG/embedding feature, default to `pgvector` inside your existing Postgres instance before reaching for a dedicated vector database, unless your corpus size or write-throughput genuinely needs it (see community-perspective below).

## What the source doesn't tell you — community perspective (2024–2026)
- **Bloom filters' single most common production use is exactly the one Pavlo gestures at but doesn't name concretely**: LSM-tree systems (Cassandra, ScyllaDB) and Google Bigtable keep **one bloom filter per on-disk SSTable** specifically to avoid opening/reading SSTables that can't contain a given key. Cassandra's own documentation exposes a tunable `bloom_filter_fp_chance` (default 0.1 for leveled compaction, 0.01 otherwise) — a direct, real-world instance of the size-vs.-accuracy trade-off the lecture describes only abstractly. A read for a key present in 1 of 100 SSTables, with a well-tuned 1% false-positive filter, touches roughly 1 + 99×0.01 ≈ 2 SSTables instead of all 100 — a ~50x reduction in disk reads. *(Source: [Apache Cassandra docs — Bloom filters](https://cassandra.apache.org/doc/4.1/cassandra/operating/bloom_filters.html); [Wikipedia — Bloom filter, Examples](https://en.wikipedia.org/wiki/Bloom_filter))*
- **Bloom filters are "sized" for an expected key count, and accuracy collapses past that capacity** — a dimension the lecture doesn't quantify. One practitioner write-up measured a filter designed for a 1% false-positive rate at its target size; at 1.5x its designed capacity the rate rose to 5.7%, at 2x to 16%, and at 3x to 43% — meaning sizing a bloom filter for *current* data volume without headroom for growth is a real operational trap. *(Source: [dev.to — System Design, Plainly: Bloom Filters & Probabilistic Structures](https://dev.to/danielsamfdo/system-design-plainly-season-3-part-5-bloom-filters-probabilistic-structures-40a8))*
- **HNSW vs. IVF is a live, actively-debated trade-off the lecture only sketches structurally, without giving real tuning guidance.** Multiple independent 2025–2026 comparisons converge on a consistent picture: **HNSW** gives higher recall (often 95%+ out of the box) and lower query latency, but uses roughly **2–5x more memory** than a comparable IVF/IVFFlat index because it must keep the full graph plus vectors resident; it also handles incremental inserts gracefully (no index-wide rebuild needed) but builds more slowly. **IVF** builds faster, uses less memory (closer to 1.1x raw vector size), and scales better to very large, mostly-static corpora, especially combined with **product quantization (PQ)** for extra compression at billion-vector scale — but its recall **drifts** as new data is inserted without periodic cluster re-training, exactly the maintenance problem the lecture flags. A common rule of thumb across these sources: default to HNSW under roughly 10M vectors with active writes; move toward IVF (or IVF+PQ) when memory or corpus size dominates, or when the data is close to static. *(Sources: [bigdataboutique.com — How to Choose the Right Vector Index](https://bigdataboutique.com/blog/hnsw-vs-ivfflat-how-to-choose-the-right-vector-index); [Milvus blog — How to Choose Between IVF and HNSW for ANN Vector Search](https://milvus.io/blog/understanding-ivf-vector-index-how-It-works-and-when-to-choose-it-over-hnsw.md))*
- **pgvector's own HNSW implementation arrived later, and later, than the lecture's framing might suggest.** The lecture notes pgvector "added HNSW I think last year" (i.e., relative to Fall 2025) — independent sources confirm pgvector shipped IVFFlat first and added HNSW support in version 0.5.0 (mid-2023), meaning for roughly its first few years of existence pgvector users only had the IVF-family option, a real adoption-lag data point the lecture doesn't dwell on.

## Deeper commentary — how this applies to your setup specifically
The most transferable mental model from this lecture, given your Oracle/MongoDB/Spring background, is "match the structure's *guarantee* to what the query actually needs — don't default to the strongest guarantee just because it's familiar." You almost certainly have JPA entities today where an existence check ("does a user with this email exist") goes through a full index/table round-trip every time; the lecture gives you explicit permission (and a name — bloom filter) to put something cheaper in front of it where false positives are tolerable (i.e., you still confirm with the real lookup on a positive). Similarly, the Oracle `ROWID`/covering-index material from Lecture 3 connects directly to this lecture's "include columns" (§7) — the same underlying idea (avoid an extra fetch of the base row when the index already has everything you need) recurs at every storage layer this course has covered. On the AI/RAG side, if your org is building retrieval features on top of Oracle or MongoDB rather than Postgres, know that Oracle 23ai and MongoDB Atlas both now ship native vector search (HNSW-based, per public documentation) — so the "just another index" framing Pavlo uses applies literally to your existing stack, not only to Postgres via pgvector.

## In your own words (fill this in yourself)
Before moving on, write 2–4 sentences here summarizing this lecture from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Run the checklist items in the Real-world implementation guide above against at least one production system you own.
- [ ] Trace `Examples/Lecture9-bloom-filter-sim.py` by hand before trusting it as a reference, and confirm you can reproduce the lecture's own Riza/ODB false-positive example without looking at the slides.
- [ ] Before Lecture 10 (latching/thread safety), make sure you can explain from memory why skip-list inserts go bottom-up while deletes go top-down (§3) — this ordering matters once concurrent readers are introduced.

## Questions / things to decide for your own vault
- Whether to build a small runnable companion simulator for skip-list insert/delete (mirroring the bloom-filter sim's structure) once Lecture 10's concurrency material is also covered, so the single-threaded and later thread-safe versions can be compared side by side.
- Whether to add a retroactive cross-link from this lecture's §5/§6 to Lecture 6 (Column-Store Databases) regarding the shared bit-packing/delta-encoding compression techniques FSTs reuse, since that connection is only asserted here, not elaborated.

## Practice
- Exercises: [[Lecture 9 - Exercises]] · Answers: [[Lecture 9 - Exercises - Answers]]
- Quiz: [[Lecture 9 - Quiz]] · Answers: [[Lecture 9 - Quiz - Answers]]
- First-principles assignments: [[Lecture 9 - First-Principles Assignments]] · Answers: [[Lecture 9 - First-Principles Assignments - Answers]]
- Flashcards for this unit are tagged `#flashcards/cmu-db/lecture9` — see [[CMU Intro to Database Systems - Flashcards]]

## Sources (external, beyond the original material)
- [Apache Cassandra docs — Bloom filters](https://cassandra.apache.org/doc/4.1/cassandra/operating/bloom_filters.html) — real-world `bloom_filter_fp_chance` tuning
- [Wikipedia — Bloom filter, Examples](https://en.wikipedia.org/wiki/Bloom_filter) — Bigtable/Cassandra/HBase/ScyllaDB/Postgres production usage list
- [dev.to — System Design, Plainly: Bloom Filters & Probabilistic Structures](https://dev.to/danielsamfdo/system-design-plainly-season-3-part-5-bloom-filters-probabilistic-structures-40a8) — false-positive-rate blowup past designed capacity
- [bigdataboutique.com — How to Choose the Right Vector Index](https://bigdataboutique.com/blog/hnsw-vs-ivfflat-how-to-choose-the-right-vector-index) — HNSW vs. IVFFlat memory/recall/write-resilience trade-offs
- [Milvus blog — How to Choose Between IVF and HNSW for ANN Vector Search](https://milvus.io/blog/understanding-ivf-vector-index-how-It-works-and-when-to-choose-it-over-hnsw.md) — IVF clustering mechanics and nlist tuning rules of thumb

## Footnotes
[^1]: Dave Andersen and CMU students, inventors of the Cuckoo Filter, referenced by Pavlo at ~11:40 without a specific paper citation given in the transcript.
[^2]: SuRF (Succinct Range Filter), created by a CMU student of Dave Andersen's now on faculty at Tsinghua University, referenced by Pavlo at ~12:05–12:37 without a specific paper citation given in the transcript.
[^3]: The HyPer team's Adaptive Radix Tree (ART), referenced by Pavlo at ~44:27–44:53 as the origin of the trie/radix-tree resurgence adopted by DuckDB, Umbra, and CedarDB.
[^4]: SQL:2023 standard's property graph query addition, referenced by Pavlo at ~1:14:56–1:15:46 as enabling server-side graph traversal in SQL without round trips.

## Claude's pick — what I'd flag as most important
- The explicit skip-list-to-HNSW connection (§3, §6, confirmed directly by Pavlo mid-lecture) is the single most valuable "aha" in this lecture — it reframes a seemingly brand-new AI-era data structure as a direct descendant of a 1990s idea, which is a genuinely useful lens for evaluating the next "new" structure that shows up in a vendor's marketing material.
- The index-vs-filter distinction (§0) and the "probabilistic structures trade exactness for speed/space" pattern (first-principles section above) are the two ideas with the longest half-life from this lecture — they recur every time you evaluate whether a new data structure is worth adopting.
- The inverted-index-vs-vector-index distinction (§5 vs. §6) is the most directly actionable item for anyone building search features today: know explicitly whether your users need exact/fuzzy *keyword* matching (inverted index) or *semantic* similarity (vector index) — they solve genuinely different problems and are not interchangeable.

## Related
- Previous: [[Lecture 8 - B+Trees]]
- Next: [[Lecture 10 - Latching in Data Structures]]
- MOC: [[CMU Intro to Database Systems - MOC]] *(not yet built — pending remaining lectures)*
