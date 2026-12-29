---
title: "Chapter 3 — Data Structures"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 3
tags: [book-notes, algorithms, algorithm-design-manual]
status: done
---

# Chapter 3 — Data Structures

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 3, "Data Structures," pp. 65–101 (Part I, "Practical Algorithm Design"). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

> [!summary] One-line takeaway
> Every abstract data type (container, dictionary, priority queue) can be built on either a contiguous structure (array-family) or a linked structure (pointer-family), and the entire chapter is really a running cost/benefit ledger between the two — arrays win on random access, cache locality, and space; linked/tree/hash structures win on flexible insertion, deletion, and ordered traversal — so picking a data structure means first naming exactly which operations your program needs fast, then shopping that ledger, as both war stories (triangle-strip peeling and DNA dictionary lookup) ultimately demonstrate by replacing one "obviously fine" structure after another until the operation that actually dominates runtime got fast enough.

## Why this matters
This chapter is the toolbox the rest of the book assumes you already own. Nearly every later catalog algorithm (graph traversal, sorting, dynamic programming, computational geometry) is described in terms of "maintain a dictionary of X" or "use a priority queue to track Y" — so if you don't have a fluent mental cost-table for arrays vs. linked lists vs. BSTs vs. hash tables vs. priority queues, you can't tell whether a described algorithm's claimed running time is actually achievable, or what changes if you swap the backing structure. The chapter's own framing is explicit: changing a data structure is like an organ transplant — it doesn't change whether the "patient" (program) is correct, only how well it performs, and the single highest-leverage design decision you make before writing any code is picking the right implementation for the operations you'll actually call.

## Direct quotes from the source
> [!quote] On why data structures matter
> "Changing a data structure in a slow program can work the same way an organ transplant does in a sick patient."

> [!quote] On the two structural families
> "Data structures can be neatly classified as either contiguous or linked, depending upon whether they are based on arrays or pointers."

> [!quote] On balance over optimality
> "Picking the wrong data structure for the job can be disastrous in terms of performance. Identifying the very best data structure is usually not as critical, because there can be several choices that perform similarly."

> [!quote] On the shape of good algorithm design
> "Building algorithms around data structures such as dictionaries and priority queues leads to both clean structure and good performance."

> [!quote] On hashing's reach
> "The three most important algorithms at [Yahoo], he said, were hashing, hashing, and hashing." — attributed by Skiena to Udi Manber.

> [!quote] On the "String 'em Up" war story's closing moral
> "We isolated a single operation... that was being performed repeatedly and optimized the data structure we used to support it... In algorithms, as in life, persistence usually pays off."

## The chapter in full (so you never need to go back to the source)

### 1. Contiguous vs. linked data structures (3.1)
Every data structure in this chapter is built from one of two physical families:
- **Contiguous** structures (arrays, matrices, heaps, hash tables) live in one unbroken slab of memory, so an element's address can be computed directly from its index.
- **Linked** structures (lists, trees, graph adjacency lists) live in separate memory chunks tied together by pointers.

**3.1.1 Arrays** — fixed-size records addressable by index, like houses numbered along a street. Advantages: constant-time indexed access, no space wasted on bookkeeping, and excellent memory locality (iterating a contiguous array is cache-friendly). The core weakness is fixed size — but **dynamic arrays** solve this by doubling capacity whenever the array fills: allocate a new array of size `2m`, copy everything over, free the old one. The elegant result is that although any single doubling costs `O(m)`, the *total* copying cost across `n` insertions is still `O(n)` — each of the `n` elements is recopied on average only about twice, since half the elements never move after being inserted, a quarter move once, an eighth move twice, and so on, a geometric series bounded by `2n`. This is the book's first worked example of **amortized analysis**: no single operation is guaranteed fast, but the *total* cost over a long sequence is.

**3.1.2 Pointers and linked structures** — a pointer holds the memory address of a data chunk. The book's C review shows the canonical singly-linked list node:
```c
typedef struct list {
    item_type item;   /* data item */
    struct list *next; /* point to successor */
} list;
```
Every linked structure needs (a) a data field, (b) at least one pointer field to another node, and (c) a head pointer so the structure is reachable at all. The book gives recursive C implementations for `search_list` (reduce to searching a smaller list, base case = empty list returns `NULL`), `insert_list` (allocate a node, splice it in at the head in O(1) — no traversal needed since order doesn't matter), and deletion, which is trickier: you must first find the *predecessor* of the node to delete (via a `predecessor_list` recursive walk), then splice around the target node and free it, with special-case handling when the head itself is deleted.

**3.1.3 Comparison** — linked lists win on never overflowing short of true memory exhaustion, simpler insert/delete, and cheaper moves of large records (swap pointers, not data); arrays win on space (no pointer overhead), random access, and cache/memory locality. Both families are also **recursive objects**: chopping the first element off a list leaves a smaller list (true of strings too — removing a character leaves a shorter string); splitting an `n`-element array at position `k` leaves two smaller arrays of size `k` and `n-k` — the insight that underlies quicksort and binary search.

> **Take-Home Lesson (book's own):** Dynamic memory allocation provides us with flexibility on how and where we use our limited storage resources.

### 2. Stacks and queues (3.2)
A **container** retrieves items independent of their content — only *insertion order* matters.
- **Stack**: last-in-first-out (LIFO). Operations `Push(x,s)` and `Pop(s)`. Trivial and fast to implement; the right default container when retrieval order genuinely doesn't matter (e.g., batch job processing). LIFO shows up naturally in recursive algorithm execution (the call stack) and everyday life (a subway car, a refrigerator).
- **Queue**: first-in-first-out (FIFO). Operations `Enqueue(x,q)` and `Dequeue(q)`. Trickier to implement than a stack, but the fair choice whenever minimizing *maximum* waiting time matters (average waiting time is identical for FIFO vs. LIFO). Queues are the data structure that drives breadth-first search in graphs (Chapter 5).

Both can be implemented with either an array or a linked list; which is better depends on whether an upper bound on container size is known in advance.

### 3. Dictionaries (3.3)
A **dictionary** retrieves items *by content* (key), not by insertion order. Core operations: `Search(D,k)`, `Insert(D,x)`, `Delete(D,x)`; many implementations also support `Max`/`Min` and `Predecessor`/`Successor` (useful for sorted traversal).

The chapter's two "Stop and Think" exercises build the cost tables every later chapter leans on:

| Dictionary operation | Unsorted array | Sorted array |
|---|---|---|
| Search | O(n) | O(log n) |
| Insert | O(1) | O(n) |
| Delete | O(1)* | O(n) |
| Successor / Predecessor | O(n) | O(1) |
| Minimum / Maximum | O(n) | O(1) |

(*) Deletion from an unsorted array is O(1) via a trick: overwrite the deleted slot with the *last* element and shrink the count, instead of shifting everything down.

| Dictionary operation | Singly unsorted | Doubly unsorted | Singly sorted | Doubly sorted |
|---|---|---|---|---|
| Search | O(n) | O(n) | O(n) | O(n) |
| Insert | O(1) | O(1) | O(n) | O(n) |
| Delete | O(n)* | O(1) | O(n)* | O(1) |
| Successor | O(n) | O(n) | O(1) | O(1) |
| Predecessor | O(n) | O(n) | O(n)* | O(1) |
| Minimum | O(n) | O(n) | O(1) | O(1) |
| Maximum | O(n)* | O(n)* | O(1)* | O(1) |

The asterisks hide the chapter's real lesson: deletion from a *singly*-linked list is slow (O(n)) because, even with a pointer `x` to the node to delete, you need its *predecessor* to re-link around it, and a singly-linked list can't look backward — you must re-walk from the head. Doubly-linked lists fix this in O(1). Similarly, `Maximum` can be made O(1) on a singly-linked list by maintaining a cached tail pointer and paying its maintenance cost out of each O(n) deletion's already-linear budget — a clean example of amortized bookkeeping ("charge the cost to an operation that's already linear, and get a related operation for free").

> **Take-Home Lesson (book's own):** Data structure design must balance all the different operations it supports. The fastest data structure to support both operations A and B may well not be the fastest structure to support either operation A or B alone.

### 4. Binary search trees (3.4)
The motivating gap: sorted arrays give fast search (binary search, O(log n)) but slow update (O(n) insert/delete); unsorted doubly-linked lists give fast update (O(1)) but slow search (O(n)). A **binary search tree (BST)** — a "linked list with two pointers per node" — aims to get both.

A **rooted binary tree** is either empty, or a root node plus a left and right rooted binary subtree. A **BST** labels each node `x` so that every key in `x`'s left subtree is `< x` and every key in its right subtree is `> x`.

**3.4.1 Implementing BSTs** — the book's C structure:
```c
typedef struct tree {
    item_type item;      /* data item */
    struct tree *parent;  /* pointer to parent */
    struct tree *left;    /* pointer to left child */
    struct tree *right;   /* pointer to right child */
} tree;
```
- **Search** recurses left or right depending on the comparison, running in `O(h)` where `h` is tree height:
```c
tree *search_tree(tree *l, item_type x)
{
    if (l == NULL) return(NULL);
    if (l->item == x) return(l);
    if (x < l->item)
        return( search_tree(l->left, x) );
    else
        return( search_tree(l->right, x) );
}
```
- **Minimum/Maximum**: the minimum is always the leftmost descendant (follow `left` pointers until `NULL`); the maximum is the rightmost descendant.
- **Traversal**: an **in-order traversal** (recurse left, process node, recurse right) visits every BST's nodes in sorted order automatically — a direct consequence of the labeling invariant. Pre-order (process-then-recurse) and post-order (recurse-then-process) exist too, but matter more for expression trees than search trees.
- **Insertion** recursively walks to the unique `NULL` pointer where the key belongs and splices a new node in there — the search and the insertion point are found in the same pass, in `O(h)`.
- **Deletion** has three cases: a leaf is simply unlinked; a node with one child is replaced by that child; a node with two children is **relabeled with its in-order successor's key** (the leftmost node of its right subtree), reducing the problem to deleting a node with at most one child. Every deletion costs at most two `O(h)` searches plus constant-time pointer surgery.

**3.4.2 How good are BSTs?** All three core operations cost `O(h)`. The best case is a perfectly balanced tree, `h = ⌈log n⌉`. But insertion order fully determines shape — inserting already-sorted keys produces a degenerate, linear-height "tree" (effectively a linked list), giving `O(n)` operations. The saving grace: averaged over all `n!` possible insertion orders, the expected height is `O(log n)` with high probability — an early example of **randomization** paying off, the same underlying idea that makes quicksort fast on average.

**3.4.3 Balanced search trees** — rather than hope for a lucky insertion order, **balanced BSTs** (red-black trees, splay trees, etc., detailed in the data-structures catalog) actively rebalance after every insertion/deletion, guaranteeing `h = O(log n)` always, so every dictionary operation is `O(log n)` worst-case. The chapter's practical advice: treat balanced trees as a black box you can safely assume gives `O(log n)` whenever you need one in an algorithm-analysis argument.

> **Take-Home Lesson (book's own):** Picking the wrong data structure for the job can be disastrous in terms of performance. Identifying the very best data structure is usually not as critical, because there can be several choices that perform similarly.

A **"Stop and Think: Exploiting Balanced Search Trees"** exercise shows three different `O(n log n)` sorting strategies that fall out purely from the dictionary black box: (1) insert everything, then do one in-order traversal; (2) insert everything, then repeatedly call `Minimum`/`Successor`; (3) insert everything, then repeatedly call `Minimum`/`Delete`. Each does `n` operations at `O(log n)` each — the lesson being that once you have a black-box balanced dictionary, many algorithms become nearly free to derive.

### 5. Priority queues (3.5)
A **priority queue** generalizes sorting to a stream of items arriving over time: `Insert(Q,x)`, `Find-Minimum(Q)`/`Find-Maximum(Q)`, `Delete-Minimum(Q)`/`Delete-Maximum(Q)`. It's far cheaper to insert a late-arriving job into a priority queue than to re-sort the whole collection from scratch each time. The book's analogy: a person's mental "list" of dating prospects, keyed by attractiveness, where dating = repeatedly extracting the current maximum, re-evaluating, and reinserting with a revised score.

The "Stop and Think" cost table for three naive backing structures:

| Priority queue operation | Unsorted array | Sorted array | Balanced tree |
|---|---|---|---|
| Insert | O(1) | O(n) | O(log n) |
| Find-Minimum | O(1)* | O(1) | O(1)* |
| Delete-Minimum | O(n) | O(1) | O(log n) |

(*) The trick making `Find-Minimum` O(1) *everywhere*: cache a pointer/index to the current minimum, updated in O(1) on every insert (only check whether the new item beats the cached minimum) and refreshed via an honest linear/logarithmic re-scan folded into the cost of each already-linear/logarithmic `Delete-Minimum`.

> **Take-Home Lesson (book's own):** Building algorithms around data structures such as dictionaries and priority queues leads to both clean structure and good performance.

The best general-purpose priority queue implementation, the **heap**, is deferred to Section 4.3 in the context of heapsort; the full catalog of priority queue implementations is in Section 12.2.

### 6. War Story: Stripping Triangulations (3.6)
**The problem**: 3D graphics hardware renders triangulated surfaces fastest when triangles are grouped into **strips** of adjacent triangles (sharing edges), since each new triangle in a strip needs only one new vertex transmitted instead of three. Minimizing the number of strips needed to cover a triangle mesh (with OpenGL's constraint that strips alternate left-right turns) is modeled as a graph problem: build a **dual graph** with one vertex per triangle and an edge between every pair of adjacent triangles; partitioning the mesh into the fewest strips corresponds to covering this dual graph with the fewest vertex-disjoint paths. A single perfect strip covering everything would be a **Hamiltonian path** — but Hamiltonian path is NP-complete, so the team targeted heuristics instead of an exact algorithm.

Two heuristics were compared:
- **Naive**: start anywhere and walk left-right until the strip dies (hits the mesh boundary or a visited triangle). Fast, simple, no quality guarantee.
- **Greedy**: at each step, peel off whichever *remaining* strip is the longest. More likely to minimize total strip count, though — as with Chapter 1's greedy heuristics — greedy isn't provably optimal here either (an early strip choice can fragment triangles that would have formed a longer strip later).

The performance bottleneck was finding the longest remaining strip fast after each peel. A naive re-walk from every triangle after each peel costs `O(kn)` per strip (`k` = average strip length) and `O(n²)` overall — unusably slow on real meshes of tens of thousands of triangles. The fix was a combined data structure:
- A **bounded-height priority queue** (an array of buckets, since strip lengths are capped by hardware at 256) kept the longest remaining strip always at the top, letting priorities be *reduced* efficiently as peeling shortened other candidate strips.
- A **dictionary** mapping each triangle to its current position in that priority queue let the program quickly find and update the right queue entry whenever a peeled strip invalidated other strips' lengths.

With this combined structure, runtime dropped to `O(n·k)`, several orders of magnitude faster than the naive `O(n²)`. On real test meshes, the greedy heuristic beat the naive one by roughly 10%–50% in total strip cost (remarkable, since the theoretical ceiling on any such improvement is about 66.6%).

**Lessons drawn explicitly by the book**: on large real datasets, only near-linear algorithms are viable at all; choosing the right data structure is usually *the* key lever for getting there; and smart heuristics (like greedy) tend to measurably beat naive ones, but by how much can only be determined empirically.

### 7. Hashing and strings (3.7)
A **hash function** maps keys to integers so that an array lookup (constant time, given an index) can double as a dictionary lookup by *content*. The book's own string-hashing scheme treats a string's characters as "digits" in a base-α number system (α = alphabet size), producing one huge integer identifier per string, which is then reduced mod `m` (the table size — ideally a large prime not close to a power of two) to pick a slot, "like a roulette wheel" spinning around a circumference-`m` wheel before settling into a bin.

**3.7.1 Collision resolution** — two keys will eventually hash to the same slot no matter how good the function is.
- **Chaining**: each of the `m` table slots holds a linked list of all items hashing there. Search/insert/delete reduce to the linked-list versions; if keys distribute uniformly, each list holds about `n/m` items.
- **Open addressing**: the table stores elements directly (no buckets); on collision, **sequential probing** tries the next open slot. Deletion is the hard case — removing an element can break the probe chain for items inserted after it, forcing re-insertion of everything in the run that follows the hole.

Expected-time costs for chaining with doubly-linked lists (worst case in parentheses in the source table): Search `O(n/m)` expected / `O(n)` worst; Insert and Delete `O(1)` both; the traversal-style operations (Successor, Predecessor, Min, Max) are `O(n+m)` either way, since hashing destroys sort order.

**3.7.2 Efficient string matching via hashing — Rabin-Karp.** The naive substring-search algorithm overlays the pattern at every text position and checks character-by-character: `O(nm)` worst case (`n` = text length, `m` = pattern length). **Rabin-Karp** instead hashes the pattern once and compares it against the hash of every length-`m` window of the text, falling back to an explicit `O(m)` character check only when hashes match (collisions should be rare, so this check is cheap on average). The trick that makes this fast rather than merely clever: the hash function is built so that sliding the window one position forward updates the hash in **constant time** rather than recomputing it from scratch —
```
H(S, j+1) = α·(H(S, j) − α^(m-1)·char(s_j)) + char(s_(j+m))
```
— subtract off the outgoing character's weighted contribution, shift everything up one "digit" by multiplying by `α`, and add in the incoming character. Taking this mod a reasonably large prime `M` keeps hash values small; the expected false-collision rate is about `1/M`, so choosing `M ≈ n` or larger makes spurious matches rare in practice. This gives Rabin-Karp an *expected* `O(n+m)` running time — a genuine randomized algorithm, not a worst-case guarantee.

**3.7.3 Duplicate detection via hashing.** Hashing generalizes far past dictionary lookup — the book calls out three applications: (1) **near-duplicate document detection** (hash each document to one integer; only documents sharing a hash need an expensive direct comparison) — cheap for exact duplicates, but any single-character edit changes the whole hash; (2) **partial-copy / plagiarism detection** (hash every overlapping length-`w` window of every document, so a shared substring of length `w` between two documents shows up as a hash collision — choose `w` long enough that an accidental match is implausible; a practical trick to control the resulting table's size is only keeping a well-chosen subset of these window hashes, e.g. multiples of 100); (3) **commitment / tamper-evidence** (in a sealed-bid auction, each party submits a hash of their bid before the deadline and the real bid after — any post-deadline tampering changes the hash and gets caught; this is a cryptographic hashing use case, distinct from the earlier, non-adversarial uses). The chapter's framing: hashing routinely turns otherwise `Θ(n log n)` or `Θ(n²)` problems into linear expected-time ones, even though its *worst-case* bounds (if an adversary chose the inputs) remain poor.

### 8. Specialized data structures (3.8)
Beyond the generic structures above, specialized data structures exist for structured object types, each covered in depth in the later catalog:
- **String data structures** — arrays of characters by default; **suffix trees/arrays** preprocess a string to make repeated pattern-matching queries fast (catalog Section 12.3).
- **Geometric data structures** — points and polygons (a polygon as an ordered array of boundary vertices); **kd-trees** and similar structures organize points/regions by spatial location for fast geometric search (catalog Section 12.6).
- **Graph data structures** — typically adjacency matrices or adjacency lists; the choice materially shapes which graph algorithms are efficient (Chapter 6, catalog Section 12.4).
- **Set data structures** — a dictionary supports fast membership queries; alternatively a **bit vector** (boolean array, one bit per universe element) is compact and fast for small universes (catalog Section 12.5). The **union-find** structure for maintaining disjoint set partitions is deferred to Section 6.1.3.

### 9. War Story: String 'em Up (3.9)
**The problem**: for **sequencing by hybridization (SBH)**, a proposed DNA-sequencing technique, the team needed to generate all length-`2k` strings consistent with a known set of length-`k` substrings of some unknown target DNA string `S`. The brute approach: concatenate every pair of known `k`-strings (`O(n²)` pairs) and check that every length-`k` window straddling the join point is itself a known valid substring — this check is the inner-loop bottleneck, run `k-1` times per concatenation.

This war story is structured as an escalating sequence of dictionary implementations, each one replaced once profiling showed it was the bottleneck:
1. **Binary search tree** — `O(log n)` string comparisons per lookup, each comparison itself `O(k)`, giving `O(k log n)` per check. Looked "pretty good" on paper. In practice: too slow past string lengths of ~2,000 characters; blows past 2 days of runtime by 4,096–8,192 characters.
2. **Hash table** — `O(k)` per lookup (no `log n` factor). About 10x faster than the BST in practice, but still hit a wall around 4,000 characters — because each of the roughly `k` straddling checks per concatenation still independently costs `O(k)`, even though consecutive checks (e.g. testing `BCDE` right after `ABCD`) differ from each other by only one character.
3. **Suffix tree** — exploits exactly that adjacency: following one pointer from a string to its longest proper suffix gets you to the right spot to test the next, overlapping, one-character-shifted query in **constant** time per subsequent check. Much faster — but a naive suffix tree needs `Θ(n²)` space (a path of length `k` for every suffix of length `k`), so it ran out of memory past ~2,000 characters.
4. **Compressed suffix tree** — represents long paths implicitly by referencing back into the original string instead of storing every character node explicitly, bringing space down to linear. This finally worked, scaling cleanly to strings of length 65,536 with no incident.

The book's own measured runtimes (seconds) make the escalation concrete: at string length 2,048, binary tree ≈ 11,442s vs. hash table ≈ 942s vs. suffix tree ≈ 554s vs. compressed suffix tree ≈ 39s; the binary tree exceeds two days past 4,096 characters while the compressed suffix tree handles 65,536 characters in well under a minute.

**The explicit moral**: isolate the single operation that dominates your program's runtime (here: dictionary string search, called deep inside nested loops), and iteratively upgrade *just* that data structure — profiling first, understanding *why* the current structure's assumptions break down, and only reaching for a fancier structure (suffix tree, then compressed suffix tree) once the simpler one's specific weakness is identified. "In algorithms, as in life, persistence usually pays off."

### 10. Chapter notes and exercises (3.10)
The book's own "Chapter Notes" cite: [ESV96] for the triangle-strip optimizer ("stripe") described in the war story; [SWA03] for hashing-based plagiarism detection; [CK94] and [PL94] as surveys of algorithmic issues in DNA sequencing by hybridization; [MS95a] for the team's own interactive SBH work reported in the second war story; and Knuth [Knu98] for more sophisticated open-addressing probe schemes than simple sequential probing.

The exercise set (3-1 through 3-25, plus implementation and interview problems) is grouped by theme: *Stacks, Queues, and Lists* (balanced-parentheses checking, reversing a linked list, shrinking dynamic arrays without ruining amortized cost); *Trees and Other Dictionary Structures* (O(1)-worst-case dictionaries over a bounded integer universe, overhead-fraction analysis of tree node layouts, modifying balanced trees so Successor/Predecessor become O(1), concatenating two BSTs in O(h)); *Applications of Tree Structures* (bin-packing heuristics, range-minimum queries, partial-sum structures — early hints at segment-tree/Fenwick-tree-style ideas); *Implementation Projects* (benchmarking several dictionary implementations on a real word-counting task; breaking Caesar shift ciphers); and *Interview Problems* (reversing a linked list without recursion, finding a linked list's middle node, comparing two binary trees for structural identity, converting a BST to a linked list).

## Core concepts (quick-scan version)

| Concept | Key fact |
|---|---|
| Contiguous vs. linked | Arrays/matrices/heaps/hash tables are contiguous; lists/trees/graphs are linked via pointers |
| Dynamic arrays | Doubling capacity gives amortized O(1) insertion despite each doubling costing O(m) |
| Amortized analysis | Total cost over n operations can be O(n) even when individual operations occasionally cost more |
| Arrays' edge | Constant-time indexed access, no pointer overhead, excellent cache locality |
| Linked lists' edge | Never "overflow" short of true memory exhaustion; O(1) splice-in insert/delete given the right pointer |
| Recursive objects | Lists, arrays, and strings are all recursively decomposable — basis for divide-and-conquer |
| Stack vs. queue | LIFO (push/pop) vs. FIFO (enqueue/dequeue); same average wait, different max wait |
| Dictionary ops | Search, Insert, Delete (+ Min/Max, Predecessor/Successor for sorted traversal) |
| Unsorted vs. sorted array dictionary | Unsorted: fast update, slow search/traversal. Sorted: reverse tradeoff (binary search) |
| Singly- vs. doubly-linked dictionary | Singly-linked Delete needs a predecessor walk — O(n); doubly-linked Delete is O(1) |
| Binary search tree | O(h) search/insert/delete; h = height; best case O(log n), worst case O(n) (sorted-order insertion) |
| BST deletion, 2-child case | Relabel node with its in-order successor, then delete that (≤1-child) node instead |
| Random BST height | Averaged over all n! insertion orders, expected height is O(log n) with high probability |
| Balanced BSTs | Actively rebalance to guarantee O(log n) height always (red-black trees, splay trees) |
| Priority queue ops | Insert, Find-Min/Max, Delete-Min/Max |
| Find-Minimum trick | Cache the current minimum; update in O(1) on insert; re-derive on delete, folded into delete's own cost |
| Triangle-strip war story | Priority queue + dictionary combo cut runtime from O(n²) to O(n·k) |
| Hash function | Maps keys (e.g. strings, base-α digit encoding) to table-slot integers via mod m |
| Collision resolution | Chaining (array of linked lists) vs. open addressing (sequential probing in-place) |
| Rabin-Karp | Rolling hash gives O(1) hash update per shifted window — expected O(n+m) string matching |
| Hashing applications | Near-duplicate detection, partial-copy/plagiarism detection via windowed hashes, tamper-evident commitments |
| String 'em Up war story | BST → hash table → suffix tree → compressed suffix tree, each swap driven by profiling |
| Specialized structures | Suffix trees/arrays (strings), kd-trees (geometry), adjacency lists/matrices (graphs), bit vectors (sets) |

## Explain it simply (the Feynman test)
Imagine you're organizing a box of index cards. If you just dump them loose in the box (an **unsorted array**), adding a new card is instant — toss it in — but *finding* one means checking every card. If instead you keep them in strict alphabetical order (a **sorted array**), finding a card is fast (flip straight to roughly the middle, then narrow down — binary search), but inserting a new one means re-shuffling every card after it to make room.

A **linked list** is like a treasure-hunt chain: each card has a sticky note pointing to where the *next* card physically is. Cards can live anywhere in the room — adding or removing one is just re-taping a note — but to find card #500 you must walk the whole chain from the start, one note at a time, and there's no way to "jump to the middle."

A **binary search tree** is the clever hybrid: cards are taped into a branching family tree where "smaller" always goes left and "bigger" always goes right. You get the fast lookup of sorted order (branch left/right like a yes/no guessing game) *and* fast insertion (just tape the new card onto whatever branch dead-ends where it belongs) — as long as the tree doesn't grow lopsided. If you happen to add cards in already-sorted order, though, every new card goes on the same side, and you end up with a long droopy vine instead of a bushy tree — back to linear search. **Balanced trees** are the fix: they quietly re-tape branches after each change so the tree never gets too lopsided.

A **hash table** skips organizing by comparison entirely: it runs each card's label through a formula that spits out a shelf number, and drops the card straight onto that shelf. Looking a card up means running the same formula and checking that one shelf — no searching at all, unless two different labels happen to land on the same shelf (a **collision**), in which case that shelf just holds a short list you check by hand.

**Rabin-Karp** is the same shelf-number trick applied to *finding a short phrase inside a long essay*: instead of comparing the phrase against every possible starting position letter-by-letter, you compute a "shelf number" for the phrase and for every same-length window of the essay — and cleverly, sliding the window one letter over only costs a tiny constant-time update to the old window's number, not a full recompute. You only do the slow letter-by-letter check on the rare occasions two shelf numbers actually match.

Both war stories are the same story told twice: you picked a data structure that seemed reasonable, it worked fine at small scale, then it hit a wall — and the fix was never "write cleverer code," it was "swap in a data structure whose cost profile actually matches what your program is hammering on repeatedly."

## First-principles breakdown

**Claim 1: the "best" data structure doesn't exist in the abstract — only the best structure *for a given set of required operations* exists.**
1. *Plain statement*: whether an array, linked list, BST, or hash table is "better" depends entirely on which operations (search, insert, delete, min/max, ordered traversal) your program actually calls, and how often.
2. *Fundamentals it depends on*: every structure in this chapter trades off *some* operation's speed for another's — this isn't an accident or a current engineering limitation, it's structural (e.g., contiguous memory enables O(1) indexing but forces O(n) mid-array insertion; pointer-chasing enables O(1) splicing but forecloses binary search).
3. *Empirical evidence*: the book's own cost tables make this precise and comparative — unsorted array flips every cost relative to sorted array; singly- vs. doubly-linked lists differ *only* in Delete and Maximum, because that's precisely where "can't look backward" bites.
4. *Rebuild*: before choosing a structure, write down the actual multiset of operations your algorithm calls and roughly how many times each is called; the structure that minimizes total cost against *that* profile is correct, even if it's "worse" on some operation you never call.
5. *Hidden assumption / boundary*: this reasoning assumes you know your operation profile in advance. When you don't (e.g., a general-purpose library container), balanced BSTs or dynamic arrays are reasonable "good enough everywhere" defaults — exactly why they're the ones usually built into standard libraries.

**Claim 2: a sequence of operations can have an acceptable *total* cost even when some individual operations in that sequence are expensive — this is what "amortized" means, and it's a genuinely different claim from "fast in the worst case."**
1. *Plain statement*: dynamic array doubling, and the "charge a cheap operation's bookkeeping to an already-expensive neighboring operation" tricks (Maximum on singly-linked lists; Find-Minimum on priority queues) all produce structures where *any single* operation can occasionally take O(n), but *n* operations in sequence still only cost O(n) total, not O(n²).
2. *Fundamentals*: this works because the "expensive" cases are rare and get proportionally rarer, or structurally tied to work that was going to be paid for anyway (array doubling happens at geometrically increasing intervals; a tail-pointer refresh piggybacks on an already-linear deletion).
3. *This is structural, not a trick specific to arrays*: the exact same reasoning pattern (geometric decay of "how often does the expensive case recur") appears in both the dynamic-array doubling proof and the recopying-cost proof — both sum a series like `Σ n/2^i` that converges to a small constant multiple of `n`.
4. *Rebuild*: to show an amortized bound, you don't need every operation to be individually fast — you need to show that the *total* "expensive work" across the whole sequence is bounded by a constant times the sequence length, often via exactly this kind of geometric-series argument, or by a "potential/credit" argument (pre-pay for future expensive operations during the cheap ones).
5. *Boundary*: amortized guarantees say nothing about any *single* operation's worst case — a system with a hard real-time deadline on every individual call (not just the average) cannot rely on amortized analysis alone; it needs a genuinely worst-case-bounded structure (e.g., a balanced tree instead of hoping for a lucky insertion order).

## Visual representation

```mermaid
flowchart LR
    subgraph Contiguous["Contiguous (array-family)"]
        A1["Array<br/>O(1) index access"]
        A2["Dynamic array<br/>amortized O(1) insert"]
        A3["Sorted array<br/>O(log n) search"]
    end
    subgraph Linked["Linked (pointer-family)"]
        L1["Singly-linked list<br/>O(1) insert, O(n) delete*"]
        L2["Doubly-linked list<br/>O(1) insert/delete"]
        L3["Tree / graph adjacency<br/>pointer-connected nodes"]
    end
    Contiguous -->|"wins: cache locality,<br/>space, random access"| Tradeoff{{"Pick by operation profile"}}
    Linked -->|"wins: flexible insert/delete,<br/>no overflow"| Tradeoff
```

```mermaid
flowchart TD
    Root["BST root: 5"] --> L["2<br/>(left subtree: all < 5)"]
    Root --> R["8<br/>(right subtree: all > 5)"]
    L --> L1["1"]
    L --> L2["3"]
    R --> R1["6"]
    R --> R2["9"]
    Root -.->|"insert 4: recurse right of 2,<br/>left of... lands as child of 3"| Note["O(h) search + splice-in"]
    Root -.->|"delete 5 (2 children):<br/>relabel with in-order successor (6),<br/>then delete 6 from right subtree"| Note2["reduces to ≤1-child deletion"]
```

```mermaid
flowchart LR
    K["Key string"] --> H["Hash function H(S) mod m"]
    H --> Slot0["Slot 0"]
    H --> Slot1["Slot 1: empty"]
    H --> Slot2["Slot 2: chain → [item A] → [item B]<br/>(collision, resolved by chaining)"]
    H --> Slot3["Slot 3"]
    style Slot2 fill:#f9c74f
```

## Worked example — built directly in your vault
Two real, runnable programs from this chapter are reproduced under `Examples/` in this source's folder:
- `Examples/bst.py` — a from-scratch binary search tree with `insert`, `search`, `delete` (handling all three deletion cases: leaf, one child, two children via in-order-successor relabeling), and an in-order `traverse` to confirm sorted output, following the book's Section 3.4.1 algorithms. Run with `python3 -I bst.py` in an empty scratch directory.
- `Examples/hash_table.py` — a hash table using chaining for collision resolution, implementing the book's own base-α polynomial string-hashing scheme from Section 3.7, plus the Rabin-Karp rolling-hash update formula from Section 3.7.2 for O(1)-per-shift substring search. Run with `python3 -I hash_table.py` in an empty scratch directory.

Both scripts were executed with `python3 -I` from `/tmp` (outside the vault, per sandboxing practice) and include an embedded `assert`-based self-check; see the handback report for verified real output.

## Real-world implementation guide
1. Before writing any code, list the *exact* operations your data will need (search? ordered iteration? arbitrary-position insert/delete? just insert-then-drain?) — this chapter's cost tables only help if you know what you're optimizing for.
2. Default to a dynamic array (or your language's standard growable-array type) unless you have a concrete reason not to — it wins on cache locality and space overhead for the overwhelmingly common case of "mostly append, mostly iterate."
3. Reach for a linked list only when you need O(1) insert/delete at a position you already hold a pointer/reference to, and you don't need random access or cache-friendly iteration (e.g., LRU-cache internals, intrusive kernel-style lists).
4. Reach for a balanced BST (or your standard library's ordered map/set) when you need *both* fast search/update *and* sorted-order iteration — don't hand-roll an unbalanced BST unless you can guarantee random insertion order.
5. Reach for a hash table/hash map when you need fast key lookup and don't care about sorted order — but budget for collision handling, and remember hashing's worst-case bounds are poor even though its *expected* behavior is excellent.
6. When a single operation dominates your program's hot path (profile first — don't guess), follow the "String 'em Up" escalation pattern: understand precisely *why* the current structure's assumption breaks down for your access pattern (e.g., "the next query differs from the last one by one character") before reaching for a fancier structure.
7. For any fixed-length pattern-matching-in-a-stream task, consider a rolling hash (Rabin-Karp-style) before a naive nested-loop scan — the constant-time window update is usually worth the modest complexity.

Checklist for this week:
- [ ] For one data-heavy module in a project you maintain, write down its actual operation profile (counts of search/insert/delete/iterate) and check whether the container type currently used is actually the cheapest fit.
- [ ] Run `Examples/bst.py` and `Examples/hash_table.py`, and manually trace one two-child BST deletion and one hash collision by hand against the printed output.
- [ ] Pick one place in your own code where you do repeated substring/window scanning (log parsing, text search, etc.) and sketch how a rolling hash would change its complexity.

## What the source doesn't tell you — community perspective
- **Arrays beat linked lists in practice by more than Big-O analysis alone suggests**, because of CPU cache behavior. Multiple 2026 technical write-ups benchmark this directly: a sequential array scan of a million integers can run roughly an order of magnitude faster than the theoretically-equivalent O(n) linked-list traversal, because contiguous memory lets the CPU prefetch whole 64-byte cache lines ahead of use, while linked-list nodes are scattered across the heap and each pointer dereference is a near-guaranteed cache miss ("pointer chasing"). ([Arrays vs Linked Lists: Why Big-O Alone Doesn't Explain the Tradeoff, DEV Community](https://dev.to/codeintuition/arrays-vs-linked-lists-why-big-o-alone-doesnt-explain-the-tradeoff-foa); [Why Arrays Beat Linked Lists on Cache Locality, TheLinuxCode](https://thelinuxcode.com/why-arrays-beat-linked-lists-on-cache-locality/))
- **This doesn't make linked structures obsolete** — they remain the right choice specifically when you need O(1) splice given an already-held node reference (LRU caches, allocator free lists, intrusive kernel lists) or when node addresses must stay stable as the structure mutates, a property arrays don't offer. ([Arrays vs Linked Lists: Why the Textbook Winner Loses on Real Hardware, DEV Community](https://dev.to/vahid_aghajani_60ce9dbec9/arrays-vs-linked-lists-why-the-textbook-winner-loses-on-real-hardware-34fj))
- **Rabin-Karp's real modern niche isn't single-pattern search** (where KMP or Boyer-Moore are typically preferred) **— it's multi-pattern and structural matching**: because the rolling-hash update is pure arithmetic, Rabin-Karp generalizes cleanly to checking a window against a *large set* of pattern hashes simultaneously (useful for dictionary/multi-pattern search), 2-D pattern matching in grids/images, and content-defined chunking in deduplicating storage systems like rsync — applications the book's single-pattern presentation doesn't surface. ([Rabin-Karp and Rolling Hashes, Fermi wiki](https://fermi.ai/wiki/cs-algo-rabin-karp); [Rabin-Karp Algorithm, CRV Science](https://crvscience.com/wiki/rabin-karp-algorithm))
- **Skiena's own course materials show this chapter's content is split across three separate lecture sessions** in his Stony Brook course (Topic 4: Elementary Data Structures; Topic 5: Dictionaries; Topic 6: Hashing) — useful context if the single-chapter pace feels dense, since the author himself teaches it over three class periods, not one. ([Skiena's Algorithms lecture videos, Stony Brook CSE](https://www3.cs.stonybrook.edu/~skiena/373/videos/))

## Deeper commentary — how this applies to your setup specifically
The most transferable move in this chapter isn't any one data structure — it's the discipline both war stories model: name the single operation that's actually in your hot loop, then shop *only* that operation's cost across structures, upgrading in small, profiling-justified steps rather than guessing upfront which "fancy" structure you'll need. In practice this means resisting the urge to reach for a hash table or a balanced tree by default "because it's fast" — a plain dynamic array is very often both simpler and, thanks to cache locality, genuinely faster for operations it supports well (sequential scan, append, bulk iterate). The amortized-analysis habit from dynamic arrays (and the Find-Minimum/Maximum caching tricks) is also worth internalizing as a general debugging lens: if a structure in your own code has one operation that looks suspiciously expensive, check whether its cost can be amortized against — or piggybacked onto — an operation that's already paying for a full pass anyway.

## In your own words (fill this in yourself)
Before moving on, write 2-4 sentences here summarizing this unit from memory, without looking back at the sections above. Self-generated recall is the single strongest retention technique — stronger than re-reading or highlighting.

## Practical / actionable takeaways
- [ ] Before picking a data structure, write down the exact operations (and rough call frequency) your code needs — then pick the structure that's cheapest against *that* profile, not the "obviously good" default.
- [ ] Default to dynamic arrays for most general storage; reach for linked lists only when you need O(1) splice at an already-held pointer.
- [ ] Use a balanced BST (or your language's ordered map) when you need both fast search/update *and* sorted iteration; never hand-roll an unbalanced BST unless insertion order is guaranteed random.
- [ ] Use a hash table for fast unordered key lookup, but budget explicitly for collision handling (chaining vs. open addressing) rather than assuming it away.
- [ ] When a specific operation dominates a hot path, profile first, then escalate data structures one justified step at a time — as the "String 'em Up" war story does (BST → hash table → suffix tree → compressed suffix tree).
- [ ] Consider a rolling hash (Rabin-Karp-style) for any repeated fixed-width substring/window scan instead of a naive nested-loop re-scan.

## Questions / things to decide for your own vault
- Do you want a cross-chapter "data structure cost-table" reference note that merges this chapter's dictionary/priority-queue tables with the heap (Ch. 4) and graph representation (Ch. 6) tables as they get built, so you have one canonical lookup table instead of scattering tables per chapter?
- The two war stories in this chapter both follow an identical "profile → identify bottleneck → upgrade structure → repeat" loop — worth a standalone "debugging via data structure escalation" note once a few more war stories from later chapters are captured, to see if the pattern holds book-wide?

## Practice
- Exercises: [[Chapter 3 - Exercises]] · Answers: [[Chapter 3 - Exercises - Answers]]
- Quiz: [[Chapter 3 - Quiz]] · Answers: [[Chapter 3 - Quiz - Answers]]
- First-principles assignments: [[Chapter 3 - First-Principles Assignments]] · Answers: [[Chapter 3 - First-Principles Assignments - Answers]]
- Flashcards for this unit are in the source-wide deck, tagged `#flashcards/algorithm-design-manual/ch3` — see [[The Algorithm Design Manual - Flashcards]]

## Video
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook CSE 373, 2016 & 2020)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — this chapter's material spans Topic 4 ("Elementary Data Structures"), Topic 5 ("Dictionaries"), and Topic 6 ("Hashing"), each with both a 2016 in-class recording and a 2020 Zoom recording, taught by the book's own author using the book's own slides.

## Sources (external, beyond the original material)
- [Arrays vs Linked Lists: Why Big-O Alone Doesn't Explain the Tradeoff (DEV Community)](https://dev.to/codeintuition/arrays-vs-linked-lists-why-big-o-alone-doesnt-explain-the-tradeoff-foa) — benchmarked cache-locality argument for why arrays beat lists in practice beyond asymptotic complexity.
- [Arrays vs Linked Lists: Why the Textbook Winner Loses on Real Hardware (DEV Community)](https://dev.to/vahid_aghajani_60ce9dbec9/arrays-vs-linked-lists-why-the-textbook-winner-loses-on-real-hardware-34fj) — real-hardware measurements plus the stable-reference case for linked structures.
- [Why Arrays Beat Linked Lists on Cache Locality (TheLinuxCode)](https://thelinuxcode.com/why-arrays-beat-linked-lists-on-cache-locality/) — cache-line/prefetcher mechanics underlying the array advantage.
- [Rabin-Karp and Rolling Hashes (Fermi algorithms wiki)](https://fermi.ai/wiki/cs-algo-rabin-karp) — modern framing of Rabin-Karp's multi-pattern-matching strength.
- [Rabin-Karp Algorithm (CRV Science)](https://crvscience.com/wiki/rabin-karp-algorithm) — applications beyond single-pattern search (2-D matching, content-defined chunking).
- [Skiena's Algorithm Design lecture videos (Stony Brook University)](https://www3.cs.stonybrook.edu/~skiena/373/videos/)

## Footnotes
The book's own "Chapter Notes" (p. 98) cite real external sources directly relevant to this chapter's content:
- [ESV96] — describes the triangle-strip optimizing program ("stripe") used in the War Story: Stripping Triangulations.
- [SWA03] — hashing techniques for plagiarism detection, referenced in Section 3.7.3.
- [CK94] and [PL94] — surveys of algorithmic issues in DNA sequencing by hybridization, the domain of the War Story: String 'em Up.
- [MS95a] — the author's own detailed writeup of the interactive SBH work reported in that war story.
- Knuth [Knu98] — *The Art of Computer Programming*, cited for more sophisticated open-addressing probe schemes than the simple sequential probing covered here.

## Claude's pick — what I'd flag as most important
- The **amortized-analysis argument for dynamic arrays** is the chapter's single most reusable mental tool — it's the same "sum a geometric series of decreasing-probability expensive events" pattern that recurs throughout algorithm analysis, and it resolves the apparent paradox of "this operation is sometimes O(n), yet the structure is still considered efficient."
- The **"String 'em Up" war story's escalation ladder** (BST → hash table → suffix tree → compressed suffix tree) is the best single illustration in the book so far of *how* to actually improve a slow program's data structure in practice: profile, understand the specific bottleneck's cause, and upgrade incrementally rather than jumping straight to the fanciest available structure.
- **Rabin-Karp's rolling hash** is worth knowing cold — the O(1)-per-shift update trick generalizes far beyond substring search (duplicate detection, content-defined chunking, multi-pattern matching), making it one of the highest-leverage small ideas in the whole chapter.

## Related
- Previous: [[Chapter 2 - Algorithm Analysis]]
- Next: Chapter 4, "Sorting and Searching" (built by a parallel agent)
- MOC: [[The Algorithm Design Manual - MOC]] (not yet built)
