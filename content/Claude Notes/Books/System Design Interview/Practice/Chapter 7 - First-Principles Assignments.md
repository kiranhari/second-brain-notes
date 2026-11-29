---
title: "Chapter 7 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 7 first-principles assignments

No answers here — see [[Chapter 7 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: uniqueness by structure, not coordination

The chapter's implicit claim: snowflake generates globally unique IDs with zero coordination needed at request time.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about what must be true of the fields that are fixed per machine).
3. What more basic, ground-truth fact about disjoint sets makes "zero coordination at request time" actually safe, rather than just convenient?
4. Rebuild the argument in your own words, explaining what work got moved to startup time instead of request time.
5. Find one realistic situation where this chapter's "zero coordination" claim is not quite as absolute as it first sounds.

## Assignment 2: the clock-synchronization dependency

The chapter's implicit claim: snowflake's entire uniqueness guarantee rests on every machine's clock advancing monotonically and accurately.

1. Restate the claim in one sentence.
2. Name one assumption buried inside "accurately" (think about what would happen if clocks were monotonic but simply wrong, running fast or slow, rather than jumping backward).
3. What ground truth about how the timestamp field is used in ID construction explains why a backward jump specifically, not just any clock inaccuracy, is the dangerous case?
4. Rebuild, in your own words, why this chapter calls clock synchronization a genuine structural dependency rather than a minor edge case.
5. Find the boundary: is there a design change to the bit layout itself (not an external fix like NTP) that would make the system more tolerant of small clock inaccuracies? What would it cost?
