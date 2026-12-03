---
title: "Chapter 12 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 12 - First-Principles Assignments - Answers

Model answers for [[Chapter 12 - First-Principles Assignments]].

## Assignment 1: Restate the claim
Most of what a specific fine-tuning task needs to change in a pretrained model is a small, low-complexity adjustment layered on top of knowledge the model already has, so representing and training only that small adjustment, instead of the entire model, captures most of the benefit at a small fraction of the cost.

## Assignment 2: Challenge an assumption
One assumption: the update a task needs is genuinely low-rank, meaning it can be captured by a small number of underlying patterns. If a task instead needs the model to absorb something broad and not well-represented by a handful of patterns, for example an entirely unfamiliar language or writing system, a low-rank update has too little representational room to capture that change well, and LoRA's accuracy gap with full fine-tuning likely grows on that kind of task.

## Assignment 3: Name the ground truths
First, a pretrained model already encodes a large amount of general, reusable structure, so most downstream tasks need only a comparatively small, targeted adjustment on top of that structure, not an entirely new model. Second, a small adjustment can be represented with far fewer numbers than the full model, as long as that adjustment has low genuine complexity, a property of the adjustment itself, not of the fine-tuning method. Third, storing values with less numeric precision only loses meaningful information once the precision drops below what the value's actual, useful variation needs, so a precision reduction matched carefully to a weight's real distribution loses far less than a naive, uniform reduction.

## Assignment 4: Rebuild the argument
Imagine judging a cooking contest. One approach: train an entirely separate, dedicated judge from scratch, purely to score each dish, and have that judge coach the contestant toward higher scores. A second approach: keep a copy of the contestant exactly as they cooked before any coaching, and compare today's dish against that earlier version directly, nudging the contestant to make today's dish more like the dishes that got picked as better. The second approach never needs to train a separate judge at all. It just needs one earlier, unchanged copy to compare against.

## Assignment 5: Find the boundary
Parameter-efficient methods like LoRA most likely stop closing the gap with full fine-tuning when a task needs the model to absorb a large volume of genuinely new information, not just a stylistic or behavioral shift. Learning an entirely new domain's vocabulary at scale, or a new writing system, needs many new, largely independent patterns rather than one small, low-rank adjustment on existing structure. Past a certain point, that kind of change resists compression into a small set of low-rank matrices, so a low-rank approximation starts to leave real, needed capability on the table that full fine-tuning captures instead.
