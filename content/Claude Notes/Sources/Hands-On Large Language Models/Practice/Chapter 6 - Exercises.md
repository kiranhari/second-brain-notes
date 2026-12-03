---
title: "Chapter 6 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 6 - Exercises

Applied questions. Answers live in a separate file: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Exercises - Answers]].

1. A teammate sets `temperature=0` and complains the model gives the exact same answer every time they rerun a creative-writing prompt. Explain why this happens, and recommend a fix.

2. Design a six-component prompt (persona, instruction, context, format, audience, tone) for asking a model to explain a technical topic of your choice to a non-technical audience.

3. A model asked to classify sentiment as "positive" or "negative" sometimes returns a full sentence instead of a single word. Propose two different fixes from this chapter, and state which one gives the stronger guarantee.

4. Trace through what happens to compute cost when you apply self-consistency with 5 samples to a prompt that originally cost one model call. State whether this cost scales linearly, and explain why that matters for a high-volume, low-stakes use case.

5. A beginner says, "chain-of-thought proves the model is really reasoning." Using the chapter's own caveat about "resembles reasoning," write a short response that corrects this claim.

6. A one-shot in-context learning example teaches a model to use a made-up word correctly, but the model still ignores the instruction on a harder example. Explain why this can happen, referencing how sampling works.
