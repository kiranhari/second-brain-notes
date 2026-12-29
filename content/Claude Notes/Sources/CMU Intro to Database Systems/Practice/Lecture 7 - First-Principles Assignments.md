# Lecture 7 — First-Principles Assignments

Related note: [[Lecture 7 - Database Hash Tables]] · Answers: [[Lecture 7 - First-Principles Assignments - Answers]]

These assignments mirror the note's first-principles breakdown, but now it's your turn to do the derivation. For each, follow the five steps: restate the claim plainly, name an assumption it depends on, identify the ground truths, rebuild the argument in your own words, and find a boundary where it breaks.

## Assignment 1 — "Simple beats fancy" (linear probing vs. cuckoo hashing)
The lecture's claim: linear probing, despite worse worst-case complexity, outperforms cuckoo hashing in most real systems.
1. Restate this claim in one sentence with no jargon from the lecture.
2. Name one assumption this claim depends on (hint: think about what's true of the *hardware* doing the lookups).
3. What are the ground truths — the more basic facts about memory/cache/hardware — that would have to hold for this claim to be true?
4. Rebuild the argument from those ground truths, in your own words, without using the words "cache" or "constant factor" as unexplained jargon.
5. Find a realistic boundary condition where this claim would flip — a situation where cuckoo hashing's worse average case would actually be the right trade.

## Assignment 2 — "O(1) is not enough information"
The lecture's claim: database systems care about the constant inside "O(1)," not just the asymptotic class.
1. Restate this claim in one sentence.
2. Name an assumption it depends on (hint: think about *scale* — how many operations are actually being run).
3. What are the ground truths that make a constant-factor difference matter economically, not just theoretically?
4. Rebuild the argument in your own words.
5. Find a boundary where this claim stops mattering — a scenario where the constant factor genuinely doesn't matter, no matter how large it is.

## Assignment 3 — Tombstones and "logically deleted but physically present"
The lecture's claim: a hash table with open addressing cannot safely delete by simply emptying a slot; it needs a tombstone.
1. Restate this claim in one sentence.
2. Name the assumption about *how lookups decide "not found"* that makes naive deletion unsafe.
3. What is the ground truth about probe sequences that makes this specific failure mode possible?
4. Rebuild, in your own words, why a tombstone fixes it without needing to touch any other key in the table.
5. Find a boundary condition: a scenario (hint: think about the lifecycle of the data structure) where it would actually be *fine* to skip tombstones entirely and just empty the slot.

## Assignment 4 — Extendible/linear hashing's "local, not global" resize
The lecture's claim: extendible hashing and linear hashing can grow the table without rehashing everything, unlike the static schemes.
1. Restate this claim in one sentence.
2. Name the assumption about the directory/bucket-pointer structure that makes a "local" resize possible at all.
3. What is the ground truth about disk I/O cost (connect this to earlier lectures) that makes this incremental-resize property valuable, not just elegant?
4. Rebuild the argument in your own words.
5. Find a boundary condition: a key distribution or workload pattern where even extendible/linear hashing's incremental resize degenerates into something as expensive as a full static-table rehash.
