---
title: "Chapter 3 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 3 - Exercises - Answers

Worked answers for [[Chapter 3 - Exercises]].

## 1. Four generation steps for "The weather today is"
Step 1: the model runs a forward pass on the tokenized prompt and predicts one new token, for example "sunny." Step 2: the model appends "sunny" to the prompt and runs a new forward pass on the full, extended sequence. Step 3: it predicts a further token, for example a period, and appends that. Step 4: it repeats again, now reading the prompt plus both earlier generated tokens. Each step feeds the model's own prior output back in as input, which is the definition of autoregressive generation.

## 2. Disabling the keys-and-values cache
Without the cache, every new generation step reruns the full attention calculation for every token in the sequence so far, not just the newest one. The second step repeats work from the first step, the third step repeats work from the first and second steps, and so on. This repeated recomputation grows with each new token, which is why the book measures a nearly 5 times slowdown, 21.8 seconds versus 4.5 seconds, when it disables the cache for a 100-token generation.

## 3. Resolving "she" in "Maria told Sarah that she passed the exam"
Attention first scores how relevant each earlier token, including "Maria" and "Sarah," is to the current token "she." Based on patterns learned during training, for example typical sentence structure and which name sits closer to the pronoun, attention assigns a higher relevance score to one of the two names. Second, attention combines information from the earlier tokens, weighted by those scores, into the output representation for "she," baking in whichever name's information scored higher.

## 4. Grouped-query attention with 4 groups
Full multi-head attention gives every head its own query, key, and value matrices, the most expressive and most memory-costly option. Multi-query attention shares one keys matrix and one values matrix across every head, the least memory-costly option, but this can hurt output quality at larger model scales. Grouped-query attention with 4 groups sits between these two: heads split into 4 groups, each group sharing one keys and values matrix pair. This uses more memory than multi-query attention but recovers most of full multi-head attention's quality, a deliberate middle-ground trade-off.

## 5. Packing and positional embeddings
Absolute positional embeddings label the first token in the context as position 1, the next as position 2, and so on, counting straight through the whole 2,048-token window. If 5 separate documents sit packed into that one window, a document that happens to start partway through, for example at position 400, gets told its first token is position 400, as if 399 tokens of real, related context came before it. In reality, those earlier 399 tokens belong to an unrelated document and carry no real connection. RoPE avoids this specific failure by encoding position relative to the attention calculation itself, rather than as one global absolute count baked in at the very start, letting positional information reset meaningfully at each document's real boundary.

## 6. Greedy versus sampling-based decoding
Greedy decoding always picks the single highest-scoring token, so it picks "Paris" every time, deterministically, regardless of "Lyon" scoring 20%. Sampling-based decoding treats the scores as real probabilities: "Paris" gets picked about 70% of the time and "Lyon" gets picked about 20% of the time, across many repeated generations, with other lower-scoring tokens filling the remaining probability. On any single run, the two methods can agree (both pick "Paris") or disagree (sampling happens to pick "Lyon"), but only sampling ever varies its output across repeated runs on the exact same input.
