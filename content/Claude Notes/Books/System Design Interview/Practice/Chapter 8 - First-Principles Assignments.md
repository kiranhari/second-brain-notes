---
title: "Chapter 8 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 8 first-principles assignments

No answers here — see [[Chapter 8 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: base62 conversion eliminates collisions

The chapter's implicit claim: encoding a globally unique ID in base62 makes URL-shortening collisions structurally impossible.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about where the "unique" part of "unique ID" actually comes from).
3. What more basic, mathematical fact about functions (specifically, about what makes a mapping "collision-free") makes this claim true?
4. Rebuild the argument in your own words, without using the words "base62," "hash," or "collision."
5. Find the boundary: under what circumstance would this claim stop being true, even with base62 conversion still in place?

## Assignment 2: 301 versus 302 is a business tradeoff, not a technical detail

The chapter's implicit claim: choosing between a 301 and a 302 redirect is really a business decision, not a minor implementation detail.

1. Restate the claim in one sentence.
2. Name one assumption this depends on (think about what the business actually values).
3. What ground truths about browser caching behavior make this tradeoff real, rather than imaginary?
4. Rebuild the argument in your own words.
5. Find the boundary: describe a situation where the choice between 301 and 302 genuinely would not matter much either way.

## Assignment 3: reusing Chapter 7 is correct, not just convenient

The chapter's implicit claim: reusing Chapter 7's distributed unique ID generator is the right engineering choice, not merely a shortcut to save writing.

1. Restate the claim in one sentence.
2. Name the assumption this depends on (think about what would have to be true of Chapter 7's design for reuse to actually be safe).
3. What ground truth about engineering effort and already-solved problems supports reusing rather than reinventing?
4. Rebuild the argument in your own words.
5. Find the boundary: under what condition would reusing Chapter 7's generator here actually be the wrong choice?
