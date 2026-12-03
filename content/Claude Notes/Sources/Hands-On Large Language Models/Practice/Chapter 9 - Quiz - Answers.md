---
title: "Chapter 9 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 9 - Quiz - Answers

Answer key and explanations for [[Chapter 9 - Quiz]].

## Medium

**M1. Correct: B.** ViT converts an image into patches, then embeds each patch, since images have no word-like units for a text tokenizer to split. A, C, and D describe claims the chapter does not make about ViT.

**M2. Correct: B.** Both CLIP encoders output vectors of the same length, placed in the same vector space, which is exactly what makes cosine similarity between them meaningful. A, C, and D invent unsupported claims.

**M3. Correct: A.** Contrastive learning pulls matched pairs together and pushes mismatched pairs apart. B, C, and D misdescribe the method entirely.

**M4. Correct: B.** Only the Q-Former, the bridge module, trains. The vision encoder and the LLM both stay frozen throughout. A, C, and D contradict this directly.

**M5. Correct: B.** Visual question answering gives the model an image plus a question about it, answered together in one step. A, C, and D describe different or unrelated tasks.

## Hard

**H1. Correct: B.** Text tokens repeat across a fixed vocabulary, so a word reliably maps to the same ID. Image patches rarely repeat exactly across different images, so a fixed-ID scheme does not generalize. A, C, and D misstate the actual limitation.

**H2. Correct: B.** Training only needs to update the small Q-Former's parameters, since the large vision encoder and LLM never receive gradient updates. A, C, and D are not reasons the chapter gives.

**H3. Correct: B.** The chapter states directly that the processor resizes any image into a fixed square, warning that very wide or tall images can get distorted. A, C, and D contradict this stated behavior.

**H4. Correct: B.** CLIP uses the image embedding itself as the pooled representation, so it has no need for a `[CLS]`-style text token the way BERT does. A, C, and D misstate CLIP's design.

## Very Hard

**V1. Correct: A.** Freezing both models saves compute, the real benefit, but it also means neither model can learn something new to correct a blind spot already baked into its own pretraining, a real cost, not a pure win. B, C, and D overstate or misstate the trade-off.

**V2. Correct: B.** The community perspective describes a 2026 shift toward native multimodal pretraining with one shared trunk, and some newer "encoder-free" designs that drop the separate vision encoder entirely. A, C, and D contradict this shift directly.

**V3. Correct: B.** An embedding space trained on broad image-caption pairs can capture coarse semantic similarity well while still placing closely related, fine-grained concepts like "cat" and "kitten" close together, without sharply separating them. A, C, and D overstate what this observation proves.
