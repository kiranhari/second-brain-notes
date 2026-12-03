---
title: "Chapter 6 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 6 first-principles assignments

No answers here — see [[Claude Notes/Books/System Design Interview/Practice/Chapter 6 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: CAP theorem

The chapter's implicit claim: a distributed system cannot simultaneously guarantee consistency, availability, and partition tolerance.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about what "partition tolerance" actually requires being true about the network).
3. What more basic, ground-truth fact about physical networks makes partition tolerance non-optional in practice?
4. Rebuild the argument in your own words: if partition tolerance is non-negotiable, why does that force a binary choice between the other two?
5. Find one realistic situation where the "choice" between consistency and availability does not actually have to be all-or-nothing for the whole system at once.

## Assignment 2: the quorum formula, W + R > N

The chapter's implicit claim: W + R > N guarantees strong consistency.

1. Restate the claim in one sentence.
2. Name one assumption it depends on (think about what "a replica in common" actually guarantees about data freshness).
3. What ground truth from basic counting (pigeonhole-style reasoning) makes this formula true?
4. Rebuild the argument in your own words, explaining specifically why the guaranteed overlapping replica is enough to ensure a read sees the latest write.
5. Find the boundary: is there a scenario where W + R > N holds, yet a client could still perceive something that feels like inconsistent behavior?

## Assignment 3: vector clocks and conflict detection

The chapter's implicit claim: a vector clock can reliably tell whether one version of data is a strict descendant of another, or a genuine conflict.

1. Restate the claim in one sentence.
2. Name one assumption this depends on (think about what has to be true about how servers increment their own counters).
3. What ground truth about partial orders (some pairs of things are comparable, some are not) explains why "sibling" (conflict) is a meaningful, distinct category from "ancestor/descendant"?
4. Rebuild the argument in your own words: why can't a vector clock just use a single global counter instead of one counter per server?
5. Find the boundary: the chapter notes that truncating old entries can make descendant relationships inaccurate. Explain, from first principles, exactly why truncation specifically breaks the mechanism you described in step 4.
