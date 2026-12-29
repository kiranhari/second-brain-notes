---
title: "5.4 - First-Principles Assignments"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, regular-expressions, practice, first-principles]
---

# Chapter 5.4 First-Principles Assignments

1. **Restate the claim**: "RE matching costs the same asymptotic time as brute-force exact substring matching, despite supporting a vastly richer pattern language." Write this claim in your own words, in one sentence.
2. **Name the hidden assumption**: What would you naively expect nondeterminism to cost, if you tried to simulate it by literally trying every possible sequence of transitions one at a time (backtracking over paths)? Why does that naive approach seem to require exponential time in the worst case?
3. **Ground truth**: What specific graph-algorithmic fact (from Chapter 4) makes "track the whole reachable set" cheap instead of exponential? Name the specific proposition/algorithm from Chapter 4 this section reuses.
4. **Rebuild from the ground up**: Starting only from "a set of states is just a Bag<Integer>, and reachability is DFS," derive (without looking at Algorithm 5.9's code) the two steps the simulation must repeat for each text character. Compare your derivation to the book's actual `recognizes()` method.
5. **Find the boundary**: Identify the single structural property of regular expressions/NFAs (as defined here) that makes "the number of possible states is bounded by M" true. Then describe one way of extending this pattern language (e.g., backreferences) that would break that property, and explain concretely why it would.
6. **Apply it elsewhere**: Describe a problem outside of string matching where "track the whole set of currently-possible configurations, rather than picking one and guessing" is also the key trick (e.g., in puzzle-solving, game-tree search, or parsing). Explain the analogy explicitly.

[[Chapter 5.4 - First-Principles Assignments - Answers|See Answers]]
