---
title: "Chapter 1 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles, trial-unit]
---

# Chapter 1 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 1 - First-Principles Assignments - Answers]].

### Assignment 1 — Binary search's speed advantage
1. Restate, in one jargon-free sentence, the claim that "binary search beats simple search."
2. Name one assumption this claim depends on.
3. Argue what would happen to binary search's advantage if that assumption were false.
4. Identify the ground truths (more basic facts about data, memory, or comparison) that must hold for the claim to be true at all.
5. Find one realistic situation where binary search's advantage would shrink to nothing or reverse.

### Assignment 2 — "Big O measures growth, not seconds"
1. Restate this claim plainly, without using the words "operations" or "notation."
2. Name an assumption implicit in treating "number of operations" as a stand-in for "speed."
3. What ground truth about computers (or about comparing algorithms across different hardware) makes "operations" a more useful unit than "seconds"?
4. Rebuild the argument for why Big O ignores constant factors, from those ground truths.
5. Find the boundary: describe a realistic situation where ignoring constant factors would lead you to the wrong practical decision, even though the Big O classification is technically correct.

### Assignment 3 — Big O as worst-case
1. Restate the claim "Big O describes worst-case behavior" in one sentence.
2. Name the assumption that makes "worst case" a *useful* thing to plan around (rather than, say, average case).
3. What ground truths about reliability/safety-critical software explain why worst-case guarantees matter more in some contexts than others?
4. Rebuild, from those ground truths, an argument for *when* average-case analysis would actually be the more appropriate thing to optimize for instead.
5. Find a boundary case: a real scenario where relying only on worst-case Big O would mislead you about an algorithm's practical performance.

### Assignment 4 — The traveling salesperson problem as "genuinely hard"
1. Restate the claim that the traveling salesperson problem (TSP) brute-force approach is O(n!) in one plain sentence.
2. Name the assumption behind "there's no known fast exact algorithm" (as opposed to "no fast exact algorithm could possibly exist").
3. What ground truth about counting (permutations) explains why the brute-force approach specifically lands on n!, rather than, say, n² or 2ⁿ?
4. Rebuild, from first principles, why doubling the number of cities from n to 2n makes the brute-force problem dramatically harder than doubling the input to an O(n) or O(n²) algorithm would.
5. Find the boundary: under what circumstances would exact brute-force TSP actually be a perfectly reasonable choice despite its O(n!) classification?
