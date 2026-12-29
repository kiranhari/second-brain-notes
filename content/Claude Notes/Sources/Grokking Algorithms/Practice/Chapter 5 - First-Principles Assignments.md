---
title: "Chapter 5 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 5 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 5 - First-Principles Assignments - Answers]].

### Assignment 1 — Collisions are mathematically unavoidable
1. Restate, in one jargon-free sentence, the claim "no hash function can completely eliminate collisions once the key space is large enough."
2. Name the mathematical principle this claim is a direct instance of.
3. Argue what would have to be true about the key space or the array for a hash function to achieve zero collisions, and explain why that's unrealistic for a general-purpose hash table (e.g., one that must accept arbitrary strings).
4. Identify the ground truths (more basic facts about counting or functions) that must hold for this claim to be true at all.
5. Find one realistic situation where a hash table genuinely *can* achieve zero collisions in practice (a "perfect hash function"), and explain what special condition makes it possible there but not in general.

### Assignment 2 — Why load factor alone doesn't determine performance
1. Restate the claim "a low load factor doesn't guarantee fast lookups" in one plain sentence, using the chapter's own all-"A" produce-store example.
2. Name the assumption implicit in treating load factor as the single number that predicts hash table performance.
3. What ground truth about how collision chains form explains why a table can have a low *average* load factor but still have one badly overloaded slot?
4. Rebuild the argument for why "good hash function" and "low load factor" are two independent levers, not one combined lever — i.e., why fixing one doesn't automatically fix the other.
5. Find the boundary: describe a hypothetical hash table design where load factor is kept extremely low (say, always resized to stay under 0.1) but performance is still bad — what would have to be true about its hash function for this to happen?

### Assignment 3 — Average case vs. worst case, and why the gap matters
1. Restate the claim "a hash table's O(1) average case and O(n) worst case are not just two numbers — they describe genuinely different circumstances" in one plain sentence.
2. Name the condition that must hold for a hash table to actually realize its O(1) average case in practice, rather than silently sliding toward its O(n) worst case.
3. What ground truth about collision-chain length explains why the average case and worst case can differ so dramatically (O(1) vs. O(n)), unlike, say, array access, where average and worst case are the same?
4. Rebuild, from first principles, why "hash tables are O(1)" is a claim that's true on average but is not a blanket guarantee — identify precisely what has to go wrong for a real system to actually experience the O(n) worst case.
5. Find a realistic engineering scenario (not the book's own all-"A" example) where the average-case assumption would quietly fail, and explain why.

### Assignment 4 — Resizing and amortized cost
1. Restate the claim "resizing is expensive, but hash tables still average O(1) per operation" in one plain sentence.
2. Name the assumption about *how often* resizing happens that makes this averaging work.
3. What ground truth about doubling (rather than, say, adding a fixed number of slots each time) explains why resizes become proportionally rarer as a hash table grows, keeping the amortized cost low?
4. Rebuild, from first principles, what would happen to the amortized cost if a hash table resized by adding a small fixed number of slots (e.g., +8) every time it crossed the load-factor threshold, instead of doubling — would the O(1) amortized average case still hold? Justify your answer.
5. Find the boundary: under what real-world usage pattern (how items are inserted and removed over time) would even a doubling-based resize strategy still fail to deliver good average-case performance?
