---
title: "Chapter 10 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 10 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 10 - Quiz - Answers]].

## Medium

**M1.** What does contrastive learning train a model to do?
A. Generate text one token at a time
B. Pull similar pairs closer and push dissimilar pairs apart in vector space
C. Classify images instead of text
D. Remove stop words from a sentence

**M2.** What is the main weakness of a cross-encoder for large-scale comparison?
A. It cannot produce a similarity score at all
B. It needs a full model pass for every pair, which does not scale to large collections
C. It only works on images
D. It cannot be trained with labeled data

**M3.** What benchmark does the chapter use as its main running evaluation score?
A. MMLU
B. HumanEval
C. STSB, evaluated with pearson_cosine
D. HellaSwag

**M4.** In the chapter's own experiment, which loss function scored the highest on STSB?
A. Softmax loss
B. Cosine similarity loss
C. Multiple negatives ranking (MNR) loss on a pretrained model
D. All three scored the same

**M5.** What does TSDAE require from its training data?
A. Entailment and contradiction labels
B. No labels at all
C. A reward model
D. A cross-encoder trained in advance

## Hard

**H1.** A team has 10,000 unlabeled sentence pairs and only 500 labeled pairs. Which technique from this chapter directly targets this situation?
A. Training a cross-encoder alone and stopping there
B. Augmented SBERT, using the 500 labeled pairs as a gold set to label the rest
C. TSDAE, since it needs no gold data of any kind
D. Full MTEB evaluation

**H2.** Why does MNR loss generally outperform cosine similarity loss in the chapter's experiment?
A. MNR loss uses a larger model
B. MNR loss turns the task into picking the correct match among candidates, a harder, more informative task
C. Cosine similarity loss cannot use GPU training
D. MNR loss does not need any negative examples

**H3.** Why does the chapter choose `[CLS]`-token pooling instead of mean pooling for TSDAE specifically?
A. Mean pooling is slower to compute
B. Mean pooling loses position information, which TSDAE's paper found works worse for this method
C. `[CLS]` pooling needs less VRAM
D. Mean pooling cannot be used with BERT

**H4.** A model trained with easy negatives only reaches 0.65 on STSB. What is the most likely reason adding hard negatives improves this score?
A. Hard negatives add more total training data
B. Hard negatives force the model to learn finer distinctions it was not previously challenged to make
C. Hard negatives remove the need for an evaluator
D. Hard negatives only matter for cross-encoders

## Very Hard

**V1.** Combine the chapter's loss-function results (0.59, 0.72, 0.80, 0.85) with the idea of gradient signal. What is the most accurate explanation for this pattern?
A. Each loss function uses a bigger model than the last
B. Each step adds a harder, more informative training signal, and starting from a pretrained model adds prior knowledge on top
C. The pattern is random and not explained by the chapter
D. Longer training time alone explains the pattern

**V2.** TSDAE reconstructs an entire sentence from one fixed-size embedding. Based on the first-principles reasoning in this chapter's note, where does this method most likely run into the same limit flagged for RNN context vectors in Chapter 1?
A. TSDAE has no such limit, since it uses a Transformer
B. On long or information-dense sentences, where a single fixed-size embedding has less room to capture every detail
C. TSDAE only has this limit when using mean pooling
D. The limit only applies to cross-encoders, not TSDAE

**V3.** A team evaluates their new embedding model only against the 2024 MTEB leaderboard snapshot described in this chapter, and concludes it beats every open-weight model. Using the Community perspective section, what is the strongest objection to this conclusion?
A. MTEB no longer exists
B. The leaderboard split into three specialized boards since, and open-weight models closed the gap with closed APIs, so an old snapshot comparison is likely out of date
C. STSB is the only benchmark that still matters
D. Open-weight models cannot be evaluated on MTEB
