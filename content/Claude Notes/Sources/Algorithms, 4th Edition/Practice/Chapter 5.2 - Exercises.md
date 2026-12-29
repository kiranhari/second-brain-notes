---
title: "Chapter 5.2 — Exercises"
tags: [book-notes, algorithms, exercises]
---

# Chapter 5.2 — Exercises
Unit note: [[Chapter 5.2 - Tries]]

1. **Draw a trie.** Describe (in words, node by node) the R-way trie built by inserting `no is th ti fo al go pe to co to th ai of th pa` in order into an empty trie.
2. **Draw a TST.** Describe the TST built from the same keys as Q1, noting at least one place where a node's left/right/mid structure differs from the trie's flat array.
3. **Null value vs. null link.** Explain the difference between a node with a null value and a null link, and why confusing the two would break `get()`.
4. **Space estimate.** Estimate (using Proposition I) the number of links needed for a trie over 500,000 twelve-character product SKUs using a 36-character alphanumeric alphabet (R=36), assuming no shared prefixes.
5. **TST vs. trie tradeoff.** A teammate wants to build an autocomplete feature over 2 million Unicode product names. Would you recommend an R-way trie or a TST, and why?
6. **Longest prefix trace.** Using the trie built from `she sells sea shells by the sea shore`, trace `longestPrefixOf("shelters")` step by step and state the result.
