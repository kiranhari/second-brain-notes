---
title: "Chapter 6 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 6 exercises

Applied, open-ended questions. No answers here, see [[Claude Notes/Books/System Design Interview/Practice/Chapter 6 - Exercises - Answers]].

1. A key-value store is configured with N=5, W=2, R=2. Is strong consistency guaranteed? Justify your answer using the chapter's own formula, and propose the smallest change to W or R that would guarantee strong consistency while keeping N=5.

2. Two clients write to the same key at nearly the same time, through two different servers, with no prior causal relationship between their writes. Walk through what vector clocks each write would receive, and explain how a third client reading both would detect the conflict.

3. A node has been unreachable for 10 minutes. Using this chapter's own failure-handling vocabulary, explain what happens during those 10 minutes (reads and writes), and what happens in the minute after it reconnects.

4. Explain, in your own words, why the book recommends a gossip protocol over all-to-all multicasting for failure detection, specifically addressing what happens as the cluster grows from 10 nodes to 10,000.

5. A Merkle tree comparison between two replicas finds a root hash mismatch. Walk through the next concrete steps the system takes, and explain why this is cheaper than comparing every key directly.

6. A bank's balance-checking system and a social media app's "like count" both use this chapter's design ideas, but likely make different CAP and quorum choices. Propose a plausible N/W/R configuration for each, and justify the difference.
