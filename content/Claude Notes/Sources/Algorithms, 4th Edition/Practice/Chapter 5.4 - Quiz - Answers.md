---
title: "5.4 - Quiz - Answers"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, regular-expressions, practice, quiz, answers]
---

# Chapter 5.4 Quiz — Answers

## Medium

1. Concatenation, or (`|`), and closure (`*`).
2. False — in this section's NFA diagrams, characters appear in the states; edges are unlabeled match/ε-transitions.
3. Nothing — an ε-transition changes state without consuming (scanning past) any character of the input text.
4. The virtual state numbered M (one past the last RE character index, 0 through M-1), reached only via a transition from the state corresponding to the RE's closing parenthesis.

## Hard

5. Tracking a set turns "which of exponentially many paths succeeds?" into "which nodes are reachable from this set?" — a question graph reachability (DFS/BFS) answers in time linear in the graph size, regardless of how many distinct paths exist between nodes. The set never grows beyond M distinct states (one per RE position), so there's no combinatorial explosion — you're not storing paths, you're storing "currently possible positions," which is bounded.
6. The stack tracks indices of left parentheses `(` and or-operators `|`, so that when the matching right parenthesis `)` is reached, the algorithm has immediate access to the position(s) needed to wire the correct ε-transitions for or and closure, including correctly handling nested parentheses (last-in-first-out matches nesting).
7. Proposition Q's running time per text character is dominated by a DFS over the ε-digraph, whose cost is proportional to the number of edges in that digraph; Proposition R bounds that edge count at O(M), which is what lets each per-character DFS cost O(M) rather than something unbounded, giving the overall O(NM) bound.

## Very Hard

8. Each of the M characters in the RE contributes ε-transitions from at most three rules: (a) the "default fall-through" rule adds 1 edge for every `(`, `*`, or `)` state; (b) the closure lookahead rule adds exactly 2 edges when a `*` follows a character or `)`; (c) the or-expression rule adds exactly 2 edges when a `)` closes an or-expression. Each individual character index can trigger at most one of (a)+(b) combined being counted toward it structurally, but since (a), (b), and (c) are each bounded by a small constant per RE position and there are M positions, the total is bounded by a constant times M; the book states this bound as "no more than 2M" by careful accounting of exactly which rule fires at which position (each position contributes at most 2 edges when the accounting is done per-position rather than per-rule).
9. A regular language (one describable by a finite automaton/RE) can only "remember" a bounded amount of information via its finite state set — it cannot count arbitrarily. Determining whether a string is a "legal RE" requires checking balanced parentheses (unbounded nesting depth), which requires unbounded memory (a stack), which exceeds what any finite automaton (hence any RE) can do. Since "legal REs" requires strictly more power than regular languages provide, no RE can describe that set — consistent with REs being exactly as powerful as regular languages, no more.
10. Without the `.*` wrapping, the NFA for pattern `pat` only reaches its accept state if the *entire* text string, read start to end, exactly matches `pat` (full-string match) — any extra characters before or after would leave the machine unable to make a match transition and it would stall. With `.*` wrapping (`.*pat.*`), the leading `.*` can consume (match) any number of characters before the "real" substring, and the trailing `.*` can consume anything after — so the NFA recognizes the text whenever `pat` occurs anywhere within it, giving substring-match semantics instead of full-string-match semantics. This is exactly the generalization the chapter calls out: "to search for a substring pat in text txt is to check whether txt is in the language described by .*pat.*."
