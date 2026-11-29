---
title: "Chapter 13 First-Principles Assignments — Answers"
tags: [book-notes, first-principles, answers, system-design]
---

# Chapter 13 first-principles assignments — answers

Assignments: [[Chapter 13 - First-Principles Assignments]].

## Assignment 1: trading space for time

1. **Restated claim:** Spending more memory to store a pre-computed answer at every single lookup point is worth it, because it means never having to compute that answer live.
2. **Assumption:** The data being cached is read far more often than it changes, so the cost of storing it redundantly everywhere is paid once while the benefit (skipping computation) is collected on every one of many, many reads.
3. **Ground truths needed:** Memory, while not free, is relatively cheap and available at scale compared to repeated computation; the underlying data (query frequencies) changes relatively slowly (on a weekly cadence here) compared to how often it is queried (potentially thousands of times per second); user-facing latency is explicitly the dominant priority in this system's own stated requirements.
4. **Rebuilt argument:** If you expect to be asked the same question an enormous number of times before the correct answer actually changes, it is worth writing the answer down everywhere someone might ask, even if that means a lot of duplicate writing, rather than re-deriving the answer from scratch every single time someone asks. The deciding factor is the ratio of "times asked" to "times the true answer changes," not the raw cost of the computation itself.
5. **Boundary where this trade would not be worth it:** A system where the underlying data changes on almost every single write (for example, a real-time multiplayer game's live player-position data) and is read comparatively rarely, in that case, pre-computing and caching a result would mean constantly rewriting cached values that are barely ever actually read before they change again, making the cache maintenance cost exceed its benefit.

## Assignment 2: scheduled batch rebuilds cannot be real-time

1. **Restated claim:** Making reads instant by pre-building everything ahead of time means that what gets read can only ever be as fresh as the last time you pre-built it.
2. **Hidden assumption:** "Instant reads" and "instant freshness" are being treated as two separate properties that a single simple design has to choose between, rather than two aspects of the same property.
3. **Ground truth:** Reconciling a live write against a live read, so that a read always reflects the absolute latest state, requires some form of synchronization or locking at read time, which directly conflicts with the goal of making reads require zero computation; the moment you ask a read to check for concurrent writes, it is no longer a pure, instant lookup.
4. **Rebuilt argument:** An instant read works by never having to ask "has anything changed since I last looked?" The moment a design has to ask that question to be accurate, instant reads are gone. So a design that wants truly instant reads has to accept that its answer is only as fresh as whenever it last checked for changes (the scheduled rebuild), not as fresh as right now.
5. **Boundary, what would actually need to change:** Moving from a scheduled batch pipeline to a streaming architecture (the book's own named examples: Kafka, Spark Streaming) that incrementally updates specific affected parts of the trie as new data arrives, rather than rebuilding the whole structure from scratch on a fixed schedule, would get closer to real freshness, at the cost of the architectural simplicity (and some of the speed) the current batch-and-swap design buys.

## Assignment 3: sharding by letter assumes uniform distribution

1. **Restated claim:** Splitting data into roughly equal alphabet ranges should produce roughly equal shards.
2. **Hidden assumption:** Every letter of the alphabet appears, in real data, about as often as every other letter.
3. **Ground truth that breaks it:** Natural language word frequency is not uniform across starting letters; letters like "s," "c," and "t" start vastly more real words and queries than letters like "x," "q," or "z."
4. **Rebuilt argument:** "Use more shards" only helps if the new shards also happen to divide the actual data evenly; simply adding more buckets does nothing if you are still dividing by a key (the alphabet) whose real-world distribution is already known to be lopsided. The actual fix has to incorporate real volume data into the sharding decision itself, grouping keys by observed load rather than by a structurally convenient but distribution-blind property like "which letter it starts with."
5. **Boundary where naive equal-range sharding would work:** A dataset keyed by something genuinely close to uniformly distributed, for example randomly generated UUIDs sharded by their first hex character, would produce well-balanced shards under naive equal-range splitting, since a good UUID generator ensures no particular prefix is systematically more common than any other, unlike real human language.
