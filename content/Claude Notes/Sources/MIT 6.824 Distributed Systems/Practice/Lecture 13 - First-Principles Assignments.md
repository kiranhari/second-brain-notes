---
title: "Lecture 13 — First-Principles Assignments"
tags: [practice, mit-6824, lecture13, first-principles]
---

# Lecture 13 — First-Principles Assignments

Each assignment follows: restate the claim → name an assumption it depends on → identify ground truths → rebuild the argument in your own words → find a boundary where it breaks. No answers here — see [[Lecture 13 - First-Principles Assignments - Answers]]. Main note: [[Lecture 13 - Spanner]].

## Assignment 1 — "Replicating the transaction coordinator eliminates two-phase commit's blocking problem."

1. Restate this claim in one sentence, without using the words "Paxos" or "replicated."
2. Name one assumption the claim depends on (hint: think about what has to be true about *when* the decision gets written down, relative to when anything irreversible happens).
3. What are the more basic truths (about majorities, logs, and leader election) that this claim actually rests on?
4. Rebuild the argument for why this works, from those more basic truths, in your own words.
5. Find a realistic situation where "the coordinator is replicated" stops being enough to guarantee the transaction eventually completes (not just "doesn't block forever in an inconsistent state," but actually completes).

## Assignment 2 — "TrueTime's commit-wait rule converts clock uncertainty into a provable real-time ordering."

1. Restate this claim in one sentence, without using the words "TrueTime," "epsilon," or "commit-wait."
2. Name one assumption the claim depends on regarding how TrueTime's reported interval relates to the actual physical clock error.
3. What are the more basic truths (about intervals, lower bounds, and the passage of real time) this claim rests on?
4. Rebuild the argument for why waiting out the interval provides a genuine guarantee, not just a probabilistic one, in your own words.
5. Find a boundary condition — a realistic failure mode — where this guarantee would silently stop holding, even though the protocol itself runs exactly as designed.

## Assignment 3 — "Snapshot isolation guarantees serializability for read-only transactions even without synchronized clocks."

1. Restate this claim in one sentence.
2. Name one assumption the claim depends on about how timestamps are assigned (hint: it's not that they're *accurate* — what is it instead?).
3. What are the more basic truths about multi-version storage and timestamp ordering that make "some valid serial order always exists" true?
4. Rebuild the argument, in your own words, for why this holds regardless of whether the timestamps correspond to real wall-clock time at all.
5. Find the boundary where this claim, true as it is, stops being *useful* on its own — i.e., what does it fail to deliver that a real system still needs?

## Assignment 4 — "A minority Paxos partition can never cause an external-consistency violation."

1. Restate this claim in one sentence.
2. Name one assumption it depends on about what a minority partition is actually prevented from doing.
3. What are the more basic truths (from Lecture 6's majority-overlap argument) that this claim is really just restating in Spanner's context?
4. Rebuild the argument for why a minority partition is "safe but unavailable" rather than "safe and available" or "available but unsafe."
5. Find a scenario (if one exists) where a partition that is *not* a clean majority/minority split — e.g., a more exotic network failure — might threaten this guarantee in a way the simple majority argument doesn't cover.
