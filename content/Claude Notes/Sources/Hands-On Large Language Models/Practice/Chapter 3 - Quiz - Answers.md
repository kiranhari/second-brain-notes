---
title: "Chapter 3 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 3 - Quiz - Answers

Answer key and explanations for [[Chapter 3 - Quiz]].

## Medium

**M1. Correct: B.** Autoregressive means the model feeds its own earlier predictions back in to make later predictions. A states the opposite. C and D describe unrelated properties.

**M2. Correct: B.** Tokenizer, stack of Transformer blocks, LM head. A mixes in components from other chapters. C and D name parts inside the stack, not the three top-level components.

**M3. Correct: B.** Greedy decoding always takes the single highest-scoring token. A describes sampling-based decoding. C and D state actions the chapter does not describe.

**M4. Correct: B.** Context length is the number of token streams, and therefore tokens, a model can process in one forward pass. A, C, and D describe other model properties entirely.

## Hard

**H1. Correct: B.** The kv cache stores earlier tokens' attention results so only the newest token needs fresh computation. A, C, and D describe unrelated or false mechanisms.

**H2. Correct: B.** Attention pulls in and weighs information from other positions in the current input, which a fixed feedforward mapping cannot do on its own. A describes the feedforward layer's role instead. C and D describe unrelated components.

**H3. Correct: B.** The chapter states directly that quality degrades badly if every block only sees a small number of earlier tokens, so GPT-3 mixes full-attention blocks in to preserve quality. A, C, and D state claims the chapter does not make.

## Very Hard

**V1. Correct: A.** Absolute positional embeddings count straight through the whole context window, so a document starting mid-window gets told it has real preceding context, when that context actually belongs to an unrelated, earlier-packed document. RoPE avoids this by encoding position relative to the attention step itself. B, C, and D state claims not covered in the chapter.

**V2. Correct: B.** The chapter note's first-principles breakdown states this caveat directly: the clean division is a useful simplifying model, not a strict fact about trained networks, since some factual recall leans on attention first and some attention patterns reflect memorized structure. A overstates the division's precision. C and D state false or unsupported claims.

**V3. Correct: B.** The Community perspective section states that MLA compresses keys and values into a much smaller latent representation before caching, cutting kv-cache size by over 90% compared to standard multi-head attention. A states the opposite of what MLA does. C and D state claims the section does not make.
