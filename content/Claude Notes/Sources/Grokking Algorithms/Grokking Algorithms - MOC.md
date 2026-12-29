---
title: "Grokking Algorithms - MOC"
tags: [moc, book-notes, algorithms]
---

# Grokking Algorithms — Map of Content

*Grokking Algorithms*, 2nd Edition — Aditya Y. Bhargava (Manning, 2024). An illustrated, Python-based, beginner-friendly tour of core algorithms and data structures: search, sorting, recursion, hash tables, graphs, trees, shortest paths, greedy/DP optimization, and a first taste of machine learning. Status: **complete** — all 13 chapters.

## Chapters

| # | One-line description | Note |
|---|---|---|
| 1 | Binary search halves a sorted list each step (O(log n)); Big O measures operation-count growth, not seconds | [[Chapter 1 - Introduction to Algorithms]] |
| 2 | Arrays (fast reads) vs. linked lists (fast inserts); selection sort — simple but O(n²) | [[Chapter 2 - Selection Sort]] |
| 3 | A function calling itself, stopped by a base case; every call gets its own call-stack frame | [[Chapter 3 - Recursion]] |
| 4 | Divide and conquer; quicksort partitions around a pivot — O(n log n) average, O(n²) worst | [[Chapter 4 - Quicksort]] |
| 5 | A hash function + an array; O(1) average lookup, but collisions and load factor can collapse it to O(n) | [[Chapter 5 - Hash Tables]] |
| 6 | Graphs model connections; BFS explores outward in rings via a queue, guaranteeing shortest (fewest-hop) paths | [[Chapter 6 - Breadth-First Search]] |
| 7 | Trees are acyclic rooted graphs; DFS traversal and Huffman coding (frequency-weighted binary tree compression) | [[Chapter 7 - Trees]] |
| 8 | Plain BSTs can degenerate to O(n) height; AVL trees, splay trees, and B-trees each fix that differently | [[Chapter 8 - Balanced Trees]] |
| 9 | Dijkstra's algorithm greedily finalizes the cheapest unvisited node on weighted graphs — breaks on negative weights | [[Chapter 9 - Dijkstra's Algorithm]] |
| 10 | Greedy picks the locally-best choice every step — exact for scheduling, approximate for knapsack/set-covering (NP-complete) | [[Chapter 10 - Greedy Algorithms]] |
| 11 | Dynamic programming fills a subproblem grid to solve knapsack *exactly*, plus longest common substring/subsequence | [[Chapter 11 - Dynamic Programming]] |
| 12 | K-nearest neighbors classifies/predicts from the k closest labeled points — the book's first statistical, ML algorithm | [[Chapter 12 - K-Nearest Neighbors]] |
| 13 | A survey of 11 further topics: linear regression, inverted indexes, Fourier transform, parallel/map-reduce, Bloom filters/HyperLogLog, Diffie–Hellman, LSH, min heaps, linear programming, epilogue | [[Chapter 13 - Where to Go Next]] |

## How the chapters fit together

Not a straight line — four thematic families emerge, cross-linked below: **foundations** (ch. 1–3), the **data-structure spine** (arrays/lists → hash tables and trees, ch. 2/5/7/8), the **graph family** (BFS, trees, Dijkstra all share traversal/queue machinery, ch. 6/7/9), **optimization twins** (greedy and DP both solve knapsack, ch. 10/11), and the **beyond-classical-algorithms wing** (KNN and the ch. 13 survey, ch. 12/13).

```mermaid
flowchart TD
    subgraph Foundations["Foundations"]
        C1[1. Intro — Binary Search, Big O]
        C2[2. Selection Sort — Arrays vs Linked Lists]
        C3[3. Recursion — Base Case, Call Stack]
    end

    subgraph Spine["Data-structure spine"]
        C4[4. Quicksort — D&C on arrays]
        C5[5. Hash Tables — array + hash fn]
        C7[7. Trees — DFS, Huffman coding]
        C8[8. Balanced Trees — AVL, Splay, B-trees]
    end

    subgraph Graphs["Graph family"]
        C6[6. BFS — shortest hop-count path]
        C9[9. Dijkstra — shortest weighted path]
    end

    subgraph Optimize["Optimization twins — both solve knapsack"]
        C10[10. Greedy — exact or approximate]
        C11[11. Dynamic Programming — exact]
    end

    subgraph Beyond["Beyond classical algorithms"]
        C12[12. KNN — statistical, ML on-ramp]
        C13[13. Where to Go Next — 11-topic survey]
    end

    C1 --> C2 --> C3 --> C4
    C2 -- "arrays+a trivial hash fn, foreshadowed in 2.5" --> C5
    C3 -- "recursion underlies DFS" --> C7
    C2 -- "linked structure underlies" --> C7
    C7 --> C8
    C5 -- "graph stored as dict of adjacency lists" --> C6
    C6 -- "shares queue/traversal machinery" --> C9
    C7 -- "trees are acyclic graphs" --> C6
    C8 -- "B-trees are the disk-bound cousin of heaps (ch.13)" --> C13
    C9 -- "greedy lock-in, like ch.10" --> C10
    C10 -- "knapsack: approximate" --> Knapsack{{Knapsack problem}}
    C11 -- "knapsack: exact" --> Knapsack
    C9 -- "heapq upgrades Dijkstra from O(V²) to O((V+E)logV)" --> C13
    C4 -. "D&C recursion, contrasted with DP's grid-building" .-> C11
    C11 --> C12
    C12 --> C13
    C1 -. "O(n!) TSP anchors NP-complete framing reused in" .-> C10
```

## Vault structure built

```
Claude Notes/Sources/Grokking Algorithms/
  Chapter 1 - Introduction to Algorithms.md         .. Chapter 13 - Where to Go Next.md   (13 chapter notes)
  Grokking Algorithms - MOC.md                       (this file)
  Grokking Algorithms - Cheat Sheet.md
  Grokking Algorithms - Links.md
  Grokking Algorithms - Canvas.canvas
  Flashcards/
    Grokking Algorithms - Flashcards.md               spaced-repetition deck, tagged #flashcards/grokking-algorithms/chN
  Practice/
    Chapter N - Exercises.md / - Answers.md            6-10 applied questions per chapter
    Chapter N - Quiz.md / - Answers.md                  15 tiered MCQs per chapter (5 Medium / 5 Hard / 5 Very Hard)
    Chapter N - First-Principles Assignments.md / - Answers.md   4 assignments per chapter (3 for ch.13)
  Examples/
    13 runnable Python scripts, one per chapter (binary_search.py, selection_sort.py, recursion.py,
    quicksort.py, hash_table.py, breadth_first_search.py, trees.py, balanced_trees.py, dijkstra.py,
    greedy_set_cover.py, dynamic_programming.py, k_nearest_neighbors.py, where_to_go_next.py)
  Images/
    38 extracted figures from the source PDF
```

## Study coverage overview

| Chapter | Exercises | Quiz questions | First-principles assignments |
|---|---|---|---|
| 1 | 6 | 15 (5/5/5) | 4 |
| 2 | 8 | 15 (5/5/5) | 4 |
| 3 | 6 | 15 (5/5/5) | 4 |
| 4 | 9 | 15 (5/5/5) | 4 |
| 5 | 9 | 15 (5/5/5) | 4 |
| 6 | 6 | 15 (5/5/5) | 4 |
| 7 | 8 | 15 (5/5/5) | 4 |
| 8 | 10 | 15 (5/5/5) | 4 |
| 9 | 6 | 15 (5/5/5) | 4 |
| 10 | 8 | 15 (5/5/5) | 4 |
| 11 | 7 | 15 (5/5/5) | 4 |
| 12 | 6 | 15 (5/5/5) | 4 |
| 13 | 6 | 15 (5/5/5) | 3 |
| **Total** | **95** | **195** | **51** |

Every chapter also has a full flashcard set in [[Grokking Algorithms - Flashcards]] (tagged `#flashcards/grokking-algorithms/chN`) and a separate, spoiler-free Answers file for each of the three practice types above.

## Guides

- [[Grokking Algorithms - Cheat Sheet]] — one dense, low-prose reference page: every term/Big-O/algorithm by chapter, a Python-construct quick-reference, and an "if you're trying to do X" lookup table.
- `Grokking Algorithms - Canvas.canvas` — a skimmable visual board with a gist card + file link per chapter, plus guides/trackers.
- [[Grokking Algorithms - Flashcards]] — the full spaced-repetition deck.
- [[Grokking Algorithms - Links]] — every external source cited, organized by chapter.
- **Study Plan: pending.** Deliberately not built yet — a phased study schedule requires asking the user for their pace/goals first, same as the "Algorithms, 4th Edition" source's Study Plan was built as a separate, explicit step.

## Open decisions (consolidated from every chapter's "Questions / things to decide")

- **Big O cheat sheet timing** (ch. 1): started now in the Cheat Sheet below rather than deferred.
- **Forward-reference stub for average-case vs. worst-case** (ch. 1): resolved — chapter 4 covers it; no stub needed since both notes now exist and cross-link.
- **Sorting-algorithms comparison note** (ch. 2, ch. 4): not yet built as a standalone note; partially covered in the Cheat Sheet's "if you're trying to do X" table below. Still open whether a dedicated comparison note (selection sort vs. quicksort, with the community-sourced benchmark numbers) is worth a standalone file.
- **Array-of-linked-lists → hash table forward stub** (ch. 2): resolved — chapter 5 now exists and is cross-linked.
- **Stack vs. queue vs. call stack comparison note** (ch. 3): still open — chapters 3, 6, and 9 each introduce one of these; no dedicated comparison note exists yet.
- **`sys.setrecursionlimit()` / trampolining standalone note** (ch. 3): still open, flagged as optional.
- **Pivot-selection forward-flag** (ch. 4): resolved by this chapter's own community-perspective section (median-of-three, introsort, 3-way partition); the book itself never revisits it.
- **Open-addressing (Python's real `dict`) deeper treatment** (ch. 5): still open — only touched via the "Algorithms, 4th Edition" cross-reference; no dedicated note in this source.
- **Data-structures comparison cheat sheet** (ch. 5): now covered by this Cheat Sheet.
- **DFS forward-stub before chapter 7** (ch. 6): resolved — chapter 7 now exists.
- **Topological sort / trees as their own stub notes** (ch. 6): trees got their own chapter (7); topological sort remains folded into chapter 6's note only, no standalone note yet.
- **Pre/in/post-order DFS variants note** (ch. 7): still open — chapter 8 uses BST traversal constantly but no dedicated traversal-order note exists.
- **AVL deletion / four-rotation-case deep dive** (ch. 8): still open, flagged as optional.
- **Bellman–Ford dedicated note** (ch. 9): still open — named only as a cross-reference pointer; no source in this vault implements it yet.
- **Revisit ch. 9's O(V²) vs. O((V+E) log V) claim once heaps are covered** (ch. 9): resolved — chapter 13 covers min heaps and the Cheat Sheet below links them.
- **Harmonic-number H(n) bound for greedy set-covering, worked example** (ch. 10): still open.
- **Forward stub: revisit ch. 10's knapsack framing once ch. 11's DP exists** (ch. 10): resolved — chapter 11 now exists and cross-links back; see "Recurring theme" below.
- **DP problem-recognition checklist note** (ch. 11): still open — would consolidate optimal-substructure / overlapping-subproblems / discreteness checks.
- **Memoization/tabulation terminology cross-reference** (ch. 11): still open — no other source in this vault covers it yet.
- **Curse of dimensionality / feature-scaling standalone note** (ch. 12): still open.
- **Cosine similarity supplementary note** (ch. 12): still open, flagged as optional.
- **Forward secrecy / TLS 1.3 dedicated stub** (ch. 13): still open.

## Recurring theme across the chapters

**The book's simple teaching version vs. the production-grade variant** surfaces repeatedly, almost every time a "beginner-friendly" implementation is introduced: hand-rolled `binary_search` vs. Python's `bisect` module (ch. 1); separate chaining vs. the open-addressing scheme Python's actual `dict` uses (ch. 5); Lomuto-style first-element-pivot quicksort vs. Timsort, what `list.sort()` actually runs (ch. 4); AVL trees' strict rebalancing vs. red-black trees, what most language standard libraries actually ship (ch. 8); Dijkstra's O(V²) array-scan vs. the `heapq`-backed O((V+E) log V) version (ch. 9, resolved by ch. 13's min-heap coverage); and greedy's approximate knapsack vs. dynamic programming's exact knapsack (ch. 10 vs. 11). The pattern: the book always teaches the mechanism that makes the *idea* clear, then each chapter's "community perspective" section names the real-world version that trades that clarity for speed or correctness at scale.

## Links & Cheat Sheet
- [[Grokking Algorithms - Cheat Sheet]] — one-page quick reference, organized by chapter.
- [[Grokking Algorithms - Links]] — every external source cited, organized by chapter.
- [[Grokking Algorithms - Flashcards]] — the full spaced-repetition deck.
- `Grokking Algorithms - Canvas.canvas` — a curated visual board (gist card + file link per chapter, plus guides/trackers) for skimming the whole book's shape at a glance.

## Study Plan
[[Algorithms Study Plan]] — combined plan interleaving this book with [[The Algorithm Design Manual - MOC|The Algorithm Design Manual]].
