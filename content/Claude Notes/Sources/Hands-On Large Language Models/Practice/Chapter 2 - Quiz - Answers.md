---
title: "Chapter 2 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 2 - Quiz - Answers

Answer key and explanations for [[Chapter 2 - Quiz]].

## Medium

**M1. Correct: B.** `input_ids` are integers, each one a lookup key into the vocabulary table. A describes the raw text before tokenization. C and D describe the model's output, not the tokenizer's.

**M2. Correct: C.** Subword tokenization keeps common full words and breaks rare words into pieces. A fails on new words. B always breaks into letters. D breaks into raw bytes, a different granularity entirely.

**M3. Correct: B.** `[SEP]` separates two input texts given to the model together, for example in reranking. A and C describe other special tokens (`<|endoftext|>`-style tokens and `[MASK]`). D describes `[PAD]`.

**M4. Correct: B.** A contextualized embedding changes based on surrounding context. A describes a static embedding, like word2vec's. C and D state false restrictions the chapter does not make.

## Hard

**H1. Correct: B.** Splitting one whitespace run into multiple tokens forces the model to track indentation token by token instead of reading it as one clear signal, which the chapter states tends to hurt performance on code tasks. A, C, and D state effects the chapter does not describe.

**H2. Correct: B.** The embedding table holds one vector per token ID from the model's own tokenizer. A different tokenizer produces different token IDs for the same text, so the old embedding table no longer lines up with the new IDs. A, C, and D invent reasons the chapter does not give.

**H3. Correct: B.** Without negative examples, a model can trivially predict "neighbor" for every input pair and still score well on a dataset of only positive examples. Negative sampling adds randomly paired, non-neighbor examples to force real learning. A, C, and D describe effects not tied to negative sampling specifically.

## Very Hard

**V1. Correct: B.** Subword tokens average about 3 characters each, so they fit roughly 3 times more real text in a fixed token budget than character tokens, which use close to 1 character per token. A and D misstate character and word tokens' real behavior. C overstates byte tokens' efficiency, since a byte token often represents less than one full character for multi-byte unicode characters.

**V2. Correct: A.** The chapter note's first-principles breakdown states this trade-off directly: byte-level tokenization removes the fixed-vocabulary "new word" problem entirely, at the cost of needing more tokens, and therefore more compute, for the same text, given the Transformer's quadratic attention cost from Chapter 1. B, C, and D state claims the chapter does not make.

**V3. Correct: B.** The Community perspective section states that byte-level and tokenizer-free models remain an active, promising research direction in 2026, sometimes matching or beating BPE on specific benchmarks, while mainstream production LLMs, including Llama 3.2, still use BPE-family tokenizers. A and C overstate the shift in either direction. D is unrelated to what the section actually covers.
