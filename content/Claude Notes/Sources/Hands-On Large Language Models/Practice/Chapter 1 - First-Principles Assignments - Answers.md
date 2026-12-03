---
title: "Chapter 1 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 1 - First-Principles Assignments - Answers

Model answers for [[Chapter 1 - First-Principles Assignments]].

## Assignment 1: Restate the claim
A model that can look at every part of an input at once, and weigh each part by relevance, keeps more information and trains faster than a model that must read the input one piece at a time and compress it into a single summary.

## Assignment 2: Challenge an assumption
One assumption: long sequences are the main problem worth solving. If most real tasks only involve short sequences, where a compressed summary loses little information anyway, then the advantage from looking at every position at once shrinks a great deal. A well-tuned sequential model can match a parallel model on short inputs. This matches what the chapter note's first-principles breakdown flags directly, that the chapter does not state how long a sequence must be before the parallel approach clearly wins.

## Assignment 3: Name the ground truths
Three ground truths. First, compressing a sequence into one fixed-size vector loses information, and the amount lost grows as the sequence grows. This is a limit set by information theory, not by any one architecture. Second, a calculation step that depends on the previous step's output cannot run before that previous step finishes. This blocks parallel execution, again independent of the architecture. Third, direct, weighted access to every input position carries strictly more information than one compressed summary. More information available to a decision step tends to improve decisions, all else equal.

## Assignment 4: Rebuild the argument
A system that reads a long message one piece at a time, and tries to remember the whole thing as a single short note, eventually loses details from early in the message. A system that instead keeps every piece on the table at once, and can reference any piece directly when deciding what to say next, does not lose those details. On top of this, a system where each piece can be checked at the same time as every other piece finishes its work faster than a system where each piece must wait for the one before it.

## Assignment 5: Find the boundary
The advantage reverses, or at least weakens, as sequence length grows very large. Checking every pair of positions against every other position grows with the square of the sequence length. Past a certain length, this quadratic cost becomes the bottleneck instead of the earlier, linear, one-step-at-a-time cost. This is exactly why the field later built linear-time alternatives, Mamba and RWKV, and why newer production systems lean on hybrid architectures that mix in only a minority of full-attention layers, as the chapter note's Community perspective section describes.
