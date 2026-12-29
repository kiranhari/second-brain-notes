# Lecture 9 — Exercises

Related note: [[Lecture 9 - Vector Indexes Inverted Indexes Skip Lists and Bloom Filters]] · Answers: [[Lecture 9 - Exercises - Answers]]

1. You're designing a system that needs to answer "has this URL ever been crawled before?" against a set of 500 million URLs, where a wrong "yes" (re-skipping an uncrawled URL) is cheap but a wrong "no" (re-crawling something already done) wastes real work. Explain how you would size a bloom filter for this use case, and what happens to its accuracy if the URL set grows 3x beyond what you originally sized for.

2. Trace through inserting the keys 5, 10, 15, 20 into an empty skip list, assuming the following (fictional, deterministic-for-the-exercise) coin flip outcomes per key at level 1 and level 2: key 5 → (level 1: heads, level 2: tails); key 10 → (level 1: tails); key 15 → (level 1: heads, level 2: heads); key 20 → (level 1: tails). Draw (in words) what the final structure's towers look like at each level, and then describe the lookup path for key 15.

3. Design a trie (uncompressed, 1-bit span, for simplicity) that stores the three 4-bit keys 0010, 0011, 1010. Then explain how you would compress it (both horizontally and vertically) into a radix tree, and identify which single leaf path in your compressed version is capable of producing a false positive on a key that was never inserted.

4. A Wikipedia-style `content` column needs full-text search. Walk through, step by step, how you would build an inverted index over it: what tokenization choices you'd make, what the posting list for the term "database" would contain, and how you would decide between plain TF ranking and BM25 ranking for this use case.

5. You are building a music-recommendation feature: given a short text description of a mood ("songs for a rainy drive"), find the 10 most similar songs out of 50 million, where new songs are added continuously (roughly 10,000/day). Would you reach for an IVF-style vector index or an HNSW-style one? Justify your choice using the maintenance trade-off described in the lecture, and describe what would go wrong if you picked the other one.

6. Explain, using the lecture's own vocabulary, why a query like `SELECT * FROM articles WHERE content LIKE '%Pavlo%'` executed against a plain B+Tree index on `content` will always degrade to a sequential scan — and why an inverted index does not have this problem, while still not being able to answer a *semantic* query like "find articles about a professor giving a lecture" without additional machinery.
