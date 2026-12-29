---
title: "Lecture 15 — First-Principles Assignments — Answers"
tags: [practice, mit-6824, lecture15, first-principles, answers]
---

# Lecture 15 — First-Principles Assignments — Answers

Pairs with [[Lecture 15 - First-Principles Assignments]]. Back to the note: [[Lecture 15 - Big Data Spark]].

### Assignment 1 — Recompute vs. replicate

**1. Plain restatement:** If a worker dies partway through a big job, it's usually cheaper to just redo the small piece of work that worker was doing than to have kept a spare copy of every intermediate result the whole time.

**2. An assumption it depends on:** that the *original* input is already durably stored somewhere else (HDFS/GFS replication) — Spark's own strategy only has to worry about *derived* data, not primary data.

**3. If that assumption were false:** if the original input weren't already durably replicated, losing a worker could mean losing the only copy of part of the input itself — at that point there would be nothing to recompute *from*, and "just recompute it" would be impossible, not merely expensive. The entire recompute-instead-of-replicate strategy is parasitic on someone else (HDFS) having already paid the replication cost for raw input.

**4. Ground truths required:** (a) durable storage for the original input exists independently of the compute layer; (b) the computation from that input to any derived RDD is a pure, repeatable function; (c) the *amount* of work needed to re-derive a lost piece is bounded — ideally proportional to the size of the lost piece, not to the size of the whole job so far.

**5. Where it would stop holding (not already in the note):** a long-running interactive session where a user is exploring many ad-hoc queries against cached intermediate RDDs and has no idea which upstream stages are "wide" versus "narrow" or where checkpoints exist — if a worker dies mid-session, the system may not have a clean notion of "how much to redo" because the queries were never planned as a single lineage graph with foreseeable checkpoint needs; recompute cost becomes unpredictable and can spike unexpectedly, which is part of why genuinely interactive, low-latency systems tend to need an explicitly different design (not pure batch-lineage replay) than the one this lecture describes.

### Assignment 2 — Immutability and determinism

**1. Plain restatement:** if you want to safely redo *only the lost part* of a computation after a crash, redoing it has to be guaranteed to produce exactly the same answer as doing it the first time would have.

**2. An assumption:** that nothing outside the record's own data and the (also-recorded) transformation logic influences the result — no clocks, no randomness not derived from the input, no reads of some other mutable system's current state.

**3. Concretely, if a transformation consulted a live, mutable database row:** redoing that transformation after a failure might read a *different* value from that row than the original run did (because time has passed and the row may have changed), producing a different output for the "same" input record. The rest of the still-alive computation, which already consumed the *original* output, would now be operating on data that's inconsistent with the replayed version — silently corrupting the overall result with no error ever raised, since nothing in the system is designed to notice this kind of drift.

**4. First-principles rebuild (no Spark/RDD/lineage words):** any system that wants to recover lost work by simply redoing it needs the redo to be a pure function of recorded, fixed inputs — otherwise "redoing it" and "doing it the first time" are two different, possibly-divergent operations wearing the same name.

**5. Boundary — where this makes the whole model unsuitable:** any workload that is fundamentally about managing live, frequently-mutated, externally-visible state — a shopping cart, a bank balance, a chat message queue being actively read/written by multiple users in real time — cannot be expressed as a chain of pure, deterministic transformations over a fixed dataset without either freezing a snapshot (losing liveness) or abandoning the determinism guarantee (losing the cheap-recovery property). This is exactly why the lecture rules Spark out for transactional/online workloads — not as an arbitrary restriction, but as a direct consequence of this assumption.

### Assignment 3 — Narrow vs. wide as a fundamental distinction

**1. Plain statement:** a narrow step only ever needs to look at the one piece of data sitting right in front of it; a wide step needs to gather pieces of data that might be scattered all over the cluster before it can produce an answer.

**2. Assumption for "narrow" to hold:** that the transformation's logic genuinely treats every record independently — no step of its computation requires comparing a record against, or combining it with, any other record.

**3. Ground truth making wide inherently expensive:** data that needs to be compared/combined across records is, in a distributed system, physically scattered across multiple machines' local memory/disk — there is no way to bring physically separate data together to be processed as one group without moving at least one side of it over the network. That physical data-movement cost is unavoidable given the premise of running on more than one machine; no amount of clever software eliminates the need to move bytes between machines when the computation genuinely needs records from different machines in the same place.

**4. Rebuild — why narrow fuses, wide doesn't:** a chain of narrow steps can be collapsed into "read one record, apply function 1, apply function 2, apply function 3, done" entirely inside one machine's memory, because nothing in that chain ever needed information from anywhere else — there's no reason to stop and wait. A wide step, by definition, cannot even start producing correct output for a given key until it has *received* every relevant record from every other machine that might hold one — which means every machine must finish producing its share of that data and the data must physically arrive, a hard synchronization point that fusing cannot remove because it's not a software inefficiency, it's a structural requirement of the computation itself.

**5. Boundary case — looks wide but isn't:** the lecture's own `groupByKey()` immediately after `distinct()` example — in principle `groupByKey()` groups by key and could require a shuffle, but if the preceding `distinct()` already had to shuffle/group the data by that same key to find duplicates, the data may already be sitting correctly partitioned by the time `groupByKey()` runs, letting Spark skip a second shuffle. The "wide-ness" of an operation is about what it logically needs (all records sharing a key, together), not a fixed cost that must always be paid — if that need is already satisfied by prior work, the actual shuffle can be skipped.

### Assignment 4 — Lazy evaluation and optimization

**1. Plain restatement:** if you write down your entire to-do list before doing any of it, you can look at the whole list and spot shortcuts (e.g., "steps 3 and 4 can be done together") that you'd never notice if you did each step the instant you thought of it.

**2. Assumption underlying this:** that the program's structure is expressible as a graph of discrete operations whose relationships (which step feeds which) are knowable in advance, before any step actually runs — i.e., the computation's "shape" doesn't itself depend on results that only exist after execution.

**3. Ground truth about information availability:** an eager system, by definition, only ever has in hand the one operation it's currently running — it has no visibility into what will be asked of it next, because that next operation hasn't been declared yet at the time the current one executes. You cannot optimize across steps you haven't seen; some information (here, "the full shape of the computation") simply does not exist yet at eager-execution time, no matter how clever the system is.

**4. Plain rebuild:** seeing your whole plan before acting on any of it is strictly more informative than acting on each instruction the moment you receive it — and more information, available earlier, can only ever help (never hurt) your ability to find a shortcut, because you can always choose to ignore the extra information and execute naively if no shortcut exists.

**5. Boundary — where laziness buys little:** a program whose operations are all already maximally independent and narrow, with no two consecutive steps that could ever be fused or whose shuffles could ever be shared (e.g., a single `map()` followed immediately by an action, with no further structure) gives the lazy planner nothing extra to find — there's no redundant work to eliminate because there was never more than one step to begin with. Lazy evaluation's benefit scales with how much *cross-step* structure exists to exploit; a trivially short or already-maximally-simple pipeline gets essentially the same execution whether planned lazily or run eagerly.
