---
title: "Lecture 18 — First-Principles Assignments"
tags: [book-notes, practice, mit-6824, lecture18, first-principles]
---

# Lecture 18 — First-Principles Assignments

No answers here — see [[Lecture 18 - First-Principles Assignments - Answers]]. Source note: [[Lecture 18 - Fork Consistency Certificate Transparency]]. These mirror the note's own first-principles breakdown (Claims 1 and 2) — now it's your turn to do the derivation.

## Assignment 1 — Interrogating "a Merkle tree makes a log tamper-evident"

1. **Restate the claim** in one sentence, with no CT-specific jargon (no "STH," "log server," "certificate").
2. **Name one assumption** this claim depends on, and argue what would happen to the whole guarantee if that assumption turned out to be false.
3. **Identify the ground truths** — the more basic facts about hash functions (not about CT, not about certificates) that would have to hold for this claim to be true.
4. **Rebuild the argument** from those ground truths, in your own words, without using the word "Merkle," "certificate," or "log."
5. **Find the boundary** — one realistic situation where "tamper-evident" stops meaning what you'd intuitively expect it to mean.

## Assignment 2 — Interrogating "fork consistency means a forked client is permanently pinned to its fork"

1. **Restate the claim** in one sentence, with no CT-specific jargon.
2. **Name one assumption** it depends on (hint: think about what has to actually happen for "pinned" to matter at all to anyone other than the victim).
3. **Identify the ground truths** — what would have to be true about communication, not cryptography, for this claim's practical value to hold.
4. **Rebuild the argument** in your own words.
5. **Find the boundary** — a realistic situation (think about network position, not cryptography) where this property stops providing any real protection.

## Assignment 3 — Interrogating "CT shifts trust from a single authority to auditing by many parties"

1. **Restate the claim** in one sentence, with no CT-specific jargon.
2. **Name one assumption** it depends on about the population of monitors.
3. **Identify the ground truths** — what has to be true about who actually runs monitors, and for whom, for "many parties audit" to actually catch a bogus certificate for an *arbitrary* name, not just famous ones like Google or Gmail.
4. **Rebuild the argument** in your own words.
5. **Find the boundary** — think about a domain owner too small, too new, or too obscure to have anyone running a monitor on their behalf. Does the claim still hold for them?

## Assignment 4 — Interrogating "detecting bad behavior after the fact is often much easier than preventing it"

1. **Restate the claim** in one sentence, in general terms (not about CT specifically — this is a general systems-design principle the lecture states explicitly).
2. **Name one assumption** it depends on about what happens *after* detection.
3. **Identify the ground truths** — what would have to be true about the cost of the bad behavior, and about who can act on detected evidence, for "easier to detect than prevent" to actually be a *good trade*, not just a *cheaper* one.
4. **Rebuild the argument** in your own words, giving one example from outside distributed systems (any domain) where this same trade-off shows up.
5. **Find the boundary** — a realistic situation where detecting something after the fact is useless, because the damage from a single occurrence is already unacceptable regardless of whether it's later proven to have happened.
