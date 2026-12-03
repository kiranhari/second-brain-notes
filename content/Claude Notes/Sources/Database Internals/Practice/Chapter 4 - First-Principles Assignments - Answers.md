---
title: "Chapter 4 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 4 — First-Principles Assignments — Answers

Model answers for [[Chapter 4 - First-Principles Assignments]].

### Assignment 1 — Breadcrumbs vs. persisted parent pointers
1. **Restate:** it's better to reconstruct the root-to-leaf path freshly for each operation than to maintain a permanent, durable record of it.
2. **Assumption:** that any given root-to-leaf path is specific to one particular operation's search key and isn't meaningfully reused by other, different operations — i.e., there's little to gain from "caching" the path across unrelated future operations.
3. **Ground truths:** an in-memory stack built during a traversal that's already happening costs essentially nothing extra, since the traversal has to happen anyway; a persisted parent pointer, by contrast, must be kept correct on disk across every structural change (parent splits, merges, rebalances), which is a recurring write cost paid on every such change, regardless of whether any operation ever actually needs that specific parent pointer again.
4. **Rebuild:** since every operation needs to traverse root-to-leaf anyway, capturing the path as a byproduct of that traversal (breadcrumbs) is free; maintaining a permanently correct, durable parent pointer is not free — it's an ongoing cost paid on every restructuring event, for information that's only actually needed in the rare case that a split or merge occurs and must propagate upward. Paying a recurring cost for a rarely-needed guarantee, when a free alternative exists for the common case, is the losing trade.
5. **Boundary:** if an engine specifically needs to walk *from* an arbitrary node *upward* without first having done a root-to-leaf descent to get there (e.g., certain concurrent traversal algorithms, like WiredTiger's parent-pointer-based leaf traversal specifically built to avoid sibling-pointer deadlocks), breadcrumbs don't exist to help, since there was no triggering root-to-leaf descent to collect them from — in that specific access pattern, a persisted (or at least maintained) parent pointer is the only way to go "up" at all.

### Assignment 2 — Fixed-size pages plus overflow vs. variable-size pages
1. **Restate:** keeping every page the same size, with a chained extension mechanism for the rare oversize case, is better than letting individual pages grow to fit their contents.
2. **Assumption:** that most records are small enough to fit comfortably within a normal fixed-size page, with oversize records being the exception rather than the rule.
3. **Ground truths:** uniform page sizes let the buffer/page cache allocate, address, and evict pages using simple, fixed-size slots; a page-ID-to-offset lookup table works cleanly when every page occupies the same amount of space; allocating a genuinely variable-size region on disk (and later possibly needing to grow it further) requires a more complex allocator capable of handling fragmentation among differently-sized regions — closer to general-purpose heap allocation than simple fixed-slot management.
4. **Rebuild:** if you can keep the allocator, cache, and addressing scheme simple by fixing page size, and handle the rare oversize case with a cheap "link to another same-size page" mechanism instead, you get the simplicity benefits of fixed-size pages everywhere, paying only a small, localized cost (one extra pointer hop) exactly where and when it's actually needed.
5. **Boundary:** the chapter states this explicitly — "if all data records are oversize, it is worth considering specialized blob storage for large values." Once oversize records stop being the rare exception and become the typical case, the entire fixed-page-plus-overflow design is solving the wrong problem (optimizing for a "mostly small, sometimes large" distribution that no longer describes the actual workload), and a storage structure purpose-built for large, variable-size objects is the correct replacement rather than a patch.
