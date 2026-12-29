---
title: "The Algorithm Design Manual - Links"
tags: [book-notes, links, reference]
---

# The Algorithm Design Manual — Links

Every external link actually cited across this book's notes, grouped by chapter.

## Chapter 1 — Introduction to Algorithm Design
- [Review of "The Algorithm Design Manual" (Gareth McCaughan)](https://www.mccaughan.org.uk/g/books/alg-design.html) — independent assessment of the book's informal, proof-light style compared to more rigorous texts.
- ["I'll start out with the classic: Introduction to Algorithms a.k.a. CLRS" (Hacker News, 2012)](https://news.ycombinator.com/item?id=3784460) — community discussion contrasting Skiena's idea-first style with CLRS's rigor-first style.
- [Hacker News discussion comparing Skiena and CLRS (2011)](https://news.ycombinator.com/item?id=2914455) — further community comparison of the two books' tradeoffs.
- [In Skiena's Psychic Modeling example, why is j included in the initial model... (Computer Science Stack Exchange, Dec 2025)](https://cs.stackexchange.com/questions/175933/in-skiena-s-psychic-modeling-example-why-is-included-in-the-initial-model-wh) — a live, specific community question about this exact chapter's war story.
- [Skiena's Algorithm Design / Analysis of Algorithms lecture videos (Stony Brook University)](https://www3.cs.stonybrook.edu/~skiena/373/videos/) — the book's own author teaching this material, with both 2016 in-class and 2020 Zoom recordings.

## Chapter 2 — Algorithm Analysis
- [A visual introduction to big O notation (Hacker News discussion, Aug 2025)](https://news.ycombinator.com/item?id=45002182) — community correction of the "Big O always means worst-case" misconception.
- [Hacker News discussion citing Knuth's clarifying note on Big O as a function class (Oct 2025)](https://news.ycombinator.com/item?id=45520316)
- [Hacker News discussion on Big O vs. real-world performance debugging (Aug 2025)](https://news.ycombinator.com/item?id=45026541)
- [Skiena's Lecture 2: Asymptotic Notation, Stony Brook CSE 373 (lecture notes PDF)](https://www3.cs.stonybrook.edu/~skiena/373/videos/pdf/L2.pdf)

## Chapter 3 — Data Structures
- [Arrays vs Linked Lists: Why Big-O Alone Doesn't Explain the Tradeoff](https://dev.to/codeintuition/arrays-vs-linked-lists-why-big-o-alone-doesnt-explain-the-tradeoff-foa)
- [Arrays vs Linked Lists: Why the Textbook Winner Loses on Real Hardware](https://dev.to/vahid_aghajani_60ce9dbec9/arrays-vs-linked-lists-why-the-textbook-winner-loses-on-real-hardware-34fj)
- [Why Arrays Beat Linked Lists on Cache Locality](https://thelinuxcode.com/why-arrays-beat-linked-lists-on-cache-locality/)
- [Rabin-Karp and Rolling Hashes (Fermi wiki)](https://fermi.ai/wiki/cs-algo-rabin-karp)
- [Rabin-Karp Algorithm (CRV Science)](https://crvscience.com/wiki/rabin-karp-algorithm)

## Chapter 4 — Sorting and Searching
- [How I Avoid QuickSort Worst-Case Behavior in Real Systems (TheLinuxCode, 2026)](https://thelinuxcode.com/how-i-avoid-quicksorts-on%C2%B2-trap-pivoting-partitioning-and-production-guardrails/) — production-engineering perspective on randomized pivots, introsort fallbacks, and why "unlikely" isn't "impossible."
- [Heapsort § Comparison with other sorts (Wikipedia)](https://en.wikipedia.org/wiki/Heapsort) — cache-locality explanation for why quicksort beats heapsort in practice despite matching Big-Oh bounds, and why introsort hybrids exist.

## Chapter 5 — Graph Traversal
- [AlgoMaster — Articulation Points and Bridges](https://algomaster.io) (via web search; Tarjan's algorithm explainer)
- [GeeksforGeeks — Articulation Points](https://www.geeksforgeeks.org/) (via web search)
- [Biconnected component (Wikipedia)](https://en.wikipedia.org/wiki/Biconnected_component)
- [Why Arrays Beat Linked Lists on Cache Locality / codeintuition.io — BFS vs DFS practical guide](https://thelinuxcode.com/)
- [learngraphtheory.org](http://learngraphtheory.org/) — interactive graph traversal visualizer

## Chapter 6 — Weighted Graph Algorithms
- Practice: [[Chapter 6 - Exercises]] · [[Chapter 6 - Quiz]] · [[Chapter 6 - First-Principles Assignments]] (+ Answers variants)

## Chapter 7 — Combinatorial Search and Heuristic Methods
- [Recursion and Backtracking for Coding Interviews (2026 Guide)](https://techscreen.app/articles/recursion-and-backtracking-interview-guide-2026)
- [Backtracking Interview Questions: Choose, Explore, Un-Choose](https://prachub.com/resources/backtracking)
- [Stony Brook CSE 373 Lecture 14: Backtracking (slides)](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec14.pdf)
- [Stony Brook CSE 373 Lecture 15: Heuristic Search (slides)](https://www3.cs.stonybrook.edu/~sael/teaching/cse373/slides/CSE373_Lec15.pdf)

## Chapter 8 — Dynamic Programming
- [[Chapter 1 - Introduction to Algorithm Design]] — counter-example discipline reused in Section 8.7

## Chapter 9 — Intractable Problems and Approximation Algorithms
- [Clay Mathematics Institute — P vs NP](https://www.claymath.org/millennium/p-vs-np/)
- [Wikipedia — P versus NP problem](https://en.wikipedia.org/wiki/P_versus_NP_problem)
- [A SAT-based Approach for Specification, Analysis, and Justification of Reductions between NP-complete Problems (arXiv 2511.18639)](https://arxiv.org/html/2511.18639)
- [ASP-Completeness Proofs of Puzzles Using the T-Metacell Framework (arXiv 2508.11570)](https://arxiv.org/html/2508.11570v1)
- [Skiena's older Audio/Video Lectures (1997 & 2007)](https://www3.cs.stonybrook.edu/~algorith/video-lectures/)

## Chapter 10 — How to Design Algorithms
- [[Chapter 10 - How to Design Algorithms]] — the 5-step algorithm-design checklist (understand → brute force/heuristic → catalog check → special cases → paradigm match), closing Part I.

## Part II Catalog — Algorithmic Resources (Chapter 19)
- Web search confirmed NetworkX (3.6/3.7, actively developed, has a legacy LEDA-format reader) and competitors igraph/graph-tool/NetworKit/rustworkx are the current standard Python graph tools, with Boost Graph Library still actively used in C++. LEDA itself remains commercially available but niche today.
