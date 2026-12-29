---
title: "5.5 - First-Principles Assignments"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, data-compression, practice, first-principles]
---

# Chapter 5.5 First-Principles Assignments

1. **Restate the claim**: "Huffman's greedy merge-the-two-smallest strategy produces a globally optimal prefix-free code." State this in your own words, and explain in one sentence why this is *not* obviously true of greedy algorithms in general.
2. **Name the hidden assumption**: The claim "no algorithm can compress every bitstream" (Proposition S) assumes compression means an injective (one-to-one) mapping from longer to strictly-shorter streams. Why must a genuinely lossless compressor be injective, and how does that assumption drive the counting-argument proof?
3. **Ground truth**: What specific mathematical fact (not an algorithmic trick) makes "minimize weighted external path length" and "minimize encoded bit length" the literal same problem? Point to the specific proposition.
4. **Rebuild from the ground up**: Without looking at the source's description, derive why LZW's decoder never needs the dictionary transmitted to it. Start from "the decoder has already decoded everything the encoder has already encoded, at every point in the stream" and work out what that guarantees.
5. **Find the boundary**: Identify the specific structural assumption each of the four methods in this section relies on (small alphabet / long runs / skewed frequency / repeated substrings). Construct one example input where ALL FOUR methods would do poorly, and explain concretely why.
6. **Apply it elsewhere**: The undecidability of "optimal compression" (finding the shortest program producing a string) is closely related to Kolmogorov complexity. Describe one other area of computer science or mathematics (outside this book) where the same "a quantity we care about can be proven impossible to compute in general" phenomenon shows up, and compare the two situations explicitly.

[[Chapter 5.5 - First-Principles Assignments - Answers|See Answers]]
