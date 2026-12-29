---
title: "Chapter 13 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 13 — Exercises — Answers

Full worked answers for [[Chapter 13 - Exercises]].

### 1. Linear regression vs. KNN regression for house price prediction
With 500 points and a reasonably linear relationship between square footage and price, **linear regression** is the sensible starting point — it's the chapter's own stated "try this first" technique, it's fast to fit and fast to predict with (just evaluate `y = mx + b`), and it's easy to interpret (the slope directly tells you "$ per extra square foot"). KNN regression becomes more attractive if you suspect the relationship is **nonlinear** (e.g., price per square foot changes at different size tiers) or depends on multiple interacting features in a way a single line can't capture — at the cost of needing to search for the k nearest neighbors at prediction time rather than evaluating one formula. The practical move: start with linear regression as a baseline, and only reach for KNN regression (or something more complex) if the linear fit's errors show a clear pattern a straight line is missing.

### 2. Inverted index for wiki search
Scanning every one of 10,000 pages' full text for every search query costs roughly O(pages × average page length) *per query* — for a wiki queried many times a day, that's enormous repeated, wasted work since the page contents don't change between queries. An **inverted index** flips the structure once, up front: build a hash table where each word is a key and the value is the list of pages containing that word. Then any search becomes a single hash lookup (O(1)-ish) per search term, regardless of how many pages exist. Real tool to reach for: **Elasticsearch**, **OpenSearch**, or — for something lighter-weight that doesn't need its own server — **SQLite's FTS5** extension or PostgreSQL's built-in `tsvector` full-text search, all of which are inverted-index-backed and production-tested, exactly matching this chapter's "real-world implementation guide" advice not to hand-roll this.

### 3. Amdahl's law and the "2 more cores = 2x faster" assumption
Before agreeing, you'd need to know **what fraction of the batch job's total time is actually spent in the part that can be parallelized**, not just how many cores are being added. Per the painting analogy: if the job spends 90% of its time in a step that genuinely parallelizes well and only 10% in an inherently serial step, adding cores helps substantially; if it's the reverse — most of the time is in a serial bottleneck (I/O, a single-threaded aggregation step, writing to one shared resource) — adding cores barely moves the needle, exactly like optimizing the painter's sketch time while the painting phase (the real bottleneck) stays untouched. You'd also want to check the overhead of splitting/merging work across the new cores and whether the work can be load-balanced evenly, both named explicitly in the chapter as additional reasons speedup is never simply linear in core count.

### 4. Hand-traced Diffie–Hellman exchange, p=23, g=5, a=4, b=3
- Client's public key: `A = g^a mod p = 5^4 mod 23 = 625 mod 23 = 4`.
- Server's public key: `B = g^b mod p = 5^3 mod 23 = 125 mod 23 = 10`.
- Client's shared secret: `B^a mod p = 10^4 mod 23`. Step: `10^2 mod 23 = 100 mod 23 = 8`; then `8^2 mod 23 = 64 mod 23 = 18`.
- Server's shared secret: `A^b mod p = 4^3 mod 23 = 64 mod 23 = 18`.

Both sides independently land on **18** as the shared secret — confirming the book's own claim: the shared secret is derived identically on both ends without `18` (or the private keys `4`/`3`) ever being transmitted; only `p`, `g`, `A=4`, and `B=10` ever crossed the channel.

### 5. Blocklist membership check at scale: Bloom filter
This is precisely the chapter's own bit.ly scenario. A plain **hash table** would work correctly but requires storing every one of the 50 million URLs in memory, which is exactly the space problem the chapter flags. **HyperLogLog** is the wrong tool entirely — it answers "how many distinct items are there," not "is this specific item a member," so it can't answer the actual question being asked. The right choice is a **Bloom filter**: it uses a small fraction of the memory a full hash table/set would need, and its one-directional error guarantee (false positives possible, false negatives impossible) is exactly acceptable here — an occasional false "might be malicious" just triggers one extra, slower authoritative check, while the guarantee of zero false negatives means a truly malicious URL is never silently waved through. What you lose compared to a hash table: certainty on every single lookup (you accept occasional unnecessary double-checks) and the ability to delete individual entries from a standard Bloom filter.

### 6. Speeding up chapter 9's Dijkstra's algorithm with a min heap
A linear scan for "the unvisited node with the smallest known distance" costs O(n) per step, repeated across up to n steps, giving O(n²) overall for that part of the algorithm. Replacing that linear scan with a **min-heap-backed priority queue** (e.g., Python's `heapq`) brings that same operation — "give me the currently-smallest-distance node" — down to O(log n) per extraction, because the heap's invariant (smallest value always at the root) makes extract-min a O(log n) operation instead of an O(n) scan. This is exactly the optimization the chapter names explicitly as the standard way to implement "an efficient version of Dijkstra's algorithm," and it's the single highest-leverage, most directly applicable callback in this whole chapter to earlier material already in this vault.
