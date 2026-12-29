---
title: "CMU Intro to Database Systems — Study Plan"
tags: [study-plan, databases, course-notes, cmu-db]
---

# CMU Intro to Database Systems — Study Plan

> [!info] Your answers
> Goal: general mastery / long-term retention. Timeline: open-ended, ~8 weeks. Weekly time: 3-5 hours. Prior familiarity: starting from zero on DBMS internals. Review intensity: full stack (quiz + exercises + flashcards + first-principles assignments), spaced.

This plan assumes you've never seen database internals before, so weeks 1-2 move a little slower than the rest. At 3-5 hours/week and 25 lectures, this is a realistic ~8-week pace — not rushed, not padded.

## How to use this plan each week
1. **New lecture(s)**: read the full note(s) top to bottom, including "Explain it simply" and the first-principles breakdown — don't skip to the quick-scan table.
2. **Same day**: do that lecture's Quiz (Medium tier only on first pass) and add its flashcards to your Spaced Repetition review queue.
3. **Within 1-2 days**: do the Exercises and First-Principles Assignments for that lecture, then check the Answers.
4. **Spaced review** (see checkpoints below): re-skim a past lecture's "Core concepts" table and re-run its Quiz cold (Hard/Very Hard tiers this time), without looking at the note first.

## Phase timeline

```mermaid
timeline
    title CMU Intro to DB Systems — 8-Week Plan
    Week 1 : Lectures 1-3 (Relational model, SQL, Storage)
    Week 2 : Lectures 4-7 (Buffer pools, LSM, Columns, Hash tables) : 1-day + 3-day review of Wk1
    Week 3 : Lectures 8-10 (B+Trees, Vector/Bloom/Skip, Latching) : 7-day review of Wk1 : 3-day review of Wk2
    Week 4 : Lectures 11-14 (Sort/Agg, Joins, Execution, Parallel) : 14-day review of Wk1 : 7-day review of Wk2
    Week 5 : Lectures 15-17 (Optimizers Pt1/2, CC Theory) : 7-day review of Wk3-4 : 30-day review of Wk1
    Week 6 : Lectures 18-20 (2PL, Timestamp Order, MVCC) : 14-day review of Wk3-4 : 30-day review of Wk2
    Week 7 : Lectures 21-25 (WAL, Recovery, Distributed x2, Capstone) : spaced review of Wk5-6
    Week 8 : Final mastery checkpoint : Very Hard tier across all 25 : toughest first-principles assignments : full-course re-skim
```

## Weekly breakdown

| Week | New lectures | This week's review (spaced from prior weeks) | Goal |
|---|---|---|---|
| 1 | 1, 2, 3 | — | Get comfortable with relational model, SQL, and page/tuple storage. These are the vocabulary everything else builds on. |
| 2 | 4, 5, 6, 7 | **+1 day / +3 day**: Wk 1 Quiz (Medium → re-try Hard tier cold) | Buffer pools and three index-adjacent storage ideas (LSM, columnar, hashing). |
| 3 | 8, 9, 10 | **+7 day**: Wk 1 flashcards + Quiz Hard tier. **+3 day**: Wk 2 Quiz Hard tier | B+Trees are the single most load-bearing lecture in the course — budget extra time here if 3-5 hrs feels tight this week. |
| 4 | 11, 12, 13, 14 | **+14 day**: Wk 1 Very Hard quiz tier. **+7 day**: Wk 2 flashcards + Hard tier | Algorithms that move data through a plan: sort, join, execution models, parallelism. |
| 5 | 15, 16, 17 | **+7 day**: Wk 3-4 flashcards. **+30 day**: Wk 1 full re-skim + Very Hard quiz | Query optimization (how the DB picks a plan) and the theory underlying concurrency control. |
| 6 | 18, 19, 20 | **+14 day**: Wk 3-4 Hard/Very Hard quiz. **+30 day**: Wk 2 full re-skim | Three concurrency-control protocols in a row (2PL, T/O, MVCC) — do the First-Principles Assignments for all three back-to-back, since the assignments are designed to make you compare them directly. |
| 7 | 21, 22, 23, 24, 25 | **spaced**: Wk 5-6 flashcards + Quiz Hard tier | Recovery and distributed databases close out the course; Lecture 25 is a capstone tying everything back together — read it last, deliberately. |
| 8 | — (buffer week) | **Final mastery checkpoint** (below) | Consolidate. If any week ran over, this is your catch-up buffer before the checkpoint. |

## Spaced review checkpoints (the actual schedule)
Each lecture gets re-touched at roughly **+1 day, +3 days, +7 days, +14 days, and +30 days** after you first read it — the table above already places these into specific weeks so you're not tracking 25 separate countdown timers. In practice this means: every week, before starting that week's new lectures, spend 20-30 minutes on the "review" column above. If a review slips by a few days, don't stress — the point of spacing is the retrieval effort, not hitting an exact day.

For flashcards specifically: once you install the [Obsidian Spaced Repetition](https://github.com/st3v3nmw/obsidian-spaced-repetition) plugin, it will schedule individual cards automatically (FSRS or SM-2) — at that point you can stop manually tracking "+N day" review for flashcards and just do whatever the plugin surfaces each day. The manual schedule above is the fallback until you install it.

## Final mastery checkpoint (end of Week 8)
One consolidated session, budget a full 3-4 hour block:
1. Run the **Very Hard tier of every lecture's Quiz** (all 25) in one sitting, cold, no notes. Expect this to take 60-90 minutes. Note which lectures you miss 2+ questions on.
2. For each lecture you flagged in step 1, redo its **First-Principles Assignments** from scratch (not just re-read the answers) — this is where "I recognize this" gets separated from "I can derive this."
3. Re-skim the [[CMU Intro to Database Systems - Cheat Sheet]] end to end in one pass — by now every term on it should be instantly recognizable; anything that isn't is your real gap list.
4. Pick the 3 weakest lectures from steps 1-3 and schedule one more +30-day review of just those three, two weeks after this checkpoint.

## If your timeline slips
25 lectures at 3-5 hrs/week is realistic but not generous — if a week runs long (especially weeks 3 and 6, which are the densest), let the *new-lecture* pace slip before you let the *spaced review* slip. Skipping review defeats the point of this plan more than finishing a week late does.

## Cross-links
- MOC: [[CMU Intro to Database Systems - MOC]]
- Cheat Sheet: [[CMU Intro to Database Systems - Cheat Sheet]]
- Flashcard deck: [[CMU Intro to Database Systems - Flashcards]]
- Links note: [[CMU Intro to Database Systems - Links]]
