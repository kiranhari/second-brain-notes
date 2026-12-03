---
title: "Chapter 3 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 3 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 3 - Quiz - Answers]].

## Medium

**M1.** What does "autoregressive" mean for a text-generation model?
A. It never reuses its own earlier output
B. It feeds its own earlier predictions back in as input for later predictions
C. It can only process one fixed-length input
D. It generates every token at once

**M2.** What are the three major components of a Transformer LLM?
A. Tokenizer, embedding matrix, decoding strategy
B. Tokenizer, stack of Transformer blocks, LM head
C. Encoder, decoder, attention head
D. Query matrix, key matrix, value matrix

**M3.** What does greedy decoding do?
A. Samples randomly from the full vocabulary
B. Always picks the single highest-scoring next token
C. Picks the lowest-scoring next token
D. Skips the LM head entirely

**M4.** What is a model's context length?
A. The number of parameters in the model
B. The number of token streams it can process in one forward pass
C. The number of attention heads it has
D. The number of Transformer blocks it has

## Hard

**H1.** Why does caching keys and values speed up text generation?
A. It skips the tokenizer entirely
B. It avoids recomputing earlier tokens' attention calculations on every new generation step
C. It reduces the model's vocabulary size
D. It disables the feedforward layer

**H2.** What specific job does the attention layer do that the feedforward layer alone cannot?
A. Store memorized facts from training data
B. Pull in and weigh information from other positions in the current input
C. Convert text into tokens
D. Decide the model's vocabulary size

**H3.** Why does GPT-3 interleave full-attention blocks with sparse-attention blocks, instead of using sparse attention in every block?
A. Full attention is cheaper to compute
B. Using sparse attention everywhere badly degrades output quality
C. Sparse attention cannot run on a GPU
D. Full attention blocks have no feedforward layer

## Very Hard

**V1.** A training pipeline packs several short, unrelated documents into one context window. Why do absolute positional embeddings cause a specific problem here that RoPE avoids?
A. Absolute embeddings tell a mid-window document it has real context before it, when that earlier context belongs to an unrelated document
B. Absolute embeddings cannot represent positions past 1,024
C. RoPE removes the need for a keys-and-values cache
D. Absolute embeddings only work for encoder-only models

**V2.** Per the chapter note's first-principles breakdown, what is the key caveat to the clean "feedforward stores knowledge, attention handles context" division of labor?
A. The division is a precise, strictly separable fact about every trained network's internals
B. Real trained models blur this division. Some factual recall depends on attention retrieving context first, and some attention patterns reflect memorized structure
C. Attention and feedforward layers are mathematically identical
D. Only encoder models actually split work this way

**V3.** Per the Community perspective section, what has DeepSeek's Multi-head Latent Attention (MLA) achieved compared to standard multi-head attention?
A. It increases kv-cache size to improve quality
B. It compresses keys and values into a much smaller latent representation, cutting kv-cache size by over 90%
C. It removes the need for grouped-query attention entirely in every model
D. It only works for image models, not language models
