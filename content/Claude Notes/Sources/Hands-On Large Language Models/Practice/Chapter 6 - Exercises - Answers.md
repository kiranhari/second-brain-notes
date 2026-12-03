---
title: "Chapter 6 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 6 - Exercises - Answers

Worked answers for [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Exercises]].

## 1. Same output every time at temperature 0
A temperature of 0 always selects the single most probable next token, with no randomness. The model is deterministic by design at this setting, so the same prompt always produces the same output. For creative writing, where variety is often the goal, the fix is to raise the temperature (for example to 0.8) and enable sampling, which lets less probable tokens get chosen some of the time.

## 2. A six-component prompt
Example, for explaining how a vaccine works: Persona: "You are an expert immunologist who regularly explains science to the public." Instruction: "Explain how a vaccine trains the immune system." Context: "The reader has no scientific background and wants a clear mental model, not a list of facts." Format: "Explain it in three short paragraphs, with no technical jargon." Audience: "A curious adult with no biology background." Tone: "Warm, clear, and patient." Each component narrows what a correct answer looks like, instead of leaving the model to guess at the reader's needs.

## 3. Fixing an unreliable classification output
Two fixes from this chapter: first, a one-shot example showing the exact expected output ("positive" or "negative," with nothing else), which guides the model toward the right shape most of the time, but the model can still deviate from it. Second, grammar-constrained sampling, which restricts the token selection process itself so the model can only generate one of the allowed labels. The second fix gives the stronger guarantee, since it changes what the model can produce, not merely what it tends to produce.

## 4. Self-consistency cost at 5 samples
Running self-consistency with 5 samples costs roughly 5 times the compute of a single call, since the method asks the same prompt multiple times and takes the majority answer. This is a roughly linear cost increase with the number of samples. For a high-volume, low-stakes use case, this multiplied cost often fails to pay for itself, since the accuracy gain needs to outweigh a real, recurring compute cost across every request.

## 5. Correcting "chain-of-thought proves real reasoning"
The chapter states directly that current models are generally considered to produce this step-by-step behavior through memorization of training data and pattern matching, not reasoning the way a human does. Chain-of-thought output can look like genuine reasoning and can improve accuracy on complex tasks, but looking like reasoning and being reasoning are different claims. The chapter deliberately uses the word "resemble" instead of asserting that the models truly reason.

## 6. A one-shot example that still gets ignored
Sampling introduces randomness. Even when a prompt clearly demonstrates the expected pattern, the model's final choice of each next token still comes from a probability distribution, not a guaranteed rule. On a harder example, the correct continuation can carry a lower probability than it did on the easier example, so the model occasionally picks a different, non-matching continuation instead. The chapter notes directly that the model can still "choose," through random sampling, to ignore the instruction.
