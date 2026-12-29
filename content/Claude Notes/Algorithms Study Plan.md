---
title: "Algorithms Study Plan — Grokking Algorithms + The Algorithm Design Manual"
tags: [study-plan, algorithms, book-notes, grokking-algorithms, algorithm-design-manual]
status: active
---

# Algorithms Study Plan

> **Scope note:** this is a *cross-source* plan covering two separate book sources in this vault, so it lives here at the `Claude Notes` root rather than inside either book's own folder:
> - [[Grokking Algorithms - MOC|Grokking Algorithms]] (`Claude Notes/Sources/Grokking Algorithms/`)
> - [[The Algorithm Design Manual - MOC|The Algorithm Design Manual]] (`Claude Notes/Sources/The Algorithm Design Manual/`)

**Goal:** general mastery / long-term retention (not interview cramming). **Pace:** open-ended, ~3–5 hrs/week. **Structure:** one combined plan — Grokking Algorithms' intuitive pass on a topic comes shortly before or alongside The Algorithm Design Manual's deeper, rigorous pass on the same topic.

## Honest scope and duration

- Grokking Algorithms: 13 chapters (all core, narrative).
- The Algorithm Design Manual: 10 narrative chapters (Part I) + 7 catalog reference notes (ch.12–18, lighter-touch, no practice sets) + 1 thin appendix (ch.19).
- That's **23 real chapter-equivalent core units** (13 + 10) plus 8 lighter catalog/appendix units to sequence around them.
- At 1–2 paired topics per week and ~3–5 hrs/week, the core pairing alone runs **~14–16 weeks**. Folding in the catalog/appendix units, review checkpoints, and the final mastery session honestly lands this at **roughly 20–22 weeks — about 5 months**, not a few weeks. This is deliberate for retention, not padding.

## Plan at a glance

```mermaid
flowchart TD
    P1["Phase 1 (wk 1-3)\nFoundations + Sorting\nGrokking 1-4 / ADM 1-4"]
    P2["Phase 2 (wk 4-6)\nData Structures + Trees\nGrokking 5,7,8 / ADM 3"]
    P3["Phase 3 (wk 7-9)\nGraphs + Shortest Paths\nGrokking 6,9 / ADM 5-6"]
    P4["Phase 4 (wk 10-12)\nOptimization: Greedy + DP\nGrokking 10-11 / ADM 8"]
    P5["Phase 5 (wk 13-14)\nIntractability + Search Heuristics\nGrokking (NP framing, ch.1) / ADM 7,9"]
    P6["Phase 6 (wk 15-17)\nBeyond-classical + Design Process\nGrokking 12-13 / ADM 2,10"]
    P7["Phase 7 (wk 18-20)\nADM Part II Catalog sweep\nADM ch.12-19"]
    P8["Phase 8 (wk 21-22)\nFinal Mastery Checkpoint\nVery-Hard quiz tier + toughest FP assignments, both books"]

    P1 --> P2 --> P3 --> P4 --> P5 --> P6 --> P7 --> P8

    R1["Review: wk1 units\n@ wk2,4,8,15"]
    R2["Review: wk4-6 units\n@ wk5,7,11,18"]
    R3["Review: wk7-9 units\n@ wk8,10,14,21"]
    R4["Review: wk10-12 units\n@ wk11,13,17,22"]

    P1 -.-> R1
    P2 -.-> R2
    P3 -.-> R3
    P4 -.-> R4
```

## Spaced review cadence

Every unit gets a first read, then review checkpoints at **+1 day, +3 days, +7 days, +14 days, +30 days**. In practice that means: skim your flashcards for that chapter the next morning, again 3 days later, again a week later, then at the two- and four-week marks. This is the same cadence both books' flashcard decks are written for.

> **Setup needed:** install the **Obsidian Spaced Repetition** community plugin (`st3v3nmw/obsidian-spaced-repetition`) — Settings → Community plugins → Browse → search "Spaced Repetition" — to automate this scheduling against both [[Grokking Algorithms - Flashcards|Grokking Algorithms Flashcards]] and [[The Algorithm Design Manual - Flashcards|The Algorithm Design Manual Flashcards]]. Both decks are plain Markdown and readable without the plugin, but the plugin is what actually schedules the +1/+3/+7/+14/+30 reviews for you.

The phase table below bakes in a "Review" column each week for whichever earlier units land on a checkpoint that week — pull the due flashcards for those chapters and redo one "Hard" quiz question per due chapter.

## Phase / week table

| Week | New units (read + practice) | Practice artifacts this week | Review (checkpoints due) | Goal |
|---|---|---|---|---|
| 1 | Grokking ch.1 (Intro/Binary Search) + ch.2 (Selection Sort); ADM ch.1 (Intro to Algorithm Design) | Exercises + Medium/Hard quiz tiers for all 3; flashcards for all 3 | — | Get comfortable with Big-O intuition (Grokking) before ADM's more rigorous RAM-model framing lands next week |
| 2 | Grokking ch.4 (Quicksort); ADM ch.2 (Algorithm Analysis) | Exercises + quiz (Medium+Hard) + 1 first-principles assignment each | wk1 units (+1 day → do on day after each read; this is the +7 day mark for wk1's earliest reads) | Pair quicksort's divide-and-conquer with ADM's formal recurrence analysis of the same algorithm |
| 3 | ADM ch.4 (Sorting and Searching, full) | Exercises + Medium/Hard/Very-Hard quiz + 1 FP assignment | wk1 units (+14 day) | Close the sorting arc: see heapsort/mergesort/randomized quicksort and binary search formalized after Grokking's intuitive pass |
| 4 | Grokking ch.5 (Hash Tables); ADM ch.3 (Data Structures) | Exercises + quiz + flashcards for both | wk1 (+30 day); wk2 units (+14 day) | Pair hash tables' intuitive collision/load-factor story with ADM's fuller survey of dictionaries, BSTs, priority queues, hashing |
| 5 | Grokking ch.7 (Trees) + ch.8 (Balanced Trees) | Exercises + quiz (Medium+Hard) for both; 1 FP assignment | wk2 (+21≈ nearest +14/+30 pass-through) | Build the tree intuition (BST degeneration, AVL/splay/B-tree fixes) ADM ch.3 already referenced |
| 6 | Re-read ADM ch.3's tree/priority-queue sections against Grokking ch.7-8 (no new chapter — consolidation week) | Very-Hard quiz tier, ADM ch.3; flashcards review pass, ch.3/7/8 | wk3 (+21≈); wk4 (+14) | Consolidate data-structure spine before moving to graphs |
| 7 | Grokking ch.6 (BFS); ADM ch.5 (Graph Traversal) | Exercises + quiz + 1 FP assignment each | wk4 (+30); wk5 (+14) | Pair BFS's queue-based shortest-hop-count story with ADM's fuller BFS/DFS toolkit (components, two-coloring, articulation points, topo sort, SCCs) |
| 8 | Grokking ch.9 (Dijkstra's Algorithm); ADM ch.6 (Weighted Graph Algorithms) | Exercises + quiz (Medium+Hard+Very-Hard) + 1 FP assignment each | wk1 (+60≈ skip, monthly-plus retention check); wk5 (+21≈); wk6 (+14) | Pair Dijkstra's greedy lock-in intuition with ADM's MST (Prim's/Kruskal's), union-find, Floyd-Warshall, and network flow |
| 9 | Consolidation week: redo hardest quiz tier for ch.6/9 (Grokking) and ch.5/6 (ADM); flashcard review pass | Very-Hard quiz re-attempt, both books' graph chapters | wk6 (+21≈); wk7 (+14); wk8 (+7) | Lock in the graph-family arc before optimization |
| 10 | Grokking ch.10 (Greedy Algorithms) | Exercises + quiz + 1 FP assignment | wk7 (+21≈); wk8 (+14) | Greedy's locally-best-choice intuition, scheduling vs. knapsack/set-cover approximation, before ADM's rigorous intractability chapter |
| 11 | Grokking ch.11 (Dynamic Programming); ADM ch.8 (Dynamic Programming) | Exercises + quiz (all 3 tiers) + 1 FP assignment each | wk8 (+21≈); wk9 (+14); wk10 (+7) | Pair knapsack/LCS taught via grid-filling with ADM's edit distance, longest increasing sequence, and principle-of-optimality framing |
| 12 | Consolidation week: redo Very-Hard quiz tier, ADM ch.8 + Grokking ch.10-11; flashcard review pass | Very-Hard re-attempt + toughest FP assignment, DP/Greedy pair | wk9 (+21≈); wk10 (+14); wk11 (+7) | Make sure the greedy-vs-DP knapsack contrast (approximate vs. exact) is solid before NP-completeness |
| 13 | ADM ch.9 (Intractable Problems and Approximation Algorithms) | Exercises + quiz (all 3 tiers) + 1-2 FP assignments | wk10 (+21≈); wk11 (+14); wk12 (+7) | The reduction chain (SAT→3-SAT→Vertex Cover→Independent Set→Clique) — Grokking's ch.1 TSP/NP mention was the on-ramp for this |
| 14 | ADM ch.7 (Combinatorial Search and Heuristic Methods) | Exercises + quiz + 1 FP assignment | wk11 (+21≈); wk12 (+14); wk13 (+7) | Backtracking, pruning, local search, simulated annealing — the practical toolkit for when ch.9's intractability bites |
| 15 | Grokking ch.12 (K-Nearest Neighbors) | Exercises + quiz + flashcards | wk1 (+90≈ final long-horizon check); wk12 (+21≈); wk13 (+14); wk14 (+7) | First statistical/ML algorithm — a lighter week by design after two dense theory weeks |
| 16 | Grokking ch.13 (Where to Go Next survey); ADM ch.2 re-skim not needed — new: ADM ch.10 (How to Design Algorithms) | Exercises + quiz for both | wk13 (+21≈); wk14 (+14); wk15 (+7) | Grokking's 11-topic survey (linear regression, Bloom filters, Diffie-Hellman, min-heaps, etc.) alongside ADM's closing 5-step design checklist — both are "zoom out" chapters |
| 17 | Consolidation week: flashcard review sweep across all 23 core units; redo any "Hard" quiz items still shaky | — (review only) | wk14 (+21≈); wk15 (+14); wk16 (+7) | Full-book retention check before moving to ADM's reference catalog |
| 18 | ADM ch.12 (Data Structures catalog) + ch.13 (Numerical Problems catalog) | Skim only — no practice sets exist for Part II; note 2-3 "Claude's pick" entries per chapter | wk15 (+21≈); wk16 (+14) | Treat as reference material to know exists, not to drill — see ADM MOC's "How Part II was scoped" note |
| 19 | ADM ch.14-16 (Combinatorial, Graph-Polynomial, Graph-Hard catalogs) | Skim only | wk16 (+21≈); wk17 (+14) | Same reference-lookup treatment; ch.16's hard graph problems connect back to wk13's reduction chain |
| 20 | ADM ch.17-19 (Computational Geometry, Set/String Problems catalogs, Algorithmic Resources appendix) | Skim only | wk17 (+21≈) | Close out the catalog; note where to come back when a real problem needs one of these |
| 21-22 | **Final Mastery Checkpoint** (see below) | Consolidated Very-Hard quiz sweep + toughest FP assignments, both books | Final flashcard sweep, both decks | Confirm long-term retention across the whole combined arc before calling this "mastered" |

## Interleaving notes

- Weeks 6, 9, 12, and 17 are **deliberate consolidation weeks** with no new chapters — they exist to let the +14/+30 day review checkpoints from the two densest prior weeks (data structures, graphs, DP) land before piling on new material, which is the main lever for long-term retention at this pace.
- Earlier units resurface naturally: ADM ch.6 (wk8) references ch.3's priority queues (wk4); ADM ch.9 (wk13) depends on ch.7's backtracking groundwork being read in wk14 — these two are intentionally reordered relative to ADM's own chapter order so the intractability-vs-heuristics pairing (ch.9 then ch.7) and the greedy/DP contrast (wk10-12) stay adjacent to their Grokking counterparts, per the user's requested pairing.

## Final mastery checkpoint (weeks 21-22)

One consolidated session (spread across the two weeks at 3-5 hrs/week) covering:
1. Every **Very Hard** tier quiz question across all 13 Grokking chapters and all 10 ADM narrative chapters (23 "Very Hard" tiers, 5 questions each = up to 115 questions — budget for re-attempting ones missed the first time through, not necessarily all 115 fresh).
2. The toughest first-principles assignment from each of the paired-topic weeks (sorting, trees, graphs/shortest-paths, greedy+DP, intractability) — roughly 8-10 assignments total.
3. A final flashcard sweep across both decks ([[The Algorithm Design Manual - Flashcards|ADM Flashcards]], [[Grokking Algorithms - Flashcards|Grokking Flashcards]]) to confirm the +30-day checkpoints all land clean.

If anything in this checkpoint still feels shaky, that's the signal to loop back to that specific chapter's note and flashcards rather than to extend the whole plan — this plan is open-ended by design, so slipping a week (or several) is expected and fine.

## Cross-links

- [[Grokking Algorithms - MOC|Grokking Algorithms — MOC]] · [[Grokking Algorithms - Cheat Sheet|Cheat Sheet]] · [[Grokking Algorithms - Flashcards|Flashcards]]
- [[The Algorithm Design Manual - MOC|The Algorithm Design Manual — MOC]] · [[The Algorithm Design Manual - Cheat Sheet|Cheat Sheet]] · [[The Algorithm Design Manual - Flashcards|Flashcards]]
