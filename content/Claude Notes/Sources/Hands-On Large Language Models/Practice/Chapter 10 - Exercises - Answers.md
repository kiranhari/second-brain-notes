---
title: "Chapter 10 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 10 - Exercises - Answers

Worked answers for [[Chapter 10 - Exercises]].

## 1. Cross-encoder versus bi-encoder at 1 million-ticket scale
A cross-encoder processes two sentences together and needs a full forward pass for every pair you want to compare. Comparing 1 million tickets pairwise needs roughly n times (n minus 1) divided by 2 forward passes, an impossibly large number. A bi-encoder fits far better here. It encodes every ticket once into a fixed-size embedding, then compares embeddings with a fast vector operation like cosine similarity, so the costly model forward pass happens once per ticket instead of once per pair.

## 2. MNR loss with only easy negatives
Training mostly stalls on learning fine distinctions. Easy negatives are randomly sampled and usually already far apart from the anchor in the model's current embedding space, so the model already "gets them right" before training even starts. A loss function only teaches the model where it currently makes mistakes. With no hard or semi-hard negatives in the mix, the model rarely receives a signal that forces it to separate closely related but distinct meanings, so its final embeddings stay coarser than embeddings trained with harder negatives.

## 3. A plan for 500 labeled complaint examples
Use Augmented SBERT. First, treat the 500 labeled examples as the gold dataset and fine-tune a cross-encoder on them. Second, gather a larger pool of unlabeled complaint text, which is usually much easier to collect than labeled text, and use the fine-tuned cross-encoder to label it, producing a silver dataset. Third, combine the gold and silver datasets and use them to fine-tune a pretrained bi-encoder, rather than training one from scratch. Starting from a pretrained sentence-transformers model, instead of base BERT, adds a second lever on top of Augmented SBERT, since the model already carries broad semantic knowledge before it ever sees your 500 examples.

## 4. Why TSDAE ties encoder and decoder weights
Tying the weights means updates to one layer during training also update the other, since they are the same parameters. This keeps the encoder and decoder tightly coupled to the same representation space, which matches TSDAE's actual goal: the encoder, not the decoder, is the part you keep and use after training. If the two sets of weights were left independent, the decoder could, in principle, learn its own separate way to reconstruct the sentence that does not depend as tightly on the quality of the encoder's embedding, which would weaken the training pressure that pushes the encoder to produce an accurate, information-dense embedding.

## 5. Domain adaptation plan for legal contracts
Stage one: adaptive pretraining. Run TSDAE, an unsupervised method, directly on the large pile of unlabeled contract text. This exposes the embedding model to legal vocabulary and sentence structure with no labels needed. Stage two: fine-tune that adapted model on a training dataset, using either supervised training if a small labeled set becomes available, or Augmented SBERT if only a handful of gold-labeled pairs exist. The chapter notes that out-of-domain data still works reasonably well at this second stage, since the first, unsupervised stage already grounded the model in the legal domain.
