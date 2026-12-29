---
title: "System Design Interview, Volume 2 — Study Plan"
tags: [book-notes, study-plan, sources/system-design-interview-vol2]
---

# System Design Interview, Volume 2 — Study Plan

**Goal:** interview prep. **Timeline:** open-ended, ~5 weeks. **Pace:** ~1-2 hours/day. **Review intensity:** full stack (quiz + exercises + flashcards + first-principles assignments), all on a spaced schedule.

Given 13 chapters at ~1-2 hrs/day, 5 weeks is a realistic, comfortable pace (roughly 2-3 new chapters per week, leaving room for spaced review of earlier chapters alongside new material) — not rushed, and not loose enough to lose momentum. If your actual available time drops below ~45 min/day on most days, expect this to stretch to 6-7 weeks; the spaced-review structure below still works, just shift each week's dates back.

```mermaid
timeline
    title 5-Week Study Plan — System Design Interview Vol. 2
    Week 1 : Ch1-3 (geospatial cluster) : first reads + practice
    Week 2 : Ch4-6 (streaming/messaging cluster) : first reads + practice + Ch1-3 day-7 review
    Week 3 : Ch7-9 (storage/correctness cluster) : first reads + practice + Ch1-6 interleaved review
    Week 4 : Ch10-13 (scale/latency cluster) : first reads + practice + Ch1-9 interleaved review
    Week 5 : Final mastery week : Very Hard quiz tiers + first-principles assignments, all 13 chapters
```

## Weekly schedule

| Week | Days | New chapters | Practice this week | Spaced review this week | Goal |
|---|---|---|---|---|---|
| 1 | Day 1-7 | Ch1 (Proximity), Ch2 (Nearby Friends), Ch3 (Google Maps) | Exercises + Medium/Hard quiz + flashcards for Ch1-3 as each is read | Day 1 re-read of Ch1 right after finishing Ch3 (short gap, catches first-pass gaps) | Build the geospatial-indexing intuition (geohash/quadtree/S2/tiles) that Ch2-3 both reuse from Ch1 |
| 2 | Day 8-14 | Ch4 (Message Queue), Ch5 (Metrics), Ch6 (Ad Click Events) | Exercises + Medium/Hard quiz + flashcards for Ch4-6 | Day-3 review of Ch1-3 (quiz + flashcards only); Day-7 review of Ch1 | Internalize Ch4's log-store mechanics before Ch6's pipeline, which depends on it |
| 3 | Day 15-21 | Ch7 (Hotel Reservation), Ch8 (Email Service), Ch9 (Object Storage) | Exercises + Medium/Hard quiz + flashcards for Ch7-9 | Day-7 review of Ch2-4; Day-14 review of Ch1; interleave one Very Hard quiz question set from Ch1-3 | Nail the correctness/storage trade-offs (idempotency, denormalization, erasure coding) that recur through Ch11-13 |
| 4 | Day 22-28 | Ch10 (Leaderboard), Ch11 (Payment System), Ch12 (Digital Wallet), Ch13 (Stock Exchange) | Exercises + Medium/Hard quiz + flashcards for Ch10-13; First-Principles Assignments for Ch11-13 (the book's deepest derivations) | Day-14 review of Ch2-6; Day-7 review of Ch5-9 | Trace the Ch11 → Ch12 → Ch13 throughline (idempotency → Event Sourcing/Raft → the same pattern over shared memory) as one continuous story, not four separate chapters |
| 5 | Day 29-35 | — (no new chapters) | Full first-principles assignments for Ch1-10 (already done for 11-13 in week 4); re-run every quiz's Very Hard tier across all 13 chapters | Day-30 review of Ch1-4; final consolidated flashcard pass across the whole deck | Final mastery checkpoint — see below |

## Spaced review checkpoints (per chapter, as each is first read)
Each chapter gets re-touched at roughly these intervals after its first read, consistent with how SM-2/FSRS space flashcard review — so this plan and the flashcard deck reinforce each other:
- **Day 1** — quick re-skim of "Core concepts" + "Claude's pick," no new material.
- **Day 3** — Medium-tier quiz questions only, cold (no peeking at the note first).
- **Day 7** — Hard-tier quiz + flashcards for that chapter, cold.
- **Day 14** — Very Hard-tier quiz + one first-principles assignment, cold.
- **Day 30** — full flashcard deck pass for that chapter + a fresh attempt at its hardest exercise.

Because chapters are read across 4 weeks, their Day 14/30 checkpoints land in later weeks — that's exactly what the weekly table's "Spaced review this week" column tracks; it isn't strict reading order, it's deliberately interleaved.

## Interleaving
Within each week, do new-chapter reading in the morning block and spaced-review quiz/flashcard passes in a separate, later block (even 20-30 minutes) rather than back-to-back — interleaving review of older material with new material measurably beats massing all review at the end, and mixing topics (e.g., a Ch2 flashcard pass right after a Ch9 first read) forces genuine retrieval rather than fresh-context recognition.

## Final mastery checkpoint (Week 5)
One consolidated session structure, done once at the end:
1. Re-run every chapter's **Very Hard** quiz tier back to back, cold, without the chapter note open — this is the single best signal of what's actually retained versus what only felt familiar during first read.
2. Attempt the **hardest first-principles assignment** from each chapter you haven't already revisited at Day 14 — these test derivation, not recall, so they're the strongest interview-readiness signal in the whole practice stack.
3. For any chapter where Very Hard quiz accuracy is below ~70% or a first-principles assignment answer feels shaky, re-read that chapter's "First-principles breakdown" and "Deeper commentary" sections (not the whole chapter) before moving on.
4. Finish with a full pass through the flashcard deck (`#flashcards/system-design-interview-vol2/ch1` through `ch13`) in one sitting as a final cold-recall check.

## Cross-links
- [[System Design Interview Volume 2 - MOC]]
- [[System Design Interview Volume 2 - Cheat Sheet]]
- [[System Design Interview Volume 2 - Canvas]]
- [[Flashcards/System Design Interview Volume 2 - Flashcards|System Design Interview Volume 2 - Flashcards]]
