---
title: "Chapter 2 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 2 exercises — answers

Questions: [[Chapter 2 - Exercises]].

## 1. Photo-sharing app storage estimate

Assumptions: 20 million DAU, 1 photo uploaded per day per user, average photo size 2 MB.

Daily storage: 20,000,000 users times 1 photo times 2 MB equals 40,000,000 MB, which is 40 TB per day (rounding 2 MB cleanly rather than guessing a more "precise" average). Following the book's own habit of rounding aggressively, 20 million rounds cleanly already, and 2 MB is already a clean unit, so the arithmetic itself needs no further rounding. If asked for a longer retention window, for example one year, multiply 40 TB by 365, giving roughly 14.6 PB, a number worth rounding to "about 15 PB" per the chapter's own rounding habit.

## 2. Spending 8 minutes on a precise QPS figure

This directly contradicts the chapter's central claim that back-of-the-envelope estimation is about process, not precision. Spending a disproportionate fraction of limited interview time (8 of 45 minutes, nearly 18%) on precision the problem does not need sends a negative signal regardless of whether the number itself was correct: it suggests the candidate does not understand what the exercise is actually testing, and it directly eats into time needed for the higher-value steps (high-level design, deep dive) that Chapter 3's time-allocation guide reserves the bulk of the session for. The book's own guidance (round 99,987/9.1 to 100,000/10) exists specifically to prevent this failure mode.

## 3. Ambiguous units versus a 20% math error

A 20% arithmetic error still lands in the right order of magnitude (500 GB stays "hundreds of GB" whether it's 400 or 600), which rarely changes a downstream design decision like whether you need sharding or a single database. An ambiguous unit, by contrast, is not a small error, it is a 1,000x error (5 KB versus 5 MB), which absolutely can flip a decision (a single server might comfortably hold 500 GB but not 500 TB, a 1,000x-larger figure the exact same "500" could represent if the unit were actually MB instead of KB at a larger item count). This is exactly why the chapter insists so firmly on labeling every unit: the ambiguity's potential error size dwarfs normal arithmetic sloppiness.

## 4. 99.9% to 99.99%, the actual downtime difference

From the book's own table: 99.9% allows about 8.76 hours of downtime per year; 99.99% allows about 52.56 minutes per year. The absolute difference is roughly 7 hours and 43 minutes less allowed downtime per year. The reason the jump is harder to engineer than it might look from the raw numbers: each additional nine does not represent a linearly harder engineering problem, it represents roughly a 10x reduction in allowed downtime, which typically demands qualitatively different techniques (better monitoring, faster failover, redundancy at every single component) rather than simply "trying a bit harder" at the previous nine's approach. The last sliver of downtime removed is always the hardest and most expensive to eliminate.

## 5. Which 2010 latency entries have likely changed ranking

Picking "disk seek" (10 ms in the book's table) and "read 1 MB sequentially from disk" (30 ms): with modern NVMe SSDs, both of these have dropped dramatically in absolute terms, often by one to two orders of magnitude, and in many modern systems disk access can now be faster than a cross-data-center network round trip was in 2010, meaning the relative ranking between "disk" and "network" has plausibly shifted in some modern setups, unlike the chapter's original ordering which placed disk firmly behind memory and network for most operations. This is exactly the kind of place the chapter note's first-principles section flags: treat the table's relative ordering as more durable than its absolute numbers, but even the ordering is not immune to hardware generations changing enough to reshuffle it in specific cases like this one.
