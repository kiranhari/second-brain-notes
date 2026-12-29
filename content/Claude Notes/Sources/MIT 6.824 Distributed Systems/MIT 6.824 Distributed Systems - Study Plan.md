---
title: "MIT 6.824 Distributed Systems - Study Plan"
tags: [study-plan, mit-6824]
---

# MIT 6.824 Distributed Systems — Study Plan

**Goal:** general mastery / long-term retention (no exam deadline).
**Pace:** ~1 lecture/day, 30-60 min/day, starting from scratch on all 20 lectures.
**Review intensity:** full stack — quiz + exercises + flashcards + first-principles assignments, all on a spaced schedule.

This plan assumes ~30-60 min/day, 7 days/week. At 1 new lecture/day it takes **20 days** to do the first pass through all 20 lectures, with spaced review checkpoints layered on top running through roughly **day 50**, ending in one consolidated mastery session. Total realistic commitment: **about 7-8 weeks** including review, not 20 days — the first-pass number is deceptively short because the review checkpoints are where retention actually gets built.

```mermaid
timeline
    title MIT 6.824 Study Plan — Phases
    Days 1-20 : First pass — one lecture/day, full note + quiz + exercises + flashcards for that lecture
    Days 2-21 (overlapping) : Day+1 review checkpoints (quick quiz re-run, previous day's lecture)
    Days 4-23 (overlapping) : Day+3 review checkpoints
    Days 8-27 (overlapping) : Day+7 review checkpoints
    Days 15-34 (overlapping) : Day+14 review checkpoints
    Days 31-50 (overlapping) : Day+30 review checkpoints
    Day 51+ : Final mastery checkpoint — hardest quiz tier + toughest first-principles assignments, all 20 lectures
```

## How a single day works

**A "first-pass" day (your 1 new lecture):**
1. Read the full unit note top to bottom (quotes → chapter in full → concepts table → ELI5 → first-principles breakdown → diagrams). ~20-30 min.
2. Do that lecture's **Quiz** (Medium tier only on first pass — save Hard/Very Hard for the day+7 checkpoint, per the interleaving note below). ~5-10 min.
3. Read (don't yet drill) that lecture's new flashcards once, so they're primed for spaced-repetition pickup. ~5 min.
4. Fill in "In your own words" at the bottom of the note from memory — this is the single highest-value 2 minutes of the day.

**A "review-only" day (no new lecture, or a new lecture plus a checkpoint from an earlier one — see the interleaving table):**
1. Run the due checkpoint(s) for whichever earlier lecture(s) land today (see table below).
2. If today also has a new lecture, do the new lecture first, then the review checkpoint — review is the thing that's allowed to get compressed on a busy day, not the new material.

## Day-by-day table (Days 1-20: first pass)

| Day | New lecture | Also due for review today (day+1 / +3 / +7 / +14 / +30 of an earlier lecture) |
|---|---|---|
| 1 | [[Lecture 1 - Introduction]] | — |
| 2 | [[Lecture 2 - RPC and Threads]] | L1 +1 |
| 3 | [[Lecture 3 - GFS]] | L2 +1 |
| 4 | [[Lecture 4 - Primary-Backup Replication]] | L3 +1, L1 +3 |
| 5 | [[Lecture 5 - Go, Threads, and Raft]] | L4 +1, L2 +3 |
| 6 | [[Lecture 6 - Fault Tolerance Raft (1)]] | L5 +1, L3 +3, L1 +7 (anchor lecture — see note) |
| 7 | [[Lecture 7 - Fault Tolerance Raft (2)]] | L6 +1, L4 +3, L2 +7 — **and run L6+L7 back-to-back once L7's note is read, since L7 directly resolves L6's cliffhanger** |
| 8 | [[Lecture 8 - Zookeeper]] | L7 +1, L5 +3, L3 +7 |
| 9 | [[Lecture 9 - More Replication, CRAQ]] | L8 +1, L6 +3, L4 +7 |
| 10 | [[Lecture 10 - Cloud Replicated DB, Aurora]] | L9 +1, L7 +3, L5 +7, L1 +14 |
| 11 | [[Lecture 11 - Cache Consistency Frangipani]] | L10 +1, L8 +3, L6 +7, L2 +14 |
| 12 | [[Lecture 12 - Distributed Transactions]] | L11 +1, L9 +3, L7 +7, L3 +14 |
| 13 | [[Lecture 13 - Spanner]] | L12 +1, L10 +3, L8 +7, L4 +14 — **this is a good day to re-skim L6's majority-overlap section right before L13, since Spanner's 2PC-over-Paxos groups leans on it** |
| 14 | [[Lecture 14 - Optimistic Concurrency Control]] | L13 +1, L11 +3, L9 +7, L5 +14, L1 +30 |
| 15 | [[Lecture 15 - Big Data Spark]] | L14 +1, L12 +3, L10 +7, L6 +14, L2 +30 |
| 16 | [[Lecture 16 - Cache Consistency Memcached]] | L15 +1, L13 +3, L11 +7, L7 +14, L3 +30 |
| 17 | [[Lecture 17 - COPS Causal Consistency]] | L16 +1, L14 +3, L12 +7, L8 +14, L4 +30 |
| 18 | [[Lecture 18 - Fork Consistency Certificate Transparency]] | L17 +1, L15 +3, L13 +7, L9 +14, L5 +30 |
| 19 | [[Lecture 19 - Bitcoin]] | L18 +1, L16 +3, L14 +7, L10 +14, L6 +30 — **pair with a 5-minute re-skim of L6's "majority vote among trusted servers" to contrast against Bitcoin's open-membership consensus** |
| 20 | [[Lecture 20 - Blockstack]] | L19 +1, L17 +3, L15 +7, L11 +14, L7 +30 — **last lecture of the course; pair with L19 since Blockstack builds directly on Bitcoin's chain** |

*(Table note: exact day numbers drift slightly once you account for every lecture's own +1/+3/+7/+14/+30 chain running in parallel — treat the table above as the intended cadence, not a rigid clock. If you miss a day, shift everything after it by the number of days missed rather than trying to cram.)*

## Days 21-34: tail of the +7/+14/+30 checkpoints for the back half

Lectures 14-20 still owe their +7, +14, and (for 14-20) +30-day checkpoints after day 20. Run these on the same cadence as above, just past the first-pass finish line:

| Day | Review due |
|---|---|
| 21 | L20 +1, L18 +3, L16 +7, L12 +14, L8 +30 |
| 22 | L19 +3, L17 +7, L13 +14, L9 +30 |
| 23 | L20 +3, L18 +7, L14 +14, L10 +30 |
| 24-27 | L15-L17 +14, L11-L13 +30 (continue the same +7/+14/+30 pattern day by day) |
| 28-34 | L18-L20 +14; L14-L20 +30 (final stretch of 30-day checkpoints) |

## Interleaving

- **Quiz tiers are deliberately staggered**: first pass = Medium only. The day+7 checkpoint is when you first hit that lecture's Hard tier. The day+30 checkpoint is when you hit Very Hard. This means your hardest questions are always being answered from memory built over weeks, not from a note you just read ten minutes ago — a much more honest test of what actually stuck.
- **First-Principles Assignments** are reserved for the day+14 and day+30 checkpoints specifically — they're the slowest, most effortful artifact, and front-loading them on day 1 of a lecture (when you're still pattern-matching the note's own first-principles breakdown rather than reconstructing it) defeats their purpose.
- **Flashcards**: once you install the Obsidian Spaced Repetition plugin, let it handle per-card scheduling automatically (FSRS or SM-2) rather than manually tracking card review in this table — this plan's day+1/+3/+7/+14/+30 cadence is for the quiz/exercises/assignments specifically, which the plugin doesn't schedule.
- **Cross-lecture pairing**: a few days above call out an explicit pairing (L6+L7, L6+L13, L6+L19, L19+L20) where reviewing two lectures together surfaces a real conceptual link the course itself draws (majority-vote consensus vs. open-membership consensus; Raft's safety argument reused inside Spanner's replicated shards). Don't skip these pairings even on a light review day — they're where the "course," not just 20 isolated lectures, actually clicks.

## Final mastery checkpoint (Day 51+, one consolidated session, ~2-3 hrs)

Once every lecture has passed its day+30 checkpoint:
1. Re-run every lecture's **Very Hard** quiz tier in one sitting, cold, no note-reopening unless you get one wrong — then go read just that section of the note.
2. Pick the **3 toughest First-Principles Assignments** across the whole course (a good starting set: L6's majority-overlap assignment, L13's TrueTime commit-wait assignment, and L19's "why does proof-of-work work without a trusted leader" assignment) and redo them from a blank page, comparing against your day-14/30 answers to see what's changed.
3. Write one paragraph, from memory, answering: *"What's the one idea that shows up, in disguise, in the most lectures of this course?"* — then check it against the MOC's "recurring theme" note. If your answer differs, that's worth sitting with, not just correcting.

## Cross-links
- MOC: [[MIT 6.824 Distributed Systems - MOC]]
- Cheat Sheet: [[MIT 6.824 Distributed Systems - Cheat Sheet]]
- Flashcards: [[MIT 6.824 Distributed Systems - Flashcards]]
- Links: [[MIT 6.824 Distributed Systems - Links]]
