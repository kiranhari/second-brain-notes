---
title: "Chapter 15 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 15 first-principles assignments

No answers here — see [[Chapter 15 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: block-level storage

The chapter's implicit claim: splitting a file into independently hashed blocks, rather than storing it as one opaque unit, is a better design for a sync service.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about how files actually get edited in practice).
3. What ground truths about hashing, editing patterns, and bandwidth would have to be true for this claim to hold?
4. Rebuild the argument in your own words, without using the word "block."
5. Find the boundary: describe a realistic file type or editing pattern where block-level storage would provide little or no benefit over whole-file storage.

## Assignment 2: relational database for strong consistency

The chapter's implicit claim: when strong consistency is a hard requirement, a relational database is the right choice specifically because of ACID.

1. Restate the claim in one sentence.
2. Name one assumption this depends on (think about what ACID actually guarantees, and what it does not).
3. What ground truths about transactions, isolation, and durability make ACID sufficient for this chapter's consistency requirement?
4. Rebuild the argument in your own words, without using the term "ACID."
5. Find the boundary: is there an aspect of "consistency," as users would describe it in plain language, that ACID alone does not guarantee, even in a perfectly functioning relational database?

## Assignment 3: the sync-conflict rule

The chapter's implicit claim: "first-processed-wins, then show both copies" is an adequate conflict-resolution strategy for this system.

1. Restate the claim in one sentence.
2. Name the assumption this rule depends on (think about how often conflicts actually occur in ordinary, non-collaborative file use).
3. What ground truth about typical user behavior (how often two people edit the exact same file at nearly the same instant) makes this simple rule acceptable here?
4. Rebuild the argument in your own words.
5. Find the boundary: name the specific point (in terms of how frequently conflicts occur) where this simple rule would need to be replaced with something more sophisticated, and explain why.
