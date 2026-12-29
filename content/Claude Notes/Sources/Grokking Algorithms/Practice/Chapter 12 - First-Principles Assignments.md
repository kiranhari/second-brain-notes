---
title: "Chapter 12 - First-Principles Assignments"
tags: [book-notes, algorithms, practice, first-principles]
---

# Chapter 12 — First-Principles Assignments

Derive and defend the chapter's core claims yourself, mirroring the note's own first-principles breakdown. No answers here — see [[Chapter 12 - First-Principles Assignments - Answers]].

### Assignment 1 — "KNN's accuracy depends on feature quality, not on the algorithm"
1. Restate, in one jargon-free sentence, the claim that KNN's logic (vote/average among nearest neighbors) can never itself be "wrong" in isolation.
2. Name one assumption this claim depends on, regarding what the chosen features must capture.
3. Argue what happens to KNN's output if that assumption is false (use the book's own cat-picture-ratings example as a concrete anchor).
4. Identify the ground truths (more basic facts about measurement, correlation, and information content) that must hold for "nearest in feature space" to mean "actually similar."
5. Find one realistic situation, outside the book's own examples, where two items could be numerically close in feature space yet not meaningfully similar in the real sense you care about.

### Assignment 2 — "The distance formula generalizes to any number of features"
1. Restate this claim plainly, without using the words "vector" or "dimension."
2. Name an assumption implicit in treating "a million numbers, same formula" as unqualified good news.
3. What ground truth about geometry/statistics (hint: how pairwise distances behave as you add more independent random features) complicates this claim once the number of features gets large?
4. Rebuild the argument for why this matters practically: what would you actually observe in a KNN system's predictions if this ground truth were ignored?
5. Find the boundary: describe a realistic feature-count threshold or warning sign that should make you suspect "nearest neighbor" is no longer a meaningful comparison in your own data.

### Assignment 3 — "k controls a tradeoff between noise-sensitivity and losing local structure"
1. Restate the claim "small k is noisy, large k oversmooths" in one sentence, without using the words "variance" or "bias."
2. Name the assumption that makes "noisy" a bad thing to begin with (i.e., what are you implicitly assuming about your training data's reliability?).
3. What ground truth about averaging/voting over small vs. large samples explains mechanically why small k amplifies the influence of any single neighbor, and large k dilutes it?
4. Rebuild, from those ground truths, an argument for why there is no single "correct" k that works for every dataset — it must depend on something about the specific data.
5. Find a boundary case: a realistic scenario where k=1 would actually be the right choice despite its noise-sensitivity, and one where a very large k would actually be the right choice despite its oversmoothing.

### Assignment 4 — "Picking good features means correlation with the target and absence of bias"
1. Restate the claim that the traveling-salesperson-style brute-force algorithms are mechanically correct but features can still make KNN produce bad results, focusing specifically on the "no bias" half of the book's two criteria.
2. Name the assumption behind "features that don't have a bias" — what does "bias" mean here, concretely, in terms of what information the feature set does and doesn't capture?
3. What ground truth about how training data gets collected (hint: think about the book's "only asking users to rate comedy movies" example) explains why bias in features is easy to introduce accidentally, without anyone intending it?
4. Rebuild, from first principles, why a feature set can be internally consistent and numerically well-behaved and still produce systematically wrong recommendations/predictions for an entire subgroup of users or items.
5. Find the boundary: under what circumstances would deliberately restricting your features (accepting some bias) actually be the right tradeoff, rather than a mistake to fix?
