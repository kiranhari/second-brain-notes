---
title: "Chapter 3 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 3 - First-Principles Assignments - Answers

Model answers for [[Chapter 3 - First-Principles Assignments]].

## Assignment 1: Restate the claim
A part of the network that recalls fixed, learned patterns handles facts the model already knows, while a separate part that compares the current input against earlier parts of the same input handles facts that only make sense in context, and a model needs both to answer most real questions well.

## Assignment 2: Challenge an assumption
One assumption: these two jobs, memorized recall and contextual comparison, stay cleanly separated inside a trained network. If training actually blends the two jobs together, for example if some memorized facts only surface after attention first retrieves the right context, then calling the feedforward layer "pure memory" and the attention layer "pure context" becomes a simplification rather than an exact description of what happens inside the model.

## Assignment 3: Name the ground truths
First, a fixed mapping from input to output, trained once and then held constant, can only reproduce patterns it already encoded during training. It has no mechanism to look elsewhere in the current input before producing its output. Second, resolving a reference like "it" requires comparing the current position against specific other positions in the very same input, a comparison that did not exist until this particular input arrived. Third, a mechanism built specifically to compare and combine information from multiple positions, which is what attention is, can perform this kind of input-specific comparison, while a fixed mapping fundamentally cannot.

## Assignment 4: Rebuild the argument
A system that only draws on things it memorized ahead of time can answer questions whose answer never depends on the specific sentence sitting in front of it right now. But some questions only make sense once you compare different parts of the exact sentence you are reading, for example figuring out who a pronoun refers to. A system limited to memorized facts alone has no way to make that comparison, since the comparison depends on this one specific input, not on anything it studied beforehand. You need a second part built specifically to look across the current input and combine the right pieces together, on the spot, every time.

## Assignment 5: Find the boundary
These efficiency techniques stop helping, or start costing more than they save, on short sequences. Sparse attention, grouped-query attention, and Flash Attention all target the cost of attention on long sequences, where the quadratic cost of full attention becomes the real bottleneck. On a short sequence, full attention is already cheap, so the extra complexity and quality trade-offs these techniques introduce buy little or nothing, and a simpler, full-attention implementation can end up just as fast or faster in practice.
