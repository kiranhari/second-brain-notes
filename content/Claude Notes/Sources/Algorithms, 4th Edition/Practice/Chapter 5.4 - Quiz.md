---
title: "5.4 - Quiz"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, regular-expressions, practice, quiz]
---

# Chapter 5.4 Quiz

## Medium

1. Which three operations are the fundamental building blocks of all regular expressions?
2. True or false: in an NFA diagram as used in this section, characters appear on the edges, not the states.
3. What does an ε-transition consume from the input text?
4. What is the "accept state" of the NFA built for an M-character RE?

## Hard

5. Explain precisely why tracking a *set* of possible NFA states, rather than trying to pick the single correct one, avoids exponential blowup.
6. What is the role of the stack in Algorithm 5.9's NFA-construction, and what two kinds of RE positions get pushed onto it?
7. Why does Proposition Q's proof depend on Proposition R's bound on the number of ε-transition edges?

## Very Hard

8. Prove, using the NFA-construction rules, that an RE of length M produces an ε-transition digraph with at most 2M edges.
9. The source states that no RE can describe the set of strings that are themselves legal REs. Explain, at a high level, why this is consistent with REs corresponding exactly to regular languages (and the fact that "balanced parentheses" is not a regular language).
10. The GREP client wraps the user's pattern in `(.*pattern.*)`. Explain exactly what would change about the NFA and its accept behavior if the `.*` wrapping were removed, and why that would turn GREP into a different kind of matcher (full-line match vs. substring match).

[[Chapter 5.4 - Quiz - Answers|See Answers]]
