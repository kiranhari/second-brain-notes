---
title: "Chapter 4 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 4 - First-Principles Assignments - Answers

Model answers for [[Chapter 4 - First-Principles Assignments]].

## Assignment 1: Restate the claim
A general-purpose, broadly trained feature extractor paired with a small, task-specific decision layer can beat a model fine-tuned for a related but different task, since the general extractor already captures useful structure the mismatched fine-tuning did not fully transfer.

## Assignment 2: Challenge an assumption
One assumption: the general-purpose embedding model's notion of similarity genuinely transfers to the target domain, movie reviews in this case. If the embedding model's training data shares little structure with movie reviews, for example if it only ever saw formal technical writing, its embeddings carry less of the signal a classifier needs, and the whole approach's advantage shrinks or disappears.

## Assignment 3: Name the ground truths
First, a classifier like logistic regression learns a small number of weights, proportional to the embedding's dimension count, not the millions of parameters a whole representation model holds. Second, training fewer weights on already-informative input data converges with far less data and far less compute than adjusting an entire network's parameters. Third, an embedding model trained broadly, across far more varied text than any single downstream task's dataset, often captures generally useful structure that transfers across many tasks, not just its original one.

## Assignment 4: Rebuild the argument
Picture one general-purpose expert who has read an enormous, varied pile of text and distilled each piece of text into a dense, reusable summary. Picture a second, much simpler helper who only needs to look at these summaries and sort them into two piles. The simple helper needs far less training, since it works on already-distilled, information-rich input, rather than starting from raw text. Meanwhile, a model built and trained entirely for one narrow original purpose, for example reading short, informal social-media posts, carries habits that do not transfer perfectly when you point it at a different kind of writing, like movie reviews.

## Assignment 5: Find the boundary
The frozen-embedding-plus-classifier approach performs worse when enough labeled, in-domain data exists to properly fine-tune a dedicated model, and the task has quirks a general-purpose embedding does not capture well, for example highly specialized jargon or structure. In that situation, full fine-tuning lets every one of the model's parameters adapt directly to the target domain's real patterns, which a frozen, general-purpose embedding plus a small classifier cannot match, since the frozen embedding never adapts to the new domain at all.
