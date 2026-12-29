---
title: "Chapter 6.2 — B-Trees"
book: "[[Algorithms, 4th Edition - MOC|Algorithms, 4th Edition]]"
chapter: 6.2
tags: [book-notes, algorithms, context, data-structures]
status: done
---

# Chapter 6.2 — B-Trees

> [!cite] Source reference
> *Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne. Chapter 6 "Context," "B-trees," pp. 866–874. Source: user's uploaded PDF.

> [!summary] One-line takeaway
> B-trees extend the 2-3 tree (Section 3.3) into a multiway balanced tree tuned to the size of a disk page or web page, guaranteeing that searching or inserting into a symbol table with trillions of items costs only about four or five probes — a result the book calls "remarkable" and genuinely counterintuitive.

## Why this matters
Search is a fundamental operation on huge data sets, and B-trees (invented by Bayer and McCreight in 1970) are still the basis of most modern database and file-system indexes. This section shows how the in-memory balanced-tree ideas of Chapter 3 scale to external storage, where the dominant cost is not comparisons but *page accesses* ("probes").

## Direct quotes from the source
> [!quote] On the external-search cost model
> "We use the term page to refer to a contiguous block of data and the term probe to refer to the first access to a page... Our goal is to develop search implementations that use a small number of probes to find any given key."

> [!quote] On the B-tree's defining structural property
> "A B-tree of order M (where M is an even positive integer) is a tree that either is an external k-node... or comprises internal k-nodes... having the following structural properties: every path from the root to an external node must be the same length (perfect balance); and k must be between 2 and M−1 at the root and between M/2 and M−1 at every other node."

> [!quote] On the headline performance result
> "A search or an insertion in a B-tree of order M with N items requires between log_M N and log_(M/2) N probes — a constant number, for practical purposes... when M is 1,000, the height of the tree is less than 4 for N less than 62.5 billion."

> [!quote] On the implications
> "Would you have guessed that you can develop a search implementation that can guarantee a cost of four or five probes for search and insert in files as large as you can reasonably contemplate needing to process?"

## The chapter in full (so you never need to go back to the source)

### 1. Motivation and cost model
Ordinary balanced search trees (Section 3.3) assume the whole structure fits in addressable memory. When data lives on disk or across the web, the dominant cost is **page accesses**, not comparisons: a "page" is a contiguous block of data (a disk block, a file, a web page), and a "probe" is the first access to a page (subsequent accesses to an already-loaded page are cheap). The book deliberately avoids pinning down exact page sizes or probe-vs-local-access cost ratios (typically on the order of 100–10,000×), because the algorithms aren't sensitive to the exact value within that range.

### 2. B-tree structure
A **B-tree of order M** generalizes 2-3 trees: choose an even parameter M, and build multiway trees where every node has at most M−1 key-link pairs and at least M/2 key-link pairs (the root is allowed to have as few as 2). "B-tree of order 4" ≈ 2-3 trees; "B-tree of order 6" has 3-, 4-, and 5-nodes. Key design choices:
- **Internal nodes** hold copies of keys paired with links to subtrees — used only to guide search.
- **External nodes** hold the actual client data (the real keys, with no duplication elsewhere).
- A **sentinel key** (less than all real keys) seeds the root, simplifying the code so every search has a well-defined starting point.
- The symbol table never contains duplicate keys, but internal nodes freely hold *copies* of keys purely to guide search — much like an index at the back of a book pointing into chapters, without literally containing the chapters' content.

**Formal definition**: a B-tree of order M is a tree that is either an external k-node, or comprises internal k-nodes (each with k keys and k links to subtrees for the k intervals the keys delimit), with every root-to-external-node path the same length (**perfect balance**), and k between 2 and M−1 at the root, M/2 and M−1 elsewhere.

### 3. Search and insert
**Search**: start at the root; at each internal node, find the interval containing the search key and follow the corresponding link; terminate at an external node — search hit if the key is there, miss otherwise. (The book always searches all the way to an external node, even though a copy might be matched earlier in an internal node, because this simplifies extending to a full ordered symbol table, and because it's rare for large M anyway.)

**Insert**: recursively insert the new key at the bottom (an external node). If that node overflows (becomes an M-node, one too many), it **splits**: the top M/2 keys move to a new node, and the split propagates upward — the parent gains a new key-link pair for the new sibling, and if the parent itself now overflows, it splits too, recursively up to the root. If the root splits, a brand-new root is created with 2 children — this is the one case the tree's height actually grows, and it's why the root is allowed to have as few as 2 key-link pairs (just below the uniform M/2 minimum of other nodes) while everything else stays perfectly balanced.

### 4. Representation — the Page API
The book encapsulates node representation behind a `Page<Key>` API: `Page(boolean bottom)` creates/opens a page; `close()` writes it back out if needed; `add(Key)`/`add(Page)` insert into external/internal pages respectively; `isExternal()`, `contains(Key)`, `next(Key)` (which subtree could contain the key), `isFull()`, and the workhorse `split()`, which moves the top half of a full page's entries to a new page and returns it. This separation lets the same `BTreeSET` logic work whether `Page` is backed by an in-memory `BinarySearchST` (Exercise 6.15), a local file, or even a web page (Exercise 6.19) — the book deliberately keeps these representation details out of the main text to emphasize the B-tree concept's generality.

### 5. The `BTreeSET` algorithm (Algorithm 6.12)
```
contains(h, key):
    if h.isExternal(): return h.contains(key)
    return contains(h.next(key), key)

add(key):   // at the root
    put(root, key)
    if root.isFull():
        lefthalf = root; righthalf = root.split()
        root = new Page(false)
        root.put(lefthalf); root.put(righthalf)

add(h, key):   // recursive, for non-root
    if h.isExternal(): h.put(key); return
    next = h.next(key)
    put(next, key)
    if next.isFull(): h.put(next.split())
    next.close()
```
`contains()` is a direct binary-ish traversal; `add()` inserts recursively at the bottom then checks for and resolves overflow on the way back up — directly analogous to 2-3 tree insertion, generalized to M-way.

### 6. Performance (Proposition B)
A search or insertion in a B-tree of order M with N items costs between log_M(N) and log_(M/2)(N) probes — a *constant* for practical M (the proof follows from every interior node having between M/2 and M−1 links, since nodes only grow via splitting a full node). For M = 1000, the tree's height is under 4 for N up to 62.5 billion items — i.e., **four or five probes total** regardless of how astronomically large the data set is, within any practically achievable range. Keeping the root in fast/internal memory saves one more probe in practice, and it's naturally the most frequently accessed node anyway (so virtual-memory caching tends to keep it resident even without special handling).

### 7. Space usage
Since pages are guaranteed at least half full, B-trees use up to roughly double the theoretically minimal space for keys, plus link overhead. For random keys, A. Yao proved (1979) that the average node holds about M·ln(2) keys — meaning roughly 44% of allocated space goes unused on average, a cost considered acceptable given the probe-count guarantee it buys.

### 8. Variants
The book briefly notes two families of B-tree variants: (1) those that pack more references per internal node to increase branching factor and flatten the tree further, and (2) those that improve space efficiency by combining underfull nodes with siblings *before* splitting (the "B\*-tree" sibling-split heuristic explored in Exercise 6.20). Both are engineering refinements on the same core idea, tuned to specific devices/applications.

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Page / probe | A page is a contiguous external block; a probe is the first access to it — the cost unit for external search |
| B-tree of order M | Multiway tree, M/2 to M−1 key-link pairs per node (root: 2 to M−1); perfectly balanced |
| Internal vs external nodes | Internal = key copies + subtree links (routing only); external = actual client data |
| Sentinel key | A key less than all others, seeded at the root to simplify search's starting condition |
| Insert via split | Overflow at the bottom propagates upward via splitting M-nodes into two (M/2)-nodes |
| Proposition B | `log_M N` to `log_(M/2) N` probes — effectively constant (4-5 probes) for huge N when M is large |
| Space usage | ~2x the theoretical minimum in the worst case; ~44% unused space on average for random keys (Yao, 1979) |
| Real-world use | Basis of most modern database and filesystem indexes since the 1970s |

## Explain it simply (the Feynman test)
Imagine a library so enormous that just walking to a single shelf takes real time — you want to find any book by walking to as few shelves as possible. A B-tree is like organizing the library in a very wide, very shallow hierarchy: the first shelf you check doesn't hold books, it holds a list of signs like "A-M this way, N-Z that way" pointing you toward a much narrower range. Each sign-shelf you check narrows your search drastically — not down to two choices (like a simple binary tree), but down to one of hundreds of choices at once, because each shelf can hold hundreds of signs. Because each step eliminates so much, you reach the actual book after only four or five shelf-visits, even if the library has billions of books. The "signs" are the internal nodes (copies of keys, just for routing); the actual books are in the external nodes (the real data).

## First-principles breakdown
**Claim: B-trees guarantee ~4-5 probes regardless of how huge N is.**
1. *Plain statement*: if each step down the tree can eliminate not just half the remaining possibilities (as in a binary tree) but a much larger fraction — say, 999/1000 — then you need far fewer steps to narrow billions of items down to one.
2. *Fundamentals it depends on*: the branching factor M must be reasonably large (hundreds to thousands), and — crucially — each node, however many keys it holds, still costs only ONE probe to access, regardless of M. This is the key fact that makes B-trees different from a plain binary search tree: in a binary tree, increasing branching factor doesn't help because each node only ever has 2 children; in a B-tree, the branching factor can be tuned to match the page size for free, since reading the whole page costs the same one probe whether it holds 2 entries or 999.
3. *Ground truth*: `log_M(N)` shrinks dramatically as M grows, because the logarithm's base directly divides the exponent — going from base 2 to base 1000 doesn't just "help a bit," it reduces the required depth by roughly a factor of `log(1000)/log(2) ≈ 10×`.
4. *Rebuild*: because a probe's cost is dominated by the "first access to a block" overhead (e.g., disk seek time, network round-trip) rather than by how much data that block contains once it's loaded, there's essentially no extra marginal cost to making each node hold hundreds of keys instead of 2 — so you should make M as large as the page size allows, and the resulting tree height collapses to a handful of levels.
5. *Boundary*: this advantage specifically exploits the gap between "cost to access a new page" (high) and "cost to scan within an already-loaded page" (low). If that gap shrinks — e.g., on a system where random access to any byte is uniformly fast (as with modern RAM, or very fast SSDs/NVMe) — the benefit of maximizing M shrinks correspondingly, and a flatter in-memory structure (or even just a large M-ary tree without the "page" framing) may be nearly as good without the B-tree's specific split/merge machinery.

## Visual representation

```mermaid
flowchart TD
    Root["Root (* K)\nsentinel key + internal keys"] --> N1["* D H\n(internal 3-node)"]
    Root --> N2["K Q U\n(internal 3-node)"]
    N1 --> E1["* B C\n(external)"]
    N1 --> E2["D E F\n(external)"]
    N1 --> E3["H I J\n(external)"]
    N2 --> E4["K M N O P\n(external)"]
    N2 --> E5["Q R T U\n(external)"]
    N2 --> E6["W X Y\n(external)"]
```

```mermaid
flowchart LR
    Full["Full external node\n(M entries, overflowed)"] -->|split| Half1["Bottom M/2 entries\n(stays in place)"]
    Full -->|split| Half2["Top M/2 entries\n(new sibling page)"]
    Half1 --> Parent["Parent gets new\nkey-link pair for sibling"]
    Half2 --> Parent
    Parent -->|"if parent also overflows"| Propagate["Split propagates upward,\npossibly creating a new root"]
```

## Worked example — built directly in your vault
Built a working, in-memory B-tree `SET` implementation in [`BTreeSET.java`](<Examples/BTreeSET.java>), following the book's `Page`/`BTreeSET` design (`Page` backed by a simple sorted array rather than a real disk file, per Exercise 6.15's suggestion of using `BinarySearchST`), with `BTreeDemo.java` inserting 5,000 random keys, confirming `contains()` finds every inserted key and correctly rejects keys never inserted, and reporting the tree's height (which stays small and roughly constant as N grows, rather than growing with N, demonstrating Proposition B's effect even with the small order M=4 used here for the demo).

**A real bug was caught and fixed during verification**: the first implementation used each child's *current* minimum key as the routing threshold the parent stores for it, directly mirroring what seemed like the obvious approach. This broke the moment a key smaller than a child's recorded threshold was later inserted into a *sibling* that had split off from it — the recorded threshold went stale, and `addChild`'s search for where to insert a new sibling (by comparing the sibling's min key against existing, possibly-stale thresholds) placed the new sibling at the *wrong position* in the parent, corrupting routing for later searches. Minimizing a random failing test case down to a 10-key insertion sequence pinpointed it. The fix: track *which child index just split* and insert its new sibling immediately after that index directly — never by re-deriving position from a (possibly stale) key comparison, since position-0 in particular is a catch-all whose recorded key is never trustworthy as a true lower bound. This is effectively the real reason the book itself uses a fixed, never-updated sentinel key rather than tracking each node's literal minimum.

## Real-world implementation guide
You will almost never hand-implement a B-tree in application code — every mainstream relational database (PostgreSQL, MySQL/InnoDB, SQLite) and most filesystems (NTFS, ext4's htree, APFS) use B-tree or B+-tree variants internally for their indexes. The practical skill is recognizing *when* B-tree-style indexing is the right tool and configuring it correctly:
1. Any time you add a database index, you are asking the database to build and maintain a B-tree (or B+-tree) behind the scenes — understand that this is what "CREATE INDEX" is actually doing.
2. The book's M/page-size relationship maps directly to a database's "page size" tuning parameter (often 4KB–16KB) — larger pages mean a larger effective M and a shallower tree, at the cost of more wasted space per page when underfull.
3. Remember Yao's ~44% average space utilization result when estimating index storage overhead — a B-tree index is never going to be "100% full" on average, and that's by design, not a flaw.

Checklist:
- [ ] Look up which storage engine your current project's database uses and confirm it uses a B-tree/B+-tree index structure (true of virtually all relational databases).
- [ ] If you've ever manually chosen or tuned a database page size, connect that choice back to this section's M-vs-probe-count tradeoff.

## What the source doesn't tell you — community perspective (2024–2025)
- **Real database systems almost universally use B+-trees, not plain B-trees** — a close variant (not covered explicitly as distinct in this section) where *all* data lives in the leaves (identical in spirit to this section's "external nodes holding all client data"), and leaves are additionally linked together in a sorted chain, enabling fast sequential range scans — this is standard in PostgreSQL, MySQL/InnoDB, and most filesystems' B-tree indexes.
- **Modern SSD/NVMe storage has changed some of the original cost-model assumptions**: the original B-tree motivation (minimize probes to a slow spinning disk) is less dominant on fast flash storage, but B-trees remain standard anyway because they still minimize *total I/O volume* and support efficient range queries and ordered iteration — properties hash indexes don't provide (see [Chapter 3.4 - Hash Tables](<Chapter 3.4 - Hash Tables.md>) for the hashing vs. ordered-structure tradeoff discussed there).
- **LSM-trees (log-structured merge-trees)** have emerged as a popular alternative to B-trees for write-heavy workloads (used in Cassandra, RocksDB, LevelDB) — B-trees are still generally preferred for read-heavy or balanced workloads, since LSM-trees trade some read performance for much better write throughput; this tradeoff is a major topic in modern database-systems literature not covered at all in this 2011-era edition of the book.

## Deeper commentary — how this applies to your setup specifically
Every time you've used a database index, you've relied on exactly this algorithm (or its B+-tree cousin). Understanding Proposition B's "4-5 probes for billions of items" result gives you real intuition for why database index lookups feel instant even against enormous tables, and why a *missing* index on a large table causes a full linear table scan — the same `O(N)` vs. `O(log_M N)` gap this section formalizes.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Recognize that "add a database index" means "ask the database to build and maintain a B-tree/B+-tree."
- [ ] Understand why larger node fan-out (M) directly reduces tree height, and why this specifically pays off when per-page access cost dominates over within-page scan cost.
- [ ] Remember Yao's ~44% average space-utilization result as a sanity check when reasoning about index storage overhead.
- [ ] Distinguish B-trees (what this section covers) from B+-trees (what most real systems actually use) when reading database internals documentation.

## Questions / things to decide for your own vault
- Do you want a dedicated "database internals" cross-reference note linking this section to the (separately existing, in this vault) *Database Internals* book notes on B-trees/B+-trees and LSM-trees, since both sources cover closely related material from different angles?

## Practice
- Exercises: [[Chapter 6.2 - Exercises]] · Answers: [[Chapter 6.2 - Exercises - Answers]]
- Quiz: [[Chapter 6.2 - Quiz]] · Answers: [[Chapter 6.2 - Quiz - Answers]]
- First-principles assignments: [[Chapter 6.2 - First-Principles Assignments]] · Answers: [[Chapter 6.2 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithms-4e/ch6-2` — see [[Algorithms, 4th Edition - Flashcards]]

## Sources (external, beyond the original material)
No external citations needed beyond the book's own text and generally well-known facts about modern database B+-tree/LSM-tree usage referenced above.

## Footnotes
No numbered endnotes in the book's own back matter correspond specifically to this section.

## Claude's pick — what I'd flag as most important
- Proposition B's result (constant ~4-5 probes regardless of N, for practical M) is one of the most genuinely surprising, memorable results in the whole book — worth internalizing as the canonical example of "exploit the gap between probe cost and local-access cost."
- The internal/external node split (routing-only copies vs. actual data) is the conceptual key that makes the whole structure work, and it's the same idea behind every real B+-tree database index you'll ever use.

## Related
- Previous: [[Chapter 6.1 - Event-Driven Simulation]]
- Next: [[Chapter 6.3 - Suffix Arrays]]
- MOC: [[Algorithms, 4th Edition - MOC]]
