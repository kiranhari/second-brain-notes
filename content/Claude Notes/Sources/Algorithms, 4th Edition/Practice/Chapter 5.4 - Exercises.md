---
title: "5.4 - Exercises"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, regular-expressions, practice]
---

# Chapter 5.4 Exercises

1. Write a regular expression that matches exactly four consecutive As.
2. Write a regular expression that matches strings containing no more than four consecutive As.
3. Give a plain-English description of the language described by `.*ABBABBA.*`.
4. Give a plain-English description of the language described by `.*A.*A.*A.*A.*`.
5. Draw the NFA for the pattern `(A*B|AC)D`, labeling every state and every ε-transition.
6. Trace the NFA simulation (state sets after each character) for the pattern `(A*B|AC)D` on input `AABD`.
7. Trace the NFA simulation for the pattern `(A*B|AC)D` on input `AABC`, and explain why it is rejected.
8. What is the difference between `null` and `ε` (the empty string) in the context of regular-expression languages?
9. Write a regular expression for binary strings that contain the substring `110`.
10. Write a regular expression for binary strings that do NOT contain the substring `110`.
11. Explain why REs (as defined in this section) cannot check whether parentheses in a string are balanced.
12. What is the worst-case running time of `NFA.recognizes()` for an N-character text and M-character pattern, and why?
13. Explain, in your own words, why `A(B|C)*D` matches `ABCCBD` but not `ABCBC`.
14. Write a Java-style RE for a simplified phone number of the form `(609) 555-1234`.
15. Why does the book's `NFA` constructor need only one stack, unlike Dijkstra's two-stack arithmetic expression evaluator?

[[Chapter 5.4 - Exercises - Answers|See Answers]]
