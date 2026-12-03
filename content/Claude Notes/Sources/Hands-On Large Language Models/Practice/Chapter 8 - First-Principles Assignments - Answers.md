---
title: "Chapter 8 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 8 - First-Principles Assignments - Answers

Model answers for [[Chapter 8 - First-Principles Assignments]].

## Assignment 1: Restate the claim
Handing a model the exact text it needs, right inside the question, makes it far more likely to answer correctly than asking the model to recall the same fact purely from what it absorbed during training.

## Assignment 2: Challenge an assumption
One assumption: the retrieved documents actually contain the correct answer. If the archive has no relevant information for a question, grounded generation has nothing correct to ground on. The model can still generate a confident, wrong answer, now wearing the appearance of being grounded, which can be worse than a plain ungrounded guess, since a user can trust it more.

## Assignment 3: Name the ground truths
Three ground truths. First, a model's parameters store a compressed, lossy summary of its training data, not an exact copy. Rare or outdated facts are more likely to get reconstructed incorrectly from that compression. Second, information placed directly in a model's input context faces no such compression loss, since the model reads it fresh at generation time rather than recalling it from training. Third, a model generally tends to prefer text that appears explicitly in its immediate context over conflicting information it only learned during training, when the two disagree.

## Assignment 4: Rebuild the argument
A person who memorized a textbook months ago, and is now asked a detail question, can misremember a fact that blurred together with similar facts over time. The same person, handed the exact relevant page from that textbook right before answering, reads the fact directly instead of relying on a fading memory, and answers correctly far more often.

## Assignment 5: Find the boundary
The benefit breaks down when the retrieval step itself fails, for example when the archive has no document that answers the question, or when the search step returns documents on a related but wrong topic. In this situation, the model stands in the same position as if it had no retrieved context, except it may now blend the wrong document's content in with its own prior training, producing an answer that looks grounded but is not.
