---
title: "Algorithms, 4th Edition - Study Plan"
tags: [book-notes, study-plan]
---

# Algorithms, 4th Edition — Study Plan

**Goal:** general mastery / long-term retention. **Timeline:** open-ended, ~13–14 weeks. **Pace:** 2–4 hours/week. **Review intensity:** full loop (read, exercises, quiz, flashcards, spaced review). **Starting point:** all 30 sections already drafted and verified — this plan is for genuinely learning the material, not re-reading it.

```mermaid
timeline
    title Algorithms, 4th Edition — 14-week plan
    Week 1 : 1.1 Basic Programming Model : 1.2 Data Abstraction
    Week 2 : 1.3 Bags, Queues, Stacks : 1.4 Analysis of Algorithms
    Week 3 : 1.5 Union-Find : Spaced review 1.1-1.2
    Week 4 : 2.1 Elementary Sorts : 2.2 Mergesort
    Week 5 : 2.3 Quicksort : 2.4 Priority Queues : Spaced review 1.3-1.5
    Week 6 : 2.5 Applications : 3.1 Symbol Tables
    Week 7 : 3.2 BSTs : 3.3 Balanced Search Trees : Spaced review 2.1-2.5
    Week 8 : 3.4 Hash Tables : 3.5 Applications
    Week 9 : 4.1 Undirected Graphs : 4.2 Directed Graphs : Spaced review 3.1-3.5
    Week 10 : 4.3 Minimum Spanning Trees : 4.4 Shortest Paths
    Week 11 : 5.1 String Sorts : 5.2 Tries : Spaced review 4.1-4.4
    Week 12 : 5.3 Substring Search : 5.4 Regular Expressions : 5.5 Data Compression
    Week 13 : 6.1 Event-Driven Simulation : 6.2 B-Trees : 6.3 Suffix Arrays : Spaced review 5.1-5.5
    Week 14 : 6.4 Network-Flow Algorithms : 6.5 Reductions : 6.6 Intractability : Final mastery checkpoint
```

## Phase / calendar table

| Week | Units to read/re-skim | Practice to do this week | Phase goal |
|---|---|---|---|
| 1 | [[Chapter 1.1 - Basic Programming Model]], [[Chapter 1.2 - Data Abstraction]] | Exercises + Quiz (Medium+Hard) for both; run the Java examples yourself, don't just read the code | Get comfortable with the book's Java conventions and API-first mindset |
| 2 | [[Chapter 1.3 - Bags, Queues, and Stacks]], [[Chapter 1.4 - Analysis of Algorithms]] | Exercises + Quiz for both; flashcards for 1.1-1.4 | Internalize tilde/order-of-growth notation — you'll use it every week after this |
| 3 | [[Chapter 1.5 - Case Study — Union-Find]] | Exercises + full Quiz (incl. Very Hard) for 1.5 | **Spaced review:** re-skim 1.1-1.2, redo their Medium quiz tier cold |
| 4 | [[Chapter 2.1 - Elementary Sorts]], [[Chapter 2.2 - Mergesort]] | Exercises + Quiz for both | First real algorithm-design tradeoffs: simplicity vs. guaranteed performance |
| 5 | [[Chapter 2.3 - Quicksort]], [[Chapter 2.4 - Priority Queues]] | Exercises + Quiz for both; flashcards for 2.1-2.4 | **Spaced review:** re-skim 1.3-1.5, redo their Medium+Hard quiz tiers cold |
| 6 | [[Chapter 2.5 - Applications]], [[Chapter 3.1 - Symbol Tables]] | Exercises + Quiz for both | Close out sorting; open the symbol-table ADT that drives the rest of the book |
| 7 | [[Chapter 3.2 - Binary Search Trees]], [[Chapter 3.3 - Balanced Search Trees]] | Exercises + full Quiz for both (3.3 is dense — budget extra time) | **Spaced review:** re-skim 2.1-2.5, redo their Medium+Hard quiz tiers cold |
| 8 | [[Chapter 3.4 - Hash Tables]], [[Chapter 3.5 - Applications]] | Exercises + Quiz for both; flashcards for 3.1-3.5 | Close out searching; contrast ordered (tree) vs. unordered (hash) tradeoffs |
| 9 | [[Chapter 4.1 - Undirected Graphs]], [[Chapter 4.2 - Directed Graphs]] | Exercises + Quiz for both | **Spaced review:** re-skim 3.1-3.5, redo their Medium+Hard quiz tiers cold |
| 10 | [[Chapter 4.3 - Minimum Spanning Trees]], [[Chapter 4.4 - Shortest Paths]] | Exercises + full Quiz for both; flashcards for 4.1-4.4 | Close out graphs; Dijkstra and MST are the most interview-relevant material in the book |
| 11 | [[Chapter 5.1 - String Sorts]], [[Chapter 5.2 - Tries]] | Exercises + Quiz for both | **Spaced review:** re-skim 4.1-4.4, redo their Medium+Hard quiz tiers cold |
| 12 | [[Chapter 5.3 - Substring Search]], [[Chapter 5.4 - Regular Expressions]], [[Chapter 5.5 - Data Compression]] | Exercises + Quiz for all three; flashcards for 5.1-5.5 | Close out strings; this week is heavier — split across more sessions if needed |
| 13 | [[Chapter 6.1 - Event-Driven Simulation]], [[Chapter 6.2 - B-Trees]], [[Chapter 6.3 - Suffix Arrays]] | Exercises + Quiz for all three | **Spaced review:** re-skim 5.1-5.5, redo their Medium+Hard quiz tiers cold |
| 14 | [[Chapter 6.4 - Network-Flow Algorithms]], [[Chapter 6.5 - Reductions]], [[Chapter 6.6 - Intractability]] | Exercises + full Quiz for all three; flashcards for 6.1-6.6 | Close out the book; **final mastery checkpoint** (below) |

If you only have the lower end of your weekly budget (2 hours) some weeks, prioritize: the section's "Core concepts" table + "Explain it simply" section + the Medium quiz tier + (where one exists) actually running the Java example yourself — skip the Very Hard tier and first-principles assignments that week, and catch them up during a later spaced-review pass.

## Spaced review checkpoints

Built into the table above at roughly the 2-week mark per unit (not the textbook 1/3/7/14/30-day cadence, compressed to fit a 14-week plan):

- **Week 3:** 1.1-1.2 re-skim + cold Medium-tier quiz retry
- **Week 5:** 1.3-1.5 re-skim + cold Medium+Hard-tier quiz retry
- **Week 7:** 2.1-2.5 re-skim + cold Medium+Hard-tier quiz retry
- **Week 9:** 3.1-3.5 re-skim + cold Medium+Hard-tier quiz retry
- **Week 11:** 4.1-4.4 re-skim + cold Medium+Hard-tier quiz retry
- **Week 13:** 5.1-5.5 re-skim + cold Medium+Hard-tier quiz retry
- **Beyond week 14 (your own pace):** 6.1-6.6 falls due for its own ~2-week-later re-skim after the plan's last week — since the formal plan ends at week 14, treat this as an informal "week 16" pass: re-skim 6.1-6.6's Core Concepts tables and redo their Hard-tier quizzes cold, ideally within 2 weeks of finishing week 14.
- **30-day checkpoint (informal, your own pace):** once ~30 days have passed since each section's first read, do one more cold pass of its Very Hard quiz tier and one First-Principles Assignment. This is the single highest-value long-term-retention check in the whole plan — worth protecting even if earlier checkpoints slip.

## Interleaving

Where the table allows it, mix in flashcard review from *earlier* chapters while reading *new* ones, rather than strictly finishing one chapter's cards before starting the next — e.g., during week 9 (Graphs), also run a quick pass of Chapter 3's flashcard tags (`#flashcards/algorithms-4e/ch3-1` through `ch3-5`) rather than only drilling the newest cards.

## A note on running the code

Unlike a pure-theory book, most sections here have a verified, compiled-and-run Java example in `Examples/`. Reading the code is not the same as running it — several real bugs were only found by actually compiling and executing these examples during the writing of these notes (see [[Algorithms, 4th Edition - MOC]]'s "Bugs found during verification" section). Budget time each week to actually run the relevant `Examples/` files yourself, not just read them — this is where the material tends to actually stick.

## Final mastery checkpoint

At the end of week 14, in one consolidated session (budget ~2 hours):
1. Redo the **Very Hard** tier of every section's quiz, cold, in one sitting — this is the fastest way to find out what's actually faded.
2. Pick 3-4 **First-Principles Assignments** you remember finding hardest (spread across at least 3 different chapters) and redo them without looking at your original answers first.
3. Try to reproduce, from memory: the red-black BST's three local repair operations (Chapter 3.3), Dijkstra's edge-relaxation invariant (Chapter 4.4), the maxflow-mincut duality (Chapter 6.4), and the Cook-Levin bootstrapping argument for NP-completeness (Chapter 6.6) — these are flagged across multiple sections' "Claude's pick" blocks as the highest-leverage ideas in the whole book.
4. Note anything that still feels shaky, and schedule one more informal review of just those spots roughly 2 weeks later.

## Cross-links
- [[Algorithms, 4th Edition - MOC]] — overall map of content.
- [[Algorithms, 4th Edition - Cheat Sheet]] — fast reference during review sessions.
- [[Algorithms, 4th Edition - Flashcards]] — the deck this plan's interleaving step draws from.
