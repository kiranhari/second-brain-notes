---
title: "Grokking Algorithms - Links"
tags: [book-notes, algorithms, links]
---

# Grokking Algorithms — Links

Every external link used across this source's notes, one heading per chapter. See each unit note's own "Sources" / "Video" sections for in-context citations.

## Chapter 1 — Introduction to Algorithms

- [Animations from Grokking Algorithms (Manning Publications, feat. author Aditya Bhargava)](https://www.youtube.com/watch?v=oo_sb4luiPo) — official preview reel of the book's own illustrated animations, used as this chapter's Video link.
- [Grokking Algorithms — best data structure and algorithms book for beginners (dev.to, javinpaul)](https://dev.to/javinpaul/grokking-algorithms-best-data-structure-and-algorithms-book-for-beginners-with-python-54cp) — community review flagging the (pre-2nd-edition) book as light on trees/tries.
- [Grokking Algorithms book summary (sobrief.com)](https://sobrief.com/books/grokking-algorithms-an-illustrated-guide-for-programmers-and-other-curious-people) — notes "uneven difficulty levels" and "occasional errors" as a recurring critique.
- [Grokking Algorithms PDF discussion (Hacker News)](https://news.ycombinator.com/item?id=41967900) — community note that the original edition's code was Python 2.
- [Extra, Extra – Read All About It: Nearly All Binary Searches and Mergesorts are Broken (Joshua Bloch, Google Research blog, 2006)](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) — classic fixed-width-integer overflow bug in naive binary search midpoint calculation.

## Chapter 2 — Selection Sort

- [Selection sort — Comparison to other sorting algorithms (Wikipedia)](https://en.wikipedia.org/wiki/Selection_sort) — insertion sort typically beats selection sort on comparisons and adapts to nearly-sorted data; selection sort's edge is minimizing writes (flash/EEPROM use case).
- [Why Arrays Beat Linked Lists on Cache Locality (TheLinuxCode)](https://thelinuxcode.com/why-arrays-beat-linked-lists-on-cache-locality/) — quantifies the chapter's caching claim via CPU cache-line/prefetch mechanics.
- [Linked Lists: Cache Misses and Benchmarks (sudonull.com)](https://sudonull.com/linked-lists-cache-misses-and-benchmarks) — independent 100,000-element benchmark: ~29× slower linked-list traversal vs. array despite equal O(n) class.
- [Array vs. Linked List — Differences and Time Complexity (HappyCoders)](https://www.happycoders.eu/algorithms/array-vs-linked-list/) — per-language pointer-overhead byte counts quantifying linked lists' memory cost.

## Chapter 3 — Recursion

- [Tail Recursion in Python (GeeksforGeeks)](https://www.geeksforgeeks.org/dsa/tail-recursion-in-python/) — confirms Python has no native tail-call optimization and shows the manual iterative conversion.
- [Solving the Impossible: True, Zero-Overhead Tail Call Optimization in Python (DEV Community)](https://dev.to/kylekeon/solving-the-impossible-true-zero-overhead-tail-call-optimization-in-python-15mh) — notes Guido van Rossum's deliberate design stance against TCO in Python.
- [Why Recursion Causes Stack Overflow (and How to Fix It) (thewebtier.com)](https://thewebtier.com/recursion-and-stack-overflow) — concrete stack-size and Python recursion-limit numbers.
- [Recursion vs Iteration: Differences, Examples, When to Use (masaischool.com)](https://www.masaischool.com/resources/recursion-vs-iteration-difference) — tabulates memory/speed/failure-mode tradeoffs.
- [Grokking Algorithms review (programmingwithswift.com)](https://programmingwithswift.com/grokking-algorithms-review/) — independent review praising this chapter's call-stack walkthrough.

## Chapter 4 — Quicksort

- [Quicksort — Formal analysis (Wikipedia)](https://en.wikipedia.org/wiki/Quicksort) — worked worst-case, best-case, and percentile-based average-case proofs the book asserts without deriving.
- [The Sort Algo Every Language Uses (Not Quicksort) — dev.to](https://dev.to/neuraldownload/the-sort-algo-every-language-uses-not-quicksort-3lk2) — on Timsort replacing plain quicksort as Python's/Java's default sort.
- [Timsort explainer — Matt George](https://itsmattgeorge.com/blog/timsort) — history and mechanics of Timsort (insertion sort + merge sort hybrid, adaptive to existing order).
- [How do you avoid a worst-case algorithm for a quicksort? — GeeksforGeeks](https://www.geeksforgeeks.org/dsa/how-do-you-avoid-a-worst-case-algorithm-for-a-quick-sort/) — randomized pivots and median-of-three, and why randomization reduces but doesn't eliminate the O(n²) risk.
- [Pivot Strategies and Randomized Quicksort — Fermi](https://fermi.ai/wiki/cs-algo-pivot-strategies-randomized-quicksort) — introsort and modern hybrid sorts (pdqsort, dual-pivot quicksort) used by C++/Rust/Go/Java.

## Chapter 5 — Hash Tables

- [Hash table — Collision resolution (Wikipedia)](https://en.wikipedia.org/wiki/Hash_table) — formal comparison of separate chaining (this book's method) vs. open addressing (Python's actual `dict` implementation).
- [PEP 456 — Secure and interchangeable hash algorithm (Python.org)](https://peps.python.org/pep-0456/) — the official proposal that made SipHash Python's default string/bytes hash algorithm to defend against hash-flooding (HashDoS) attacks.
- [SipHash (Wikipedia)](https://en.wikipedia.org/wiki/SipHash) — background on SipHash's design and adoption across Python, Ruby, Rust, and Perl.

## Chapter 6 — Breadth-First Search

- [Breadth-first search (Wikipedia)](https://en.wikipedia.org/wiki/Breadth-first_search) — BFS's formal definition, O(V+E) complexity, and its history (Zuse 1945, Moore 1959, Lee's 1961 wire-routing algorithm).
- [Breadth First Search (BFS): Algorithm, Example & GPS Navigation (HackerEarth)](https://blog.hackerearth.com/blog/breadth-first-search-bfs-algorithm-example-gps-navigation) — explains real GPS systems use Dijkstra's/A* rather than plain BFS, since road networks are weighted.
- [Depth-First Search vs. Breadth-First Search (Baeldung)](https://www.baeldung.com/cs/dfs-vs-bfs) — the memory/frontier-shape tradeoff between BFS's queue and DFS's stack, both O(V+E) time.
- [Shortest Paths in Unweighted Graphs Using BFS (Bohrium SciencePedia)](https://www.bohrium.com/en/sciencepedia/feynman/graph_theory_undergraduate-shortest_paths_in_unweighted_graphs_using_BFS) — frames BFS as Dijkstra's algorithm's uniform-weight special case.

## Chapter 7 — Trees

- [Binary Tree Traversal: Four Orders, One Tree (codeintuition.io)](https://www.codeintuition.io/blogs/binary-tree-traversal) — breakdown of pre/in/post/level order, used to supplement terms the book itself never names.
- [Tree traversal — Applications (Wikipedia)](https://en.wikipedia.org/wiki/Tree_traversal) — canonical reference for pre-order (copy/serialize), post-order (delete), in-order (sorted BST output) use cases.
- [Huffman Coding: The 70-Year-Old Algorithm Behind gzip, PNG, and JPEG (dev.to/appexuk)](https://dev.to/appexuk/huffman-coding-the-70-year-old-algorithm-behind-gzip-png-and-jpeg-2f0a) — ties the chapter's toy example to DEFLATE/zlib and the Shannon entropy bound.
- [How It Works, a Worked Example, and Its Role in ZIP, PNG and JPG Compression (telegraphics.com.au)](https://telegraphics.com.au/svn/huffman/) — notes Huffman alone is "obsolete" but omnipresent as a component.
- [What are the real-world applications of huffman coding? (Stack Overflow)](https://stackoverflow.com/questions/2199383/what-are-the-real-world-applications-of-huffman-coding) — documents the pathological near-uniform-frequency case where compression can make output larger.

## Chapter 8 — Balanced Trees

- [AVL Tree vs Red Black Tree: Key Differences and When to Use Each](https://leyaa.ai/codefly/learn/data_structures_theory/qna/avl-tree-vs-red-black-tree) — read-heavy-vs-write-heavy tradeoff between AVL's strict balancing and red-black's relaxed balancing.
- [Red Black Tree vs AVL Tree (GeeksforGeeks)](https://www.geeksforgeeks.org/red-black-tree-vs-avl-tree/) — side-by-side comparison table (balancing strictness, rotation counts, storage overhead).
- [Comparative Performance of the AVL Tree and Three Variants of the Red-Black Tree (arXiv, 2024)](https://arxiv.org/pdf/2406.05162v15) — real benchmark data showing AVL often outperforming red-black variants.
- [Red–black tree — Applications and related data structures (Wikipedia)](https://en.wikipedia.org/wiki/Red%E2%80%93black_tree) — documents real red-black tree usage (Java TreeMap, Linux CFS scheduler/epoll).
- [Splay tree (Grokipedia)](https://grokipedia.com/page/Splay_tree) — explains splay trees' temporal/spatial locality exploitation vs. AVL/red-black/treap.
- [curriculum/algorithms/splay-tree.md (Techtonica, GitHub)](https://github.com/Techtonica/curriculum/blob/main/algorithms/splay-tree.md) — real-world applications (compiler symbol tables, caching, network routers).
- [B+ tree (Wikipedia)](https://en.wikipedia.org/wiki/B%2B_tree) — why real databases use the B+-tree variant specifically.
- [Balanced Multiway Search Trees for Disks (Jyotiprakash Mishra)](https://blog.jyotiprakash.org/b-trees/) — concrete seek-time vs. memory-reference numbers quantifying the chapter's analogy.
- [B-tree — B-tree usage in databases (Wikipedia)](https://en.wikipedia.org/wiki/B-tree) — worked numeric example showing why reducing tree height/levels matters physically.

## Chapter 9 — Dijkstra's Algorithm

- [Dijkstra's algorithm — Negative edge issues (Wikipedia)](https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm) — minimal negative-weight counter-example and the cost of extending Dijkstra for negative edges vs. switching to Bellman–Ford.
- [Why does Dijkstra's Algorithm fail on negative weights? (GeeksforGeeks)](https://www.geeksforgeeks.org/why-does-dijkstras-algorithm-fail-on-negative-weights/) — the "finalized vertex can't be revisited" failure mechanism.
- [A* Search: Dijkstra With a Sense of Direction (bliztek.com)](https://bliztek.com/blog/post/a-star-search-heuristics) — A* as Dijkstra plus a heuristic; real turn-by-turn GPS navigation's use of straight-line-distance heuristics.

## Chapter 10 — Greedy Algorithms

- [Set cover problem — Greedy algorithm (Wikipedia)](https://en.wikipedia.org/wiki/Set_cover_problem) — states the H(n) ≈ ln(n) worst-case approximation bound for greedy set-covering (Chvátal, 1979) and Feige's (1998) inapproximability result.
- [Greedy Approximate Algorithm for Set Cover Problem (GeeksforGeeks)](https://www.geeksforgeeks.org/greedy-approximate-algorithm-for-set-cover-problem/) — complexity/approximation-factor summary.
- [Fair Set Cover (arXiv:2405.11639)](https://arxiv.org/html/2405.11639v3) — real-world set-cover applications (crew scheduling, facility location, computational biology, staffing).
- [What Is NP-Complete? Definition, Examples, And Why It Matters (ITU Online, 2026)](https://www.ituonline.com/tech-definitions/what-is-np-complete-non-deterministic-polynomial-time-complete/) — plain-language NP-complete framing.

## Chapter 11 — Dynamic Programming

- [What is the difference between memoization and dynamic programming? (Stack Overflow)](https://stackoverflow.com/questions/6184869/what-is-the-difference-between-memoization-and-dynamic-programming/6185005) — distinction between memoization (top-down) and tabulation (bottom-up, what this chapter builds without naming it).
- [Dynamic programming (Wikipedia)](https://en.wikipedia.org/wiki/Dynamic_programming) — formal definition of optimal substructure and overlapping subproblems.
- [Knapsack problem (Wikipedia)](https://en.wikipedia.org/wiki/Knapsack_problem) — real-world applications (capital budgeting, cargo loading, cryptography) and the NP-hard-but-pseudo-polynomial nuance.
- [0/1 Knapsack in practice — a deep guide (TheLinuxCode)](https://thelinuxcode.com/01-knapsack-in-practice-a-deep-guide-for-0-1-knapsack-problem0945/) — where 0/1 knapsack shows up in modern systems (ad budgets, edge-device telemetry).
- [Longest Common Subsequence (Fermi wiki)](https://fermi.ai/wiki/cs-algo-longest-common-subsequence) — connects this chapter's LCS grid to `diff`/version control and bioinformatics alignment.
- [Longest common subsequence (Wikipedia)](https://en.wikipedia.org/wiki/Longest_common_subsequence) — formal definition; notes LCS is not necessarily unique.

## Chapter 12 — K-Nearest Neighbors

- [K-nearest neighbors algorithm — Dimension reduction (Wikipedia)](https://en.wikipedia.org/wiki/K-nearest_neighbors_algorithm) — why Euclidean distance becomes unhelpful in high dimensions.
- [How to Find The Optimal Value of K in KNN (GeeksforGeeks, 2026)](https://www.geeksforgeeks.org/machine-learning/how-to-find-the-optimal-value-of-k-in-knn/) — the cross-validation sweep used in practice to pick k.
- [Three Cases Where the Same Data Gives Opposite Results — feature scaling failures (MathIsimple, 2026)](https://www.mathisimple.com/machine-learning/articles/feature-scaling-standardization-failures) — concrete numeric example of unscaled vs. scaled features flipping a KNN-style prediction.

## Chapter 13 — Where to Go Next

- [What Is Perfect Forward Secrecy (PFS)?](https://my-ssl.com/learn/perfect-forward-secrecy) — ephemeral (EC)DHE as the forward-secrecy mechanism; mandatory in TLS 1.3.
- [Diffie–Hellman key exchange — Ephemeral and/or static keys (Wikipedia)](https://en.wikipedia.org/wiki/Diffie%E2%80%93Hellman_key_exchange) — ephemeral vs. static DH variants and their forward-secrecy/authenticity trade-offs.
- [Bloom Filters: How Chrome Checks Billions of Malicious URLs Using Almost No Memory (dev.to)](https://dev.to/rajkiran_389/system-design-23-bloom-filters-how-chrome-checks-billions-of-malicious-urls-using-almost-no-42na) — production walkthrough of Chrome Safe Browsing's Bloom filter use.
- [How Databases Skip Millions of Disk Reads (grindengineer.substack.com)](https://grindengineer.substack.com/p/bloom-filters-how-databases-skip-millions-of-disk-reads) — Bloom filter use in Cassandra/BigTable/HBase and Medium's recommendation system.
- [MapReduce vs Spark (2026) (integrate.io)](https://www.integrate.io/blog/apache-spark-vs-hadoop-mapreduce/) — why most 2026-era teams run Spark rather than classic disk-based Hadoop MapReduce.
- [Hadoop, Apache Spark and Apache Wayang (scalytics.io)](https://www.scalytics.io/blog/apache-hadoop-vs-apache-spark-vs-apache-wayang-the-evolution-of-big-data-processing) — history of MapReduce (Dean & Ghemawat, 2004) and Spark's in-memory successor architecture.
