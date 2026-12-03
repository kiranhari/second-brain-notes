---
title: "Chapter 5 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 5 first-principles assignments

No answers here — see [[Claude Notes/Books/System Design Interview/Practice/Chapter 5 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: locality of change

The chapter's implicit claim: mapping servers and keys onto the same ring, with a clockwise-lookup rule, means a membership change only affects a small fraction of keys.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about how the hash function itself behaves).
3. What more basic, ground-truth fact about how a key's "owner" is computed makes this locality property true?
4. Rebuild the argument in your own words, contrasting it directly with why modulo hashing lacks this property.
5. Find one realistic situation where the locality property, while technically still true, would not actually help much in practice.

## Assignment 2: virtual nodes and balance

The chapter's implicit claim: adding more virtual nodes per server always improves load balance.

1. Restate the claim in one sentence.
2. Name one assumption it depends on (think about what "balance" is actually being measured here, storage or something else).
3. What ground truth about randomness and sample size explains why more virtual nodes reduces standard deviation?
4. Rebuild the argument in your own words, without using the word "variance."
5. Find the boundary: is there a point where adding more virtual nodes stops being worth it? What would make you stop adding more?

## Assignment 3: choosing a partitioning algorithm

The chapter's implicit claim: the ring with virtual nodes is the right default choice for partitioning data across servers.

1. Restate the claim in one sentence.
2. Name the hidden assumption buried in calling it "the right default" (think about what kind of system it is being compared against).
3. What ground-truth property does the ring-with-virtual-nodes combination actually optimize for, that the alternatives (jump hash, rendezvous hashing, Maglev) each trade off differently?
4. Rebuild, in your own words, the one-sentence decision rule for choosing between these four algorithms.
5. Find the boundary: describe a realistic system where the ring would actually be the wrong choice, and name which alternative would fit better and why.
