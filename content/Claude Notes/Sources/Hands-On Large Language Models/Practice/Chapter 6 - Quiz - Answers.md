---
title: "Chapter 6 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 6 - Quiz - Answers

Answer key and explanations for [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Quiz]].

## Medium

**M1. Correct: B.** A temperature of 0 always picks the single most likely token, giving the same output on every run. A, C, and D describe unrelated or false effects.

**M2. Correct: A.** top_p restricts token choice to the smallest set reaching a cumulative probability threshold. B, C, and D describe unrelated concepts.

**M3. Correct: B.** The chapter builds the basic prompt from instruction and data first, then adds output indicators on top. A, C, and D describe later, advanced components.

**M4. Correct: A.** Few-shot prompting gives the model two or more examples of the pattern wanted. B describes self-consistency. C describes grammar-constrained sampling. D is unrelated.

**M5. Correct: B.** Chain prompting splits a task across multiple prompts, with one prompt's output becoming the next prompt's input. A describes self-consistency. C describes chain-of-thought within one prompt. D describes grammar-constrained sampling.

## Hard

**H1. Correct: C.** Grammar-constrained sampling restricts which tokens the model can generate, giving a hard guarantee on output shape. A and B help but do not guarantee compliance, since the model can still deviate. D changes randomness, not format compliance.

**H2. Correct: B.** The chapter states explicitly that additional reasoning tokens let the model distribute more compute over the reasoning process before committing to an answer. A, C, and D misstate what chain-of-thought changes.

**H3. Correct: B.** Running the same prompt 10 times costs roughly 10 times the compute, trading that cost for a potentially more reliable majority-vote answer. A and D invent a false trade. C ignores the clear cost the chapter states directly.

**H4. Correct: B.** The book states that scaling up later tends to go more smoothly than scaling down, and a small model like Phi-3-mini runs on modest hardware (8GB of VRAM). A is an unsupported generalization. C and D state false limitations.

## Very Hard

**V1. Correct: B.** The chapter deliberately uses the word "resemble" and attributes the behavior to memorization and pattern matching, not confirmed human-style reasoning, even while the output pattern looks like system 2 style deliberation. A overstates the claim the chapter makes. C and D misstate the chapter's actual, more careful position.

**V2. Correct: A.** Dedicated reasoning models already perform extended internal computation before producing a final answer, which narrows the gap that sampling multiple times and voting is meant to close, since the model is less likely to produce wildly different answers on repeated runs. B, C, and D state false technical limitations.

**V3. Correct: B.** Token generation still samples from a probability distribution, even after a clear one-shot example. A harder prompt can shift the probability of the correct continuation downward. This lets an incorrect token win out on that specific generation. A, C, and D state false or overly rigid claims the chapter does not support.
