---
title: "Chapter 6 - First-Principles Assignments - Answers"
tags: [book-notes, practice, first-principles, answers]
---

# Chapter 6 - First-Principles Assignments - Answers

Model answers for [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - First-Principles Assignments]].

## Assignment 1: Restate the claim
Asking a model to generate its reasoning before its final answer gives the model more total computation, and more of its own prior output to build on, than asking it to jump straight to the answer.

## Assignment 2: Challenge an assumption
One assumption: the model's stated intermediate reasoning genuinely causes or reflects the process that produces its final answer, rather than the model generating a plausible-looking explanation alongside an answer it reaches independently of that explanation. If this breaks down, then a longer reasoning trace adds cost and time with no real accuracy benefit, and a reader auditing that trace to check the answer can end up reading a story, not a record of the actual computation.

## Assignment 3: Name the ground truths
First, a generative model computes a bounded amount of processing per generated token, so limiting the model to a short output limits its total computation on the problem. Second, each new token conditions on every prior token the model itself generated, so an earlier, correct intermediate result becomes available context for later tokens, rather than needing to be recomputed from scratch. Third, sampling introduces randomness at each token, so a single run's output is one draw from a distribution, not a guaranteed, fixed result.

## Assignment 4: Rebuild the argument
Picture solving a hard problem purely in your head, forced to blurt out only the final number with no scratch work. You likely make more mistakes than when you are allowed to write down each step as you go. Writing down a step is not just a record. It gives you something solid to build the next step on, instead of holding the whole problem in your head at once. A system built the same way, forced to produce its intermediate steps as actual output before its final answer, gets the same benefit: each written step becomes solid ground for the next one, instead of an unrecorded, error-prone leap.

## Assignment 5: Find the boundary
These techniques help most where the first-try answer has a real chance of being wrong, and where extra compute is affordable. The trade-off reverses on a dedicated reasoning model that already spends internal computation on a problem before answering, where additional explicit step-by-step prompting adds cost and time without a matching gain in accuracy, since the model is no longer short on computation the way an instant-answer, non-reasoning model is. This matches the Community perspective section's own finding, that 2026-era reasoning models show close to no benefit from added chain-of-thought prompting, while still costing real extra time.
