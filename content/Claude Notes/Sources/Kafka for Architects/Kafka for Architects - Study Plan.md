---
title: "Kafka for Architects - Study Plan"
tags: [book-notes, kafka, study-plan]
---

# Kafka for Architects — Study Plan

Goal: general mastery and long-term retention, not a deadline. Pace: roughly 1 hour/day. Starting point: some hands-on Kafka experience already, so Part 1's basics move faster and more time goes to Parts 2-3. Review intensity: full stack (quiz + exercises + flashcards + first-principles assignments), spaced over time.

```mermaid
timeline
    title Kafka for Architects — 5-week plan
    Week 1 : Ch1-4 (Part 1 — building blocks, faster pace)
    Week 2 : Ch5-7 (Part 2 — use cases, contracts, patterns) + Week 1 day-7 review
    Week 3 : Ch8-9 (streaming, enterprise mgmt) + Week 1 day-14 review + Week 2 day-7 review
    Week 4 : Ch10-12 (project org, ops, future) + Week 2 day-14 review + Week 3 day-7 review
    Week 5 : Full-book day-30 review + final mastery checkpoint
```

## Phase / calendar table

| Week | Days | Read / do | Goal |
|---|---|---|---|
| 1 | Mon-Tue | Ch1 note + exercises + quiz; Ch2 note + exercises + quiz | You already know the basics — move through the ecosystem overview and cluster/topic/partition internals at a brisk pace, confirming nothing's missing. |
| 1 | Wed-Thu | Ch3 note + exercises + quiz; Ch4 note + exercises + quiz | Producers and consumers — the first-principles assignments here matter more than the recall quiz since you likely already know the mechanics; focus on *why* the config knobs exist. |
| 1 | Fri | Flashcards for Ch1-4 (fresh); Day-1 review of Ch1-2 (quiz only) | First spaced-repetition pass while the ecosystem/cluster material is still fresh (1-day checkpoint). |
| 2 | Mon | Ch5 note + exercises + quiz — Kafka vs. RabbitMQ/Pulsar/cloud alternatives | Useful for justifying architecture decisions out loud; do the first-principles assignments here even if you skim the core-concepts table. |
| 2 | Tue-Wed | Ch6 note + exercises + quiz + first-principles assignments — data contracts/Schema Registry | Likely your highest-value chapter if you haven't owned schema governance before; don't rush it. |
| 2 | Thu-Fri | Ch7 note + exercises + quiz + first-principles assignments — interaction patterns, Connect, transactions (longest chapter in the book) | Split across two sessions if 1 hour isn't enough; this chapter alone is ~8,700 words. |
| 2 | Weekend | Day-7 review of Ch1-4 (quiz + flashcards); Day-3 review of Ch5 | Spaced checkpoint for Week 1 material, light touch on Ch5. |
| 3 | Mon-Tue | Ch8 note + exercises + quiz + first-principles assignments — Kafka Streams/ksqlDB/Flink | Heavy chapter; the windowing/join semantics are worth a second pass if any quiz question in the Very Hard tier trips you up. |
| 3 | Wed-Thu | Ch9 note + exercises + quiz + first-principles assignments — KRaft, deployment, security | |
| 3 | Fri | Flashcards for Ch5-9 (fresh) | |
| 3 | Weekend | Day-14 review of Ch1-4 (quiz, Very Hard tier only); Day-7 review of Ch5-7 | |
| 4 | Mon | Ch10 note + exercises + quiz + first-principles assignments — project org, GitOps, testing | |
| 4 | Tue | Ch11 note + exercises + quiz + first-principles assignments — operations, monitoring, DR | |
| 4 | Wed | Ch12 note + exercises + quiz + first-principles assignments — what's next (orchestration, diskless Kafka, AI/ML) | Shortest, most exploratory chapter — one session is enough. |
| 4 | Thu-Fri | Flashcards for Ch10-12 (fresh); Day-14 review of Ch5-7; Day-7 review of Ch8-9 | |
| 5 | Mon-Wed | Day-30 review across all 12 chapters: run the full flashcard deck once end to end; re-skim the MOC and Cheat Sheet | This is the consolidation pass — by now spacing has hit every chapter at least 3 times. |
| 5 | Thu-Fri | **Final mastery checkpoint** (see below) | |

## Spaced review checkpoints

Each chapter gets re-touched at roughly **1 day, 3 days, 7 days, 14 days, and 30 days** after you first read it, matching how the flashcard deck's spaced-repetition scheduler (SM-2/FSRS, once you install the Obsidian Spaced Repetition plugin) will naturally re-surface the same cards — the calendar above and the plugin reinforce each other rather than duplicating effort. A "review" at each checkpoint means: re-run that chapter's quiz (just the tiers you missed last time) and let the flashcard deck handle recall on its own schedule — you don't need to re-read the full chapter note unless a quiz question stumps you, in which case jump straight to that chapter's "Core concepts" or "First-principles breakdown" section rather than the whole note.

## Interleaving

From Week 2 onward, each week's plan mixes a short review of 1-2 older chapters into the days you're reading new ones (see the Week 2-4 rows above) rather than batching all review to the end — interleaving old and new material is what makes the spacing effect work, instead of cramming review into one pass.

## Final mastery checkpoint

After Chapter 12, do one consolidated session covering:
- Every **Very Hard**-tier quiz question across all 12 chapters, re-attempted cold (no notes).
- 2-3 of the toughest first-principles assignments you flagged as hardest the first time — pick one each from Ch6 (data contracts), Ch7 (delivery guarantees), and Ch8 (stream processing), since those are where the book's first-principles breakdowns surfaced the most boundary conditions.
- A free-recall pass: without opening any note, write out from memory how the Customer 360 ODS's design evolved from Chapter 3 (producer setup) through Chapter 9 (security) — this tests whether you retained the running case study as a connected story, not just isolated facts per chapter.

## Links
- MOC: [[Kafka for Architects - MOC]]
- Cheat Sheet: [[Kafka for Architects - Cheat Sheet]]
- Flashcard deck: [[Kafka for Architects - Flashcards]]
- Links note: [[Kafka for Architects - Links]]
- Canvas board: [[Kafka for Architects - Canvas]]
