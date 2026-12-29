---
tags: [algorithms, searching, exercises, answers]
source: "Algorithms, 4th Edition — Sedgewick & Wayne"
chapter: "3.5"
---

# Chapter 3.5 — Exercises — Answers

Related: [[Chapter 3.5 - Applications]] | Questions: [[Chapter 3.5 - Exercises]]

1. A SET needs exactly the "key present?" subset of a symbol table's behavior — `add`, `delete`, `contains`, `size`, iteration. A full symbol table already provides all of that (plus a value slot you simply never read). Wrapping and storing a dummy value avoids re-implementing insertion, deletion, resizing, and balancing logic that's already correct.
2. `WhiteFilter`: `if (set.contains(word)) StdOut.println(word);`. `BlackFilter`: `if (!set.contains(word)) StdOut.println(word);`. The only change is the `!` before `set.contains(word)`.
3. Printed: `a b c` (in that order). `a` is new → printed, added. `b` is new → printed, added. `a` is already in the set → skipped. `c` is new → printed, added. `b` is already in the set → skipped. `a` is already in the set → skipped.
4. `Queue` has no default "auto-create on first access" behavior — calling `st.get(key).enqueue(val)` when `st.get(key)` returns `null` (key never seen) throws a `NullPointerException`. The `contains` check ensures a fresh `Queue` is created and stored exactly once per new key, before any `enqueue` call ever happens on it. Always calling `st.put(key, new Queue<>())` first would work too, but it would silently discard every value enqueued so far for a key seen on an earlier line — each `put` would create and store a brand-new empty queue, wiping prior entries.
5. Once. A `SET` is a mathematical set — adding the same element multiple times is a no-op after the first add (`contains` returns true, so the underlying symbol table's `put` just overwrites the key with the same dummy value; no duplicate entry is created).
6. O(k), where k is the number of nonzero entries the vector actually stores. The loop `for (int i : st.keys())` visits exactly the stored entries — no more, no less — and each `get`/array access inside the loop is O(1) expected.
7. `SparseVector` doesn't need ordering, `rank`, `select`, or sorted iteration over indices — it only needs fast `get`/`put`/`keys()`. A hash table gives O(1) expected for those, versus O(log n) for a red-black BST. Switching to `ST` would cost a guaranteed logarithmic factor on every operation for no benefit, since nothing in `dot()` relies on indices being visited in sorted order.
8. `rank()`/`select()` (find the k-th smallest key, or a key's rank among all keys) and ordered range queries/iteration (all keys between lo and hi, or "give me every key in sorted order") — both require an ordering on keys that hashing discards entirely, so no hash-based symbol table can support them efficiently regardless of how fast its `get`/`put` are.
9. The symbol table's convention is "last write wins" — `RedBlackBST.put()` with a key already present simply overwrites `h.val`. So a later query returns whichever row for that key was processed *last* while reading the file top to bottom, silently discarding the earlier row's value. (This is exactly the duplicate-key behavior the book flags as a client responsibility, not something the implementation guards against.)
10. Because `readString()` and `readLine()` serve two independent reading "cursors" over the same underlying content — a client calls one or the other exclusively in a given program, never both. Building `tokenScanner` lazily over the whole file (rather than incrementally per line) keeps the token cursor consistent and simple: `Scanner.hasNext()`/`next()` just walk the full text's whitespace-delimited tokens, with no need to coordinate position with the separately-maintained `lines`/`lineIndex` state used by `readLine()`.
