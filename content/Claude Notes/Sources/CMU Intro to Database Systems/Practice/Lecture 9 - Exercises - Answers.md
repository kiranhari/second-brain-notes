# Lecture 9 — Exercises Answers

Related note: [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] · Exercises: [[Lecture 9 - Exercises]]

### 1. Sizing a bloom filter for "has this URL ever been crawled"

This is exactly the asymmetric-cost profile a bloom filter is built for: a false positive (telling the crawler "already crawled" for a URL that wasn't) costs you a missed crawl — tolerable, eventually self-correcting if re-checked later — while a false negative would mean wasted re-crawl work, and the lecture's one hard guarantee is that this *never* happens with a plain bloom filter. Sizing means choosing the bit-vector size `m` and hash-function count `k` for your expected key count `n` (500M URLs) and your target false-positive rate `p` — the lecture doesn't give the formula, but the mechanics it does describe (§1) are: more hash functions reduce false positives *up to a point*, but too many relative to a fixed `m` saturate the bit vector toward all-1s (as directly demonstrated in `Examples/Lecture9-bloom-filter-sim.py`'s sweep, where k=32 against a small vector hit 100% false positives). If the URL set grows 3x past the size you designed for, the false-positive rate rises sharply and unpredictably — community research cited in the note's "What the source doesn't tell you" section measured a filter at 3x its designed capacity hitting a 43% false-positive rate, meaning nearly half of all genuinely-new URLs would be wrongly skipped. The fix is either over-provisioning `m` with real headroom up front, or periodically rebuilding a larger filter as the key set grows — the same "accept periodic maintenance cost" pattern the lecture uses for IVF cluster retraining and Lucene FST merging.

### 2. Skip list insert trace with fixed "coin flips"

Given the stated outcomes:
- **Key 5**: heads at level 1, tails at level 2 → gets a tower reaching level 1 (not level 2).
- **Key 10**: tails at level 1 → stays at level 0 (bottom) only.
- **Key 15**: heads at level 1, heads at level 2 → gets a tower reaching level 2 (the tallest so far).
- **Key 20**: tails at level 1 → stays at level 0 only.

Per the lecture's insert algorithm (§3), every key always exists at level 0 (the bottom, full sorted linked list) regardless of coin flips — only the *upper* towers are probabilistic. So:
- **Level 0 (bottom, all keys)**: 5 → 10 → 15 → 20 → end.
- **Level 1 (keys 5, 15)**: 5 → 15 → end (10 and 20 didn't get a level-1 tower).
- **Level 2 (key 15 only)**: 15 → end (the only key whose coin flips reached this high).

**Lookup for key 15**: start at the entry point of the highest level that has any nodes — level 2. The only entry there is 15 itself, so the search finds it immediately at the top level without ever dropping to level 1 or level 0 — this is the "approximate O(log n)" payoff: a lucky tower height can let a lookup terminate almost immediately at the very top.

### 3. Trie for keys 0010, 0011, 1010 (1-bit span) and its radix-tree compression

**Uncompressed trie** (level = bit position, left-to-right MSB to LSB):
- Level 1 (bit 1, MSB): both `0010`/`0011` and `1010` exist, so both children (0 and 1) are present.
  - Branch `0` leads toward 0010/0011.
  - Branch `1` leads toward 1010.
- Level 2 (bit 2): under branch `0`, bit is `0` for both 0010 and 0011 → only one child, `0`. Under branch `1`, bit is `0` for 1010 → only one child, `0`.
- Level 3 (bit 3): under `00`, bit is `1` for both remaining keys → one child, `1`. Under `10`, bit is `1` for 1010 → one child, `1`.
- Level 4 (bit 4, LSB): under `001`, the two keys finally differ — `0010` has bit `0`, `0011` has bit `1` → **two** children here, the first real branch point since level 1. Under `101`, bit is `0` for 1010 → one child, `0`, reaching the leaf for 1010.

**Compressing it**: horizontal compression doesn't remove much here since each level (except level 4's left branch) already has only the children that are actually present. The real win is **vertical compression**: the straight single-child run from level 2 through level 3 under branch `0` (bits `0`→`1`, no differentiation) collapses into a single compressed edge labeled "01" leading straight to the level-4 branch point. Similarly, the straight run under branch `1` (levels 2–4, bits `0`→`1`→`0`, all single-child) collapses into one compressed edge labeled "010" leading directly to a leaf pointer for 1010.

**Where a false positive can occur**: the compressed edge under branch `1` (leading to 1010) is a classic vertical-compression "guess" — any key starting with `1` that happens to share the final destination's truncated path representation but wasn't actually `1010` (e.g., a hypothetical key `1011` if it had been inserted and then deleted, or simply a malformed/corrupted lookup key sharing the prefix `1`) would land at that same leaf pointer without the intermediate bits `0`,`1`,`0` having been individually re-checked — the lecture's point (§4) is that you must always follow the leaf pointer to the real record to confirm, precisely because the compressed path alone only proves "maybe."

### 4. Building an inverted index over Wikipedia's `content` column

Step by step, per §5: (1) **Tokenize**: split each `content` value into individual terms — at minimum by whitespace/punctuation, but real systems add tokenizer tricks (lowercasing, stripping hyphens, possibly n-gram splitting for fuzzy matching, as the lecture describes for "Wuang" → trigrams). (2) **Build the term dictionary**: for every distinct term, create a dictionary entry (e.g., a B+Tree key in Postgres's GIN, or an FST offset in Lucene). (3) **Build posting lists**: for the term "database," the posting list is the set of record IDs (row/article identifiers) of every row whose tokenized `content` contains "database," typically with term-frequency counts attached for ranking. (4) **Choose a ranking function**: plain **TF** (term frequency relative to the term's frequency across the whole corpus) is simple and is what Postgres supports natively without extensions; **BM25** additionally decays the weight of a term that appears an excessive number of times in one document (preventing keyword-stuffed documents from dominating rankings) and is what Lucene/Elasticsearch-class engines provide — for a Wikipedia-scale corpus where article length and repetition vary wildly, BM25's decay behavior is the better default; TF alone is acceptable only if you don't need sophisticated ranking or don't want the extra infrastructure (e.g., Postgres extensions) BM25 requires.

### 5. IVF vs. HNSW for a continuously-growing, 50M-song similarity search

**HNSW** is the better fit here, and the deciding factor is exactly the lecture's described maintenance trade-off (§6): IVF's accuracy depends on K-means clusters whose centroids were computed from the data available *at build time* — as new songs stream in continuously (10,000/day), the true data distribution drifts away from those original centroids, degrading recall until clusters are rebuilt/retrained (the same kind of deferred-maintenance problem Lucene's FST merging handles for text). HNSW, by contrast, supports incremental insertion directly into the existing multi-layer graph (each new song's embedding gets wired into its approximate nearest neighbors at each layer it's randomly assigned to, per the skip-list-style coin flip) without requiring a full structural rebuild. If you picked IVF instead, you would either need a frequent, costly re-clustering job running continuously to keep pace with 10,000 new songs/day, or you would accept steadily degrading recall as the real data distribution outgrows your original cluster boundaries — exactly the failure mode the lecture flags as IVF's "challenge... how do you maintain this."

### 6. Why `LIKE '%Pavlo%'` degrades to a sequential scan, and what an inverted index fixes (and doesn't)

A B+Tree's key must represent the **entire column value** (the whole `content` string), not the individual words inside it — so there is no way to jump directly to "rows containing the substring Pavlo" via tree traversal; the DBMS has no choice but to read and pattern-match every row's full value, i.e., a sequential scan, exactly as the lecture states (§5). An **inverted index** fixes this specific problem because it tokenizes `content` into individual terms *ahead of time* and indexes on those terms directly — a lookup for "Pavlo" becomes a direct posting-list fetch, no scan required. But an inverted index still only matches **tokens** (exact terms, or near-matches via tokenizer tricks like n-grams) — it has no notion of *meaning*. A query like "articles about a professor giving a lecture" would require the literal words "professor," "giving," or "lecture" (or close token variants) to appear in the text; an article that only says "Pavlo taught class" would not match, even though it's semantically exactly what's being searched for. Answering that kind of query requires a **vector/embedding-based** approach (§6) — converting both the query and the stored text into embeddings and searching by semantic proximity rather than token overlap, which is precisely the problem inverted indexes cannot solve and vector indexes exist to solve instead.
