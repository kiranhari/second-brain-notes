---
title: "Chapter 13 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 13 — Exercises

Applied practice questions for [[Chapter 13 - Where to Go Next]]. No answers here — see [[Chapter 13 - Exercises - Answers]].

1. You're building a feature that predicts a house's sale price from its square footage, using a training set of 500 recent sales. Would linear regression or the chapter 12 KNN regression approach be the better starting point? Walk through the tradeoff.

2. You're building a basic internal document search tool for a company wiki with 10,000 pages. Explain, step by step, why an inverted index beats scanning every page's text for each search query, and name one real library/engine you'd reach for instead of hand-rolling it.

3. A colleague wants to add 2 more CPU cores to a batch job and expects it to run roughly twice as fast. Using Amdahl's law (the painting analogy from this chapter), explain what information you'd need before agreeing with that expectation.

4. Trace a tiny Diffie–Hellman exchange by hand with `p = 23`, `g = 5`, client private key `a = 4`, server private key `b = 3`. Compute the client's public key, the server's public key, and the final shared secret from both sides — and confirm both sides land on the same value.

5. You need to check, billions of times a day, whether a URL is on a blocklist of 50 million known-malicious sites, without storing all 50 million URLs in memory. Would you reach for a hash table, a Bloom filter, or HyperLogLog? Justify your choice and explain what you'd lose compared to the alternatives.

6. Your chapter 9 Dijkstra's algorithm implementation currently does a linear scan to find the unvisited node with the smallest known distance at each step. Explain exactly which data structure from this chapter would speed that up, and what the new per-step time complexity would be.
