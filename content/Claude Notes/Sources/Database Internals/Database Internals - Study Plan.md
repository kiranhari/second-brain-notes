---
title: "Database Internals - Study Plan"
tags: [book-notes, study-plan]
---

# Database Internals — Study Plan

**Goal:** general mastery / long-term retention. **Timeline:** open-ended, ~6–8 weeks. **Pace:** 2–4 hours/week. **Starting point:** mostly new material across all 14 chapters.

```mermaid
timeline
    title Database Internals — 7-week plan
    Week 1 : Ch1 B-Tree Basics setup : Ch2 B-Trees
    Week 2 : Ch3 File Formats : Ch4 Implementing B-Trees
    Week 3 : Ch5 Transactions and Recovery : Spaced review Ch1-2
    Week 4 : Ch6 B-Tree Variants : Ch7 LSM Trees : Part I Conclusion
    Week 5 : Ch8 Distributed Systems Intro : Ch9 Failure Detection : Spaced review Ch3-5
    Week 6 : Ch10 Leader Election : Ch11 Replication and Consistency : Spaced review Ch6-7
    Week 7 : Ch12 Anti-Entropy : Ch13 Distributed Transactions : Ch14 Consensus : Part II Conclusion : Final mastery checkpoint
```

## Phase / calendar table

| Week | Units to read/re-skim | Practice to do this week | Phase goal |
|---|---|---|---|
| 1 | [[Chapter 1 - Introduction and Overview]], [[Chapter 2 - B-Tree Basics]] | Exercises + Quiz (Medium+Hard) for both | Establish DBMS vocabulary and why B-Trees exist |
| 2 | [[Chapter 3 - File Formats]], [[Chapter 4 - Implementing B-Trees]] | Exercises + Quiz for both; flashcards for Ch1-4 | Get comfortable with byte-level page layout |
| 3 | [[Chapter 5 - Transaction Processing and Recovery]] | Exercises + full Quiz (incl. Very Hard) for Ch5 | **Spaced review:** re-skim Ch1-2, redo their Medium quiz tier cold |
| 4 | [[Chapter 6 - B-Tree Variants]], [[Chapter 7 - Log-Structured Storage]], [[Part I Conclusion]] | Exercises + Quiz for Ch6-7; Part I Conclusion quiz | Close out Part I; consolidate buffering/immutability/ordering model |
| 5 | [[Chapter 8 - Introduction and Overview (Distributed Systems)]], [[Chapter 9 - Failure Detection]] | Exercises + Quiz for both | **Spaced review:** re-skim Ch3-5, redo their Medium+Hard quiz tiers cold |
| 6 | [[Chapter 10 - Leader Election]], [[Chapter 11 - Replication and Consistency]] | Exercises + Quiz for both (Ch11 is long — budget extra time) | **Spaced review:** re-skim Ch6-7, redo their Medium+Hard quiz tiers cold |
| 7 | [[Chapter 12 - Anti-Entropy and Dissemination]], [[Chapter 13 - Distributed Transactions]], [[Chapter 14 - Consensus]], [[Part II Conclusion]] | Exercises + Quiz for Ch12-14; Part II Conclusion quiz | Close out Part II; **final mastery checkpoint** (below) |

If you only have the lower end of your weekly budget (2 hours) some weeks, prioritize: the chapter's "Core concepts" table + "Explain it simply" section + the Medium quiz tier — skip the Very Hard tier and first-principles assignments that week, and catch them up during a later spaced-review pass.

## Spaced review checkpoints

Built into the table above at roughly the 2-week mark per unit (not the textbook 1/3/7/14/30-day cadence, compressed to fit a 7-week plan):

- **Week 3:** Ch1–2 re-skim + cold Medium-tier quiz retry
- **Week 5:** Ch3–5 re-skim + cold Medium+Hard-tier quiz retry
- **Week 6:** Ch6–7 re-skim + cold Medium+Hard-tier quiz retry
- **Beyond week 7 (your own pace):** Ch8–14 all fall due for their own ~2-week-later re-skim after the plan's last week — since the formal plan ends at week 7, treat this as an informal "week 9" pass: re-skim Ch8-14's Core Concepts tables and redo their Hard-tier quizzes cold, ideally within 2 weeks of finishing week 7.
- **30-day checkpoint (informal, your own pace):** once ~30 days have passed since each chapter's first read, do one more cold pass of its Very Hard quiz tier and one First-Principles Assignment. This is the single highest-value long-term-retention check in the whole plan — worth protecting even if earlier checkpoints slip.

## Interleaving

Where the table allows it, mix in flashcard review from *earlier* chapters while reading *new* ones, rather than strictly finishing one chapter's cards before starting the next — e.g., during week 4 (B-Tree Variants, LSM Trees), also run a quick pass of Ch1-3's flashcard tags (`#flashcards/database-internals/ch1` through `ch3`) rather than only drilling the newest cards.

## Final mastery checkpoint

At the end of week 7, in one consolidated session (budget ~1.5–2 hours):
1. Redo the **Very Hard** tier of every chapter's quiz, cold, in one sitting — this is the fastest way to find out what's actually faded.
2. Pick 2–3 **First-Principles Assignments** you remember finding hardest (one from Part I, one or two from Part II) and redo them without looking at your original answers first.
3. Try to reproduce, from memory, Chapter 7's RUM Conjecture triangle, Chapter 11's consistency-model ladder, and Chapter 14's Paxos safety rule (adopt the highest-numbered already-accepted value) — these three are flagged across multiple chapters' "Claude's pick" sections as the highest-leverage ideas in the whole book.
4. Note anything that still feels shaky, and schedule one more informal review of just those spots roughly 2 weeks later.

## Cross-links
- [[Database Internals - MOC]] — overall map of content.
- [[Database Internals - Cheat Sheet]] — fast reference during review sessions.
- [[Database Internals - Flashcards]] — the deck this plan's interleaving step draws from.
