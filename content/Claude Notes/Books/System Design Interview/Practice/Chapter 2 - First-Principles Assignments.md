---
title: "Chapter 2 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 2 first-principles assignments

No answers here — see [[Chapter 2 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: precision is not the goal

The chapter's implicit claim: during back-of-the-envelope estimation, rounding aggressively and accepting imprecision is better than computing an exact answer.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about what has to be true of the decision the estimate feeds into).
3. What ground truths about design decisions and their sensitivity to input size would have to be true for "imprecision is fine" to actually hold?
4. Rebuild the argument in your own words, without using the word "precision."
5. Find a realistic situation, even within a system design context, where imprecision would actually be unacceptable, and explain why that situation differs from the chapter's usual case.

## Assignment 2: why nines are nonlinear

The chapter's implicit claim: each additional "nine" of availability is harder to achieve than the previous one, even though the downtime numbers shrink by a seemingly similar-looking amount each time.

1. Restate the claim in one sentence.
2. Name the assumption buried in "the numbers shrink by a similar-looking amount" that makes this claim non-obvious at first glance.
3. What ground truth about the ratio between successive nines (not the absolute downtime numbers) explains why engineering difficulty does not scale linearly with the number itself?
4. Rebuild the argument in your own words.
5. Find the boundary: is there a point past which adding more nines stops being worth the cost for most businesses? What would determine that point?
