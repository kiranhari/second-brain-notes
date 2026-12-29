---
title: "Lecture 2 - First-Principles Assignments"
tags: [practice, first-principles, cs329z, lecture2]
---

# Lecture 2 — First-Principles Assignments

No answers here — see [[Lecture 2 - First-Principles Assignments - Answers]].

These assignments ask you to do the same derivation Claude's own first-principles breakdown (in the main note) did — but now it's your turn, on a claim the note didn't already fully work through.

## Assignment 1 — "A bigger context window is always at least as good as a smaller one"
1. **Restate the claim** in one jargon-free sentence.
2. **Name one assumption** the claim depends on, and argue what would happen if that assumption were false.
3. **Identify the ground truths** — the more basic facts about attention, memory, or data that would have to hold for the claim to be true.
4. **Rebuild the argument** from those ground truths in your own words, without using the term "context rot" itself.
5. **Find the boundary** — one realistic agent-building situation where a bigger window would genuinely help, despite the general pattern.

## Assignment 2 — "Linear attention is strictly worse than full attention"
1. Restate the claim plainly.
2. Name one assumption this claim depends on.
3. Identify the ground truths about compute cost, memory, and recall that bear on whether this claim holds.
4. Rebuild the argument (or rebuild a counter-argument, if you conclude the claim is false) from those ground truths.
5. Find the boundary — a realistic deployment scenario where choosing a linear-attention (or hybrid) model would be the *better* engineering choice despite its long-context weaknesses.

## Assignment 3 — "RLVR is a strictly better post-training technique than RLHF"
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truths about what RLVR actually requires (and what RLHF provides that RLVR structurally cannot) that bear on whether the claim holds.
4. Rebuild the argument from those ground truths.
5. Find the boundary — a realistic task domain where RLVR's verifiability requirement simply cannot be met, forcing a return to RLHF (or SFT) despite RLHF's documented problems.

## Assignment 4 — "Appending content to the end of a conversation is always 'free' (no extra cost) compared to the content already there"
1. Restate the claim plainly.
2. Name one assumption it depends on.
3. Identify the ground truths about the KV cache, attention cost, and context rot that bear on this claim.
4. Rebuild the argument (or the correction to it) from those ground truths.
5. Find the boundary — explain precisely what "free" does and doesn't mean here, distinguishing between the specific cost that appending avoids (cache invalidation) and the specific cost it does not avoid (growing total context length).
