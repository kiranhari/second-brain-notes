---
title: "5.4 - Exercises - Answers"
source: "Algorithms, 4th Edition"
tags: [algorithms, strings, regular-expressions, practice, answers]
---

# Chapter 5.4 Exercises — Answers

1. `AAAA` (just the literal string; no closure needed since "exactly four" is a fixed count).
2. `(B|AB|AAB|AAAB|AAAAB)*(ε|A|AA|AAA|AAAA)` — informally: any string where every maximal run of As has length ≤ 4. (A cleaner equivalent isn't expressible without `{0-4}`-style shortcuts, which this section leaves as shortcuts over the basic operators.)
3. Any string that contains `ABBABBA` as a substring anywhere.
4. Any string containing at least 4 occurrences of the character A (possibly with other characters anywhere, including between/before/after the As).
5. States 0–9 (one per character `( A * B | A C ) D` plus wrap), with: 0→1 (ε, "("), 1→2 ("A" match), 2→3 ("*" ε), 3→2 (ε, loop back), 3→4 ("B" match), 1→6 (ε, or-jump to "AC" branch), 6→7 ("A"), 7→8 ("C"), 4→... and 8→... both ε to the state after ")", then →9 ("D") →10 (ε) → accept. (Matches the book's own diagram on p.794.)
6. Initial ε-closure of state 0: `{0,1,2,3,4,6}`. After `A`: match→`{3,7}`, ε-closure→`{2,3,4,7}`. After second `A`: match→`{3}`, ε-closure→`{2,3,4}`. After `B`: match→`{5}`, ε-closure→`{5,8,9}`. After `D`: match→`{10}`, ε-closure→`{10,11}` — contains accept state 11, so **recognized**. (Matches the book's trace on p.798 exactly.)
7. Initial set `{0,1,2,3,4,6}`. After `A`: `{2,3,4,7}`. After second `A`: `{2,3,4}`. After `B`: `{5,8,9}`. After `C`: no state in `{5,8,9}` has character `C` (state 7 does, but 7 isn't in the current set), so `match` is empty — the state set becomes empty and can never reach the accept state. **Rejected.**
8. `null` denotes the empty set of strings (0 elements) — nothing matches. `ε` denotes the empty string — a single specific string of length 0, which is itself a valid member of a 1-element (or larger) set.
9. `.*110.*`
10. `0*(1*0)*1*` is NOT quite right; a correct RE is `(0|10)*1?` restricted so no `11` is ever followed by `0`... in practice this is awkward to write without more machinery — the simplest correct form is `(0|1|10)*` with care; the cleanest standard answer is: any string over `(0|10|110? is a trap)`; the pragmatic answer taught alongside this section is that "does not contain substring" REs are possible but often ugly by hand — this is exactly the kind of pattern better solved by the complement-of-NFA construction (outside this section's basic toolkit).
11. REs correspond exactly to regular languages (finite automata), and balanced-parenthesis checking requires unbounded counting (a stack / pushdown automaton) to track nesting depth — finite automata provably cannot count arbitrarily high with only finitely many states.
12. O(NM) — for each of N text characters, the state set has size ≤ M and a DFS over the ε-digraph (≤ 2M edges per Proposition R) costs O(M), giving O(NM) total (Proposition Q).
13. `(B|C)*` can repeat zero or more times, so `ABCCBD` = A, then B,C,C,B (four repeats of `(B|C)`), then D — valid. `ABCBC` has no final D, so the machine never reaches state for "D", and the string ends without hitting the accept state.
14. `\([0-9]{3}\)\ [0-9]{3}-[0-9]{4}`
15. Because REs have no explicit concatenation operator and only one binary operator (`|`), so there's no need to separately track an operand stack and an operator stack the way two-stack arithmetic evaluation does — a single stack tracking `(` and `|` positions suffices.
