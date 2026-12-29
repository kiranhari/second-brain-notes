---
title: "Grokking Algorithms - Flashcards"
tags: [book-notes, algorithms, flashcards]
---

# Grokking Algorithms — Flashcards

Spaced-repetition deck for this source, using the **Obsidian Spaced Repetition** plugin syntax (`st3v3nmw/obsidian-spaced-repetition`). This is a community plugin you install yourself: Settings → Community plugins → Browse → search "Spaced Repetition." This file is plain Markdown and is readable/usable without the plugin too.

## Chapter 1 — Introduction to Algorithms

#flashcards/grokking-algorithms/ch1

What is the precondition binary search requires of its input list?::The list must already be sorted.

What does binary search return if the target item is not found?::`None` (null) — in the book's Python code.

Binary search running time, in Big O notation::O(log n)

Simple (linear) search running time, in Big O notation::O(n)

What is the maximum number of guesses binary search needs for a number between 1 and 100?::7 guesses

log₂ 8 = ?::3, because 2³ = 8

What does Big O notation actually measure?::How the number of operations an algorithm performs grows as input size grows — not elapsed seconds.

Is Big O notation a best-case, average-case, or worst-case measure (as used in this chapter)?::Worst-case — it describes the most operations an algorithm could ever need, regardless of what happens on any one lucky run.

List the five common Big O run times from fastest to slowest.::O(log n), O(n), O(n log n), O(n²), O(n!)

What is the Big O running time of brute-force traveling salesperson (checking every city ordering)?::O(n!) — factorial time

In the binary search code, what does the line `mid = (low + high) // 2` compute?::The index of the middle element of the current search range (`low` to `high`).

What happens to binary search's step count when the input list size doubles?::It increases by only **one** step (because log₂ grows extremely slowly).

What happens to simple search's step count when the input list size doubles?::It roughly **doubles** too (linear growth).

What is the key difference between how Big O treats "15x faster at n=100" vs. "33 million times faster at n=1 billion" in the Bob/NASA example?::A speed ratio measured at one input size does not transfer to another input size when the two algorithms belong to different Big O classes (here, O(n) vs. O(log n)).

What real-world constraint breaks binary search's O(log n) guarantee even on sorted data?::Lack of O(1) random access to arbitrary indices — e.g., data on a linked list or sequential-access medium, where reaching the "middle" itself costs O(n).

What Python standard-library module implements binary search (so you rarely hand-roll it)?::`bisect` (e.g., `bisect.bisect_left`)

## Chapter 2 — Selection Sort

#flashcards/grokking-algorithms/ch2

What is the Big O running time of reading an element by index from an array?::O(1) — random access, direct index arithmetic.

What is the Big O running time of inserting into the middle of an array?::O(n) — every subsequent element must shift down.

What is the Big O running time of inserting at a known node in a linked list?::O(1) — only if you already hold a direct reference to that node.

What is the Big O running time of reading an arbitrary element from a linked list?::O(n) — must walk sequentially from the head; no random access.

Why are arrays used more often than linked lists in practice, beyond random access?::CPU caching: contiguous array elements let the CPU prefetch nearby data via cache lines; linked list nodes are scattered, defeating prefetching.

What is selection sort's overall Big O running time?::O(n²) — an O(n) scan for the smallest remaining element, repeated n times.

Why does selection sort's average per-pass scan of 1/2×n elements still collapse to O(n²), not O(n²/2)?::Big O notation discards constant multiplicative factors (like 1/2) since they don't change the growth-rate family.

Is selection sort adaptive to already-sorted input?::No — `find_smallest` always scans every remaining element with no early exit, so it does identical work regardless of input order.

What specific advantage does selection sort have over insertion sort despite both being O(n²)?::Selection sort does only n−1 writes/swaps total (vs. up to n(n−1)/2 for insertion sort) — useful on write-costly media like flash/EEPROM.

Why can't binary search run in true O(log n) time on a linked list, even if sorted?::Binary search needs O(1) random access to the midpoint of any remaining range; reaching a linked list's midpoint requires an O(n) walk.

What real-world data structure does the chapter's "array of 26 linked lists" (bucketed by first letter) foreshadow?::A hash table (ch. 5) — a trivial hash function (first letter) bucketing into chained linked lists.

What two things must be true for an array's insert to be cheap (O(1)) rather than costly?::Adding at the end with free contiguous space available (amortized O(1)); otherwise it's O(n) (shifting) or requires a full reallocation+copy.

What is the exact (non-asymptotic) comparison-count formula for selection sort on n elements?::n(n−1)/2 — the literal count; O(n²) is its asymptotic growth classification, not a literal operation count.

## Chapter 3 — Recursion

#flashcards/grokking-algorithms/ch3

What is recursion, as the book defines it?::A function that calls itself.

Every recursive function has two parts — name them.::The base case (stops recursion) and the recursive case (calls itself again).

What happens if a recursive function has no base case (or an unreachable one)?::It recurses indefinitely; in Python this eventually raises `RecursionError: maximum recursion depth exceeded`.

What two operations does a stack data structure support?::Push (insert on top) and pop (remove/read the top).

What is the call stack?::The stack a computer automatically uses to track in-progress function calls, each with its own saved local variables.

When function A calls function B, what happens to A while B runs?::A is paused in a partially completed state; its variables stay stored on the call stack until B returns and A resumes.

In the `fact(3)` trace, do `fact(3)`, `fact(2)`, and `fact(1)` share one `x` variable?::No — each call has its own separate copy of `x` in its own stack frame; one call can't read another's copy.

According to the chapter (quoting Leigh Caldwell), what is recursion's real benefit?::A performance gain for the *programmer* (clarity), not necessarily for the *program* — loops can be faster.

In the book's opening "look for key in nested boxes" example, where does the recursive version's "pile of boxes to search" actually get tracked?::Implicitly, on the call stack itself — each paused recursive call represents one unfinished box search.

What is the practical cost of relying on the call stack for deep recursion?::Memory: every unfinished call keeps its own stack frame alive, and a very tall stack can use a lot of memory.

What two fixes does the chapter name for a recursive function whose stack gets too tall?::Rewrite it to use a loop instead, or use tail recursion (an advanced, language-dependent technique).

Does Python (CPython) perform tail-call optimization?::No — even a tail-recursive function still allocates a new stack frame per call in standard Python.

What is Python's default recursion depth limit?::1000 frames (`sys.getrecursionlimit()`), which untrusted/unbounded-depth recursion can exceed.

## Chapter 4 — Quicksort

#flashcards/grokking-algorithms/ch4

What are the two steps of divide and conquer (D&C)?::(1) Figure out the base case, (2) divide or decrease the problem until it becomes the base case.

In the book's quicksort code, what element is chosen as the pivot?::The first element of the array (`pivot = array[0]`).

What is quicksort's base case?::An array with 0 or 1 elements — return it as-is.

What are quicksort's three steps?::(1) Pick a pivot, (2) partition into elements less-than and greater-than the pivot, (3) recursively call quicksort on both sub-arrays.

Quicksort's worst-case running time, in Big O::O(n²) — as slow as selection sort.

Quicksort's average-case running time, in Big O::O(n log n) — the same as its best case, when the pivot is chosen randomly.

What causes quicksort's worst case?::A pivot that's always the smallest or largest remaining element (e.g., first-element pivot on an already-sorted array), producing one empty sub-array per level.

In the chapter's call-stack analysis, how much work happens at every level of the call stack, regardless of partition balance?::O(n) — every remaining element gets compared against some pivot at every level it survives to.

Total quicksort running time formula, per the chapter::(height of the call stack) × (O(n) work per level).

Why is quicksort's average case also its best case?::A uniformly random pivot has a high probability of landing in a "good enough" central range on each call, keeping expected call-stack depth at O(log n).

What exception breaks quicksort's randomized-pivot fix?::An array where every element is identical — `less` absorbs everything regardless of which (identical) element is picked as pivot, still giving O(n²).

Why can quicksort be faster than merge sort in practice even though both can be O(n log n)?::Quicksort typically has a smaller constant factor and hits its average case (O(n log n)) far more often than its worst case (O(n²)).

What does Big O's hidden "constant factor" represent?::A fixed per-operation cost multiplying the growth-rate expression (e.g., `c * n log n`) that Big O notation itself discards.

When can you safely ignore the constant factor, and when can't you?::Safely ignored when comparing algorithms in *different* Big O classes (e.g., binary vs. simple search); NOT safely ignored when comparing algorithms in the *same* class (e.g., quicksort vs. merge sort).

What real-world sorting algorithm replaced plain quicksort as Python's and Java's default, and why?::Timsort — a stable, adaptive hybrid of insertion sort and merge sort that exploits already-sorted "runs" common in real-world data, avoiding quicksort's worst-case trap.

## Chapter 5 — Hash Tables

#flashcards/grokking-algorithms/ch5

What two requirements does a good hash function need to satisfy (per the book)?::It must be consistent (same input always gives the same output), and it should map different inputs to different outputs.

What two things combine to form a hash table?::A hash function and an array.

What is a hash table called in Python?::A dictionary (`{}`).

What is a collision in a hash table?::When two different keys get assigned to the same slot.

What collision-resolution method does Grokking Algorithms use?::Separate chaining — start a linked list at the colliding slot.

What is the load factor of a hash table?::Occupied slots ÷ total slots.

Per the book's rule of thumb, at what load factor should a hash table resize, and by how much?::Resize when load factor > 0.7; the rule of thumb is to double the array size.

What is a hash table's average-case running time for search, insert, and delete?::O(1) — constant time — for all three.

What is a hash table's worst-case running time for search, insert, and delete?::O(n) — linear time — for all three.

Why are hash tables called "the best of both worlds" versus arrays and linked lists?::They're as fast as arrays at search and as fast as linked lists at insert/delete, in the average case.

What mathematical principle guarantees that collisions can never be fully eliminated in a general-purpose hash table?::The pigeonhole principle — more possible keys than array slots means at least one slot must hold more than one key.

What is a "perfect hash function"?::A hash function that maps every key to its own unique slot with zero collisions — rare in practice, only feasible for a small, fixed, known key set.

Name three real-world use cases for hash tables given in the chapter.::Lookups/relationship modeling (phone book, DNS), duplicate detection (voting booth), and caching/memoization (Facebook page cache).

What collision-resolution strategy does Python's actual `dict` use (not the book's own method)?::Open addressing (probing other slots in the same array), not separate chaining.

What hash algorithm does CPython use for strings/bytes since 3.4, and why?::SipHash — a keyed, randomized hash function that defends against hash-flooding (HashDoS) attacks.

## Chapter 6 — Breadth-First Search

#flashcards/grokking-algorithms/ch6

A graph is made up of two fundamental components::nodes and edges

In a directed graph, if Alex → Rama, then Alex is Rama's::in-neighbor, and Rama is Alex's out-neighbor

Breadth-first search answers two question types: "is there a path from A to B?" and::"what is the shortest path from A to B?"

BFS explores a graph outward from the start node in expanding rings, checking all first-degree connections before any::second-degree connections

The data structure BFS uses to guarantee insertion-order processing is a::queue (FIFO)

A queue is::FIFO (first in, first out); a stack is LIFO (last in, first out)

The book implements a graph in Python as a::hash table (dict) mapping each node to a list of its out-neighbors

Without a `searched` set, BFS on a graph with a cycle will::loop infinitely, re-enqueueing the same nodes forever

BFS's running time is::O(V+E), where V is the number of vertices/nodes and E is the number of edges

Python's `collections.deque` supports `popleft()` in::O(1) time, versus `list.pop(0)` which is O(n)

An undirected graph has no arrows, and the relationship holds::in both directions — you just say "neighbor" instead of in/out-neighbor

BFS's shortest-path guarantee silently depends on every edge counting as exactly::one hop (an unweighted graph) — it breaks for weighted graphs, where Dijkstra's algorithm is needed instead

A tree is defined as a graph where::no edges ever point back (no cycles)

BFS was reinvented in 1959 by::Edward F. Moore to find the shortest path out of a maze

## Chapter 7 — Trees

#flashcards/grokking-algorithms/ch7

What is a rooted tree?::A tree with one designated node (the root) with no parent, from which all other nodes are reached; every other node has exactly one parent.

What property of trees lets traversal code skip "already visited" tracking?::Trees have no cycles and each node has only one parent, so the same node can never be reached twice.

What's the key difference between using BFS vs. DFS to traverse the same file-directory tree?::BFS queues a folder and finishes the current level first (goes wide); DFS enters a folder immediately upon finding it (goes deep) — same nodes visited, different order.

Why can't depth-first search guarantee a shortest path?::It descends fully into one branch before checking others, so it may find a farther match before ever checking a closer one on a different branch.

What is a binary tree?::A tree where every node has at most two children, called the left child and right child.

In the book's "tilt" example, why can 3 letters be encoded in 2 bits instead of 8?::2 bits give 4 possible combinations, enough to distinguish 3 symbols, versus ISO-8859-1's fixed 8-bit/256-character width.

What is the core idea of Huffman coding?::Build a binary tree from character frequencies so more-frequent characters get shorter variable-length binary codes, minimizing total encoded bits.

How do you read a code off a Huffman tree?::Start at the root; every left branch appends 0, every right branch appends 1; stop once you reach a letter (a leaf).

Why is the code `a=0, b=1, c=00` ambiguous?::`a`'s code (0) is a prefix of `c`'s code (00), so reading `001` could be "aab" or "cb" — you can't tell where one code ends and the next begins.

What three tree properties guarantee Huffman codes are unambiguous?::(1) Letters live only at leaf nodes, (2) there's a unique root-to-leaf path per leaf, (3) no cycles — guaranteeing no code is a prefix of another and decoding always terminates.

Why must the tree used for Huffman coding be rooted?::The decoder needs an unambiguous known starting point to begin walking from for each new symbol; a graph without a root gives no such guarantee.

Why does Huffman coding specifically use a binary tree?::Binary digits (0/1) map naturally to exactly two branch choices per node; a third child would leave its digit undefined.

What's the difference between ISO-8859-1 and UTF-8?::ISO-8859-1 is a fixed 8-bit encoding (256 characters); UTF-8 is a variable-length (1-4 byte) encoding implementing the broader Unicode standard.

How is a Huffman-encoded bitstream decoded, and why not by chunking?::One bit at a time, walking the tree from the root — chunking (e.g., every 8 bits) doesn't work because Huffman codes have variable lengths, unlike fixed-width ISO-8859-1.

Where does Huffman coding actually run in real-world software?::As the entropy-coding backend inside DEFLATE (ZIP, gzip, PNG, HTTP gzip) and JPEG/MP3 — almost always paired with another technique (like LZ77), rarely used standalone.

## Chapter 8 — Balanced Trees

#flashcards/grokking-algorithms/ch8

What is the one extra rule that turns a plain binary tree into a binary search tree (BST)?::Left child's value (and its entire subtree) is smaller than the node; right child's value (and its entire subtree) is bigger.

Why does inserting already-sorted values into a plain BST produce the worst case?::Every new value is bigger than everything inserted so far, so it always becomes the rightmost node's right child — the tree degenerates into a line with height O(n), functionally a linked list.

What single quantity determines a BST's search/insert performance?::Its height — the number of steps from root to the farthest node.

What is an AVL tree's balance factor, and what range is acceptable?::height(right subtree) − height(left subtree); acceptable range is −1, 0, or 1 — outside that range triggers a rotation.

How many rebalancing operations does an AVL tree need, at most, per insert?::Exactly one — because a single insert can only shift one ancestor's balance factor out of range, and fixing it restores the pre-insert subtree height.

What does a "rotation" do to a tree?::Locally rearranges a small cluster of nodes into a new shape that preserves BST ordering while reducing height (e.g. a 3-node line A→B→C becomes B as root with A and C as children).

What is the defining behavior of a splay tree?::Every time a node is accessed, it is rotated up to become the new root, so recently/frequently accessed nodes cluster near the top.

What performance guarantee do splay trees offer, and what's the catch?::Amortized O(log n) per search across a sequence of n searches (O(n log n) total) — but any single search can individually take O(n) time.

When are splay trees the right choice, and when are they the wrong choice?::Right choice: workloads with temporal locality (repeated/recent-access patterns, e.g. caching). Wrong choice: systems needing a hard per-operation latency guarantee, since individual ops aren't bounded.

What is a B-tree, structurally, compared to a binary tree?::A generalized BST where each node can hold multiple keys and have more than two children — specifically, children = keys + 1.

Why do B-trees pack many keys/children into each node instead of staying strictly binary?::To minimize disk seek time — once you've paid the cost of a seek, you might as well read a lot of data (many keys) in that one trip, which reduces the total number of seeks needed.

Why are B-trees (specifically B+-trees) the default index structure in relational databases?::Databases spend most of their time on disk I/O, and B-trees minimize the number of disk seeks per lookup by maximizing branching factor, keeping even billion-row indexes to just 3-4 levels.

What's the key tradeoff between AVL trees and red-black trees in practice?::AVL trees balance more strictly (faster lookups, more rotations on write); red-black trees balance more loosely (slightly slower lookups, fewer rotations on write) — making red-black the common choice in write-heavy general-purpose libraries (Java TreeMap, C++ std::map).

What's the shortest possible height for any BST, and why can't you beat it?::O(log n) — because a binary-branching structure can eliminate at most half the remaining nodes per level, the same halving logic as binary search.

## Chapter 9 — Dijkstra's Algorithm

#flashcards/grokking-algorithms/ch9

What problem does Dijkstra's algorithm solve that BFS cannot?::Finding the lowest-total-weight path in a weighted graph (BFS only guarantees fewest segments).

What are Dijkstra's algorithm's four steps, in order?::(1) Find the cheapest unprocessed node, (2) update/relax the costs of its out-neighbors, (3) repeat for every node, (4) reconstruct the final path from the parents table.

What is a weighted graph vs. an unweighted graph?::Weighted = every edge carries a number (cost); unweighted = every edge counts the same (BFS territory).

What does the `costs` table store in the book's implementation?::The current best-known cost from the start node to each node; unknown costs start at `math.inf`.

What does the `parents` table store, and why?::Which node to back-track through to reconstruct the shortest path once all costs are finalized.

Why can't a node be reconsidered after it's added to `processed`?::Because the algorithm's correctness invariant assumes a processed node's cost can never improve later — only true when all weights are non-negative.

Why does Dijkstra's algorithm break on negative-weight edges?::A node can be finalized (processed) at a cost that's later beaten by a path through a negative-weight edge, but the algorithm never revisits processed nodes, so it keeps the stale, wrong value.

What algorithm correctly handles negative-weight edges, per this chapter?::The Bellman–Ford algorithm (named but not implemented in this book).

Why are non-negative-weight cycles harmless to Dijkstra's algorithm?::Every additional loop around a non-negative cycle can only add cost, never reduce it, so looping is never advantageous.

Why is a reachable negative-weight cycle worse than just "an error" for shortest-path problems?::It makes "shortest path" to certain nodes undefined — you can always find a cheaper path by looping the negative cycle one more time, with no lower bound.

What is the running time of the book's own array-scan Dijkstra implementation, and why?::O(V²) — `find_lowest_cost_node` does a full O(V) scan, repeated once per processed node.

What running time does a heap/priority-queue-based Dijkstra achieve, and what's the tradeoff for implementing it?::O((V+E) log V); the tradeoff is needing lazy deletion since heaps don't support cheap arbitrary-entry updates.

How does A* improve on plain Dijkstra for single-source/single-target queries?::It adds a heuristic estimate of remaining distance (f = g + h), exploring toward the goal instead of uniformly in all directions, while still guaranteeing optimality if the heuristic never overestimates.

In the "trading for a piano" example, why does the final path skip Poster even though it was processed first (cheapest, $0)?::Being cheapest-and-processed-first only guarantees that node's own cost is optimal — it doesn't guarantee every other node's shortest path routes through it.

## Chapter 10 — Greedy Algorithms

#flashcards/grokking-algorithms/ch10

A greedy algorithm, as defined in this chapter, picks what kind of choice at each step?::The locally optimal choice — hoping it leads to a globally optimal solution.

In the classroom scheduling problem, which class is picked first?::The class that ends the soonest.

Is the classroom scheduling greedy algorithm exact or approximate?::Exact — it provably finds the globally optimal solution.

Why did greedily picking the most expensive item (the stereo) fail in the knapsack example?::It used all the capacity, leaving no room for the laptop + guitar, which together were worth more ($3,500 vs. $3,000).

What is the "power set" of n stations, and how many subsets does it contain?::Every possible subset of the n stations; it contains 2^n subsets.

What is the Big O runtime of brute-force set-covering (checking every subset)?::O(2^n).

What is the greedy set-covering algorithm's rule?::Repeatedly pick the station/set that covers the most states/elements not yet covered, until everything is covered.

What is the Big O runtime of the greedy set-covering algorithm?::O(n²), where n is the number of stations.

By what two criteria does the book say approximation algorithms are judged?::How fast they are, and how close they come to the optimal solution.

What does `states_needed & states_for_station` compute in the book's code?::A set intersection — the states that are both still needed and covered by this station.

The book names set-covering as what class of problem, deferring full explanation to Appendix B?::NP-hard.

What is the proven worst-case approximation bound for greedy set-covering (not stated numerically in the book itself)?::H(n) ≈ ln(n) + 0.577 times the optimal cover size (Chvátal, 1979).

What technique does the book defer to chapter 11 as the way to solve the knapsack problem exactly?::Dynamic programming.

Name the three NP-hard/NP-complete example problems Appendix B uses.::The set-covering problem, the traveling salesperson problem, and the Boolean satisfiability (SAT) problem.

## Chapter 11 — Dynamic Programming

#flashcards/grokking-algorithms/ch11

Dynamic programming is best defined as what?::A technique that solves a hard problem by breaking it into subproblems, solving each one exactly once, and building up a table (grid) of their solutions.

Why does dynamic programming give an exact answer to the 0/1 knapsack problem, unlike chapter 10's greedy approach?::It keeps the true best answer for every smaller subproblem (every item-count × capacity combination) rather than committing irreversibly to one choice early, the way greedy does.

In the knapsack DP grid, what do the rows and columns represent?::Rows = items; columns = knapsack capacities from 1 lb up to the maximum capacity.

What is the universal knapsack cell formula?::cell[i][c] = max(value without this row's item, value of this item + best value of the remaining capacity) — i.e. max(cell[i-1][c], values[i] + cell[i-1][c - weights[i]]).

In the book's guitar/stereo/laptop/4lb example, why does the laptop row's 4lb cell update from $3,000 to $3,500?::Because laptop ($2,000) + best value for the 1lb left over (guitar, $1,500, looked up from an earlier row) = $3,500, beating the stereo-only $3,000.

If you discover a new item after already building the knapsack grid, what does the book say you must do?::Add one new row using the same formula as every other row — you do NOT need to rebuild the whole grid from scratch.

Can an existing knapsack grid cell's value ever decrease when a new row (item) is added?::No — a cell's value can only stay the same or improve, never regress, since every row's formula is a max() against the prior best.

Can dynamic programming solve the fractional knapsack problem (partial items allowed)?::No — DP's grid can only represent whole take/skip decisions. The fractional knapsack problem is instead solved optimally by a greedy algorithm.

Why can't the standard knapsack DP grid handle the book's "Paris travel" item-dependency scenario?::Dynamic programming requires subproblems to be discrete and independent; here one item's effective cost depends on whether another item was already chosen, which the fixed-weight cell lookup can't represent.

What is the key difference between longest common substring and longest common subsequence?::Substring requires matching letters to be contiguous; subsequence only requires the same relative order, allowing gaps.

What is the longest-common-substring cell formula?::Match: cell[i][j] = cell[i-1][j-1] + 1. Mismatch: cell[i][j] = 0 (hard reset).

What is the longest-common-subsequence cell formula, and how does it differ from substring's?::Match: cell[i][j] = cell[i-1][j-1] + 1 (same as substring). Mismatch: cell[i][j] = max(cell[i-1][j], cell[i][j-1]) — no reset to zero, unlike substring.

Where does the final answer live in a longest-common-substring grid, vs. a knapsack grid?::Knapsack: always the last (bottom-right) cell. Longest common substring: the largest value anywhere in the grid, which may not be the last cell.

Name three real-world applications of dynamic programming the chapter explicitly cites.::Biologists comparing DNA strands via longest common subsequence; `diff`/git diff computing file differences; Levenshtein distance for spell-check and plagiarism/duplicate-content detection.

What two structural properties must a problem have for dynamic programming to apply (per the chapter's own recap)?::It must optimize something under a constraint, AND it must break into discrete subproblems that don't depend on each other.

## Chapter 12 — K-Nearest Neighbors

#flashcards/grokking-algorithms/ch12

K-nearest neighbors (KNN) classifies or predicts a new point by looking at its::k closest already-labeled neighbors in feature space

In KNN, classification means::majority vote among the k nearest neighbors' labels (a category)

In KNN, regression means::averaging the k nearest neighbors' numeric values (a number)

Why is the algorithm called "k"-nearest neighbors instead of "five"-nearest neighbors?::Because k can be any positive integer chosen by the user — 5 is just one example value

KNN measures "nearest" using the::Euclidean/Pythagorean distance formula: sqrt(sum of squared differences across features)

An ordered list of numbers representing an item (e.g. (2,2) for a fruit) is called a::vector

Cosine similarity differs from Euclidean distance by comparing::the angle between two vectors instead of their straight-line distance — more robust to one user rating everything consistently higher/lower

The book's bakery example predicts loaves to bake by averaging the::k=4 nearest past days' loaves-sold counts, giving 218.75 loaves

The two criteria the book names for picking good KNN features are::(1) features that directly correlate with the target, (2) features that don't have a hidden bias

Feature extraction means::turning a raw item (fruit, user, image, email) into a fixed-length numeric vector

In the book's 5-step ML training overview, the steps are::gather data → clean data → extract features → train the model (90% of data) → validate/evaluate (held-back 10%)

Adjusting a model's settings (e.g. k=5 → k=7) and re-evaluating is called::parameter tuning

Why use an odd k for binary classification?::To avoid tie votes between the two classes

Why does unscaled feature magnitude break KNN distance calculations?::A feature with a much larger numeric range dominates the squared-difference sum, making smaller-range (possibly more predictive) features nearly irrelevant to "nearest"

The curse of dimensionality (community research, not in the book) means::in high-dimensional feature spaces, Euclidean distances between most point pairs become nearly equal, making "nearest neighbor" comparisons less meaningful

## Chapter 13 — Where to Go Next

#flashcards/grokking-algorithms/ch13

Linear regression predicts what kind of value, and how does it relate to it?::A continuous numeric value, by fitting a line through plotted points and reading off the prediction from that line.

What does an inverted index map, and what is it the backbone of?::Maps word → list of documents/pages containing that word; it's the core data structure behind search engines.

What does the Fourier transform do to a signal, per the book's smoothie analogy?::Decomposes it into its individual constituent frequencies (ingredients), enabling compression (MP3/JPG), signal processing, and apps like Shazam.

Why doesn't doubling your CPU core count generally double your algorithm's speed?::Overhead of splitting/merging work, Amdahl's law (speedup capped by how much of total time the parallelized part represents), and uneven load balancing across cores.

What is map/reduce, and what problem does it solve that a single relational database struggles with?::A distributed computation pattern (map step transforms data chunks in parallel, reduce step combines results) spread across many machines; solves queries/jobs against billions+ of rows that overwhelm a single-machine database.

What is the asymmetric error guarantee of a Bloom filter?::False positives are possible ("probably present" can be wrong); false negatives are impossible (a "definitely not present" answer is always correct).

What does HyperLogLog estimate, as distinct from a Bloom filter's job?::The approximate number of distinct items (cardinality) in a set, using a tiny fraction of the memory an exact count would need — vs. a Bloom filter's membership test for one specific item.

What mechanical property lets both sides of a Diffie–Hellman exchange land on the identical shared secret?::Modular exponentiation is commutative in the exponent — (g^a)^b mod p = (g^b)^a mod p — so combining private/public values in either order yields the same result.

Why does real HTTPS use the ephemeral Diffie–Hellman variant specifically?::Fresh private keys are generated per connection, so compromising one connection's key never exposes any other connection's traffic — this property is now called forward secrecy, mandatory in TLS 1.3.

How does locality-sensitive hashing (Simhash) differ from a typical cryptographic hash like SHA-256?::Simhash produces only a small hash change for a small input change (useful for similarity detection); SHA-256 deliberately produces a totally unrelated hash for even a one-character change.

What invariant defines a min heap, and what two operation complexities does it give you?::The smallest value is always at the root; O(1) peek-min, O(log n) extract-min (vs. an O(n) linear scan).

How does a min-heap-backed priority queue improve on the book's original chapter-9 Dijkstra's algorithm implementation?::Replaces the O(n) linear scan for "smallest unvisited distance" with an O(log n) extract-min, speeding up each step of the algorithm.

What does linear programming optimize, and how does it relate to the book's chapters 9-11 graph/greedy algorithms?::Maximizes/minimizes a linear objective subject to linear constraints; it's a strictly more general framework, and those earlier graph/greedy algorithms are specialized, faster solutions to special cases it could also solve.

Why can't basic Diffie–Hellman alone protect against a man-in-the-middle attacker?::It only guarantees a shared secret with whoever completed the exchange — it has no built-in way to verify identity, so an attacker can run the exchange twice, impersonating each side to the other.
