---
title: "Chapter 9 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 9 - First-Principles Assignments - Answers

Model answers for [[Chapter 9 - First-Principles Assignments]].

## Assignment 1: Restate the claim
Two already-trained experts, one that reads pictures well and one that writes well, can work together on a new joint task the moment a small, cheaply trained translator learns to pass information between them, with no need to retrain either expert.

## Assignment 2: Challenge an assumption
One assumption: the frozen vision encoder's own representations already carry enough visual structure for a lightweight connector to translate usefully. If the vision encoder's representations are poor, noisy, or missing some visual property entirely, no amount of training on the small connector can invent that missing information, since the connector only ever reshapes what the frozen encoder already produced.

## Assignment 3: Name the ground truths
Three ground truths. First, a Transformer encoder only ever processes a sequence of numerical vectors. It has no built-in way to know, or to care, what kind of data produced those vectors. Second, training cost scales roughly with how many parameters actually receive gradient updates during training, not with how many parameters exist in the whole system. Third, a frozen model's pretrained representations stay fixed throughout, so any new capability the whole system gains has to come entirely from whatever new component sits between the frozen parts.

## Assignment 4: Rebuild the argument
A system built from numbers alone cannot tell where those numbers came from, so handing it numbers from a new kind of source works exactly as well as handing it numbers from the source it already understood. Separately, retraining only a small go-between piece, instead of retraining two already-skilled, large systems from the ground up, costs far less, since only that small piece's internal settings actually need to change during training. Whatever new ability the combined system displays has to live entirely inside that one small, newly trained piece, since nothing else in the system is allowed to change.

## Assignment 5: Find the boundary
The frozen-model choice becomes a real limitation whenever the target use case needs visual understanding the frozen vision encoder's original training never covered, for example interpreting a highly stylized diagram, a handwriting sample, or an image genre the vision encoder rarely saw during its own pretraining. In these cases, the small connector has no way to supply visual understanding the frozen encoder itself never learned to represent in the first place, since the connector only translates existing representations, it does not create new ones.
