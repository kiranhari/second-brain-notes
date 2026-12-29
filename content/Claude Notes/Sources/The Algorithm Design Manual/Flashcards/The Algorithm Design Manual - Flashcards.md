---
title: "The Algorithm Design Manual — Flashcards"
tags: [book-notes, algorithm-design-manual, flashcards]
---

# The Algorithm Design Manual — Flashcards
Running spaced-repetition deck for this source. Uses the [Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) community plugin syntax — install it via Settings → Community plugins → browse → "Spaced Repetition" to get automated scheduling; this file works as plain Markdown even without the plugin.

## Chapter 1 — Introduction to Algorithm Design
#flashcards/algorithm-design-manual/ch1

What is the fundamental difference between an algorithm and a heuristic, per the book?::An algorithm always produces a correct result; a heuristic may usually do a good job, but without providing any guarantee. #flashcards/algorithm-design-manual/ch1

What two parts does a problem specification need, according to the book?::(1) The complete set of allowed input instances, and (2) the required properties of the algorithm's output. #flashcards/algorithm-design-manual/ch1

Why does the nearest-neighbor TSP heuristic fail even if you always start from the leftmost point?::Rotate the example 90 degrees and every point becomes equally "leftmost" — the hopscotching failure reappears in the new direction, so no fixed starting rule avoids it. #flashcards/algorithm-design-manual/ch1

On the "two parallel rows of points" counter-example, why does the closest-pair heuristic produce a bad tour?::It connects the closest pairs, which span the narrow gap between the rows, causing the final tour to zig-zag across the gap repeatedly instead of sweeping each row's boundary — over 20% longer than optimal as e→0. #flashcards/algorithm-design-manual/ch1

Why is the brute-force `OptimalTSP` algorithm correct but useless in practice?::It enumerates all n! orderings; for n≈1,000 (realistic circuit boards), this is computationally infeasible even for all the world's computers running until the end of the universe. #flashcards/algorithm-design-manual/ch1

What greedy rule does `EarliestJobFirst` use for movie scheduling, and why does it fail?::Accept the earliest-starting non-conflicting job; it fails when the earliest job is also very long, blocking many shorter jobs that together would have beaten it. #flashcards/algorithm-design-manual/ch1

What greedy rule does `ShortestJobFirst` use, and why does it fail?::Repeatedly accept the shortest remaining job, discarding conflicts; it can block exactly two other jobs that together beat the one short job chosen, limiting the result to as little as half the optimal payoff. #flashcards/algorithm-design-manual/ch1

What rule does the book's correct and efficient `OptimalScheduling` algorithm use, and why does it work?::Always accept the remaining job with the earliest completion (finish) date; this works because the earliest-finishing job can never be excluded from some optimal solution, so picking it is never a loss. #flashcards/algorithm-design-manual/ch1

What two properties must a good counter-example have?::Verifiability (you can compute the algorithm's answer and display a provably better one) and simplicity (all unnecessary detail stripped away). #flashcards/algorithm-design-manual/ch1

Name the five counter-example hunting tactics the book suggests.::Think small; think exhaustively; hunt for the weakness; go for a tie; seek extremes. #flashcards/algorithm-design-manual/ch1

What is the book's central claim about the relationship between recursion and mathematical induction?::They are the same underlying idea — both have a base/boundary condition and a general condition that reduces the problem to smaller pieces. #flashcards/algorithm-design-manual/ch1

In the "Stop and Think: Incremental Correctness" proof of `Increment(y)`, why was the naive hypothesis "true for y=n-1" insufficient?::The recursive call for odd y is `Increment(⌊y/2⌋)`, roughly half of y, not n-1 — the hypothesis had to be strengthened to "true for all y ≤ n-1" to cover this. #flashcards/algorithm-design-manual/ch1

For an arithmetic-type progression `S(n,p) = Σ i^p`, what is its closed-form growth rate for p ≥ 1?::`Θ(n^(p+1))` — e.g. the sum of squares is cubic, the sum of cubes is quartic. #flashcards/algorithm-design-manual/ch1

For a geometric progression `G(n,a) = Σ a^i`, what happens as n→∞ when a < 1, and why is this called the "free lunch" of algorithm analysis?::It converges to a constant regardless of how many terms are added (e.g. 1+1/2+1/4+1/8+...≤2 forever) — a linear number of terms sums to only a constant amount of total work. #flashcards/algorithm-design-manual/ch1

What happens to a geometric progression `G(n,a) = Σ a^i` as n→∞ when a > 1?::It grows explosively: `G(n,a) = Θ(a^(n+1))`. #flashcards/algorithm-design-manual/ch1

What are the seven combinatorial objects the book introduces for "modeling" a real-world problem?::Permutations, subsets, trees, graphs, points, polygons, and strings. #flashcards/algorithm-design-manual/ch1

What tell-tale words suggest a problem should be modeled as a "subset," per the book?::"Cluster," "collection," "committee," "group," "packaging," or "selection." #flashcards/algorithm-design-manual/ch1

What is the recursive decomposition rule for a permutation of {1,...,n}, per the book?::Delete the first element and you get a permutation of the remaining n-1 things. #flashcards/algorithm-design-manual/ch1

In the "Psychic Modeling" war story, what was the Lotto Systems Group's actual request?::Given a candidate set S of n numbers (with at least j guaranteed correct), find the smallest set of k-number tickets guaranteed to win a prize (match at least l numbers) regardless of which j numbers in S turn out correct. #flashcards/algorithm-design-manual/ch1

What abstract, NP-complete problem did Skiena's team first model the Lotto ticket problem as?::Set cover — treating each ticket as covering the l-element subsets of S that it contains. #flashcards/algorithm-design-manual/ch1

Why was the Lotto team's first model (28-ticket solution) wrong, even though the algorithm itself worked correctly?::It required covering every possible l-subset of S, which was stronger than necessary — the real j-of-n guarantee meant many l-subsets never needed independent coverage, so a 5-ticket solution sufficed. #flashcards/algorithm-design-manual/ch1

What is the explicit moral of the Psychic Modeling war story?::Validate your model against a small, hand-worked example — bounced off whoever actually knows the requirement — before investing in building the full algorithm. #flashcards/algorithm-design-manual/ch1

Why does the book say pseudocode is "the most mysterious" of its three algorithm-expression notations, and what mistake does it warn against?::It's informally "a programming language that never complains about syntax errors"; the warning is against using pseudocode to dress up a vague idea so it merely looks more formal — clarity should be the goal. #flashcards/algorithm-design-manual/ch1

Why does generalizing the movie scheduling problem to allow gapped intervals (e.g. filming Sept and Nov, hiatus in Oct) break the chapter's efficient algorithm?::The earliest-completion-time argument no longer guarantees correctness for this generalized problem, and no efficient algorithm is known for it — illustrating the "honorable" technique of narrowing allowed instances to make an efficient algorithm possible. #flashcards/algorithm-design-manual/ch1

## Chapter 2 — Algorithm Analysis

What are the two most important tools for machine-independent algorithm comparison, per Chapter 2?::The RAM model of computation, and asymptotic (worst-case) analysis using the Big Oh notation. #flashcards/algorithm-design-manual/ch2

Under the RAM model, what counts as one time step?::Each simple operation (+, *, -, =, if, call) and each memory access; loops/subroutines are NOT single steps — they're compositions of many steps. #flashcards/algorithm-design-manual/ch2

Why does the chapter argue worst-case complexity is the most useful of best/worst/average?::It's easy to calculate and distressingly likely to happen (the casino analogy), while average-case is hard to even rigorously define and best-case is too rare to plan around. #flashcards/algorithm-design-manual/ch2

What does f(n) = O(g(n)) mean formally?::There exists a constant c such that f(n) ≤ c·g(n) for all sufficiently large n (n ≥ n0) — g(n) is an upper bound on f(n). #flashcards/algorithm-design-manual/ch2

What does f(n) = Θ(g(n)) mean formally?::Both O(g(n)) and Ω(g(n)) hold — g(n) is a tight bound on f(n), with possibly different constants c1 and c2 for the upper and lower bounds. #flashcards/algorithm-design-manual/ch2

State the chapter's basic dominance chain from least to most dominant.::1 ≪ log n ≪ n ≪ n log n ≪ n² ≪ n³ ≪ 2ⁿ ≪ n! (i.e. n! ≫ 2ⁿ ≫ n³ ≫ n² ≫ n log n ≫ n ≫ log n ≫ 1). #flashcards/algorithm-design-manual/ch2

What is the Big Oh rule for adding two bounded functions?::O(f(n)) + O(g(n)) → O(max(f(n), g(n))) — the sum is governed entirely by the dominant term; same rule applies to Ω and Θ. #flashcards/algorithm-design-manual/ch2

What is the Big Oh rule for multiplying a function by a positive constant c?::O(c·f(n)) → O(f(n)) — multiplying by any constant c>0 never changes the asymptotic class. #flashcards/algorithm-design-manual/ch2

Why is n² = O(n³) not a contradiction, despite looking "jarring"?::Read "=" as "is one of the functions that are" O(n³) — n² is indeed one of the (many) functions upper-bounded by a constant times n³; it's not a symmetric equivalence claim. #flashcards/algorithm-design-manual/ch2

What is selection sort's exact comparison count S(n), and what Big Oh class does it prove?::S(n) = (n-1)+(n-2)+...+1; bounded above by n(n-1)=O(n²) and below by (n/2)²=Ω(n²), proving S(n)=Θ(n²). #flashcards/algorithm-design-manual/ch2

What "round it up" rule of thumb does Chapter 2 recommend for quick worst-case analysis of nested loops?::Assume each loop always runs its maximum possible number of iterations, ignoring early-termination conditions — always gives a correct (if occasionally loose) upper bound. #flashcards/algorithm-design-manual/ch2

What is the final simplified Big Oh running time the chapter derives for findmatch (substring search)?::O(nm), where n = text length and m = pattern length — derived by successively applying the addition/multiplication Big-Oh rules to O(n+m+(n-m)(m+2)). #flashcards/algorithm-design-manual/ch2

What is the running time of the elementary triple-nested-loop matrix multiplication algorithm?::O(xyz) for an x×y times y×z matrix product — or O(n³) when all dimensions equal n. #flashcards/algorithm-design-manual/ch2

Why do logarithms arise in algorithm analysis, per the chapter's take-home lesson?::Logarithms arise in any process where things are repeatedly halved or doubled (e.g. binary search, binary trees, bit representations). #flashcards/algorithm-design-manual/ch2

What is the book's power(a,n) fast exponentiation algorithm's running time, and how does it achieve this?::O(lg n) multiplications, by halving the exponent each recursive call (at most 2 multiplications per halving), versus O(n) for naive repeated multiplication. #flashcards/algorithm-design-manual/ch2

Why does changing a logarithm's base not affect an algorithm's asymptotic running time?::Changing base only multiplies by a constant factor (log_c a), which Big Oh discards — e.g. log(3/2)(1,000,000)≈35 vs log2(1,000,000)≈20, not a significant practical difference. #flashcards/algorithm-design-manual/ch2

In the "Mystery of the Pyramids" war story, what was the original algorithm's complexity, and what did Skiena's fix achieve?::Original: at least O(n²) via brute-force testing. Fix: recognizing the problem as knapsack and precomputing a sorted "two-table" of pairwise pyramidal-number sums reused via binary search, achieving O(n^(4/3) lg n) — about 30,000x faster at n=1,000,000,000. #flashcards/algorithm-design-manual/ch2

What is the war story's central stated lesson about algorithmic vs. hardware speedups?::Algorithmic improvement offers far greater potential speedup than more expensive hardware — Skiena's 30,000x algorithmic speedup dwarfed the ~100x max achievable from a 16-processor supercomputer upgrade. #flashcards/algorithm-design-manual/ch2

What does it mean for f(n) to "dominate" g(n), per the formal limit definition in Section 2.9.2?::lim(n→∞) g(n)/f(n) = 0 — f grows so much faster that g becomes a vanishing fraction of f as n grows without bound. #flashcards/algorithm-design-manual/ch2

What is the "Little Oh" notation f(n)=o(g(n)), and what is it used for?::It means g(n) strictly dominates f(n) (not just bounds it) — used to ask for algorithms "better than" a given class, e.g. requesting an o(n²) algorithm means "better than quadratic." #flashcards/algorithm-design-manual/ch2

## Chapter 3 — Data Structures
What's the core distinction between contiguous and linked data structures?::Contiguous = single memory slab, index→address directly (arrays, heaps, hash tables); linked = distinct chunks bound by pointers (lists, trees, graphs). #flashcards/algorithm-design-manual/ch3

Why is dynamic-array doubling amortized O(1) per insertion despite each doubling costing O(m)?::Total recopy work across n insertions sums to a geometric-style series bounded by ~2n, not n per doubling. #flashcards/algorithm-design-manual/ch3

Why is deletion O(1) for an unsorted array given a pointer to the item?::Overwrite the deleted slot with the last element and decrement n — no shifting needed. #flashcards/algorithm-design-manual/ch3

Why is Delete O(n) on a singly-linked list but O(1) on a doubly-linked list?::Need the predecessor's pointer to splice around the deleted node; singly-linked has no backward pointer so must walk from head. #flashcards/algorithm-design-manual/ch3

What's the key trick for O(1) Find-Minimum on any backing structure?::Cache a pointer to the current min; update in O(1) on insert, refresh via honest rescan folded into Delete-Minimum's own cost. #flashcards/algorithm-design-manual/ch3

What defines a binary search tree's labeling invariant?::For node x, all keys in left subtree < x, all keys in right subtree > x. #flashcards/algorithm-design-manual/ch3

How does in-order traversal of a BST relate to sorted order?::Recursing left, processing node, recursing right visits all nodes in sorted order automatically. #flashcards/algorithm-design-manual/ch3

How do you delete a BST node with two children?::Relabel it with its in-order successor's key (leftmost node of right subtree), then delete that successor node instead. #flashcards/algorithm-design-manual/ch3

What's the worst-case BST height, and when does it occur?::O(n) — a degenerate linear "tree," caused by inserting keys in already-sorted order. #flashcards/algorithm-design-manual/ch3

What guarantee do balanced search trees (red-black, splay) provide over plain BSTs?::O(log n) height always, regardless of insertion order — all dictionary ops stay O(log n) worst case. #flashcards/algorithm-design-manual/ch3

What two data structures combined to speed up the triangle-strip war story from O(n²) to O(n·k)?::A bounded-height priority queue (longest remaining strip on top) plus a dictionary (locate each triangle's queue entry for fast updates). #flashcards/algorithm-design-manual/ch3

What are the two main hash collision resolution strategies?::Chaining (array of linked lists per slot) and open addressing (sequential probing into the next open slot). #flashcards/algorithm-design-manual/ch3

What makes Rabin-Karp's rolling hash fast?::Sliding the window one position updates the hash in O(1) via subtract-outgoing/multiply-by-base/add-incoming, instead of recomputing from scratch. #flashcards/algorithm-design-manual/ch3

What is Rabin-Karp's expected running time, and why "expected" not worst-case?::O(n+m) expected; worst case can degrade to O(nm) if hash collisions are unluckily frequent — it's a randomized algorithm. #flashcards/algorithm-design-manual/ch3

In the "String 'em Up" war story, what was the data structure escalation path and what triggered each upgrade?::BST (too slow, O(k log n)) → hash table (O(k), still too slow — can't exploit overlap between consecutive queries) → suffix tree (fast, but O(n²) space) → compressed suffix tree (fast and O(n) space). #flashcards/algorithm-design-manual/ch3

Name three practical applications of hashing beyond dictionary lookup.::Near-duplicate document detection, plagiarism/partial-copy detection via windowed hashes, and tamper-evident bid commitments. #flashcards/algorithm-design-manual/ch3

Why are arrays and linked lists both considered "recursive objects"?::Splitting an array gives two smaller arrays; chopping the first element off a list gives a smaller list — the basis for divide-and-conquer algorithms like quicksort and binary search. #flashcards/algorithm-design-manual/ch3

## Chapter 4 — Sorting and Searching
Why does the book say heapsort is "nothing but" selection sort with a better data structure?::Both repeatedly find-and-remove the minimum of the unsorted remainder; heapsort just does find/remove in O(log n) via a heap instead of O(n) via linear scan. #flashcards/algorithm-design-manual/ch4

In the book's array-based heap, what are the index formulas for a node k's left child, right child, and parent?::Left child 2k, right child 2k+1, parent ⌊k/2⌋ (1-indexed array, no pointers needed). #flashcards/algorithm-design-manual/ch4

What does bubble_up do during heap insertion, and what is its time complexity?::Repeatedly swaps a newly-inserted element with its parent while it violates heap order, bottoming out at the root; O(log n), bounded by heap height. #flashcards/algorithm-design-manual/ch4

How can an n-element heap be built in O(n) time instead of O(n log n)?::Pack all n keys into the array first, then call bubble_down on every internal node from the last back to the root (n/2 calls); most calls start near leaves and do almost no work, so the total sums to ≤2n via a geometric-series argument. #flashcards/algorithm-design-manual/ch4

What invariant does quicksort's partition step guarantee, and why does this alone prove quicksort correct?::The pivot lands in its final sorted position, and no element ever crosses from one side to the other afterward — so the two sides can be sorted completely independently and recursively. #flashcards/algorithm-design-manual/ch4

Why does the book say "for any deterministic method of pivot selection, there exists a worst-case input instance" for quicksort?::A deterministic rule makes the pivot a fixed function of the input, so an adversary (or natural structure like an already-sorted array) can always construct an input that makes that exact rule pick the worst possible pivot every time. #flashcards/algorithm-design-manual/ch4

What does randomizing the pivot (or pre-shuffling the input) actually change about quicksort's guarantee?::It changes the claim from "fast with high probability, IF you hand me random data" to "fast with high probability, on ANY input" — there is no longer a well-defined adversarial worst-case input, only worst-case luck. #flashcards/algorithm-design-manual/ch4

What is a "good enough" pivot in the book's expected-case analysis of quicksort, and what's the probability of picking one?::A pivot whose rank lands in the center half of sorted order (between the 25th and 75th percentile); any uniformly random pivot is good-enough with probability 1/2. #flashcards/algorithm-design-manual/ch4

Why does the book say comparing two different Θ(n log n) sorting algorithms (e.g. quicksort vs. mergesort) is beyond what Big-Oh analysis can settle?::Big-Oh and the RAM model are too coarse to distinguish same-asymptotic-class algorithms; implementation details like cache behavior decide it instead — quicksort is typically 2-3x faster in practice due to better locality of reference. #flashcards/algorithm-design-manual/ch4

What is distribution/bucket sort's core assumption, and what real-world counter-example does the book give for when it fails?::It assumes roughly uniform data distribution; the counter-example is the surname "Shiflett," so common in Charlottesville, VA that refining buckets letter-by-letter through "Sh→Shi→...→Shiflett" does almost no effective partitioning. #flashcards/algorithm-design-manual/ch4

What is the Ω(n log n) lower bound argument for comparison-based sorting?::Any comparison sort must behave differently on each of the n! distinct permutations, so its execution can be modeled as a decision tree with n! leaves; the shortest such tree has height lg(n!) = Θ(n log n). #flashcards/algorithm-design-manual/ch4

In the "Give me a Ticket on an Airplane" war story, what key fact about the input let Skiena avoid materializing all m×n fare pairs?::Both component fare lists arrived pre-sorted, so pair (i+1,j) or (i,j+1) is never cheaper than (i,j) — letting a priority queue of index-pairs (keyed by summed cost) generate candidates best-first without ever building the full m×n grid. #flashcards/algorithm-design-manual/ch4

In the "Skiena for the Defense" war story, what turned out to actually matter for sorting huge files, contrary to Skiena's expectation?::Not in-place/in-memory comparison-count optimization (heapsort vs. quicksort) but disk I/O — minimizing block reads/writes via multiway external mergesort fed by an in-memory heap. #flashcards/algorithm-design-manual/ch4

What is binary search's one-sided variant used for, and how does it work without knowing the array size?::Finding a transition point in an unbounded array (e.g. a run of 0s then 1s) by probing at exponentially growing intervals (A[1],A[2],A[4],A[8]...) until overshooting, then binary-searching inside that bracket — O(log p) regardless of true array size. #flashcards/algorithm-design-manual/ch4

What recurrence form does the master theorem solve, and what are its three cases based on?::T(n) = aT(n/b) + f(n); the three cases depend on whether the leaves (Case 1), every level equally (Case 2), or the root/combining cost (Case 3) dominates total cost. #flashcards/algorithm-design-manual/ch4

For Strassen's matrix multiplication recurrence T(n) = 7T(n/2) + O(n²), which master-theorem case applies and what's the result?::Case 1 (leaves dominate), since n^(log2 7) ≈ n^2.807 grows faster than the O(n²) combining cost, giving T(n) = Θ(n^2.81). #flashcards/algorithm-design-manual/ch4

Why does the book call the geometric-series convergence in Section 4.3.4's heap-construction analysis a "free lunch"?::Summing h·n/2^(h+1) over all heights h converges to at most 2n (linear) rather than the naive n log n upper bound, because most bubble-down calls start near leaves and do almost no work. #flashcards/algorithm-design-manual/ch4

## Chapter 5 — Graph Traversal
What's the only structural difference between BFS and DFS?::The container holding discovered-but-unprocessed vertices — a FIFO queue for BFS, a LIFO stack (or recursion) for DFS. #flashcards/algorithm-design-manual/ch5

Why does the BFS tree give shortest paths on unweighted graphs?::Vertices are discovered in strictly increasing order of distance from the root, so the tree path to each node uses the fewest possible edges. #flashcards/algorithm-design-manual/ch5

What are the only two edge classes possible in an undirected graph's DFS?::Tree edges and back edges — cross/forward edges are structurally impossible since every reachable vertex is fully expanded before the DFS call returns. #flashcards/algorithm-design-manual/ch5

What are the four possible edge classes in a directed graph's DFS?::Tree, back, forward, and cross edges. #flashcards/algorithm-design-manual/ch5

What is an articulation vertex (cut-node)?::A vertex whose deletion disconnects a connected component of the graph. #flashcards/algorithm-design-manual/ch5

What does reachable_ancestor[v] == v mean in the articulation-vertex algorithm?::No back edge from v's subtree escapes past v — the edge (parent[v], v) is a bridge, and parent[v] is an articulation vertex. #flashcards/algorithm-design-manual/ch5

When is the root of a DFS tree an articulation vertex?::Only if it has two or more children — no edge can connect separate subtrees of the root, since DFS would have merged them into one exploration otherwise. #flashcards/algorithm-design-manual/ch5

What is a bridge?::A single edge whose removal disconnects the graph; a tree edge with no back edge spanning it. #flashcards/algorithm-design-manual/ch5

How is topological sort computed from DFS?::Push each vertex onto a stack in process_vertex_late (i.e., in finish order); popping the stack yields a valid topological order — the reverse of DFS finish order. #flashcards/algorithm-design-manual/ch5

Why is a directed cycle incompatible with topological sort?::You can't keep moving left-to-right on a line and still return to your starting point. #flashcards/algorithm-design-manual/ch5

What two notions of connectivity exist for directed graphs?::Weakly connected components and strongly connected components, both findable in O(n+m). #flashcards/algorithm-design-manual/ch5

What does low[v] represent in the strongly-connected-components algorithm?::The oldest vertex known to be in the same SCC as v, reachable via back edges or cross edges to not-yet-assigned components. #flashcards/algorithm-design-manual/ch5

Why is adjacency list preferred over adjacency matrix for most graph problems?::O(n+m) space vs O(n²), and Θ(m+n) traversal vs Θ(n²) — the chapter's own comparison table names it the winner for most problems. #flashcards/algorithm-design-manual/ch5

What's the lesson of the "I was a Victim of Moore's Law" war story?::An asymptotically worse-but-simpler structure (adjacency matrix) is fine until hardware/scale outgrow it — the relative O(n²) vs O(n+m) gap only widens as n grows, even as both get faster. #flashcards/algorithm-design-manual/ch5

What's the lesson of the "Getting the Graph" war story?::Even "just reading the input" can become accidentally quadratic; the fix is indexing candidates by shared structure (here, per-vertex triangle lists) instead of comparing every pair. #flashcards/algorithm-design-manual/ch5

What three cases determine whether a non-root vertex v is an articulation vertex?::Bridge cut-node (reachable_ancestor[v]==v), parent cut-node (reachable_ancestor[v]==parent[v]), plus the separate root-cut-node rule for the DFS root. #flashcards/algorithm-design-manual/ch5

What's the "take-home lesson" the chapter gives for BFS/DFS together?::They provide the mechanisms to visit every edge and vertex, and they form the basis of most simple, efficient graph algorithms. #flashcards/algorithm-design-manual/ch5

Why can't cross edges occur in an undirected graph's DFS but can in a directed graph's?::Undirected traversal is symmetric — any would-be cross edge was already traversed from the other side, becoming a tree/back edge; directed edges don't get this automatic symmetry. #flashcards/algorithm-design-manual/ch5

## Chapter 6 — Weighted Graph Algorithms
What is the only real difference between the book's Prim's and Dijkstra's C implementations?::Dijkstra's compares `distance[w] > distance[v]+weight` (cumulative path cost) instead of Prim's `distance[w] > weight` (next-edge cost only) — three lines changed total. #flashcards/algorithm-design-manual/ch6

Why does Prim's algorithm provably build a minimum spanning tree?::Proof by contradiction: the first "fatal" edge (x,y) could always be swapped for an alternate crossing edge (v1,v2) on the MST's x-to-y path, and (v1,v2) must weigh at least as much (or Prim's would've picked it first) — so no real mistake was ever made. #flashcards/algorithm-design-manual/ch6

What's the key difference between Prim's and Kruskal's approach to building an MST?::Prim's grows one tree from a fixed starting vertex, always adding the cheapest tree-to-nontree edge; Kruskal's has no fixed start — it globally sorts all edges and adds the cheapest one that doesn't create a cycle (tested via union-find). #flashcards/algorithm-design-manual/ch6

Why does Kruskal's algorithm need the union-find data structure specifically?::It needs both `same_component` and `merge_components` fast; the two naive alternatives (explicit labels, or re-traversing the graph) each support only one of those operations efficiently. #flashcards/algorithm-design-manual/ch6

What's the trick for keeping union-find trees shallow?::On every union, attach the smaller tree as a child of the bigger tree's root — this never increases the bigger tree's height, bounding both union and find at O(log n). #flashcards/algorithm-design-manual/ch6

What modern optimization goes beyond this chapter's union-by-size to make union-find near-constant time?::Path compression — every node visited during a `find` gets re-pointed directly at the root, dropping amortized cost to O(α(n)), the inverse Ackermann function (≤4 in practice). #flashcards/algorithm-design-manual/ch6

Why does Dijkstra's algorithm fail on graphs with negative edge weights?::It permanently finalizes a vertex's distance once chosen, assuming nothing discovered later can make it smaller — a sufficiently negative later edge can violate that (the book's "bank lobby" analogy). #flashcards/algorithm-design-manual/ch6

What's the key insight behind Dijkstra's algorithm?::If the shortest s-to-t path passes through x, it must contain the shortest s-to-x path as a prefix — so shortest paths must be computed to nearer vertices before farther ones. #flashcards/algorithm-design-manual/ch6

What does Floyd-Warshall's `W[i,j]^k` recurrence compute?::The shortest i-to-j path using only vertices numbered 1..k as allowed intermediates; `W[i,j]^k = min(W[i,j]^(k-1), W[i,k]^(k-1) + W[k,j]^(k-1))`. #flashcards/algorithm-design-manual/ch6

Why does Floyd-Warshall prefer an adjacency matrix over an adjacency list?::It's one of the rare graph algorithms that needs all n² pairwise distances anyway, so matrix storage is no extravagance; non-edges must init to MAXINT, not 0, or they'd look like free teleportation. #flashcards/algorithm-design-manual/ch6

How does Floyd's algorithm compute transitive closure (e.g. the "blackmail graph")?::Run Floyd's; any [i,j] entry still at MAXINT means no directed path exists from i to j — anything below it means i can reach j. #flashcards/algorithm-design-manual/ch6

How does bipartite matching reduce to network flow?::Add source s → every L vertex (cap 1), every R vertex → sink t (cap 1), and weight every original bipartite edge 1; max s-t flow = max matching size. #flashcards/algorithm-design-manual/ch6

What is the max-flow-min-cut theorem?::The maximum flow from s to t always equals the weight of the minimum s-t cut (an edge set whose removal disconnects s from t). #flashcards/algorithm-design-manual/ch6

What does the residual flow graph R(G,f) represent?::For each edge (i,j) with capacity c and flow f: a forward edge (i,j) weighted c-f if positive (room to add flow), and a backward edge (j,i) weighted f if positive (room to undo flow). #flashcards/algorithm-design-manual/ch6

What did Edmonds and Karp prove about augmenting-path selection?::Always choosing the shortest (BFS-found) augmenting path guarantees O(n³) augmentations suffice — this is exactly what using BFS in the augmenting-path loop achieves. #flashcards/algorithm-design-manual/ch6

In "Nothing but Nets," why was Euclidean distance the wrong edge weight for the robot's MST-based clustering?::The robot's two axes move simultaneously at the same speed, so true travel cost is the L∞ metric (max of x- and y-displacement), not Euclidean distance — correct modeling mattered as much as the algorithm. #flashcards/algorithm-design-manual/ch6

How did "Dialing for Documents" reduce phone-keypad text decoding to a graph problem?::Each word-position is a token with all matching dictionary words as candidate vertices; edges connect consecutive positions, weighted by word-pair/frequency statistics; the cheapest path across the DAG is the best sentence interpretation. #flashcards/algorithm-design-manual/ch6

What is the chapter's explicit closing thesis (Section 6.6)?::"Designing novel graph algorithms is very hard, so don't do it. Instead, try to design graphs that enable you to use classical algorithms to model your problem." #flashcards/algorithm-design-manual/ch6

Can Prim's/Kruskal's be adapted to find a maximum spanning tree?::Yes — negate all edge weights and run Prim's/Kruskal's; the most-negative tree in the negated graph is the heaviest in the original. (This trick does NOT work for turning shortest-path into longest-path.) #flashcards/algorithm-design-manual/ch6

What property does every minimum spanning tree automatically have, "for free"?::It's also a minimum bottleneck spanning tree — it minimizes the single largest edge weight used, a direct corollary of Kruskal's correctness proof. #flashcards/algorithm-design-manual/ch6

## Chapter 7 — Combinatorial Search and Heuristic Methods
What distinguishes an algorithm (backtracking) from a heuristic (simulated annealing) in terms of guarantees?::An algorithm/backtracking is exact — it enumerates every possibility and is guaranteed correct; a heuristic trades that guarantee for the ability to handle problems too large to search exhaustively. #flashcards/algorithm-design-manual/ch7

About how many objects can 1 million permutations cover? 1 million subsets?::~10-11 objects for permutations (n!); ~20 items for subsets (2^n). #flashcards/algorithm-design-manual/ch7

What are the five application-specific hooks in the book's generic backtrack() engine?::is_a_solution, construct_candidates, process_solution, make_move, unmake_move. #flashcards/algorithm-design-manual/ch7

Why does backtracking use DFS instead of BFS?::DFS space is proportional to tree height (just the current path); BFS space is proportional to tree width, which grows exponentially for interesting problems. #flashcards/algorithm-design-manual/ch7

In what order are subsets of {1,2,3} generated by the book's backtrack code?::{123} {12} {13} {1} {23} {2} {3} {} — TRUE tried before FALSE at each position, so all-trues first, empty set last. #flashcards/algorithm-design-manual/ch7

What two pruning techniques does Section 7.2 describe for TSP backtracking?::Cost-bound pruning (stop once partial cost exceeds the best complete tour found) and symmetry pruning (fix the tour's start vertex, saving a factor of n). #flashcards/algorithm-design-manual/ch7

What typical problem size can pruned backtracking handle, per the chapter's take-home lesson?::Roughly 15 <= n <= 50 items, depending on the problem. #flashcards/algorithm-design-manual/ch7

What two square-selection / candidate-generation choices had the biggest impact on Sudoku backtracking speed?::Most-constrained square selection (fewest remaining candidates first) and look-ahead pruning (detect any other square left with zero candidates) — combined, they cut the Hard puzzle from "never finished" to 10,374 steps. #flashcards/algorithm-design-manual/ch7

In the Covering Chessboards war story, how many pieces were needed to weakly-then-strongly cover all 64 squares, and what trick enabled the search?::7 pieces (with a queen and knight superimposed on one square); enabled by pruning on cheap "weak attacks" (ignoring blocking) before checking the expensive "strong attack" (blocking-aware) condition. #flashcards/algorithm-design-manual/ch7

What is the TSP solution-space representation used throughout Section 7.5?::An array S of n-1 vertices representing all (n-1)! circular permutations of the tour. #flashcards/algorithm-design-manual/ch7

When does random sampling do well as a search heuristic?::When acceptable solutions are a high proportion of the space (e.g., finding primes) or the solution space has no coherence (no sense of "getting warmer"). #flashcards/algorithm-design-manual/ch7

What is the core weakness of hill climbing / local search?::It gets permanently stuck at the first local optimum it reaches ("King of the Hill," not "King of the Mountain") with no mechanism to escape. #flashcards/algorithm-design-manual/ch7

What is simulated annealing's acceptance rule for a worsening move?::Accept it with probability e^(-delta/(k*T)), where delta is the cost increase and T is the current temperature — more likely early (high T), less likely late (low T). #flashcards/algorithm-design-manual/ch7

On the 48-capitals TSP benchmark, how did random sampling, hill climbing, and simulated annealing rank?::Random sampling worst (>3x optimal), hill climbing better (19.6% over optimal), simulated annealing best (9.2% over at 1.5M iterations, 2.2% over at 5M iterations). #flashcards/algorithm-design-manual/ch7

What are the typical geometric cooling-schedule parameters the book recommends?::Initial temperature ~1, decay factor alpha between 0.8 and 0.99 (T_k = alpha * T_{k-1}), with 100-1,000 iterations per temperature level. #flashcards/algorithm-design-manual/ch7

What is Skiena's explicit stance on genetic algorithms?::Skeptical — he states he has never encountered a problem where they were the right approach nor seen favorably-impressive results, and recommends simulated annealing instead. #flashcards/algorithm-design-manual/ch7

Why does the "Not a Radio" war story's graph-matching model fail, and what replaces it?::Matching only works for 2-part assemblies; not-radios have 3+ parts, making it NP-complete hypergraph matching. The corrected model is constrained bin packing solved via simulated annealing. #flashcards/algorithm-design-manual/ch7

What was the key lesson of the Annealing Arrays war story about cost functions?::A cost function needs fine enough granularity to reward partial progress, not just the final goal — the first attempt stalled because it only rewarded shrinking the larger array dimension, and needed three more rounds of added terms (other dimension, "roughly square," usefulness-weighting) to converge well. #flashcards/algorithm-design-manual/ch7

Why does the book say "speedup means nothing" when evaluating parallel algorithms?::Because the 1-processor baseline is usually a weak sequential algorithm chosen for easy parallelization; a better sequential algorithm (e.g. alpha-beta pruning vs. brute-force minimax) can save far more work than any parallel speedup over that weak baseline. #flashcards/algorithm-design-manual/ch7

What went wrong in the "Going Nowhere Fast" war story, and what's the fix?::Equal-sized integer range partitions assumed equal work, but per-integer test cost grew with integer size, so the slowest partition held up the whole job; the fix is load-balancing partitions by estimated total work, not equal input size. #flashcards/algorithm-design-manual/ch7

## Chapter 8 — Dynamic Programming
What two things does dynamic programming combine, per the chapter's own framing?::The correctness of exhaustive search with the efficiency of caching/storing results. #flashcards/algorithm-design-manual/ch8

Why does caching help fib_c but not quicksort/backtracking/DFS?::Those algorithms' recursive calls always use distinct parameter values — nothing is ever looked up twice, so storing results buys nothing. #flashcards/algorithm-design-manual/ch8

What are the three steps of the chapter's general DP recipe (Section 8.3)?::(1) Formulate a recurrence; (2) bound the number of distinct subproblem parameters by a polynomial; (3) specify a safe evaluation order. #flashcards/algorithm-design-manual/ch8

What are the three operations that define standard edit distance?::Substitution, insertion, deletion — each costing 1 under the standard definition. #flashcards/algorithm-design-manual/ch8

In edit distance's D[i,j] recurrence, what are the three candidate values?::D[i-1,j-1]+match_cost (match/substitute), D[i,j-1]+1 (insert), D[i-1,j]+1 (delete) — take the min. #flashcards/algorithm-design-manual/ch8

How is the actual edit sequence reconstructed from the DP table, not just the cost?::Each cell stores a parent pointer (MATCH/INSERT/DELETE); walk backward from the goal cell to (0,0), or recurse (which reverses automatically). #flashcards/algorithm-design-manual/ch8

What's the key recurrence for Longest Increasing Subsequence?::li = max(0<j<i, sj<si) { lj + 1 }, l0 = 0; answer is max over all li. O(n²) naive. #flashcards/algorithm-design-manual/ch8

What structural constraint in the "Evolution of the Lobster" war story is what makes DP applicable?::Matched pixel-runs/intervals cannot cross — guaranteeing any match splits the problem into two independent, smaller subproblems. #flashcards/algorithm-design-manual/ch8

In the Partition Problem, what does M[n,k] represent, and what's its recurrence?::The minimum possible largest-partition-sum splitting the first n elements into k ranges: M[n,k] = min_i max(M[i,k-1], suffix_sum(i+1..n)). #flashcards/algorithm-design-manual/ch8

What trick drops the Partition Problem from O(kn³) to O(kn²)?::Precomputing prefix sums p[i], so any range sum is p[j]-p[i-1] in O(1) instead of resummed each time. #flashcards/algorithm-design-manual/ch8

What is the CKY algorithm's core recurrence for CFG parsing?::M[i,j,X] = OR over productions X→YZ and split points k of (M[i,k,Y] AND M[k+1,j,Z]); O(n³) given Chomsky normal form. #flashcards/algorithm-design-manual/ch8

What is the minimum weight triangulation recurrence, and its complexity?::T[i,j] = min(i<k<j) (T[i,k]+T[k,j]+d(i,k)+d(k,j)), basis T[i,i+1]=0; O(n³) time, O(n²) space. Becomes NP-complete with interior points. #flashcards/algorithm-design-manual/ch8

Why is the naive LP[i,j] recurrence for longest simple path actually incorrect, not just slow?::It doesn't enforce simplicity — nothing in state (i,j) prevents vertex j from having already appeared on the path to x, so it can silently construct a cycle. #flashcards/algorithm-design-manual/ch8

What is the "principle of optimality" that a DP state must satisfy?::Partial solutions must be optimally extendable based only on the state reached so far, not on the specific history of decisions that produced it. #flashcards/algorithm-design-manual/ch8

How does enlarging LP[i,j] to LP[i,j,S] fix correctness, and what's the remaining cost?::Tracking the exact visited-vertex-set S lets the recurrence check x,j∉S before extending (fixes correctness), but S ranges over 2^n subsets — still exponential, just smaller than (n-3)! paths. #flashcards/algorithm-design-manual/ch8

In the "What's Past is Prolog" war story, why did the leaf-order constraint help rather than hurt?::Because rules must stay ordered, any optimal trie subtree is a run of consecutive rules — only C(n,2) possible runs, not an exponential number of groupings. #flashcards/algorithm-design-manual/ch8

In the PDF-417 bar-code war story, what state satisfies the principle of optimality, and what's its complexity?::(character position, current mode): M[i,j] = min(1≤m≤4)(M[i-1,m] + c(Si,m,j)); O(n) time since only 4 modes. #flashcards/algorithm-design-manual/ch8

By how much did DP beat the existing greedy heuristics in the trie and bar-code war stories?::20% smaller tries (Prolog trie minimization) and 8% tighter encoding on average (PDF-417 bar codes), measured against real-world benchmarks. #flashcards/algorithm-design-manual/ch8

What condition does the chapter say DP needs on its combinatorial objects to be efficient?::An inherent left-to-right order (strings, sequences, polygons, trees) — without it, the state space is usually doomed to exponential. #flashcards/algorithm-design-manual/ch8

What's the difference between memoization and tabulation, per the community research added to this chapter's note?::Memoization (top-down) computes only reachable states but risks recursion-depth limits; tabulation (bottom-up) computes every state via loops, avoiding recursion limits and easing space-reduction tricks. #flashcards/algorithm-design-manual/ch8

## Chapter 9 — Intractable Problems and Approximation Algorithms
What is a reduction, formally?::A translation of every instance of one problem into an instance of another such that the answers are preserved — `A(G) = B(Y)`. #flashcards/algorithm-design-manual/ch9

Which direction must a reduction go to prove hardness?::Known-hard problem → target problem (never the reverse, which only yields a slow algorithm). #flashcards/algorithm-design-manual/ch9

Why is satisfiability called "the mother of all NP-complete problems"?::Cook's theorem reduces every problem in NP to it, anchoring the entire reduction tree. #flashcards/algorithm-design-manual/ch9

What is the relationship between Vertex Cover and Independent Set?::S is a vertex cover iff V−S is an independent set; reduces both ways via k' = |V|−k. #flashcards/algorithm-design-manual/ch9

How does Independent Set reduce to Clique?::Complement the graph (swap edges and non-edges). #flashcards/algorithm-design-manual/ch9

What makes 3-SAT hard but 2-SAT easy?::3-SAT's clause-chaining reduction needs slack only present at 3+ literals; 2-SAT solves in linear time via DFS. #flashcards/algorithm-design-manual/ch9

What is P?::The class of problems with a known polynomial-time algorithm. #flashcards/algorithm-design-manual/ch9

What is NP?::The class of problems whose proposed solutions can be verified in polynomial time (P ⊆ NP). #flashcards/algorithm-design-manual/ch9

What's the difference between NP-hard and NP-complete?::NP-hard = at least as hard as all of NP; NP-complete = NP-hard AND in NP. #flashcards/algorithm-design-manual/ch9

Give an example of NP-hard but not in NP.::Optimal chess play — verifying a forced win needs an exponential reply tree. #flashcards/algorithm-design-manual/ch9

What are Skiena's 4 go-to hardness-proof source problems?::3-SAT (default), integer partition (large numbers), vertex cover (selection), Hamiltonian path (ordering). #flashcards/algorithm-design-manual/ch9

What is the 2-approximation algorithm for Vertex Cover?::Repeatedly pick an arbitrary uncovered edge, add both endpoints to the cover, delete all edges touching them. #flashcards/algorithm-design-manual/ch9

Why is the greedy Vertex Cover approximation guaranteed ≤2x optimal?::The selected edges form a matching (vertex-disjoint), so optimal must use ≥1 vertex per matched edge. #flashcards/algorithm-design-manual/ch9

How is Euclidean TSP approximated within 2x optimal?::DFS-traverse a minimum spanning tree, then shortcut past repeated vertices using the triangle inequality. #flashcards/algorithm-design-manual/ch9

What is the approximation ratio for greedy Set Cover?::Θ(log n) — worse than a constant factor, but provably bounded (and tight). #flashcards/algorithm-design-manual/ch9

What's the simple 2-approximation for Maximum Acyclic Subgraph?::Pick any vertex permutation; the larger of the left-to-right / right-to-left edge groups is acyclic and ≥ half of optimal. #flashcards/algorithm-design-manual/ch9

What does the "boiling water" analogy illustrate?::Reducing a new task to an already-solved one — the honorable way to generate algorithms from old ones. #flashcards/algorithm-design-manual/ch9

What did the "Hard Against the Clock" war story prove live?::Inequivalence of Programs with Assignments is NP-complete, via 3-SAT → one program evaluating all clauses, the other trivially false. #flashcards/algorithm-design-manual/ch9

What was the fix in "And Then I Failed" (Uniconnected Subgraph)?::Split each undirected edge into a new vertex with two outgoing arcs, add a universal sink — reduces to vertex cover. #flashcards/algorithm-design-manual/ch9

Is P vs. NP resolved?::No — as of this writing it remains the Clay Mathematics Institute's unsolved $1,000,000 Millennium Prize Problem. #flashcards/algorithm-design-manual/ch9

## Chapter 10 — How to Design Algorithms
What is the correct answer to "Can I do it this way?" when rejecting an approach, per this chapter?::Never just "no" — always "no, because..." (the reason must be articulated and written down). #flashcards/algorithm-design-manual/ch10

What is the chapter's distinction between a "strategic" and a "tactical" question?::Strategic = big-picture framing (e.g. "is this a graph problem?"); tactical = implementation detail (e.g. adjacency list vs. matrix) that only matters once strategy is settled. #flashcards/algorithm-design-manual/ch10

What are the 5 steps of Skiena's algorithm-design checklist, in order?::(1) Understand the problem, (2) try brute force / a simple heuristic, (3) check the catalog (Part II), (4) look for solvable special cases, (5) match a standard design paradigm. #flashcards/algorithm-design-manual/ch10

What questions does checklist step 1 ask about a new problem?::Exact input/output, a hand-solvable small instance, required optimality vs. close-enough, typical instance size, speed requirement, implementation effort available, and what "kind" of problem it is (numerical/graph/geometric/string/set). #flashcards/algorithm-design-manual/ch10

What two things does checklist step 2 ask you to try?::Brute force (search all subsets/arrangements, keep the best) and a simple repeated-rule heuristic (biggest/smallest/random first) — checking correctness/complexity for the former and checking which inputs break the latter for the latter. #flashcards/algorithm-design-manual/ch10

What does checklist step 2's heuristic sub-question implicitly invoke from Chapter 1?::The counter-example-hunting discipline — "on what inputs does this heuristic work badly, and if none found, can I prove it always works?" #flashcards/algorithm-design-manual/ch10

What three things does checklist step 3 ask you to verify before concluding a problem isn't in the catalog?::That you browsed all pictures, checked every plausible index keyword, and searched the web/Google Scholar and the book's companion site. #flashcards/algorithm-design-manual/ch10

What follow-up question does the chapter attach to finding a solvable special case (step 4)?::Why can't this special-case algorithm be generalized to a wider class of inputs? #flashcards/algorithm-design-manual/ch10

Name the design paradigms checklist step 5 asks you to consider.::Sorting, divide-and-conquer (splitting the problem), dynamic programming (exploiting left-to-right order), data structures (hash table/heap for repeated operations), randomization/simulated annealing, linear/integer programming, and NP-completeness recognition. #flashcards/algorithm-design-manual/ch10

What is the point of the "Right Stuff" test-pilot anecdote in this chapter?::A procedural checklist, worked through calmly under pressure, is what lets you avoid freezing up ("crashing") when facing a new problem — the pilots survived by running through known actions instead of panicking. #flashcards/algorithm-design-manual/ch10

Why does this chapter sit at the end of Part I rather than the start of the book?::It's a retrieval index over Chapters 1-9's techniques (sorting, DP, data structures, graph/geometric modeling, intractability) — step 5's paradigm-matching is meaningless without already knowing those paradigms. #flashcards/algorithm-design-manual/ch10

How does a modern course (NTNU IDATA2302) distill this chapter's paradigms?::Into four named ideas: brute force (try everything), divide-and-conquer (split and recurse), greedy (best move now, needs per-problem proof), and randomize (pick a move at random, e.g. quicksort's pivot). #flashcards/algorithm-design-manual/ch10

## Part II Catalog — Data Structures & Numerical Problems
#flashcards/algorithm-design-manual/catalog

Why does the book recommend isolating a dictionary's implementation behind an interface rather than embedding calls directly?::So you can swap implementations (hash table, BST, skip list, etc.) later to tune performance without rewriting application code — procedure-call overhead rarely matters enough to justify skipping this. #flashcards/algorithm-design-manual/catalog

What priority queue variant gives O(1) insert and extract-min when keys are small integers in a bounded range?::The bounded-height priority queue (array of n buckets, one per possible key value, with a "top" pointer to the smallest nonempty bucket). #flashcards/algorithm-design-manual/catalog

Why are suffix arrays often preferred over suffix trees in practice?::They use roughly 4x less memory, are easier to implement, and are typically as fast or faster to search, at the cost of slightly more complex construction. #flashcards/algorithm-design-manual/catalog

For graph representation, when should you use an adjacency matrix instead of the default adjacency list?::Only when the graph is small or very dense — for sparse or very large graphs, adjacency lists win, and matrices blow out to Θ(n²) space regardless of actual density. #flashcards/algorithm-design-manual/catalog

What data structure is the standard choice for maintaining disjoint set partitions (e.g. connected components), and what two optimizations make it near-constant time?::Union-find; union-by-size/height plus path compression. #flashcards/algorithm-design-manual/catalog

Why do kd-trees lose effectiveness in high dimensions?::The volume of a unit sphere shrinks exponentially relative to the unit cube as dimensionality grows, so nearest-neighbor search must examine exponentially many cells — mitigate by projecting away unimportant dimensions. #flashcards/algorithm-design-manual/catalog

Why does the book advise against writing your own linear-system solver or LP solver?::Numerical round-off/pivoting choices are an "art" that mature libraries (LAPACK, lp_solve, GLPK, commercial solvers) have already optimized — correctness and performance both suffer from a homegrown implementation, especially at scale. #flashcards/algorithm-design-manual/catalog

Why is computing a matrix's permanent fundamentally harder than computing its determinant, despite nearly identical formulas?::The determinant decomposes multiplicatively (det(AB)=det(A)det(B)), enabling O(n³) algorithms via LU-decomposition, but the permanent has no such decomposition and is #P-complete — it counts perfect matchings in a graph's adjacency matrix. #flashcards/algorithm-design-manual/catalog

What makes the 0/1 knapsack problem NP-complete when its fractional relaxation is trivially solved by a greedy algorithm?::The inability to split items — the "price per pound" greedy rule only works when you can take any fraction of an item; the all-or-nothing constraint destroys the greedy-optimality guarantee. #flashcards/algorithm-design-manual/catalog

What single algorithmic idea connects fast integer multiplication (13.9) and signal processing (13.11)?::The Fast Fourier Transform — FFT-based convolution is the fastest known method for multiplying very large integers, reducing O(n²) term-by-term multiplication to O(n log n). #flashcards/algorithm-design-manual/catalog

## Part II Catalog — Combinatorial & Graph Polynomial-Time Problems
#flashcards/algorithm-design-manual/catalog

What rule of thumb should guide most sorting-algorithm choices for small-to-medium n?::"When in doubt, sort" — use insertion sort under ~100 items, an O(n lg n) algorithm (quicksort/heapsort/mergesort) beyond that, and consider external-memory sorting past ~5,000,000 items. #flashcards/algorithm-design-manual/catalog

Why is quickselect (randomized partition-based selection) preferred over sort-then-index for finding a single kth element?::It runs in O(n) expected time by recursing into only the relevant half of the partitioned data, instead of paying O(n lg n) to fully sort first. #flashcards/algorithm-design-manual/catalog

What property makes Gray code ordering valuable for generating subsets?::Adjacent subsets differ by exactly one element (insertion or deletion), making incremental algorithms like set cover extremely efficient to update. #flashcards/algorithm-design-manual/catalog

Why is SAT (satisfiability) singled out as theoretically important beyond its direct applications?::It is the original NP-complete problem (Cook's theorem) — the root problem from which essentially all other NP-completeness proofs are derived. #flashcards/algorithm-design-manual/catalog

What's the key difference between weakly and strongly connected components in a directed graph?::Weakly connected ignores edge direction (one connected piece if direction is erased); strongly connected requires a directed path between every pair of vertices in both directions. #flashcards/algorithm-design-manual/catalog

When should you use Prim's algorithm vs. Kruskal's algorithm for MST?::Prim's is faster on dense graphs (O(n²) naive), Kruskal's is faster on sparse graphs (O(m lg m)) since it's driven by sorting edges. #flashcards/algorithm-design-manual/catalog

Why does adding a constant to every edge weight fail to fix Dijkstra's algorithm on a graph with negative weights?::It biases the algorithm toward paths with fewer edges, which may no longer correspond to the shortest-weighted path in the original graph. #flashcards/algorithm-design-manual/catalog

What do matching, shortest path, and edge/vertex connectivity all have in common algorithmically?::They can all be reduced to and solved via network flow — recognizing a flow reduction is one of the highest-leverage modeling skills in graph algorithms. #flashcards/algorithm-design-manual/catalog

What is the Chinese postman problem, and what classic algorithm does it reduce to?::Finding the shortest tour that covers every edge of a graph at least once (when no Eulerian cycle exists); it reduces to finding a minimum-weight perfect matching between the graph's odd-degree (or imbalanced) vertices. #flashcards/algorithm-design-manual/catalog

Why is planarity testing described as a "relatively rare" practical need despite its theoretical importance?::Most graph-drawing applications don't require a crossing-free embedding specifically; the book notes it was among the least-visited pages of its companion algorithm repository, even though planar graphs have useful sparsity properties (|E| ≤ 3|V|−6). #flashcards/algorithm-design-manual/catalog

## Part II Catalog — Graph Hard & Computational Geometry Problems
#flashcards/algorithm-design-manual/catalog

What is the best known approximation factor for Vertex Cover, and is a better one known to be impossible?::2-factor via maximal matching; proven no better than 1.1666-factor is possible (Håstad) — whether a better-than-2× algorithm exists is still open. #flashcards/algorithm-design-manual/catalog

Why can clique, independent set, and vertex cover all be solved with the same underlying code?::Karp's 1972 reduction ties them together: max independent set = max clique in the complement graph, and V minus a vertex cover is exactly an independent set. #flashcards/algorithm-design-manual/catalog

What guarantee does the MST-based heuristic give for Euclidean Steiner tree, and who proved it?::Steiner tree / MST ratio ≥ √3/2 ≈ 0.866 (the Gilbert-Pollak conjecture), proved by Du and Hwang after ~20 years open. #flashcards/algorithm-design-manual/catalog

Is graph isomorphism known to be NP-complete?::No — its complexity is still open, conjectured to sit strictly between P and NP-complete, alongside integer factorization. #flashcards/algorithm-design-manual/catalog

What does Vizing's theorem guarantee for edge coloring, and why is it "a reward" over defaulting to vertex coloring?::Any graph is edge-colorable with at most Δ+1 colors (Δ = max degree), constructively in O(nmΔ) time — tighter than the generic line-graph-to-vertex-coloring reduction. #flashcards/algorithm-design-manual/catalog

Why does first-fit-decreasing bin packing work well in practice despite bin packing being NP-complete?::Sorting items largest-first then inserting into the first bin with room provably uses at most 22% more bins than optimal in 1D, usually much closer in practice. #flashcards/algorithm-design-manual/catalog

Why does nearest-neighbor search get fundamentally harder above ~20 dimensions?::A sphere of radius r fills proportionally less of its bounding cube's volume as dimensionality grows, so volume-partitioning structures like kd-trees degenerate toward linear search ("curse of dimensionality"). #flashcards/algorithm-design-manual/catalog

What is the key difference between Hamming distance and Hausdorff distance for shape similarity?::Hamming = area of symmetric difference after overlay (sensitive to boundary noise, needs alignment); Hausdorff = max distance from any point on one shape to its nearest point on the other (asymmetric, robust to uniform boundary fattening but sensitive to thin protrusions). #flashcards/algorithm-design-manual/catalog

What is the standard trick for reducing polygonal-robot motion planning (translation only) to the already-solved point-robot case?::Take the Minkowski sum of each obstacle with the robot's shape ("expanded obstacles"), then solve point-robot shortest path (visibility graph + Dijkstra) in the fattened environment. #flashcards/algorithm-design-manual/catalog

What makes the Delaunay triangulation the "quality triangulation of choice," and what structure is it dual to?::It maximizes the minimum angle over all possible triangulations (avoiding skinny triangles) and is buildable in O(n log n); it is dual to the Voronoi diagram. #flashcards/algorithm-design-manual/catalog

## Part II Catalog — Set/String Problems & Algorithmic Resources
#flashcards/algorithm-design-manual/catalog

What is the key difference between Set Cover and Set Packing?::Set Cover allows elements to be covered multiple times (minimize sets used); Set Packing requires selected subsets to be mutually disjoint (no element covered twice). #flashcards/algorithm-design-manual/catalog

What approximation bound does the greedy heuristic guarantee for Set Cover?::At most ln n times optimal (best known approximation overall is Θ(lg n) times optimal — worse than Vertex Cover's 2x bound). #flashcards/algorithm-design-manual/catalog

Why is Boyer-Moore often preferred over KMP for pattern lengths > 5?::It scans right-to-left and can skip large chunks of text on a mismatch, giving near-sublinear behavior in practice, though KMP has better guaranteed worst-case linear time. #flashcards/algorithm-design-manual/catalog

What does the Aho-Corasick algorithm solve, and in what time?::Searching for k different patterns in a text simultaneously, in linear time, via a single automaton (used in classic fgrep). #flashcards/algorithm-design-manual/catalog

In approximate string matching, what happens if substitution cost exceeds insertion+deletion cost?::Substitutions are never used, and the problem reduces to Longest Common Subsequence. #flashcards/algorithm-design-manual/catalog

What is the Burrows-Wheeler transform and why does it help compression?::It sorts all cyclic shifts of a string and reports the last character of each shift; it's reversible and clusters repeated characters into runs, making the result 10-15% more compressible. #flashcards/algorithm-design-manual/catalog

Why did Skiena recommend against inventing a new cryptosystem?::Only systems that have survived years of public scrutiny (AES, RSA) are trusted; most home-grown cryptosystems have historically been broken. #flashcards/algorithm-design-manual/catalog

What is the time complexity of Hopcroft's DFA minimization algorithm?::O(n log n), improving on the naive O(n^2) partition-refinement approach. #flashcards/algorithm-design-manual/catalog

How does Shortest Common Superstring reduce to TSP?::Build an overlap graph where edge weight (vi,vj) = length of Si minus the overlap of Sj with Si; the minimum-weight Hamiltonian path gives the shortest superstring (an asymmetric TSP instance). #flashcards/algorithm-design-manual/catalog

Why has LEDA become less central to combinatorial computing since 2008?::The modern Python graph ecosystem (NetworkX, igraph, graph-tool) has largely displaced LEDA for everyday graph/combinatorial work, even though LEDA is still commercially sold. #flashcards/algorithm-design-manual/catalog
