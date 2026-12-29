---
title: "5.4 - First-Principles Assignments - Answers"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, regular-expressions, practice, first-principles, answers]
---

# Chapter 5.4 First-Principles Assignments — Answers

1. Even though an RE can describe infinitely many strings using "or" and "repeat forever" operators, checking whether one specific text matches costs no more (asymptotically) than checking whether one specific fixed substring appears — both are proportional to (text length) × (pattern length).

2. Naively, you'd try each choice point (every `|` and every decision of "repeat again or stop" at a `*`) as a branch in a decision tree, and recursively try all combinations until one path either succeeds or every path fails. The number of such paths can grow exponentially with the number of choice points in the RE, so backtracking over all of them in the worst case costs time exponential in M.

3. The multiple-source reachability computation from Algorithm 4.4 (`DirectedDFS` with a set of source vertices) — this is literally reused unchanged: the NFA's ε-transition digraph plays the role of the digraph, and the "current possible state set" plays the role of the source-vertex set.

4. Derivation: (a) you need to know, among the states you could currently be in, which ones have a character that matches the next text character — a single filtering pass, O(size of current set); (b) having identified the new candidate states (post-match), you need to expand that set to include everything reachable from it via "free" moves (ε-transitions), which is exactly a DFS from a multi-vertex source set over the ε-digraph. Repeat (a) then (b) once per text character. This matches `recognizes()` precisely: the `match` bag is step (a), and the `new DirectedDFS(G, match)` call is step (b).

5. The property is: an NFA state corresponds 1:1 to a *position within the fixed-length RE string* (an integer in `[0, M]`), never to anything about the specific substring of input matched so far. Because the RE has fixed length M, there are only M+1 possible positions, hence at most M+1 possible states, no matter how the text looks. Backreferences break this because they require the state to remember *which actual characters* an earlier group captured (e.g., "whatever matched `(.+)` the first time, in full, to compare against later") — that information has unbounded variety (any substring of any length), so it cannot be encoded into a bounded set of integer positions; the "state" would need to range over all possible captured substrings, which is unbounded, destroying the finite-state guarantee and the polynomial-time bound.

6. Example: solving a word-search or maze puzzle where you don't know your exact position due to sensor noise ("I'm at one of these 5 possible cells") — rather than guessing one cell and backtracking on failure, you track the whole belief-set of possible current cells and update it as you take each step/sensor reading, exactly as BFS/DFS over a transition graph. This is the same idea used in "powerset construction" (NFA-to-DFS determinization) and in belief-state tracking for partially observable search problems — in both cases, the state we track is "the set of all states consistent with observations so far," not a single guessed state.
