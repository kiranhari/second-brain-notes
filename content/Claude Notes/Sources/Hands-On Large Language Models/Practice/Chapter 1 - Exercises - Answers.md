---
title: "Chapter 1 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 1 - Exercises - Answers

Worked answers for [[Chapter 1 - Exercises]].

## 1. Bag-of-words on "happy dog" versus "glad puppy"
A bag-of-words search engine builds its vocabulary from exact word forms. "Happy dog" and "glad puppy" share zero words. The system scores these two queries as unrelated, even though a human reader treats them as near-synonyms. Bag-of-words has no concept of word meaning. It only counts word forms. This is the exact flaw the chapter raises. Word2vec and later embedding methods fix it by giving related words similar vectors.

## 2. Translation without attention
Without attention, the encoder compresses the full input sentence into one fixed-size context vector. The decoder then works only from that single vector. For "I love llamas" to "Ik hou van lama's," the decoder must recover four separate words ("Ik," "hou," "van," "lama's") from one compressed summary of the whole sentence. The decoder struggles most on "lama's," the final word, since by then the single context vector carries signal from every earlier word with no way to refocus specifically on "llamas." Attention fixes this by giving the decoder direct, weighted access to every encoder position, so it can pull "llamas" back into focus exactly when generating "lama's."

## 3. Correcting "BERT and GPT are interchangeable"
BERT and GPT are both Transformer-based, but the book splits them into two different families with different jobs. BERT is encoder-only. The book calls it a representation model. BERT is built to understand and encode language, mainly for producing embeddings or doing classification. GPT is decoder-only. The book calls it a generative model. GPT is built to generate new text one token at a time. You cannot swap one in for the other. BERT does not generate free-form text well, and GPT does not produce the kind of bidirectional representation that makes BERT useful for feature extraction. The shared Transformer architecture does not make the two models interchangeable.

## 4. Fixing a foundation model that ignores questions
The model is missing the fine-tuning step, specifically instruction tuning. A foundation model, straight out of pretraining, only learned to predict the next word in its training corpus. It never learned to treat a user message as a question that needs an answer. Fixing this needs a second training phase on instruction-style data, pairs of a user prompt and the ideal response, so the model learns to answer rather than merely continue.

## 5. Is a 300-million-parameter model an LLM?
Under this chapter's definition, the claim does not hold. The book states that "large" is arbitrary and that a model that runs on consumer hardware and does not generate text still counts as an LLM in this book's own usage. Size alone does not decide the label. A 300-million-parameter model that performs a specific language task well, for example classification, counts as an LLM under the book's wider definition, even though it is tiny next to GPT-3's 175 billion parameters.

## 6. Sequence length and self-attention cost
Self-attention computes a relevance score between every pair of tokens in the sequence. Doubling the sequence length from N to 2N does not double the number of pairs. It roughly quadruples it, since the pair count scales with the square of N. This is a quadratic relationship, not linear or constant. It matters for the "GPU-poor" framing because VRAM use grows the same way. A model that fits in 8GB of VRAM at a short context length can need far more than 16GB at a longer context length, well past what a free Google Colab T4 instance provides.
