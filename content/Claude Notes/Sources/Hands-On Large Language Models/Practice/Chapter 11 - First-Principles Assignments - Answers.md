---
title: "Chapter 11 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 11 - First-Principles Assignments - Answers

Model answers for [[Chapter 11 - First-Principles Assignments]].

## Assignment 1: Restate the claim
A frozen model can only express new, task-specific behavior through a small classification head, while unfreezing the model's own parameters gives training far more capacity to reshape the model's internal representations directly toward the target task.

## Assignment 2: Challenge an assumption
One assumption: more trainable parameters always point toward a better solution, never a worse one. If the labeled dataset is very small, unfreezing more parameters gives the model more ways to fit noise in that small dataset instead of the true underlying pattern, a problem called overfitting. In that case, unfreezing more layers can lower accuracy on new, unseen data, even though it lowers error on the training data itself.

## Assignment 3: Name the ground truths
First, only parameters that update during training can shift the model's behavior, so a frozen parameter contributes nothing new regardless of how good or bad its starting value is. Second, a Transformer's layers build on each other in sequence, so later layers combine and refine what earlier layers already produced, which tends to make later layers more specific to the exact task at hand. Third, more trainable parameters raise the model's capacity to fit the training data, which helps accuracy up to the point where the available labeled data can still constrain that capacity usefully.

## Assignment 4: Rebuild the argument
Picture a long relay team passing a baton down the line. The earliest runners mostly just get the baton moving in the right general direction, a skill useful in nearly every race. The last couple of runners make the final, race-specific adjustments that actually determine whether this particular race gets won. Retraining only the last couple of runners for this specific race captures most of what matters for winning it. Keeping every single runner exactly as they were before, with nobody retrained at all, leaves the team with no race-specific adjustment whatsoever, which costs the team the most.

## Assignment 5: Find the boundary
Unfreezing more layers stops helping, and can start hurting, once the labeled dataset is too small to safely support that many trainable parameters. With too few examples, a model with too much unfrozen capacity starts to memorize quirks of the specific training examples rather than learning the general pattern behind them, which shows up as strong training accuracy but weak accuracy on new data. This is the overfitting risk the chapter's own freezing experiments do not directly test, since the Rotten Tomatoes dataset used there is large enough to avoid this failure mode.
