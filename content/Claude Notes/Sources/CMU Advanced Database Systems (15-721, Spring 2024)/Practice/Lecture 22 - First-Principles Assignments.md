---
title: "Lecture 22 - First-Principles Assignments"
tags: [book-notes, course-notes, practice, first-principles]
---

# Lecture 22 — Amazon Redshift: First-Principles Assignments

Each assignment follows: restate the claim → name an assumption it depends on → identify ground truths → rebuild the argument in your own words → find the boundary where it breaks. See [[Lecture 22 - Amazon Redshift Data Warehouse System]] for the full note (especially its own "First-principles breakdown" section) and [[Lecture 22 - Exercises]] for applied (not derivation-focused) practice. Answers: [[Lecture 22 - First-Principles Assignments - Answers]].

## Assignment 1 — The fleet-wide compilation cache
The lecture claims Redshift's global, cross-tenant compilation cache is safe and effective because cached fragments encode "a column of data is a column of data" — pure physical structure, never customer content.
1. Restate this claim in one jargon-free sentence.
2. Name one assumption this claim depends on (about what information a "compiled fragment" can and cannot encode).
3. What are the more basic, underlying truths (about compilers, about what a physical query-plan fragment actually represents) that would have to hold for this claim to be true?
4. Rebuild the argument from those ground truths, without using the phrase "a column of data is a column of data."
5. Find a realistic boundary condition: under what circumstances could a compiled fragment stop being purely "structural" and start leaking something customer-specific?

## Assignment 2 — AQUA's quiet retirement
The lecture treats AQUA's unannounced 2022-ish retirement as evidence that a hardware-acceleration differentiator can become obsolete and be quietly withdrawn.
1. Restate, in one sentence, what claim this is actually evidence *for* (be precise: evidence about AQUA specifically, about FPGAs in general, or about something else?).
2. Name an assumption underlying the inference "AQUA was removed, therefore it stopped being valuable."
3. Identify the ground truths about cloud vendor economics and platform engineering (e.g., why Nitro might deliver comparable value more cheaply) that would need to hold for this inference to be sound.
4. Rebuild, from those ground truths, the most defensible version of what AQUA's retirement actually tells us.
5. Find the boundary: describe a scenario where a feature's disappearance from documentation/config would *not* indicate the underlying capability became obsolete.

## Assignment 3 — Dual compilation strategy
The lecture claims combining pre-compiled vectorized primitives with full holistic C++ compilation gives Redshift the benefits of both approaches.
1. Restate the claim plainly, without using the words "primitives" or "holistic."
2. Name the assumption about query-workload structure (distribution of plan shapes, repetition rate) this claim implicitly depends on.
3. Identify the ground truths about CPU execution (function-call overhead, instruction-cache behavior, compiler optimization scope) that explain why combining the two approaches could outperform either alone.
4. Rebuild the argument in your own words from those ground truths.
5. Find the boundary: at what point (in terms of query diversity, fleet scale, or compilation-cache hit rate) does the "best of both worlds" claim stop holding, and the combined approach becomes worse than picking one strategy cleanly?

## Assignment 4 — The innovator's dilemma as applied to Snowflake vs. incumbents
The lecture uses the innovator's dilemma to explain why Snowflake, not Oracle/Teradata/the cloud giants, disrupted the cloud data-warehouse market.
1. Restate the innovator's-dilemma claim in one sentence with no business jargon.
2. Name the assumption about incumbents' internal decision-making (why existing revenue "disincentivizes" change) this claim depends on.
3. Identify the more basic economic/organizational ground truths (e.g., how revenue structures create internal resistance to cannibalizing a profitable product line) that would have to hold for the dilemma to actually explain Snowflake's rise, rather than just correlate with it.
4. Rebuild the explanation from those ground truths in your own words.
5. Find the boundary: what evidence, if it existed, would show that timing/market luck (rather than a genuine innovator's dilemma) was the real explanation for Snowflake's success?

## Assignment 5 — "Commoditized internals, differentiation moved to UX/optimizer"
The lecture's closing thesis claims that because every major OLAP competitor now does vectorization, push-based execution, and compilation, the real differentiation has moved to front-end UX and optimizer quality.
1. Restate the claim in one sentence without using the word "commoditized."
2. Name the assumption about what customers actually value, or can actually perceive, that this claim depends on.
3. Identify the ground truths about competitive markets (what happens to a capability once it becomes available to all competitors at comparable quality) that would need to hold for "commoditized" to actually imply "no longer a valid basis for competitive advantage."
4. Rebuild the argument in your own words from those ground truths.
5. Find the boundary: is there a workload or customer segment where raw execution-engine internals (not UX/optimizer quality) would still be the decisive purchasing factor, even in 2026? Name one and explain why.
