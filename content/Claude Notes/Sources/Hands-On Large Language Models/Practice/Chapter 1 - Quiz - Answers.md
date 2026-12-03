---
title: "Chapter 1 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 1 - Quiz - Answers

Answer key and explanations for [[Chapter 1 - Quiz]].

## Medium

**M1. Correct: B.** Bag-of-words counts word forms. It has no notion of meaning. A: word order does get lost too, but the chapter frames the bigger flaw as missing semantics. C and D describe what bag-of-words does well, counting, not what it fails to do.

**M2. Correct: B.** The tokenizer splits text into tokens before the model sees them. A, C, and D describe jobs that belong to storage, image models, or a scheduler, not a tokenizer.

**M3. Correct: B.** BERT is encoder-only. The book calls encoder-only models representation models, since they focus on producing embeddings rather than generating text. A describes a generative, decoder-only model like GPT. C is false, BERT relies entirely on self-attention. D is false, BERT (2018) came after the Transformer (2017).

**M4. Correct: B.** Context length or context window caps the number of tokens the model processes at once. A, C, and D describe hardware needs, parameter count, and language support, none of which the chapter defines as context length.

**M5. Correct: C.** Pretraining on a broad corpus comes first. Fine-tuning (A) and preference tuning (B) happen afterward, on top of a pretrained model. Quantization (D) is a compression technique, not a training step.

## Hard

**H1. Correct: C.** GPT-1 is decoder-only and never trained a `[CLS]`-style token meant to pool the whole input into one representation. Swapping it in for BERT in a pipeline built around that token causes a mismatch. A ignores the real architectural difference. B and D invent unsupported claims about parameter count and attention.

**H2. Correct: B.** Removing recurrence lets the Transformer process a full sequence in parallel during training, since no step depends on the step before it. A and D are not stated as the chapter's explanation for the speed gain. C is false, the Transformer is built entirely from attention.

**H3. Correct: B.** Instruction tuning is a further fine-tuning phase, applied on top of the same pretrained weights, using instruction-style data. A and C contradict the premise that both models share the same starting weights. D is unrelated to the chapter's content.

**H4. Correct: B.** The book attributes stronger proprietary performance to heavier investment by well-resourced providers, not to a rule that openness itself limits capability. A, C, and D state claims the chapter does not make.

## Very Hard

**V1. Correct: B.** The first-principles breakdown in the chapter note flags that self-attention computes a relevance score between every pair of tokens, so its compute and memory cost grows with the square of the sequence length. This is the trade-off behind Chapter 3's "Recent Improvements to the Transformer Architecture" and behind linear-time alternatives like Mamba and RWKV. A, C, and D misstate what self-attention actually costs or needs.

**V2. Correct: B.** The chapter's broad definition covers non-generative, decoder-only, or small models, and explicitly calls a pretrained-but-not-instruction-tuned model a foundation model. A applies the narrower, press-style definition the chapter argues against. C is wrong, this model is decoder-only, not encoder-only. D invents a size threshold the chapter does not set.

**V3. Correct: B.** The Community perspective section states that pure state-space models still lag on precise in-context recall and complex reasoning. Hybrid architectures keep a minority of attention layers specifically to preserve that recall and reasoning strength, while gaining most of the efficiency that pure state-space models offer. A, C, and D contradict facts stated directly in the Community perspective section.
