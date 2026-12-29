---
tags: [algorithms, searching, first-principles, answers]
source: "Algorithms, 4th Edition — Sedgewick & Wayne"
chapter: "3.5"
---

# Chapter 3.5 — First-Principles Assignments — Answers

Related: [[Chapter 3.5 - Applications]] | Questions: [[Chapter 3.5 - First-Principles Assignments]]

### 1. Restate, then rebuild

Precise claim: "Any symbol table that correctly implements `put(k,v)`, `get(k)`, `delete(k)`, `contains(k)`, `size()`, and `keys()` can be turned into a SET with zero new algorithmic logic, by (a) fixing a single dummy value object, (b) implementing `add(k)` as `put(k, DUMMY)`, and (c) delegating `contains`/`delete`/`size`/iteration straight through." The six methods listed are exactly the ones needed — nothing about balancing, hashing, resizing, or tree rotation needs to be touched or re-derived, because none of that logic depends on what the *value* is; it's all keyed on comparing/hashing the *key*. This is why [`SET.java`](Examples/SET.java) and [`HashSET.java`](Examples/HashSET.java) in this vault are each under 15 lines — the "hard part" (correct put/get/delete over N entries) was already solved in Sections 3.2–3.4.

### 2. Ground truth check: sparsity is about the representation, given the assumption

Assumptions (stated explicitly, as required): a `double` is 8 bytes; a Java `double[]` array has roughly a 16-byte header; a `HashST` entry costs roughly 2 references (key, value) plus boxing overhead for the key/value objects — call it ~48 bytes per stored entry as a rough working figure (consistent with the 48-bytes-per-entry figure the book itself uses for `SequentialSearchST` nodes in the cost-summary table).

(a) Dense array: 1,000,000 × 8 bytes + 16 bytes header ≈ **8,000,016 bytes (~7.6 MB)**, regardless of how many entries are actually nonzero.
(b) Sparse (3 entries): 3 × 48 bytes ≈ **144 bytes**.

For equal memory under these assumptions: solve `48k ≈ 8,000,016` → `k ≈ 166,667`. So the two representations use roughly equal memory once about **one-sixth of the entries are nonzero** (16.7% density) — well past what anyone would colloquially call "sparse." This confirms sparsity is fundamentally about the *ratio* of nonzero entries to total dimension, not an absolute count, and that the break-even point is a function of the overhead ratio you assumed (here, 48 bytes/entry vs. 8 bytes/entry dense, a 6:1 ratio — which is exactly the reciprocal of the 16.7% break-even density).

### 3. Find the boundary of "last write wins"

Smallest demonstrating input: a two-row `.csv` file —
```
alice,100
alice,200
```
with `keyField=0, valField=1`. Querying `alice` returns `200`, silently discarding the `100` row — a user skimming the file might reasonably expect either "an error" (duplicate key) or "both values," and gets neither; they get whichever happened to be read last, which depends on file order, not on any explicit rule visible in the output.

Smallest change to surface (not fix) the hazard: in the `while (in.hasNextLine())` loop, before calling `st.put(key, val)`, add `if (st.contains(key)) StdOut.println("warning: overwriting key " + key);`. This doesn't change the dictionary semantics (still last-write-wins) but makes the silent overwrite visible at the moment it happens, converting a hidden surprise into a logged, auditable event — the minimal intervention that respects the existing API contract while removing the silence.

### 4. Rebuild `FileIndex` without a `SET`

Using a plain `ST<File, Object>`-per-word approach doesn't actually need a count — it needs exactly the same "have I seen this file for this word before?" check a SET gives you, just implemented manually: keep `ST<String, ST<File, Boolean>>` (word → map of file → true). When indexing a word occurrence, do `if (!innerMap.contains(file)) innerMap.put(file, true)`. Because `put` on an already-present key just overwrites (still `true`), re-encountering the same word in the same file any number of times leaves the inner map's size unchanged — one entry per distinct file. This is functionally identical to `SET<File>` (which is, after all, exactly this pattern wrapped in a named class) — the exercise's point is that `SET` isn't adding new capability, it's naming and packaging a pattern (dedup via a dummy-valued symbol table) that's already fully expressible with the tools from 3.1–3.4.

### 5. The boundary where the one-pass trick stops being free

The property that makes `LookupIndex`'s single pass work: at the moment a line is read, the entire record is available at once — `a[0]` (the key) and `a[1..]` (all the values for that key) arrive together, as one complete unit, so both `st.put`-side and `ts.put`-side updates for that line can be done immediately with full information, no need to wait for "the rest of the data" to decide anything.

Scenario where this breaks: suppose instead of a file where each line lists one key and *all* its values together, you have a **streaming transaction log** where each line independently says `account,transaction_id` — one key-value pair per line, with records for the same account scattered arbitrarily far apart in the stream (e.g., interleaved with many other accounts' transactions, across a file too large to re-read backward). You can still build the forward index (`account → queue of transaction_ids`) in one pass, since each line adds to an existing queue incrementally. But if you *additionally* wanted the inverted index to report, for each transaction ID, "how many total transactions did this account have as of this point" — a value that depends on information not yet available at the time this line is read (future lines for the same account) — no single pass suffices; you'd need either a second pass or an explicit two-phase build (accumulate counts first, then annotate). The dividing line is whether a line's *complete* contribution to both indexes is knowable the instant that line is read, or depends on data that arrives later.
