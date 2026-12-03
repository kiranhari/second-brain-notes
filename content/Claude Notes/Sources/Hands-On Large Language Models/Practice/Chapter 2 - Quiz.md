---
title: "Chapter 2 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 2 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 2 - Quiz - Answers]].

## Medium

**M1.** What does a tokenizer's `input_ids` output represent?
A. Raw text, unchanged
B. A list of integers, each one a lookup key into the tokenizer's vocabulary
C. The model's final generated text
D. The model's attention scores

**M2.** Which tokenization scheme keeps full words and breaks rare words into smaller pieces?
A. Word tokens
B. Character tokens
C. Subword tokens
D. Byte tokens

**M3.** What does a `[SEP]` token do in BERT's tokenizer?
A. Marks the end of all generation
B. Separates two input texts passed to the model together
C. Masks a token for prediction
D. Pads short inputs to a fixed length

**M4.** What is a contextualized word embedding?
A. A fixed vector assigned once per vocabulary token
B. A vector that changes for the same word depending on its surrounding context
C. A vector used only for images
D. A vector that only encoders can produce, never decoders

## Hard

**H1.** A tokenizer represents 4 consecutive whitespace characters as 3 separate tokens instead of 1. What effect does this have on a code-generation model?
A. No effect, whitespace tokens are ignored
B. It makes tracking indentation level harder for the model, which tends to hurt performance
C. It speeds up training significantly
D. It prevents the model from generating any code at all

**H2.** Why does swapping a pretrained model's tokenizer for a different one break the model, without retraining?
A. Tokenizers are not allowed to be swapped by license
B. The model's embedding table only has meaningful vectors for the token IDs its own tokenizer produces
C. All tokenizers produce identical token IDs
D. The model does not use a tokenizer at all

**H3.** In word2vec, what problem does negative sampling solve?
A. It prevents the model from training too slowly
B. It stops a model from trivially predicting "neighbor" for every pair, by adding real non-neighbor examples
C. It reduces the vocabulary size
D. It removes the need for a sliding window

## Very Hard

**V1.** A designer wants a context length of 2,048 tokens to hold as much real text as possible. Based on the chapter's token-granularity trade-offs, which choice fits best, and why?
A. Character tokens, since they always represent text most efficiently
B. Subword tokens, since they average about 3 characters per token versus roughly 1 for character tokens
C. Byte tokens, since they always use the fewest tokens per character
D. Word tokens, since they never fail on new words

**V2.** Per the chapter note's first-principles breakdown, what trade-off does byte-level tokenization make compared to subword tokenization?
A. It removes the new-word problem entirely but needs more tokens, raising the Transformer's quadratic attention cost for the same text
B. It has no trade-off at all compared to subword tokenization
C. It only works for English text
D. It eliminates the need for an embedding table

**V3.** Per the Community perspective section, what is the honest 2026 status of byte-level, tokenizer-free models?
A. They have fully replaced BPE in every production LLM
B. They remain an active research frontier that sometimes matches or beats BPE on benchmarks, while mainstream production models still use BPE-family tokenizers
C. They were abandoned as a research direction by 2026
D. They only apply to image models, not language models
