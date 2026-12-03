---
title: "Designing Data-Intensive Applications - Study Plan"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
tags: [book-notes, study-plan, ddia]
status: done
---

# Designing Data-Intensive Applications — Study Plan

Built for: general deep understanding (no deadline-driven target), ~30-45 minutes a day, coming in as a true amateur to distributed systems and database internals, with daily spaced-repetition flashcard review alongside new material.

## How this plan is structured

Ten weeks, roughly 1.4 chapters a week, matched to a 30-45 minute daily session. Each week pairs one or two chapters with their own worked example, exercises, and quiz, and layers in the growing flashcard deck once Week 2 begins. Nothing here assumes you remember anything from a prior week without the flashcards' help, that's the whole point of spaced repetition: let the deck carry the long-term memory load instead of your own willpower.

### Daily session shape (~35 minutes)

- **15-20 min**: read the week's chapter note's "chapter in full" and "core concepts" sections (skim the already-covered sections on review days).
- **5-10 min**: review that day's due flashcards in Obsidian (Settings → Community plugins → browse → install "Spaced Repetition" if you haven't yet).
- **10-15 min**: one exercise or quiz question from the current chapter's Practice/ folder, checking the answer file only after you've genuinely attempted it.

### Weekly session shape (once a week, ~45-60 min, can replace a daily session)

- Read the current chapter's "Explain it simply," "First-principles breakdown," and "Deeper commentary" sections together, these are the parts worth more unhurried attention than a quick daily read allows.
- Run the chapter's worked example yourself (re-run the verified script, don't just read the output) if you're comfortable with Python; otherwise just re-read it carefully.
- Attempt one tier of that chapter's quiz (Medium first, working up to Hard and Very Hard as you gain confidence).

## Week-by-week schedule

### Before Week 1 (Day 0 — 20 minutes)
- Read [[00 - Amateur's Foundation & Mental Models]] to build intuition for RAM vs. SSD vs. network speeds, core backend terms, and how all 14 chapters fit together in 3 real systems.
- Bookmark [[Where Does This Go - Quick Reference]] to use alongside your weekly quizzes and system-design practice.

### Week 1 — The foundations of "what are we even optimizing for"
- [[Chapter 1 - Trade-Offs in Data Systems Architecture]]
- [[Chapter 2 - Defining Nonfunctional Requirements]]
- Focus: get comfortable with OLTP vs. OLAP, and with percentiles instead of averages, these two ideas quietly recur for the rest of the book.
- Flashcards: start reviewing Ch.1-2 cards daily from day 3 onward (give yourself two days of just reading first).

### Week 2 — Data models
- [[Chapter 3 - Data Models and Query Languages]]
- Focus: don't try to memorize every query language's syntax, focus on *when* you'd reach for relational vs. document vs. graph, that's the transferable judgment.
- Flashcards: Ch.1-3 daily review begins.

### Week 3 — Storage engines
- [[Chapter 4 - Storage and Retrieval]]
- Focus: LSM-trees vs. B-trees is the single most load-bearing distinction in this chapter, make sure you can explain the write-amplification trade-off in your own words before moving on.

### Week 4 — Encoding and evolution
- [[Chapter 5 - Encoding and Evolution]]
- Focus: schema evolution (forward/backward compatibility) is a concept that pays off the moment you touch any real production system, worth the extra day if it doesn't click immediately.

### Week 5 — Replication
- [[Chapter 6 - Replication]]
- Focus: this is a genuinely dense chapter. Take the full week if needed, don't rush past leaderless replication and quorums just to stay on schedule.

### Week 6 — Sharding
- [[Chapter 7 - Sharding]]
- Run: [[Chapter 7 - Hash Mod N vs Fixed Shard Count]] yourself, the 75%-vs-49% key-movement numbers are much more memorable once you've seen them computed, not just read about them.

### Week 7 — Transactions and distributed systems trouble
- [[Chapter 8 - Transactions]]
- [[Chapter 9 - The Trouble with Distributed Systems]]
- Run: [[Chapter 8 - Write Skew Simulation]] and [[Chapter 9 - Fencing Token Simulation]].
- Focus: this is the heaviest week in the plan, two dense chapters. If you only have time for one weekly deep-dive session, spend it here, the ideas in these two chapters (write skew, fencing tokens) are the ones most engineers never learn until they've been personally burned by them.

### Week 8 — Consensus
- [[Chapter 10 - Consistency and Consensus]]
- Run: [[Chapter 10 - Lamport Clock Simulation]].
- Focus: the single fact worth over-learning this week: quorum reads/writes alone do not guarantee linearizability. If nothing else sticks from this chapter, make that one stick.

### Week 9 — Batch and stream processing
- [[Chapter 11 - Batch Processing]]
- [[Chapter 12 - Stream Processing]]
- Run: [[Chapter 11 - MapReduce Shuffle Simulation]] and [[Chapter 12 - CDC Dual-Write Race Simulation]].
- Focus: the dual-write race condition (Ch.12) is worth real attention, it's the kind of bug you'll actually recognize in real codebases once you've seen it named.

### Week 10 — Philosophy and ethics, then consolidate
- [[Chapter 13 - A Philosophy of Streaming Systems]]
- [[Chapter 14 - Doing the Right Thing]]
- Run: [[Chapter 13 - Multishard Payment Idempotence Simulation]].
- Consolidation day: revisit the [[Designing Data-Intensive Applications - MOC|MOC]]'s "recurring themes" section and see how many of the four themes you can now explain unprompted, in your own words, using at least two chapters' examples each.

## After Week 10

- Keep the flashcard deck running daily, even after finishing, spaced repetition's value compounds the longer you keep it going, and the deck already covers all 14 chapters.
- Revisit the Very Hard tier of each chapter's quiz a month after finishing, these are deliberately the questions that require genuinely holding the material, not just recognizing it.
- If a specific real system or project later makes one of these chapters newly relevant (say, you start working on a sharded database, or you hit a stream-processing bug), jump straight back to that chapter's "Real-world implementation guide" and "Deeper commentary" sections rather than re-reading the whole book in order.

## If your pace changes

This plan assumes steady, no-deadline progress. If your available time increases (say, you want to compress this ahead of an interview), the fastest safe compression is to keep every chapter's "chapter in full" read but skip the weekly deep-dive sessions' extra reading, relying on flashcards to carry the depth instead. The one thing not worth compressing: actually running the worked examples yourself at least once, verified, hands-on execution is what makes Chapters 7 through 13's trickiest ideas (hash rebalancing, write skew, fencing tokens, Lamport clocks, shuffle joins, dual-write races, idempotent retries) actually stick.
