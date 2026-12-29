---
title: "The Algorithm Design Manual — MOC"
tags: [moc, book-notes, algorithms, algorithm-design-manual]
status: done
---

# The Algorithm Design Manual — Map of Content

*Steven S. Skiena, 2nd ed. (Springer, 2008).* Full-recipe book-to-obsidian-notes treatment: Part I's nine narrative chapters + synthesis chapter, each with quotes, a full walkthrough, a core-concepts table, a Feynman explainer, first-principles breakdowns, Mermaid diagrams, runnable code examples, a real-world implementation guide, cited community research, exercises/quiz/first-principles practice sets, and flashcards. Part II's "Hitchhiker's Guide to Algorithms" catalog (~75 reference problems) is deliberately scoped lighter — see "How Part II was scoped" below.

## Part I — Practical Algorithm Design

| # | Chapter | One-line hook |
|---|---|---|
| 1 | [[Chapter 1 - Introduction to Algorithm Design]] | Algorithms vs. heuristics; counter-examples; recursion = induction; modeling into 7 combinatorial objects |
| 2 | [[Chapter 2 - Algorithm Analysis]] | The RAM model, Big-Oh/Big-Omega/Big-Theta, dominance relations, logarithms, the Pyramids war story |
| 3 | [[Chapter 3 - Data Structures]] | Contiguous vs. linked, dictionaries, BSTs, priority queues, hashing, suffix structures |
| 4 | [[Chapter 4 - Sorting and Searching]] | Heapsort, mergesort, quicksort + randomization, binary search, divide-and-conquer recurrences |
| 5 | [[Chapter 5 - Graph Traversal]] | BFS/DFS, connected components, two-coloring, articulation vertices, topological sort, SCCs |
| 6 | [[Chapter 6 - Weighted Graph Algorithms]] | Prim's/Kruskal's MST, union-find, Dijkstra's, Floyd-Warshall, network flow/bipartite matching |
| 7 | [[Chapter 7 - Combinatorial Search and Heuristic Methods]] | Backtracking, pruning, Sudoku, random sampling, local search, simulated annealing |
| 8 | [[Chapter 8 - Dynamic Programming]] | Caching vs. computation, edit distance, longest increasing sequence, principle of optimality |
| 9 | [[Chapter 9 - Intractable Problems and Approximation Algorithms]] | Reductions, P vs. NP, NP-completeness proofs, approximation algorithms |
| 10 | [[Chapter 10 - How to Design Algorithms]] | The book's own 5-step design checklist, closing Part I |

## Part II — The Hitchhiker's Guide to Algorithms (Catalog)

| Ch | Catalog note | Problems covered |
|---|---|---|
| 12 | [[Chapter 12 - Catalog - Data Structures]] | Dictionaries, Priority Queues, Suffix Trees/Arrays, Graph Data Structures, Set Data Structures, Kd-Trees |
| 13 | [[Chapter 13 - Catalog - Numerical Problems]] | Linear Equations, Bandwidth Reduction, Matrix Multiplication, Determinants/Permanents, Optimization, Linear Programming, RNG, Factoring/Primality, Arbitrary-Precision Arithmetic, Knapsack, DFT |
| 14 | [[Chapter 14 - Catalog - Combinatorial Problems]] | Sorting, Searching, Median/Selection, Generating Permutations/Subsets/Partitions/Graphs, Calendrical Calculations, Job Scheduling, Satisfiability |
| 15 | [[Chapter 15 - Catalog - Graph Problems Polynomial-Time]] | Connected Components, Topological Sorting, MST, Shortest Path, Transitive Closure, Matching, Eulerian Cycle, Connectivity, Network Flow, Graph Drawing, Planarity |
| 16 | [[Chapter 16 - Catalog - Graph Problems Hard]] | Clique, Independent Set, Vertex Cover, TSP, Hamiltonian Cycle, Graph Partition, Vertex/Edge Coloring, Graph Isomorphism, Steiner Tree, Feedback Sets |
| 17 | [[Chapter 17 - Catalog - Computational Geometry]] | Robust Primitives, Convex Hull, Triangulation, Voronoi Diagrams, Nearest Neighbor, Range Search, Point Location, Intersection Detection, Bin Packing, Medial-Axis, Polygon Partitioning/Simplifying, Shape Similarity, Motion Planning, Line Arrangements, Minkowski Sum |
| 18 | [[Chapter 18 - Catalog - Set and String Problems]] | Set Cover, Set Packing, String Matching, Approximate String Matching, Text Compression, Cryptography, FSM Minimization, Longest Common Substring/Subsequence, Shortest Common Superstring |
| 19 | [[Chapter 19 - Algorithmic Resources]] | Software systems (LEDA, CGAL, Boost Graph Library, etc.), data sources, bibliographic resources, consulting — thin appendix, one consolidated note |

### How Part II was scoped (read this before expecting ~75 full chapters)
Part II is explicitly a **reference catalog** of roughly 75 standard algorithmic problem types, not a sequence of narrative chapters — the book itself presents each entry in a fixed, compact format (Input/Output, Discussion, Implementations, Related Problems), designed for lookup rather than cover-to-cover reading. Giving each of the ~75 entries the same full-recipe treatment as Part I's narrative chapters (quotes, Feynman explainer, first-principles breakdowns, a dedicated practice set, flashcards, etc.) would have produced ~75 largely repetitive units at a cost disproportionate to the actual content — the book's own catalog entries are typically 2-5 pages of definition + practical notes + pointers, not multi-section narrative arguments.

Instead, each of Part II's 7 top-level catalog chapters (12 through 18) got **one well-organized reference note**, preserving everything genuinely useful per problem — its one-line definition, precise input/output, the book's own practical discussion (named algorithms, real applications, complexity facts), its related-problem cross-references, and implementation/library pointers — plus a chapter-level cross-reference map and a "Claude's pick" of the most practically useful 2-3 entries per chapter. Chapter 19 ("Algorithmic Resources") is a thin appendix about software libraries and data sources, not catalog content, so it got one short consolidated note rather than catalog treatment.

This means Part II has no per-problem exercises/quiz/flashcards/first-principles sets — those exist for Part I's 10 narrative chapters, where there's a genuine argument/technique to internalize per unit, not just a definition to look up.

## Cross-cutting threads worth tracing across the whole book
- **The counter-example discipline** (Ch 1) recurs explicitly in Ch 4 (quicksort's adversarial worst case), Ch 6 (Prim's/Kruskal's correctness proofs), and Ch 8 (the "cavalier extension claim" bug class revisited in DP's principle of optimality).
- **Modeling into one of 7 combinatorial objects** (Ch 1, Section 1.4) is the organizing idea behind the entire Part II catalog — every catalog chapter is effectively "here's what's known once you've modeled your problem as X."
- **The reduction web**: Ch 9's SAT → 3-SAT → Vertex Cover → Independent Set → Clique chain is the backbone connecting Ch 16's hard graph problems and Ch 18's Set Cover back to Ch 1's own Psychic Modeling war story (which Skiena's team originally modeled as Set Cover).
- **Design Graphs, Not Algorithms** (Ch 6.6) and the 5-step checklist (Ch 10) both converge on the same meta-lesson: recognizing a standard structure/paradigm beats inventing new machinery.
- **War stories** run through every Part I chapter (17 total across Ch 1-9) and are the book's main vehicle for showing the modeling process failing and recovering in realistic conditions — see the Cheat Sheet's "War story index" for the full list.

## Study material index
- [[The Algorithm Design Manual - Cheat Sheet|Cheat Sheet]] — one-page quick reference (algorithms, complexities, decision guide)
- [[The Algorithm Design Manual - Canvas|Canvas]] — visual board with per-chapter gists
- [[The Algorithm Design Manual - Links|Links]] — every external link cited, by chapter
- [[The Algorithm Design Manual - Flashcards|Flashcards]] — running spaced-repetition deck, tagged by chapter
- Practice sets: `Practice/Chapter N - Exercises/Quiz/First-Principles Assignments.md` (+ Answers), Chapters 1-10
- Study Plan: [[Algorithms Study Plan]] — combined plan interleaving this book with [[Grokking Algorithms - MOC|Grokking Algorithms]]

## Related
- Sibling source in this vault: [[Grokking Algorithms - MOC|Grokking Algorithms]] (lighter, Python-illustrated introduction — useful as a gentler on-ramp before or alongside this book)
