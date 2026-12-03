---
title: "Chapter 1 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 1 - Exercises

Applied questions. Answers live in a separate file: [[Chapter 1 - Exercises - Answers]].

1. A team builds a search engine with bag-of-words alone. Explain how you expect it to behave on the queries "happy dog" and "glad puppy." State why it treats these two queries as different, even though they mean close to the same thing.

2. You read that attention lets a decoder look back at every encoder position. Trace through what happens without attention, using the translation example "I love llamas" to "Ik hou van lama's." State which part of the sentence the decoder struggles with, and why.

3. A colleague says, "BERT and GPT are both Transformers, so they are interchangeable." Write a short response that corrects this claim. Use the representation-versus-generative distinction from this chapter.

4. You have a GPT-style foundation model that completes text well but ignores direct questions. Explain what training step is missing, and what change to the training data fixes it.

5. A startup claims their new 300-million-parameter model is not a "large language model" because it is small. Use this chapter's own definition. Argue for or against that claim.

6. Trace through what happens to compute cost when you double the input sequence length for a Transformer's self-attention layer. State whether this matches a linear, quadratic, or constant relationship. Explain why this matters for the "GPU-poor" framing in this chapter.
