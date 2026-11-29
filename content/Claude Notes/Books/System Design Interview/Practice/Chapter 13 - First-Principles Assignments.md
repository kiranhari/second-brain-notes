---
title: "Chapter 13 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 13 first-principles assignments

No answers here — see [[Chapter 13 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: trading space for time

The chapter's implicit claim: caching the top-k queries at every trie node is worth the extra memory it costs.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about how often the data actually changes versus how often it is read).
3. What ground truths about memory cost versus the cost of recomputation make this trade worthwhile in this specific case?
4. Rebuild the argument in your own words, without using the words "cache," "trie," or "node."
5. Find the boundary: describe a scenario (not autocomplete) where the same space-for-time trade would NOT be worth making.

## Assignment 2: scheduled batch rebuilds cannot be real-time

The chapter's implicit claim: a design built around scheduled, swap-in trie rebuilds cannot also provide real-time freshness.

1. Restate the claim in one sentence.
2. Name the hidden assumption about how "freshness" and "fast reads" relate to each other in this architecture.
3. What ground truth about reconciling concurrent writes and reads explains why a read-optimized, swap-in design sacrifices freshness?
4. Rebuild, in your own words, why you cannot get both "instant reads" and "instant freshness" from the same simple design simultaneously.
5. Find the boundary: describe what would have to change architecturally (not just "rebuild more often") to get closer to real freshness without destroying the fast-read property.

## Assignment 3: sharding by letter assumes uniform distribution

The chapter's implicit claim: naive first-letter sharding is a reasonable first instinct for scaling the trie.

1. Restate the claim in one sentence.
2. Name the hidden assumption buried inside "split the alphabet into equal ranges."
3. What ground truth about real language usage breaks that assumption?
4. Rebuild, in your own words, why the fix (a shard map manager informed by real data) is a different kind of solution than simply "use more shards."
5. Find the boundary: describe a dataset (not English search queries) where naive, equal-range sharding by a natural-seeming key actually would produce balanced shards.
