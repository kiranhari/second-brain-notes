---
title: "Chapter 5 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 5 - Quiz - Answers

Answer key and explanations for [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Quiz]].

## Medium

**M1. Correct: B.** Embedding comes first. Dimensionality reduction and clustering follow, in that order. D is a later, optional representation step, not part of the core clustering pipeline.

**M2. Correct: B.** High dimensionality makes meaningful structure harder to find, since the number of possible value combinations grows fast and distance measures become less reliable. A, C, and D describe unrelated or false benefits.

**M3. Correct: B.** HDBSCAN finds its own cluster count and marks points it cannot confidently assign as outliers. A describes k-means, the opposite of B. C and D state false limits on HDBSCAN.

**M4. Correct: B.** The IDF part of c-TF-IDF downweights words common across most or all clusters, like stop words, and upweights words specific to one cluster. A describes the opposite effect. C and D are unrelated to what c-TF-IDF weights.

**M5. Correct: B.** The authors describe the pipeline as Lego blocks, with every stage replaceable. A, C, and D contradict this modular design directly.

## Hard

**H1. Correct: A.** Raising `min_cluster_size` forces HDBSCAN to require larger groups before it calls them a cluster, producing fewer, larger clusters. B changes representation quality, not cluster count directly. C removes a needed preprocessing step and does not control cluster count. D changes the 2D visualization, not the clustering result, which runs on 5 dimensions in the book's own example.

**H2. Correct: B.** KeyBERTInspired reranks keywords by embedding similarity, and an embedding model can fail to represent a specialist abbreviation like "nmt" well, even though a domain expert reads real meaning into it. A is false, the chapter confirms "nmt" appeared and scored well under plain c-TF-IDF. C and D are not stated or implied anywhere in the chapter.

**H3. Correct: A.** Running the LLM once per topic, rather than once per document, keeps the labeling step affordable, since a dataset can have millions of documents but only hundreds of topics. B, C, and D describe benefits the chapter does not attribute to this design choice.

**H4. Correct: B.** The book states directly that a 2D plot is only an approximation, and that direct inspection stays part of real cluster analysis. A and C overstate what the plot proves. D assumes an error where none is established.

## Very Hard

**V1. Correct: B.** The Community perspective section states that direct LLM-driven clustering can produce more readable groupings for small corpora, but with less run-to-run consistency than the statistical pipeline, since the LLM step is generative rather than deterministic. A, C, and D state claims the chapter note does not make.

**V2. Correct: B.** MMR specifically targets redundant, near-duplicate keywords by iteratively building a smaller, more diverse keyword set, explicitly including the book's own "summary" and "summaries" example. A describes a different fix, targeting low-meaning keywords rather than redundant ones. C is false, the chapter explains why plain c-TF-IDF still produces redundant keywords. D is unrelated to keyword redundancy.

**V3. Correct: B.** The first-principles breakdown frames the curse of dimensionality as a property of clustering algorithms operating in high-dimensional spaces generally, not a flaw specific to any one embedding model. A better embedding model can still produce high-dimensional vectors that need the same dimensionality reduction step. A, C, and D state false or unsupported claims.
