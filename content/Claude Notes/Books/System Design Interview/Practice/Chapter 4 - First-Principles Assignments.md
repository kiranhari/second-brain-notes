---
title: "Chapter 4 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 4 first-principles assignments

No answers here — see [[Chapter 4 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: the memory-versus-accuracy tradeoff

The chapter's implicit claim: there is no single best rate-limiting algorithm; each one trades memory for accuracy differently.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about what would have to be true for "no single best algorithm" to actually hold, rather than one algorithm simply dominating all others).
3. What ground truth about storing exact timestamps versus storing a single counter explains why accuracy and memory use are fundamentally in tension here?
4. Rebuild the argument in your own words, without naming any specific algorithm.
5. Find the boundary: is there a traffic pattern or scale where this tradeoff effectively disappears, where one algorithm would just be strictly better than the others with no real downside?

## Assignment 2: atomicity over locking

The chapter's implicit claim: atomic operations (Lua scripts, Redis sorted sets) are the right fix for the race condition, not locks.

1. Restate the claim in one sentence.
2. Name the assumption buried in "atomic operations are the right fix" (think about what property a fix actually needs to satisfy, beyond just preventing the race condition).
3. What ground truth about how locks work (what a lock actually does while held) explains why they conflict with a low-latency requirement specifically?
4. Rebuild the argument in your own words.
5. Find the boundary: describe a system where using a lock, despite its latency cost, would still be the right choice over an atomic-operation-based alternative.
