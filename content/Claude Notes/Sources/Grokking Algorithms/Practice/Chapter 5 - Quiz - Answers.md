---
title: "Chapter 5 - Quiz - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 5 — Quiz — Answers

Answer key and explanations for [[Chapter 5 - Quiz]].

## Medium

**M1. B — It must be consistent, and it should map different inputs to different outputs.**
These are the chapter's two explicitly stated requirements. A, C, and D describe properties the chapter never mentions as requirements for a hash function.

**M2. C — A hash function and an array.**
Stated directly: "Put a hash function and an array together, and you get a data structure called a hash table." A, B, and D don't match the book's own definition.

**M3. B — When two different keys are assigned the same slot.**
This is the book's explicit definition: "This is called a collision: two keys have been assigned the same slot." A describes a hash function bug (returning an out-of-bounds index), not a collision. C and D describe unrelated failure modes the book never discusses in this context.

**M4. C — Separate chaining — starting a linked list at the colliding slot.**
The book states this directly as "the simplest" fix: "if multiple keys map to the same slot, start a linked list at that slot." A and B describe real collision-resolution strategies used by other systems (see this note's "community perspective" section), but they are not what this chapter's text itself presents. D is false — the book never suggests rejecting colliding keys.

**M5. B — The number of occupied slots divided by the total number of slots.**
Directly stated and illustrated with worked examples (2/5, 1/3, etc.). A, C, and D describe plausible-sounding but different quantities the chapter does not call "load factor."

## Hard

**H1. B — O(1) for all three.**
The chapter states plainly: "In the average case, hash tables take O(1) for everything," and the book's own performance table marks search, insert, and delete all O(1) in the average case. A, C, and D don't match the chapter's stated average case.

**H2. B — It violates the requirement that different inputs should map to different outputs, so everything collides into one slot.**
The book gives this exact example: "a hash function is no good if it always returns '1' for any word you put in." This isn't about speed (A) or memory (D) — it's that such a function completely fails the second stated requirement, making the hash table useless (every key collides). C is false; nothing about consistency itself is disallowed — the problem is the *lack* of differentiation between distinct inputs.

**H3. B — Every item collides into a single slot, producing one giant linked list while every other slot sits empty.**
This is exactly the book's own escalated example and its accompanying figure: "the entire hash table is totally empty except for one slot. And that slot has a giant linked list!" A, C, and D describe failure modes the book never claims happen (hash functions don't "crash," memory doesn't run out from unused slots, and load factor is never negative).

**H4. C — Resize at load factor > 0.7; create a bigger array and reinsert every existing item using the hash function again.**
Directly stated: "a good rule of thumb is to resize when your load factor is greater than 0.7," and the book's resize example explicitly reinserts every item into the new array "using the hash function." A, B, and D all misdescribe the book's own resize procedure (nothing is deleted, and items are not simply copied to the same index, since the hash function's valid range changes with table size).

**H5. B — They're as fast as arrays at search and as fast as linked lists at insert/delete.**
The book's own words: "Hash tables are as fast as arrays at searching... And they're as fast as linked lists at inserts and deletes. It's the best of both worlds!" A, C, and D are not claims the chapter makes.

## Very Hard

**V1. B.**
Both search and insert (checking for an existing key before adding) and delete must first use the hash function to find the correct slot, then walk that slot's chain — the chapter's own reasoning (illustrated by the all-"A" produce example) is that a long chain slows down *whatever operation* has to walk it, not specifically search. A and C invert this relationship (insert/delete are not secretly fast, nor is search secretly the only slow one) — the book's own performance table lists all three as O(n) worst case. D is false — this is a property of the collision-resolution strategy (chaining), not a Python-specific quirk.

**V2. B.**
This is the pigeonhole principle, elaborated in this note's first-principles breakdown: the book's own "white lie" admission ("it's almost impossible to write a hash function that does this") is a direct consequence of mapping an effectively unbounded key space onto a fixed-size array — true for *any* hash function design, including CityHash, contradicting A. C is false; the pigeonhole argument has nothing to do with the specific arithmetic (modulo or otherwise) used inside the hash function. D is false; the same counting argument applies regardless of what kind of data is being hashed.

**V3. B.**
A load factor of 0.3 means the table is, on average, nowhere near full — so if specific lookups are still slow, the problem isn't "the table is too full" (which load factor measures in aggregate), but that the hash function is distributing keys *unevenly*, exactly as the book's own all-"A" produce example demonstrates (an almost-empty table that still has one catastrophically long chain). A and D wrongly treat load factor as the only variable that matters; C misdiagnoses the fix (resizing smaller would make an uneven distribution worse, not better).

**V4. B — Amortized analysis.**
The book states resizing is "expensive" but that, "averaged out, hash tables take O(1) even with resizing" — this is precisely amortized analysis: a resize costs O(n) (every item must be rehashed), but because the array at least doubles each time, resizes become proportionally rarer as the table grows, so the *total* resizing cost spread over all the insertions since the last resize works out to a constant amount per insertion on average. A, C, and D describe analysis techniques the book doesn't use and that don't match this specific claim.

**V5. B.**
The prime-number hash function's defining advantage, per this note's "core concepts" and "chapter in full" sections, is that it uses *every character* of the string (summed, then taken modulo the table size) rather than collapsing the string down to one shared feature like length (exercise 2) or first letter (the alphabetical example) — both of which many distinct strings can share identically, producing systematic collisions. A is a non-sequitur (prime numbers aren't computationally "faster"); C overstates the guarantee (it reduces, but doesn't eliminate, collisions — two different letter combinations can still sum to the same value modulo the table size); D is false — nothing in the book ties this hash function's design to a string-length limit.
