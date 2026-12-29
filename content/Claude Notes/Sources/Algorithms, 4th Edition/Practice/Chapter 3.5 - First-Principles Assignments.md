---
tags: [algorithms, searching, first-principles]
source: "Algorithms, 4th Edition — Sedgewick & Wayne"
chapter: "3.5"
---

# Chapter 3.5 — First-Principles Assignments

Related: [[Chapter 3.5 - Applications]] | Answers: [[Chapter 3.5 - First-Principles Assignments - Answers]]

1. **Restate, then rebuild.** The claim "SET is just a symbol table with the values dropped" sounds trivial. Restate it as a precise engineering claim about *what code can be reused unchanged*, then list every method a full symbol table (`put`, `get`, `delete`, `contains`, `size`, `keys`) would need to expose for a SET wrapper to be buildable with zero new algorithmic logic.

2. **Ground truth check: is sparsity actually about the data, or about the representation?** Take a 1,000,000-entry vector where exactly 3 entries are nonzero. Compute, from first principles (not by looking up a formula), the actual memory used by (a) a `double[1000000]` array and (b) a `HashST` storing 3 entries. State your assumptions about per-entry overhead explicitly, then decide: at what number of nonzero entries would the two representations use roughly equal memory, given your assumptions?

3. **Find the boundary of "last write wins."** `RedBlackBST.put()` silently overwrites a value when a key is re-inserted. Construct the smallest possible input to `LookupCSV` (number of rows, field choices) that demonstrates this is a *real* hazard rather than a theoretical one — i.e., an input where a naive user would be surprised by the output. Then propose the smallest code change to `LookupCSV` that would make the hazard impossible to hit silently (not necessarily "fix" it — just surface it).

4. **Rebuild `FileIndex` without a `SET`.** Suppose `SET<File>` didn't exist yet. Using only a plain symbol table (`ST<Key,Value>`-style `get`/`put`), design a data structure that gives you the same "distinct files containing this word" guarantee without ever allowing a duplicate file entry for a word, and justify why your design still achieves this in the face of a word appearing many times in the same file. (Hint: what do you actually need the *value* to be, if not a count?)

5. **The boundary where `LookupIndex`'s one-pass trick stops being free.** `LookupIndex` builds both the forward and inverted index in a single pass over the input. Identify precisely what property of the input format (think about what's known about `a[0]` vs. `a[1..]` at the moment each line is read) makes the one-pass approach possible, then construct a realistic indexing scenario (describe it in words — doesn't need code) where that property does *not* hold, forcing a two-pass approach instead.
