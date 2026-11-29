---
title: "Chapter 9 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 9 first-principles assignments

No answers here — see [[Chapter 9 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: the URL Frontier's two-queue split

The chapter's implicit claim: politeness and priority genuinely need two separate mechanisms (front queues and back queues), not one combined mechanism.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about what would have to be true for a single combined mechanism to actually fail).
3. What more basic fact about concurrent systems and shared resources makes politeness and priority genuinely orthogonal (independent) concerns?
4. Rebuild the argument in your own words, without using the words "front queue," "back queue," or "politeness."
5. Find the boundary: describe a crawling scenario so small or constrained that a single combined queue would actually work fine.

## Assignment 2: hashing solves deduplication at scale

The chapter's implicit claim: comparing hash values, instead of raw content, is the only practical way to detect duplicate content at billions-of-pages scale.

1. Restate the claim in one sentence.
2. Name the assumption this depends on (think about what has to be true of the hash function itself).
3. What ground truth about hash function output size versus document size makes hash comparison so much cheaper than full-text comparison?
4. Rebuild the argument in your own words.
5. Find the boundary: describe a case where comparing hash values alone would give a wrong answer (a false "these are identical" or false "these are different").

## Assignment 3: extensibility through pluggable modules

The chapter's implicit claim: supporting a new content type (like images) should require adding a new module, not redesigning the core pipeline.

1. Restate the claim in one sentence.
2. Name the assumption this depends on (think about what the "core pipeline" would need to already provide for this to work).
3. What ground truth about software architecture (specifically, about where variability should live) supports designing it this way?
4. Rebuild the argument in your own words.
5. Find the boundary: describe a new requirement so different from the current design that it would NOT fit cleanly as a pluggable module, and would force a real redesign of the core pipeline instead.
