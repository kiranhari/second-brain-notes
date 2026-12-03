---
title: "Chapter 10 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 10 - First-Principles Assignments - Answers

Model answers for [[Chapter 10 - First-Principles Assignments]].

## Assignment 1: Restate the claim
A model only improves where its current answer is wrong or uncertain, so training examples that are already easy to get right teach the model almost nothing, while examples near the model's current boundary of confusion teach it the most.

## Assignment 2: Challenge an assumption
One assumption: a harder negative is always a correctly labeled negative. If the process used to generate hard negatives sometimes mislabels a true positive as a hard negative, for example a sentence that is actually a valid match but gets treated as the wrong answer, then training on it pushes the model to separate two things that must stay close together. This degrades the embedding instead of sharpening it. Label quality limits how much a harder task can help.

## Assignment 3: Name the ground truths
First, a model's parameters update in the direction that reduces loss on the examples it sees, so an example the model already handles correctly contributes close to zero gradient. Second, information content in a training example scales with how much it challenges the model's current state, not with how many examples you have. Third, a model only generalizes correctly if its training labels are themselves correct, so harder examples only help as long as their labels stay accurate.

## Assignment 4: Rebuild the argument
Imagine two games. In the first, you pick which of two cards matches a target card, and only one of the two choices looks remotely similar to begin with. In the second, you pick the one matching card out of ten, where several of the ten look plausible at first glance. The second game forces you to notice small, precise differences between cards that the first game never required you to notice. Playing the second game repeatedly builds a much sharper sense of what actually makes cards alike or different, compared to playing only the first game.

## Assignment 5: Find the boundary
Harder negatives stop helping, and can actively hurt, once the process generating them starts producing mislabeled examples, items marked as a mismatch that a human actually calls a match. Beyond some difficulty level, the line between "hard negative" and "mistaken label" gets genuinely blurry, especially when hard negatives come from an automated process like cosine similarity reranking rather than careful human review. Past that point, more difficulty adds more label noise rather than more useful signal. The embedding model's quality degrades instead of improving.
