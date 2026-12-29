---
title: "Chapter 7 — Quiz — Answers"
tags: [book-notes, algorithm-design-manual, quiz, answers]
---

# Chapter 7 — Quiz — Answers
Questions: [[Chapter 7 - Quiz]]

## Medium

**M1. B.** The book's generic `backtrack()` is customized for any application via exactly five hooks: `is_a_solution` (is the current partial vector complete?), `construct_candidates` (what are the legal next values?), `process_solution` (what to do with a finished solution), and `make_move`/`unmake_move` (incrementally update/revert an auxiliary data structure). (A), (C), (D) invent plausible-sounding but fabricated hook names.

**M2. B.** The book states DFS's current state is "completely represented by the path from the root to the current search depth-first node" — space proportional to tree *height* — while BFS's queue stores every node at the current level, proportional to tree *width*, which "grows exponentially in its height" for most interesting problems. (A) is false — neither DFS nor BFS inherently finds the optimum first without an objective-aware search like branch-and-bound. (C) is false — the book explicitly gives a recursive BFS-adjacent discussion; recursion is specifically what makes DFS elegant, not what makes BFS impossible. (D) is false — both visit the same total set of nodes if run to completion; the difference is space, not total node count.

**M3. B.** The book reports simulated annealing at 36,617.4 (9.2% over the optimal 33,523.7) using 1.5 million iterations — matching or beating hill climbing's 40,121.2 (19.6% over) and far beating random sampling's 101,712.8 (over 3x optimal). (A), (C), (D) invert or flatten this clearly-stated ranking.

## Hard

**H1. B.** Table 7.1 shows "most constrained + local count" already solves Easy/Medium fast (48/84 steps) but still takes 1,243,838 steps on Hard; adding look-ahead (detecting that some *other* open square has zero remaining candidates, before even selecting it) drops Hard to 10,374 steps — the single largest marginal jump in the table, and the book explicitly credits look-ahead as "the best way to prune a search." (A), (C), (D) are fabricated factors never mentioned in the war story.

**H2. B.** A strong attack respects blocking pieces (expensive — you must trace lines of sight); a weak attack ignores blocking entirely (cheap). Because any strong-attack-covering board is necessarily also a weak-attack-covering board (strong attacks are a subset of weak attacks), you can run a cheap first pass that eliminates any board where even weak coverage fails — pruning a huge number of boards with a single inexpensive check, before ever paying for the expensive blocking-aware check on the much smaller surviving set. (A), (C), (D) invent mechanisms not described in the war story.

## Very Hard

**V1. B.** Matching works cleanly only for 2-part assemblies (pairs of part instances within tolerance); since "everyone knows not-radios have more than two parts," the real problem becomes matching on **hypergraphs** (edges spanning 3+ vertices), which is NP-complete and can even take exponential time just to enumerate candidate hyperedges. Skiena's corrected model reframed it as **constrained bin packing** (each not-radio = a bin with a total-defect capacity, each part = an item, with the added constraint that each bin needs exactly one item per part type), solved with simulated annealing. (A), (C), (D) invent technical obstacles the war story never mentions.

**V2. B.** The book's point is specifically that measuring speedup against your *own* 1-processor version is misleading, because that baseline ("the one-processor parallel version of your code") is typically a weak sequential algorithm to begin with — chosen for ease of parallelization, not for sequential quality. The minimax/alpha-beta example makes this concrete: brute-force tree search parallelizes trivially and shows great "speedup," but switching to the smarter *sequential* alpha-beta algorithm can save 99.99% of the work outright, dwarfing any speedup number from parallelizing the weaker brute-force version. (A), (C), (D) invent unrelated or fabricated limitations.
