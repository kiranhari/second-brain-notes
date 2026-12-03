---
title: "Chapter 2 — B-Tree Basics"
book: "[[Database Internals - MOC|Database Internals]]"
chapter: 2
tags: [book-notes, databases, storage-engines, b-trees]
status: done
---

# Chapter 2 — B-Tree Basics

> [!cite] Source reference
> *Database Internals: A Deep Dive into How Distributed Data Systems Work* — Alex Petrov (O'Reilly, 2019). Chapter 2: "B-Tree Basics," pages 25–43. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> B-Trees exist because binary search trees have the right complexity but the wrong shape for disk: high fanout and low height turn "many cheap comparisons" into "few expensive seeks," which is exactly what a block-addressed storage medium rewards.

## Why this matters
[[Chapter 1 - Introduction and Overview]] introduced buffering, immutability, and ordering as the three axes storage engines vary on. This chapter picks up "mutability" and asks: given that in-place updates are one valid design, what tree shape actually works well on disk? The answer — B-Trees — is the structure [[Chapter 3 - File Formats|Chapter 3]] and [[Chapter 4 - Implementing B-Trees|Chapter 4]] spend two more chapters turning into a real, byte-level, on-disk implementation.

## Direct quotes from the source
> [!quote] On why this chapter exists
> "Before we dive into B-Trees, let's first talk about why we should consider alternatives to traditional search trees, such as, for example, binary search trees, 2-3-Trees, and AVL Trees."

> [!quote] On why binary search trees fail on disk
> "If we wanted to maintain a BST on disk, we'd face several problems. One problem is locality: since elements are added in random order, there's no guarantee that a newly created node is written close to its parent."

> [!quote] On the core design goal
> "Considering these factors, a version of the tree that would be better suited for disk implementation has to exhibit the following properties: High fanout to improve locality of the neighboring keys. Low height to reduce the number of seeks during traversal."

> [!quote] On B+-Trees specifically
> "B-Trees allow storing values on any level: in root, internal, and leaf nodes. B+-Trees store values only in leaf nodes. ... B+-Trees became widespread, and we refer to them as B-Trees, similar to other literature on the subject."

## The chapter in full (so you never need to go back to the source)

### Why not just use a binary search tree?
A **binary search tree (BST)** is a sorted, in-memory structure: every node holds a key, a value, and two child pointers, starting from one **root node**. Each node splits the key space — everything in its left subtree is smaller, everything in its right subtree is larger (Figures 2-1 and 2-2). Searching means repeatedly following left or right pointers until you find the key or hit a leaf (a node with no children).

**Tree balancing.** Insertions don't follow any particular pattern, so a BST can degrade into a pathological, linked-list-like shape (Figure 2-3b) where one branch is far longer than the other — turning the desired O(log N) search into worst-case O(N). A tree is **balanced** when its height is log₂N and the height difference between any two subtrees is at most one. Balancing is typically restored via **rotation**: after an insert leaves a branch unbalanced, the middle node (the "rotation pivot") is promoted a level and its old parent becomes its child (Figure 2-4).

**Why BSTs are impractical on disk.** Balanced BSTs give average O(log N) lookup, but their low fanout (max 2 children per node) means frequent rebalancing — relocating nodes and updating pointers constantly — which is expensive maintenance overhead on disk. Two specific problems:
1. **Locality** — nodes are added in random order, so there's no guarantee a new node lands physically near its parent; following child pointers can span many disk pages. "Paged binary trees" (grouping BST nodes into pages, Figure 2-6) partially help, but balancing still requires page reorganization and pointer updates, and the underlying fanout problem remains.
2. **Height** — with fanout of only 2, tree height is log₂N, meaning O(log₂N) disk seeks per lookup — and in the worst case, as many seeks as comparisons, since there's no inherent locality. 2-3-Trees and other low-fanout trees have the same problem: fine in memory, impractical as external (disk) storage.

The design conclusion: a disk-friendly tree needs **high fanout** (to improve locality of neighboring keys — fewer, fatter nodes) and **low height** (fewer seeks per traversal) — and the two are inversely correlated: higher fanout per node directly produces lower overall height for the same key count.

### Disk-based structures: why the medium matters
Not every structure that's asymptotically fine in memory works well on disk — on-disk structures have to account for the medium's physical limitations, and matter most when the dataset is too large to fit (or stay) in memory.

**Hard disk drives (HDDs).** Seeks are expensive because they require physically rotating the disk and moving the read/write head; once positioned, sequential reads/writes are comparatively cheap. The smallest transfer unit is a **sector** (typically 512 bytes–4 KB). This asymmetry — expensive random access, cheap sequential access — is the historical reason "sequential I/O is good" is repeated so often in storage-engine literature.

**Solid state drives (SSDs).** No moving parts. Physically: memory cells → strings (32–64 cells) → arrays → pages → blocks → planes → dies (Figure 2-5). The smallest *writable/readable* unit is a **page** (2–16 KB); the smallest *erasable* unit is a **block** (64–512 pages), hence "erase block." Critically, a cell must be erased before it can be rewritten, and erasing happens only at block granularity — so writes to an already-written page require relocating live data elsewhere first. The **Flash Translation Layer (FTL)** is the firmware component that maps logical page IDs to physical locations, tracks empty/written/discarded pages, and performs garbage collection (finding erasable blocks, relocating any still-live pages out of them first, then erasing). Because SSDs have no mechanical seek, the random-vs-sequential latency gap is much smaller than on HDDs — though not zero, due to prefetching, page-level parallelism, and background garbage collection, which can still hurt write performance under random/unaligned write workloads.

**Block device abstraction.** Both HDDs and SSDs are addressed in chunks rather than individual bytes, and most operating systems expose a **block device abstraction** that hides the internal structure and buffers I/O — reading a single word still reads the whole containing block. This is a hard constraint any on-disk data structure has to design around.

**On-disk structures, generally.** Because the smallest unit of disk operation is a block, and you already pay to fetch a whole block to follow any pointer inside it, the smart move is to lay out the data structure to *exploit* that fact rather than fight it. On-disk "pointers" also behave differently than in-memory pointers: offsets are usually precomputed (if the pointer is written before the thing it points to) or cached in memory until flushed — long dependency chains of pointers add real complexity, so engines try to minimize both the number of pointers and how far they span. Put together: on-disk structures should optimize for locality, compact internal representation, and few out-of-page pointers — which is precisely what high fanout + low height (established above) delivers. **B-Trees are the synthesis of these two requirements.**

### Ubiquitous B-Trees
B-Trees were introduced by Rudolf Bayer and Edward M. McCreight in 1971; by 1979 Douglas Comer had already catalogued many variants. The book's analogy: a B-Tree is like a library's catalog room — pick the right cabinet, then shelf, then drawer, then card — a hierarchy that narrows the search at each step, the same way BSTs do, but with far higher fanout per step (Figure 2-7 compares binary tree, 2-3-Tree, and B-Tree node shapes side by side; Figure 2-8 shows an alternative BST drawing style that highlights the structural similarity to B-Trees).

B-Trees are **sorted** (keys inside each node are in order), so a binary search locates a key within a node, giving overall logarithmic lookup complexity — e.g., about 32 comparisons to find a key among 4 billion items. Because each node holds dozens or hundreds of items, though, that's roughly 32 comparisons but only a handful of **disk seeks** (one per tree level, not one per comparison) — this distinction between "seeks" and "comparisons" is central to why B-Trees are fast in practice. B-Trees support both **point queries** (`=`) and **range queries** (`<`, `>`, `≤`, `≥`), since keys are stored in order.

**Node hierarchy (Figure 2-9).** Each node holds up to N keys and N+1 child pointers, and nodes fall into three groups: the single **root node** (no parent), **leaf nodes** (no children, bottom of the tree), and **internal nodes** (everything connecting root to leaves — usually more than one level of these). Since B-Trees are fundamentally a page-organization technique, "node" and "page" are used interchangeably. **Occupancy** is the ratio of a node's actual key count to its capacity. **Fanout** (keys per node) is the key tuning lever: higher fanout amortizes the cost of balancing operations and reduces seeks, since more keys/pointers live in one block (or a few consecutive blocks).

**B+-Trees specifically.** "B-Tree" in the book (and in most practical usage, including MySQL InnoDB) is really an umbrella term for **B+-Trees**: B-Trees in the strict original sense allow storing values at any level (root, internal, or leaf); B+-Trees store values *only* at the leaf level, with internal nodes holding nothing but separator keys used purely to route the search. Because all actual data lives at the leaf level, every mutating operation (insert/update/delete/retrieve) touches leaves first, and only propagates upward during splits/merges.

**Separator keys.** The keys stored in B-Tree nodes (also called index entries or divider cells) split the tree into subtrees/branches, each holding a corresponding key range, and are kept sorted to support binary search (Figure 2-10). The first pointer in a node leads to the subtree holding keys less than the first key; the last pointer leads to the subtree holding keys ≥ the last key; pointers in between lead to the subtrees for the ranges between consecutive keys. Some B-Tree variants add **sibling pointers** (often just on the leaf level) so range scans don't need to climb back up to the parent to find "the next node" — some implementations link siblings in both directions, enabling reverse iteration too.

A structurally important fact: B-Trees are built **bottom-up** (unlike BSTs, which grow top-down) — the leaf level grows first, which in turn grows the internal levels and the tree's height. Because nodes reserve space for future insertions, **occupancy can be as low as ~50%** without hurting B-Tree performance (higher occupancy is common but not required for correctness).

**Lookup complexity, two ways.** By *block transfers*: the logarithm base is N (keys per node) — at most log_N(M) pages are addressed for M total items, equal to the tree's height h. By *comparisons*: the logarithm base is 2, since each node's internal search is a binary search — log₂(M) comparisons total. In both complexity-analysis convention and practice, the base is usually just written as log(M), since a different logarithm base only changes the constant factor, and constant factors don't change asymptotic complexity.

**Lookup algorithm.** Traverse root → leaf exactly once: binary-search the current node for the first separator key greater than the search key, follow the corresponding child pointer, repeat until reaching a leaf — where you either find the exact key, or conclude it's absent by locating its *predecessor* (needed for range scans and inserts, not just point lookups). Point queries stop once the key is found or confirmed absent; range scans continue by following sibling pointers from the first matching key until the range's end.

**Counting conventions.** Different sources describe node capacity differently — Bayer & McCreight's original paper uses a device-dependent constant k (pages hold between k and 2k keys, k+1 to 2k+1 pointers); Graefe's more modern treatment just says N keys and N+1 pointers. Both converge on the same structure; the book uses N throughout for clarity.

**Node splits (insertion).** Locate the target leaf via the lookup algorithm, then append the key/value. If the node would exceed its capacity (N key-value pairs for leaves, N+1 pointers for internal nodes), it **overflows** and must split:
1. Allocate a new sibling node.
2. Copy the second half of the elements (from the **split point**/midpoint onward) to the new node.
3. Insert the new element into whichever of the two nodes it now belongs to (determined by comparing against the promoted key).
4. Add the split point's first key, and a pointer to the new node, into the *parent* — this is called **promoting** the key.

If the parent is itself full, it splits too, and this can **propagate recursively all the way to the root**. When the root splits, a brand-new root is allocated holding just the split-point key, and the old root (now holding half its old entries) is demoted one level alongside its new sibling — this is the *only* way tree height increases (height only changes at root split or at a root-forming merge; leaf/internal levels only grow horizontally otherwise). Figures 2-11 and 2-12 walk through a leaf split and a nonleaf split, respectively, during insertion of element 11.

**Node merges (deletion).** Locate and remove the target key/value from its leaf. If a node's occupancy falls under a threshold (**underflow**), it's merged with a sibling: if the combined contents of two adjacent same-parent nodes fit in one node, they're concatenated; if not, keys are redistributed between them instead (rebalancing, detailed in Chapter 4). Precisely: nodes merge if their combined key-value count (leaves) or combined pointer count (internal nodes) is ≤ N (or N+1, respectively). Figure 2-13 shows a leaf merge during deletion of element 16; Figure 2-14 shows a nonleaf merge during deletion of element 10, where the corresponding separator key is pulled ("demoted") from the parent since the merge eliminates a pointer at the lower level. Merges, like splits, can propagate all the way to the root.

### Summary (the book's own)
BSTs have the right asymptotic complexity but the wrong shape for disk: low fanout forces frequent, expensive relocations and pointer updates. B-Trees solve this by raising fanout (fewer, larger nodes) and lowering height (fewer seeks), with splits and merges as the mechanisms that keep the tree balanced as data is added and removed. The chapter deliberately stops at the conceptual/in-memory level — turning this into a real on-disk B-Tree (binary encoding, page layout) is the subject of Chapters 3 and 4.

## Core concepts (quick-scan version)

| Concept | One-line definition |
|---|---|
| Binary search tree (BST) | Sorted structure, 2 children/node, O(log N) average, O(N) worst case if unbalanced |
| Balanced tree | Height = log₂N, subtree height difference ≤ 1 |
| Rotation | Local restructuring (promote a pivot node) to restore balance after insert/delete |
| Fanout | Max children/keys per node — the key B-Tree tuning lever |
| Paged binary tree | BST nodes grouped into pages to improve locality; still low fanout |
| Sector (HDD) | Smallest HDD transfer unit, 512 B–4 KB |
| Page (SSD) | Smallest SSD read/write unit, 2–16 KB |
| Block / erase block (SSD) | Smallest SSD erase unit, 64–512 pages |
| Flash Translation Layer (FTL) | SSD firmware: logical→physical page mapping + garbage collection |
| Block device abstraction | OS-level hiding of disk internals; I/O happens at block granularity |
| B-Tree | High-fanout, low-height, sorted, page-organized search tree |
| B+-Tree | B-Tree variant storing values only at leaves; internal nodes hold only separator keys |
| Root / internal / leaf node | The 3 structural node roles in a B-Tree |
| Occupancy | Actual keys held ÷ node capacity |
| Separator key | A key in a node that routes search to the correct child subtree |
| Sibling pointer | Leaf-level pointer to the next (and sometimes previous) leaf, for range scans |
| Split | Node overflow handling: allocate sibling, move half the entries, promote split-point key to parent |
| Merge | Node underflow handling: combine siblings, demote separator key from parent |
| Underflow | A node's occupancy falls below the merge threshold |

## Explain it simply (the Feynman test)
Imagine a phone book with only two columns per page, sorted alphabetically (a binary search tree). To find "Garcia," you flip through many, many pages, each one eliminating only half the remaining names — and if the phone book was built by just stapling in pages wherever there happened to be room, "Garcia" could be a hundred pages away from the "G" section's other names, so a librarian fetching each page is a separate trip across the room.

A B-Tree is what happens when you redesign that phone book with wide pages — each page lists maybe 500 names, not 2 — and each page tells you "page 40 has Aaronson–Chen, page 41 has Chen–Garcia, page 42 has Garcia–Lee," and so on. Now, finding "Garcia" takes maybe 3 trips to the shelf instead of 20, because each trip narrows the search a lot more. That's **fanout**: wide pages mean fewer trips (fewer "seeks"), even though you still have to scan a bit within each wide page once you grab it (a "comparison," which is cheap once the page is in your hands).

**Splitting** is what the librarian does when a page gets too full to add one more name: they grab a new blank page, move half the names there, and update the shelf's own index card ("page 42: Garcia–Lee" becomes "page 42: Garcia–Humphrey" and "page 43: Humphrey–Lee"). **Merging** is the reverse — if two neighboring pages both get nearly empty (lots of people with those last names moved away), the librarian consolidates them onto one page and removes the now-redundant index card.

## First-principles breakdown

**Claim: "B-Trees need high fanout and low height because disk seeks are the expensive operation to minimize."**

1. **State it plainly.** Fewer, fatter nodes mean fewer trips to disk per lookup, because each trip already costs the same (one block fetch) regardless of how much useful data that block contains — so you want each trip to carry as much useful routing information as possible.
2. **Ground truths.** (a) Disk I/O happens at block granularity — fetching one byte costs the same as fetching the whole block containing it. (b) Random access on the dominant historical medium (spinning HDDs) was dramatically more expensive than sequential access, due to physical head movement and rotational latency. (c) A node's internal search (binary search within an already-fetched block) is comparatively "free" in wall-clock terms next to the cost of the seek that fetched the block in the first place.
3. **What's empirical vs. assumed.** (a) and (c) are architecture-level facts that hold regardless of era. (b) is specifically an **HDD-era** empirical fact, not a universal truth about "disks" — the book itself later notes that SSDs narrow (without eliminating) the random/sequential latency gap, since there's no physical head to move, though FTL-level garbage collection and page/block granularity still create real, if smaller, costs.
4. **Rebuild independent of the book's framing.** The real principle isn't "seeks are expensive, full stop" — it's "whatever the per-trip cost to fetch a block is, minimize the number of trips by making each trip's payload (the node) carry as much useful routing information as possible." On a medium where per-trip cost shrinks (SSD, and further, persistent memory), the incentive to maximize fanout weakens somewhat, though it doesn't disappear, since block-granularity I/O and cache-line effects persist in some form on nearly every storage medium.
5. **Boundary condition.** On NVMe SSDs specifically, random 4 KB read/write costs are much closer to sequential costs than on HDDs (commonly cited as roughly 4–10x slower rather than HDD's ~100x), which is exactly why the long-standing "LSM Trees beat B-Trees because they avoid random I/O" argument (Chapter 7's subject) has been actively revisited in 2023–2026 systems research — see "What the source doesn't tell you" below. The chapter's B-Tree rationale isn't wrong, but its *strength* is tied to the storage medium's random-access penalty, which has measurably shrunk since the book's 2019 publication.

## Visual representation

![Binary search tree](../Database%20Internals/Images/Ch2-Figure-2-1-Binary-Search-Tree.png)
*Figure 2-1 (book's original). A binary search tree.*

![BST node invariants](../Database%20Internals/Images/Ch2-Figure-2-2-BST-Node-Invariants.png)
*Figure 2-2 (book's original). Binary tree node invariants — left subtree < node key < right subtree.*

![Balanced vs unbalanced tree](../Database%20Internals/Images/Ch2-Figure-2-3-Balanced-vs-Unbalanced-Tree.png)
*Figure 2-3 (book's original). Balanced (a) vs. pathological/unbalanced (b) tree shapes.*

```mermaid
flowchart TD
    A[Insert N items in sorted order,\nno rebalancing] --> B[Pathological tree:\nheight approaches N]
    C[Insert N items,\nrebalance after each op] --> D[Balanced tree:\nheight approaches log2 N]
    B --> E[Lookup cost: O N ]
    D --> F[Lookup cost: O log N ]
```

![Rotation step](../Database%20Internals/Images/Ch2-Figure-2-4-Rotation-Step.png)
*Figure 2-4 (book's original). A rotation step: the pivot node is promoted, its old parent becomes its child.*

![SSD organization](../Database%20Internals/Images/Ch2-Figure-2-5-SSD-Organization.png)
*Figure 2-5 (book's original). SSD organization: cells → strings → arrays → pages → blocks → planes → dies.*

![Paged binary trees](../Database%20Internals/Images/Ch2-Figure-2-6-Paged-Binary-Trees.png)
*Figure 2-6 (book's original). Grouping BST nodes into pages improves locality but not fanout.*

![BST vs 2-3-Tree vs B-Tree nodes](../Database%20Internals/Images/Ch2-Figure-2-7-BST-vs-2-3Tree-vs-BTree-Nodes.png)
*Figure 2-7 (book's original). Binary tree, 2-3-Tree, and B-Tree nodes side by side.*

![Alternative binary tree representation](../Database%20Internals/Images/Ch2-Figure-2-8-Alternative-Binary-Tree-Representation.png)
*Figure 2-8 (book's original). BST drawn in the rectangle/pointer-block style used for B-Trees, to highlight the structural similarity.*

![B-Tree node hierarchy](../Database%20Internals/Images/Ch2-Figure-2-9-BTree-Node-Hierarchy.png)
*Figure 2-9 (book's original). B-Tree node hierarchy: root, internal nodes, leaf nodes.*

```mermaid
flowchart TD
    Root["Root Node\n(1 node, no parent)"]
    I1["Internal Node"]
    I2["Internal Node"]
    L1["Leaf Node"]
    L2["Leaf Node"]
    L3["Leaf Node"]
    L4["Leaf Node"]
    Root --> I1
    Root --> I2
    I1 --> L1
    I1 --> L2
    I2 --> L3
    I2 --> L4
```

![Separator keys](../Database%20Internals/Images/Ch2-Figure-2-10-Separator-Keys.png)
*Figure 2-10 (book's original). How separator keys split a node's range into subtrees.*

![Leaf node split](../Database%20Internals/Images/Ch2-Figure-2-11-Leaf-Node-Split.png)
*Figure 2-11 (book's original). Leaf node split during insertion of element 11.*

![Nonleaf node split](../Database%20Internals/Images/Ch2-Figure-2-12-Nonleaf-Node-Split.png)
*Figure 2-12 (book's original). Nonleaf node split during insertion of element 11.*

```mermaid
flowchart LR
    A[Node overflows\non insert] --> B[Allocate new sibling node]
    B --> C[Move elements from\nsplit point onward to sibling]
    C --> D[Insert new element into\ncorrect one of the two nodes]
    D --> E[Promote split-point key\n+ pointer to parent]
    E --> F{Parent full?}
    F -- Yes --> B
    F -- No --> G[Done]
```

![Leaf node merge](../Database%20Internals/Images/Ch2-Figure-2-13-Leaf-Node-Merge.png)
*Figure 2-13 (book's original). Leaf node merge during deletion of element 16.*

![Nonleaf node merge](../Database%20Internals/Images/Ch2-Figure-2-14-Nonleaf-Node-Merge.png)
*Figure 2-14 (book's original). Nonleaf node merge during deletion of element 10 — the separator key is demoted from the parent.*

## Worked example — built directly in your vault
A minimal, from-scratch in-memory B-Tree (insert + split, implementing exactly the split algorithm this chapter describes) is a natural first runnable artifact for this book, since Chapter 2 is the first chapter with a concrete algorithm rather than pure architecture. Given the open question from Chapter 1's note about whether to build one cumulative toy engine across chapters, this is held until that's decided — flagged again in "Questions" below so it isn't silently skipped.

## Real-world implementation guide
1. Next time you choose a database or index type, ask whether its underlying structure is a B-Tree (or B+-Tree) — this is true for most relational engines' default indexes (MySQL InnoDB, PostgreSQL's default B-Tree index, SQLite) — and expect the read/write tradeoffs this chapter describes: good point/range query performance, moderate write amplification from splits/merges.
2. If you're debugging unexpectedly slow range scans on an indexed column, check whether the engine's B-Tree variant has sibling (leaf-level) pointers — if range scans require repeated parent traversal instead, that's a specific, checkable inefficiency.
3. If you're choosing a key for a clustered/primary index (tying back to Chapter 1), prefer a key whose insertion pattern won't pathologically skew splits (e.g., monotonically increasing keys mostly split at the right edge, which is usually fine; near-random UUIDs can cause more scattered, costlier splits — this becomes very concrete in Chapter 4's discussion of right-only appends).
4. When reading a database's own documentation or source about its "B-tree index," check whether it's really describing a B+-Tree (values only at leaves) — almost all production "B-Tree indexes" are, and conflating the two can lead to wrong assumptions about where data actually lives.

Checklist for this week:
- [ ] Identify which index type(s) your most-used database defaults to, and confirm whether it's a B+-Tree.
- [ ] Find one query in your own system that does a range scan, and check (via `EXPLAIN` or equivalent) whether it's using an index range scan or a full scan.
- [ ] Note your primary key's insertion pattern (monotonic vs. random) for your largest table, since this affects split behavior discussed further in Chapter 4.

## What the source doesn't tell you — community perspective (2025–2026)
- **The HDD-era random-access penalty this chapter leans on has shrunk significantly on NVMe SSDs, actively reopening the B-Tree vs. LSM-Tree debate.** Multiple 2025–2026 sources report that on modern NVMe drives, random 4 KB access is roughly 4–10x slower than sequential, compared to roughly 100x on HDDs — far smaller than the gap that originally motivated LSM Trees' append-only design (the book's own Chapter 7 subject). USENIX's ;login: has published pieces explicitly "revisiting" the B+-Tree vs. LSM-Tree tradeoff on modern hardware, finding that B-Trees can have *lower* write amplification than LSM-Trees when given a large enough cache or when records are larger, and that in-storage transparent compression further closes the storage-cost gap. The practical 2025–2026 consensus leans toward: high sustained write load still favors LSM-Trees, but read-heavy/point-lookup workloads are increasingly competitive on B-Trees given modern SSDs — a nuance this chapter doesn't yet have, since it predates most of this specific hardware-driven re-evaluation. [Revisiting B+-tree vs. LSM-tree (USENIX ;login:)](https://www.usenix.org/publications/loginonline/revisit-b-tree-vs-lsm-tree-upon-arrival-modern-storage-hardware-built), [LSM-Trees, NVMe SSDs, and Modern Storage Realities](https://dev.to/lovestaco/lsm-trees-nvme-ssds-and-modern-storage-realities-5cgd)
- **Zoned Namespace (ZNS) SSDs are a newer hardware feature this chapter's SSD discussion predates.** ZNS lets an LSM-based engine write append-only SSTables directly into physical erase zones, bypassing much of the FTL's own garbage collection — reportedly extending SSD hardware lifespan. This is a refinement of the FTL/garbage-collection picture in this chapter's "Solid State Drives" section, not a contradiction of it. [LSM-Trees vs B-Trees: Which Side of the Disk You Tax](https://dev.to/gxqwb_ai/lsm-trees-vs-b-trees-which-side-of-the-disk-you-tax-4b14)
- **Community chapter-notes (e.g., Noah Tigner's walkthrough, and a public GitHub notes repo) treat this chapter as a settled, accurate foundation** — no substantive disagreement with its BST/B-Tree argument turned up, consistent with Chapter 1's reception pattern. [Database Internals Ch. 2 — B-Tree Basics (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-2/)

## Deeper commentary — how this applies to your setup specifically
Same open item as Chapter 1: I don't yet know the specific systems you're mapping this onto. One thing worth deciding now, since it will recur every chapter from here on: when a chapter's B-Tree mechanics diverge from what a specific real engine does (e.g., PostgreSQL's B-Tree implementation details vs. this chapter's generic model), do you want that noted inline per chapter, or saved for a dedicated "how this book's model differs from Postgres/MySQL/SQLite specifically" comparison note later? Either works; flagging so it's a deliberate choice rather than a default.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this chapter from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Be able to state, from memory, why BSTs don't work well on disk (locality + height) and how B-Trees fix both.
- [ ] Be able to distinguish "B-Tree" from "B+-Tree" precisely, and know that almost all practical "B-Tree indexes" are really B+-Trees.
- [ ] Check one real index in a system you use and confirm whether it has sibling/leaf-level pointers for range scans.

## Questions / things to decide for your own vault
- Should Chapter 2 onward build toward one cumulative toy B-Tree implementation in `Examples/`, or stay as independent per-chapter snippets? (carried over from Chapter 1, now concretely relevant since this chapter has real algorithms to implement)
- Do you want a running "how this book's model differs from [specific real database]" comparison note, or per-chapter inline notes only?

## Practice
- Exercises: [[Chapter 2 - Exercises]] · Answers: [[Chapter 2 - Exercises - Answers]]
- Quiz: [[Chapter 2 - Quiz]] · Answers: [[Chapter 2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 2 - First-Principles Assignments]] · Answers: [[Chapter 2 - First-Principles Assignments - Answers]]
- Flashcards for this chapter are in the book-wide deck, tagged `#flashcards/database-internals/ch2` — see [[Database Internals - Flashcards]]

## Video
- [B-trees and data organization. (Database Internals chapter 2) — YouTube](https://www.youtube.com/watch?v=-FzLvbCYL0o) — a video walkthrough built specifically around this chapter's content.

## Sources (external, beyond the original material)
- [Revisiting B+-tree vs. LSM-tree (USENIX ;login:)](https://www.usenix.org/publications/loginonline/revisit-b-tree-vs-lsm-tree-upon-arrival-modern-storage-hardware-built)
- [LSM-Trees, NVMe SSDs, and Modern Storage Realities](https://dev.to/lovestaco/lsm-trees-nvme-ssds-and-modern-storage-realities-5cgd)
- [LSM-Trees vs B-Trees: Which Side of the Disk You Tax](https://dev.to/gxqwb_ai/lsm-trees-vs-b-trees-which-side-of-the-disk-you-tax-4b14)
- [Database Internals Ch. 2 — B-Tree Basics (noahtigner.com)](https://noahtigner.com/articles/database-internals-chapter-2/)
- [B-trees and data organization (YouTube)](https://www.youtube.com/watch?v=-FzLvbCYL0o)

## Footnotes
[^1]: Bayer, R., and E. M. McCreight. 1972. "Organization and maintenance of large ordered indices." *Acta Informatica* 1, no. 3 (September): 173-189. The original B-Tree paper; source of the k/2k node-capacity convention and the leaf/nonleaf underflow handling described under "Counting Keys" and "B-Tree Node Merges."
[^2]: Comer, Douglas. 1979. "Ubiquitous B-Tree." *ACM Computing Survey* 11, no. 2 (June): 121-137. Source of this section's title and the historical note that many B-Tree variants existed by 1979.
[^3]: Knuth, Donald E. 1998. *The Art of Computer Programming, Volume 3* (2nd Ed.): *Sorting and Searching*. Boston: Addison-Wesley Longman. Cited for BST/AVL-Tree/2-3-Tree background and the "multiway trees" terminology for high-fanout trees.
[^4]: Knuth, Donald E. 1997. *The Art of Computer Programming, Volume 1* (3rd Ed.): *Fundamental Algorithms*. Boston: Addison-Wesley Longman. Cited for the constant-factor/logarithm-base complexity argument.
[^5]: Sedgewick, Robert, and Kevin Wayne. 2011. *Algorithms* (4th Ed.). Boston: Pearson. Cited for the binary search tree node-invariant discussion.
[^6]: Nievergelt, J. 1974. "Binary search trees and file organization." *Proceedings of 1972 ACM-SIGFIDET workshop*, 165-187. Cited for why BSTs' maintenance costs make them impractical as on-disk structures.
[^7]: Larrivee, Steve. 2015. "Solid State Drive Primer." *Cactus Technologies* (blog), February 9, 2015. Source of the SSD cell/string/array/page/block/plane/die hierarchy (Figure 2-5).
[^8]: Cesati, Marco, and Daniel P. Bovet. 2005. *Understanding the Linux Kernel* (3rd Ed.). Sebastopol: O'Reilly Media, Inc. Cited for the block device abstraction.
[^9]: Goossaert, Emmanuel. 2014. "Coding For SSDs." *CodeCapsule* (blog), February 12, 2014. Cited for SSD random-vs-sequential latency nuance (prefetching, parallelism).
[^10]: Graefe, Goetz. 2011. "Modern B-Tree Techniques." *Foundations and Trends in Databases* 3, no. 4 (April): 203-402. Cited for the N-keys/N+1-pointers convention and for referring to B+-Trees as the modern default design.
[^11]: Nichols, Ann Eljenholm. 1966. "The Past Participle of 'Overflow:' 'Overflowed' or 'Overflown.'" *American Speech* 41, no. 1 (February): 52-55. The book's own (wry) citation for the term "overflowed" describing a full node.

## Claude's pick — what I'd flag as most important
- The seeks-vs-comparisons distinction (same logarithmic complexity, two different bases, two very different real-world costs) is the single most practically useful idea in this chapter — it's the reasoning tool for evaluating any tree-shaped index's real-world performance, not just B-Trees.
- The split/merge algorithms (4 steps and 3 steps respectively) are worth being able to reproduce from memory — they recur, with variations, through the rest of Part I.
- The "high fanout + low height" design goal is a direct, traceable consequence of block-granularity disk I/O, not an arbitrary convention — and that derivation (not just the conclusion) is what makes the first-principles breakdown's SSD caveat make sense.

## Related
- Previous: [[Chapter 1 - Introduction and Overview]]
- Next: [[Chapter 3 - File Formats]]
- MOC: [[Database Internals - MOC]] *(to be built after all chapters)*
- Cheat Sheet: [[Database Internals - Cheat Sheet]]
