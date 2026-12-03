---
title: "Chapter 1 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 1 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 1 - Quiz - Answers]].

## Medium

**M1.** What does bag-of-words fail to capture about language?
A. Word order within a sentence
B. The meaning, or semantic relationship, between words
C. The total number of words in a document
D. Whether a word appears more than once

**M2.** What is the main role of a tokenizer in an LLM pipeline?
A. It stores the model's weights on disk
B. It splits input text into tokens before the model processes it
C. It converts model output back into images
D. It schedules which GPU runs the model

**M3.** What makes BERT a "representation model" in this book's terms?
A. It only generates text, one token at a time
B. It is encoder-only and focuses on producing embeddings, not generating text
C. It has no attention mechanism at all
D. It was trained before the Transformer existed

**M4.** What does the "context length" or "context window" of an LLM control?
A. How many GPUs the model needs
B. The maximum number of tokens the model can process at once
C. The model's total parameter count
D. How many languages the model supports

**M5.** In the two-step LLM training process, what comes first?
A. Fine-tuning on a narrow task
B. Preference tuning with human feedback
C. Pretraining on a broad text corpus
D. Quantization for deployment

## Hard

**H1.** A team swaps BERT for GPT-1 in a text classification pipeline that reads the `[CLS]` token's embedding. What is the most likely result?
A. No change, since both models are Transformers
B. Better accuracy, since GPT-1 has more parameters
C. A problem, since GPT-1 is decoder-only and has no `[CLS]`-style pooled representation built for this use
D. Faster training, since GPT-1 has no attention mechanism

**H2.** Why did the Transformer train faster than the earlier RNN-with-attention architecture?
A. The Transformer uses fewer parameters overall
B. The Transformer removes recurrence, so training runs in parallel across the sequence
C. The Transformer does not use attention at all
D. The Transformer only needs a single GPU

**H3.** A foundation model and an instruct-tuned model start from the same pretrained weights. What is the most accurate way to describe the difference between them?
A. The instruct-tuned model has more parameters
B. The instruct-tuned model went through an extra fine-tuning phase on instruction-style data
C. The foundation model was never trained at all
D. The foundation model only works with proprietary APIs

**H4.** Why does a proprietary model sometimes outperform an open model on a given benchmark, according to the book's 2024-era framing?
A. Proprietary models are always smaller
B. Proprietary providers often invest more heavily, and openness alone does not decide capability
C. Open models cannot use attention
D. Proprietary models never get updated

## Very Hard

**V1.** A researcher argues that self-attention has no real downside compared to RNN-based attention. Based on the first-principles reasoning in this chapter's note, what cost does self-attention trade in?
A. Self-attention cannot represent context at all
B. Self-attention's compute and memory cost grows with the square of the sequence length
C. Self-attention requires labeled data, while RNNs do not
D. Self-attention cannot run on a GPU

**V2.** A 7-billion-parameter decoder-only model performs text classification well but was never fine-tuned to chat. Per this chapter's broad definition, which label or labels fit it correctly?
A. It is not an LLM, since it does not generate conversational text
B. It is an LLM, and specifically a foundation model, since it has not gone through instruction fine-tuning
C. It is an encoder-only representation model
D. It cannot be called an LLM until it exceeds 100 billion parameters

**V3.** Combine ideas from this chapter and from the Community perspective section. Why do hybrid Mamba-attention architectures, rather than pure state-space models, now dominate production use, despite pure state-space models having a linear-time advantage?
A. Pure state-space models cannot run on any hardware
B. Hybrids keep enough attention layers to preserve strong in-context recall and complex reasoning while gaining most of the efficiency benefit
C. Hybrids use no attention at all
D. Mamba and RWKV were abandoned entirely by 2026
