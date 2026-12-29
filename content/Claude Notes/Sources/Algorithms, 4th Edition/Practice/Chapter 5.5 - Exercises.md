---
title: "5.5 - Exercises"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, data-compression, practice]
---

# Chapter 5.5 Exercises

1. What does it mean for a code to be "prefix-free," and why does that property make delimiter-free decoding possible?
2. Give an example of a uniquely decodable code that is not prefix-free.
3. What is the compression ratio, and how is it defined in terms of |B| and |C(B)|?
4. State Proposition S in your own words, and summarize the counting-argument proof.
5. Why is Huffman compression necessarily a two-pass algorithm?
6. How many bits are needed to Huffman-encode N copies of the same single character a, as a function of N (ignoring trie/count overhead)?
7. What is the "weighted external path length" of a trie, and what does Proposition T say about it?
8. Explain the "tricky situation" in LZW coding (the cScSc pattern) and how the implementation detects and fixes it.
9. Why does LZW not need to transmit its dictionary, unlike Huffman, which must transmit its trie?
10. In LZW compression, what is the "lookahead character," and why is it needed?
11. Suppose all symbol frequencies in a Huffman coding problem are equal. What does the resulting code look like?
12. Why might run-length encoding produce an *expanded* (larger) output on ordinary English text?
13. Explain why Huffman's algorithm uses a priority queue (min-heap) rather than, say, a sorted array, for its construction.
14. What happens to run-length encoding's compression ratio when you double the resolution of a bitmap being encoded, and why?
15. Why is "writing the trie" necessary for Huffman decompression, and what traversal order is used to encode/decode it?

[[Chapter 5.5 - Exercises - Answers|See Answers]]
