---
title: "Algorithms, 4th Edition - MOC"
tags: [moc, book-notes, algorithms]
---

# Algorithms, 4th Edition — Map of Content

*Algorithms, 4th Edition* — Robert Sedgewick & Kevin Wayne (Addison-Wesley, 2011). The classic Java-based reference on algorithms and data structures: fundamentals, sorting, searching, graphs, strings, and a final "context" chapter connecting the book's methods to event simulation, B-trees, suffix arrays, maxflow, reductions, and computational intractability. Status: **complete** — all 30 sections across 6 chapters.

## How the chapters fit together

```mermaid
flowchart TD
    subgraph Ch1["Chapter 1 — Fundamentals"]
        C11[1.1 Basic Programming Model] --> C12[1.2 Data Abstraction]
        C12 --> C13[1.3 Bags, Queues, Stacks]
        C13 --> C14[1.4 Analysis of Algorithms]
        C14 --> C15[1.5 Union-Find]
    end
    subgraph Ch2["Chapter 2 — Sorting"]
        C21[2.1 Elementary Sorts] --> C22[2.2 Mergesort]
        C22 --> C23[2.3 Quicksort]
        C23 --> C24[2.4 Priority Queues]
        C24 --> C25[2.5 Applications]
    end
    subgraph Ch3["Chapter 3 — Searching"]
        C31[3.1 Symbol Tables] --> C32[3.2 BSTs]
        C32 --> C33[3.3 Balanced Search Trees]
        C33 --> C34[3.4 Hash Tables]
        C34 --> C35[3.5 Applications]
    end
    subgraph Ch4["Chapter 4 — Graphs"]
        C41[4.1 Undirected Graphs] --> C42[4.2 Directed Graphs]
        C42 --> C43[4.3 Minimum Spanning Trees]
        C43 --> C44[4.4 Shortest Paths]
    end
    subgraph Ch5["Chapter 5 — Strings"]
        C51[5.1 String Sorts] --> C52[5.2 Tries]
        C52 --> C53[5.3 Substring Search]
        C53 --> C54[5.4 Regular Expressions]
        C54 --> C55[5.5 Data Compression]
    end
    subgraph Ch6["Chapter 6 — Context"]
        C61[6.1 Event-Driven Simulation]
        C62[6.2 B-Trees]
        C63[6.3 Suffix Arrays]
        C64[6.4 Network-Flow Algorithms]
        C65[6.5 Reductions]
        C66[6.6 Intractability]
        C62 --> C63 --> C64 --> C65 --> C66
    end
    C15 --> C21
    C25 --> C31
    C35 --> C41
    C44 --> C51
    C55 --> C61
    C32 -.foundation for.-> C62
    C53 -.foundation for.-> C63
    C44 -.foundation for.-> C64
    C44 -.reduces to.-> C65
    C64 -.reduces to.-> C65
```

## Chapter 1 — Fundamentals

| Section | One-line summary | Note |
|---|---|---|
| 1.1 | Java primer via the book's own APIs; `BinarySearch`, static methods, recursion basics | [[Chapter 1.1 - Basic Programming Model]] |
| 1.2 | Designing data types: APIs, implementations, clients; `Point2D`, immutability | [[Chapter 1.2 - Data Abstraction]] |
| 1.3 | Collection ADTs: `Bag`, `Queue`, `Stack` via linked lists and resizing arrays | [[Chapter 1.3 - Bags, Queues, and Stacks]] |
| 1.4 | Big-O/tilde analysis, empirical measurement, the scientific method applied to algorithms | [[Chapter 1.4 - Analysis of Algorithms]] |
| 1.5 | Dynamic connectivity: quick-find, quick-union, weighted union-find with path compression | [[Chapter 1.5 - Case Study — Union-Find]] |

## Chapter 2 — Sorting

| Section | One-line summary | Note |
|---|---|---|
| 2.1 | Selection sort, insertion sort, shellsort; `O(N²)` baselines and the shellsort speedup | [[Chapter 2.1 - Elementary Sorts]] |
| 2.2 | Top-down and bottom-up mergesort; the `O(N log N)` guarantee, stability | [[Chapter 2.2 - Mergesort]] |
| 2.3 | Quicksort's partitioning scheme, 3-way partitioning, randomized pivot selection | [[Chapter 2.3 - Quicksort]] |
| 2.4 | Binary heaps, heapsort, and the `PQ` API underlying event-driven simulation | [[Chapter 2.4 - Priority Queues]] |
| 2.5 | Sort-based reductions: duplicate removal, order statistics, and client applications | [[Chapter 2.5 - Applications]] |

## Chapter 3 — Searching

| Section | One-line summary | Note |
|---|---|---|
| 3.1 | The symbol-table (ordered-map) ADT; `BinarySearchST` as a baseline implementation | [[Chapter 3.1 - Symbol Tables]] |
| 3.2 | Binary search trees: recursive `get`/`put`, the worst-case-linear-height problem | [[Chapter 3.2 - Binary Search Trees]] |
| 3.3 | Red-black BSTs (2-3 tree isomorphism) guaranteeing `O(log N)` worst case | [[Chapter 3.3 - Balanced Search Trees]] |
| 3.4 | Hashing, separate chaining vs. linear probing, amortized `O(1)` performance | [[Chapter 3.4 - Hash Tables]] |
| 3.5 | Symbol-table applications: dictionary clients, inverted indexes, sparse vectors | [[Chapter 3.5 - Applications]] |

## Chapter 4 — Graphs

| Section | One-line summary | Note |
|---|---|---|
| 4.1 | Undirected graph representation, DFS/BFS, connected components | [[Chapter 4.1 - Undirected Graphs]] |
| 4.2 | Digraphs, directed DFS/BFS, topological sort, strong components (Kosaraju-Sharir) | [[Chapter 4.2 - Directed Graphs]] |
| 4.3 | MST via Prim's and Kruskal's algorithms, the cut property | [[Chapter 4.3 - Minimum Spanning Trees]] |
| 4.4 | Dijkstra, topological-sort-based DAG shortest paths, Bellman-Ford for negative weights | [[Chapter 4.4 - Shortest Paths]] |

## Chapter 5 — Strings

| Section | One-line summary | Note |
|---|---|---|
| 5.1 | LSD/MSD radix sort, 3-way string quicksort — exploiting string structure for sub-comparison-sort speed | [[Chapter 5.1 - String Sorts]] |
| 5.2 | R-way tries and TSTs for efficient prefix-based symbol tables | [[Chapter 5.2 - Tries]] |
| 5.3 | Brute-force, Knuth-Morris-Pratt, Boyer-Moore, and Rabin-Karp substring search | [[Chapter 5.3 - Substring Search]] |
| 5.4 | NFA simulation of regular expressions via Thompson's construction | [[Chapter 5.4 - Regular Expressions]] |
| 5.5 | Run-length encoding, Huffman coding, LZW — the compression toolkit | [[Chapter 5.5 - Data Compression]] |

## Chapter 6 — Context

| Section | One-line summary | Note |
|---|---|---|
| 6.1 | Event-driven particle simulation; priority-queue-driven collision prediction | [[Chapter 6.1 - Event-Driven Simulation]] |
| 6.2 | B-trees: page/probe cost model, order-M multiway balance, ~4-5 probes for billions of items | [[Chapter 6.2 - B-Trees]] |
| 6.3 | Suffix arrays: sort suffixes to find the longest repeated substring, keyword-in-context | [[Chapter 6.3 - Suffix Arrays]] |
| 6.4 | Maxflow/Ford-Fulkerson, the maxflow-mincut duality theorem, residual networks | [[Chapter 6.4 - Network-Flow Algorithms]] |
| 6.5 | Reduction as a problem-solving tool: sorting/shortest-paths/maxflow/linear programming as models | [[Chapter 6.5 - Reductions]] |
| 6.6 | P vs. NP, NP-completeness, the Cook-Levin theorem, coping with intractability | [[Chapter 6.6 - Intractability]] |

## Vault structure built

```
Claude Notes/Sources/Algorithms, 4th Edition/
  Chapter N.M - <Title>.md              30 section notes (Chapters 1-6)
  Algorithms, 4th Edition - MOC.md       (this file)
  Algorithms, 4th Edition - Cheat Sheet.md
  Algorithms, 4th Edition - Links.md
  Algorithms, 4th Edition - Canvas.canvas
  Flashcards/
    Algorithms, 4th Edition - Flashcards.md   spaced-repetition deck, all 30 sections
  Practice/
    Chapter N.M - Exercises.md / - Answers.md
    Chapter N.M - Quiz.md / - Answers.md        (tiered: Medium/Hard/Very Hard)
    Chapter N.M - First-Principles Assignments.md / - Answers.md
  Examples/
    Runnable, compiled-and-verified Java examples for every section where the
    book itself presents client code (BinarySearch, sorts, BSTs/RedBlackBST/
    hash tables, graph/digraph/MST/shortest-paths algorithms, string-sort/trie/
    substring-search/NFA/compression clients, BTreeSET, SuffixArray/LRS/KWIC,
    FlowNetwork/FordFulkerson), plus the booksite utility classes (In, StdIn,
    StdOut, MyQueue, MyStack) reimplemented minimally as needed to run them.
```

## Study coverage overview

- **23/30 sections** have: direct quotes, a full "chapter in full" walkthrough, a core-concepts table, a Feynman-style explanation, a first-principles breakdown, Mermaid diagrams, a real-world implementation guide, community-perspective research (2024–2025 updates), exercises, a 8-question tiered quiz (Medium/Hard/Very Hard), first-principles assignments, and flashcards — all with separate spoiler-free answer files.
- **Most sections** also have a verified, compiled-and-run Java example in `Examples/` — the handful that don't (6.1's physics, 6.5's and 6.6's purely conceptual theory) explicitly document why a runnable example wasn't the right fit for that unit.
- **All runnable examples were genuinely compiled and executed**, not just written — this process caught and fixed several real bugs (see "Bugs found during verification" below), rather than taking any client program's correctness on faith.

## Bugs found during verification (across the whole book)

- **`tinyW.txt` transcription bug** (Section 1.1): a stray `99` instead of `84` in the test whitelist file, caught by comparing `BinarySearch`'s actual output against the book's own worked trace.
- **`Topological.isDAG()` inverted condition** (Chapter 4): a `order == null` vs. `order != null` bug that produced false "cycle detected" results on `tinyDAG.txt`.
- **`BTreeSET` stale-routing-key bug** (Section 6.2): the single most involved bug found in this project — a routing position computed from a comparison against a possibly-stale child minimum, rather than from the structurally-known split point, corrupted the tree after certain insertion sequences. Found via systematic test-case minimization (20 keys down to a 10-key minimal failing sequence) and fixed by switching to an index-based sibling-insertion approach. See [[Chapter 6.2 - B-Trees]]'s "Worked example" section for the full story.
- **`tinyTale.txt` newline-vs-wrapped-line transcription bug** (Section 6.3): transcribing the book's five *displayed* lines as five real newline-separated lines (rather than recognizing the "lines" as terminal word-wrap of one continuous line) silently changed the computed longest repeated substring. See [[Chapter 6.3 - Suffix Arrays]]'s "Worked example" section.

These are flagged here deliberately — verifying runnable examples by actually compiling and running them (per this project's original scope decision) is only valuable if the bugs it finds along the way are surfaced, not silently fixed and forgotten.

## Recurring theme across the book

Almost every chapter's central move is the same: **identify the cost model that actually matters for a given context (comparisons for in-memory sorting, probes for external B-trees, augmenting paths for maxflow, poly-time reductions for complexity theory), then design an algorithm that is provably optimal, or provably close to optimal, against exactly that cost model** — the book is less "here are some algorithms" and more "here is how to think precisely about what you're actually paying for."

## Single most important first-principles insight that recurred

**A huge fraction of this book's "surprising" results come from exploiting an asymmetry between two different kinds of cost** — binary search exploits sorted order vs. unsorted scan cost; B-trees exploit page-access cost vs. within-page scan cost; the maxflow-mincut theorem exploits the gap between "a flow's value" and "a cut's capacity" to produce a free optimality certificate; NP-completeness exploits the asymmetry between *finding* a solution and *certifying* one. Recognizing "is there an asymmetry here I can exploit?" is the single most transferable habit this book teaches.

## What this book doesn't cover (flagged across chapters, not a gap in these notes)

- Modern SA-IS-style linear-time suffix array construction (Section 6.3 only covers the sort-based elementary approach).
- Dinic's algorithm, push-relabel, and the 2022 near-linear-time maxflow result (post-dates this 2011-era edition; flagged explicitly in [[Chapter 6.4 - Network-Flow Algorithms]]).
- B+-trees specifically (Section 6.2 covers B-trees; real databases almost universally use the B+-tree variant).
- Parameterized complexity / fixed-parameter tractability (a modern refinement of the P/NP-complete dichotomy covered in [[Chapter 6.6 - Intractability]]).
- Concurrent/parallel algorithms as a first-class topic (briefly touched via parallel precedence-constrained scheduling in Section 6.5, not developed further).

## Links & Cheat Sheet
- [[Algorithms, 4th Edition - Cheat Sheet]] — one-page-per-chapter quick reference.
- [[Algorithms, 4th Edition - Links]] — every external source cited, organized by chapter.
- [[Algorithms, 4th Edition - Flashcards]] — the full spaced-repetition deck.
- `Algorithms, 4th Edition - Canvas.canvas` — a curated visual board (MOC, all 30 section notes, Cheat Sheet, Links, Flashcards) for skimming the whole book's shape at a glance.

## Study Plan
[[Algorithms, 4th Edition - Study Plan]] — a 14-week phased schedule (general mastery goal, 2-4 hrs/week, full read/exercise/quiz/flashcard loop), with spaced review checkpoints and a final mastery pass.
