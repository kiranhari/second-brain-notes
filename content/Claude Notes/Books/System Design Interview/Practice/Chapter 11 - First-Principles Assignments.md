---
title: "Chapter 11 First-Principles Assignments"
tags: [book-notes, first-principles, system-design]
---

# Chapter 11 first-principles assignments

No answers here — see [[Chapter 11 - First-Principles Assignments - Answers]]. Each assignment follows: restate the claim, name an assumption, identify the ground truths, rebuild the argument, find the boundary.

## Assignment 1: fanout on write speeds up reads

The chapter's implicit claim: pre-computing a feed at write time makes reading that feed faster later.

1. Restate this claim in one sentence, with no jargon from the book.
2. Name one assumption this claim depends on (think about how many times a given post actually gets read after being written).
3. What ground-truth facts about computation and storage make pre-computing worthwhile in the cases where it is worthwhile?
4. Rebuild the argument in your own words, without using the words "fanout," "push," or "cache."
5. Find one realistic situation where pre-computing a feed entry would actually waste more work than it saves.

## Assignment 2: storage balance is not load balance (revisited for fanout)

The chapter's implicit claim: evenly distributing feed-cache writes across fanout workers is enough to keep the system healthy.

1. Restate the claim in one sentence.
2. Name the hidden assumption about how evenly those writes are actually triggered across different authors.
3. What ground truth about follower-count distribution breaks this assumption?
4. Rebuild, in your own words, why a small number of accounts can dominate total fanout work even if most accounts post at a similar rate.
5. Find the boundary: describe a hypothetical social network where follower counts are genuinely uniform, so the naive always-push approach would actually be fine.

## Assignment 3: ID-only caching versus full-object caching

The chapter's implicit claim: storing only post IDs (not full post content) in the feed cache is the right tradeoff.

1. Restate the claim in one sentence.
2. Name one assumption this depends on (think about how expensive the hydration step actually is relative to the cost of keeping full copies in sync).
3. What ground truth about mutability (posts and profiles can be edited after creation) makes ID-only caching the safer default?
4. Rebuild the argument in your own words, explaining why storing a reference is cheaper in the long run than storing a copy, specifically for data that can change.
5. Find the boundary: describe a kind of content where caching the full object directly (not just an ID) would actually make more sense than this chapter's default.
