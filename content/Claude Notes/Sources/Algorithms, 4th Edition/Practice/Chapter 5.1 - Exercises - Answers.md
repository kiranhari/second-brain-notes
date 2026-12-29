---
title: "Chapter 5.1 — Exercises — Answers"
tags: [book-notes, algorithms, exercises, answers]
---

# Chapter 5.1 — Exercises — Answers
Questions: [[Chapter 5.1 - Exercises]]

1. **Trace LSD.** Pass 1 (sort on character index 1, the 2nd/last char) groups by last letter; pass 2 (index 0, first char) then stably sorts the pass-1 result by first letter, yielding the final order (fully worked traces of this exact kind appear on p.707 of the book for the California-plate example — the mechanism is identical: each pass is a full stable key-indexed-count pass over the whole array, right to left).

2. **Trace MSD.** The first call key-indexed-counts on character 0, splitting into buckets by first letter (`a`, `c`, `f`, `g`, `i`, `p`, `t`); each resulting subarray with more than one entry recurses to sort on character 1. Subarrays of size 1 (e.g. any key whose first letter is unique) require no further recursion.

3. **Why stability matters for LSD.** The whole correctness proof (Proposition B) depends on each pass preserving the relative order established by previous (less significant) passes among keys that tie on the current character. If key-indexed counting weren't stable, a later (more significant) pass could scramble the order two keys were correctly placed in by an earlier pass, even though neither key's current character differs — breaking the inductive argument that "ties here just preserve what prior passes already got right."

4. **MSD worst case.** With N identical strings, every level of recursion examines every character of every string (since the key-indexed-counting step still has to look at the character, even though it's identical for all N strings) and finds a single subarray of size N again — so recursion depth equals the string length, examining `N` characters at each of `W` levels: `O(NW)` time, matching the LSD bound (confirming the book's "worst case: behaves like LSD" claim). Extra space-wise, worst case needs one `count[]` array of size `R+2` allocated at every one of the `W` recursion levels — proportional to `R` times the string length, exactly as Proposition D (continued) states.

5. **Design check.** LSD, because IP addresses stored as 4 fixed-width byte fields are exactly the "fixed-length keys" use case LSD is built for — simple, linear time, no recursion overhead, no risk of MSD's small-subarray or extra-space pitfalls. 3-way string quicksort is the more general tool for variable-length keys; it would work here too but adds unnecessary complexity for a problem LSD solves more directly.

6. **3-way string quicksort trace.** Picking the first key `she` as pivot on character 0 (`'s'`): keys starting with a letter before `'s'` (`by`? no — `by` starts with `'b'`< `'s'`; actually walking the list `she sells seashells by the sea shore`) partition into `< s` (`by`), `== s` (`she`, `sells`, `seashells`, `sea`, `shore`), `> s` (`the`) on character 0. The `== s` group then recurses on character 1 (`h` vs `e` vs `e` vs `e` vs `h`), splitting further into `e...` (`sells`, `seashells`, `sea`) and `h...` (`she`, `shore`) groups, and so on recursively — exactly mirroring the book's own worked `she/sells/seashells/by/the/sea/shore` example trace on p.721.
