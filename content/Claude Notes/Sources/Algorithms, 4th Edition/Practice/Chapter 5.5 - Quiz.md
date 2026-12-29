---
title: "5.5 - Quiz"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, data-compression, practice, quiz]
---

# Chapter 5.5 Quiz

## Medium

1. What four types of structural redundancy do the four methods in this section each exploit?
2. Why is `close()` essential (not merely polite) when writing with `BinaryStdOut`?
3. What makes a compression method "lossless" as opposed to "lossy"?
4. What is the role of the priority queue in Huffman's `buildTrie()`?

## Hard

5. Explain, with reference to Proposition T, why Huffman's algorithm is equivalent to minimizing a tree's weighted external path length.
6. Why does LZW use a TST specifically (rather than, say, a hash table) for its compression-time dictionary?
7. Walk through why the Huffman code for `ABRACADABRA!` actually expands the data (120 bits vs 96 bits ASCII) despite being "optimal."

## Very Hard

8. Prove, using the exchange argument sketched in Proposition U's proof, why it is always safe to assume the two lowest-frequency symbols end up as siblings at maximum depth in some optimal Huffman trie.
9. The source states that optimal data compression (finding the shortest program producing a given string) is undecidable. Explain the connection between this fact and Proposition S (no algorithm compresses every bitstream) — are they the same claim, or different claims that reinforce each other?
10. Explain precisely why LZW's compression ratio on a genomic virus sequence (random-looking 4-letter data) is *worse* than simple 2-bit fixed-width coding, even though LZW is described as generally very effective.

[[Chapter 5.5 - Quiz - Answers|See Answers]]
