---
title: "Chapter 5 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 5 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Quiz - Answers]].

## Medium

**M1.** What is the first step in the book's text-clustering pipeline?
A. Clustering the documents
B. Converting documents to embeddings
C. Reducing dimensionality
D. Generating topic labels with an LLM

**M2.** Why does the pipeline reduce the dimensionality of embeddings before clustering?
A. To make the embeddings load faster from disk
B. High-dimensional data makes it harder for clustering algorithms to find meaningful structure
C. To remove duplicate documents
D. To convert embeddings into bag-of-words counts

**M3.** What makes HDBSCAN different from a centroid-based method like k-means?
A. HDBSCAN requires you to set the number of clusters in advance
B. HDBSCAN finds the number of clusters on its own and can mark points as outliers
C. HDBSCAN only works on image data
D. HDBSCAN cannot run on reduced embeddings

**M4.** What does c-TF-IDF weight down?
A. Words that appear in only one cluster
B. Words that appear across most or all clusters
C. The total number of documents in a cluster
D. The embedding model's vocabulary size

**M5.** What is BERTopic's own description of its own modular design?
A. A black box with no replaceable parts
B. A set of Lego blocks, where each pipeline stage is replaceable
C. A single fixed algorithm with no configuration options
D. A tool that only works with OpenAI models

## Hard

**H1.** A dataset of 44,949 documents clusters into 156 groups with HDBSCAN. A teammate wants far fewer, larger clusters. What change achieves this most directly?
A. Increase `min_cluster_size`
B. Switch the embedding model to a larger one
C. Remove the dimensionality reduction step
D. Decrease the number of UMAP dimensions to 2

**H2.** KeyBERTInspired removes the keyword "nmt" from a topic about machine translation. What causes this?
A. "nmt" never appeared in the original documents
B. The embedding-based reranking does not represent the abbreviation well, even though it carries real meaning to domain experts
C. KeyBERTInspired only works on English text
D. c-TF-IDF already removed "nmt" before KeyBERTInspired ran

**H3.** Why does running an LLM-based labeling step once per topic, rather than once per document, matter for a dataset with millions of documents?
A. It keeps the labeling step affordable and fast at scale, since the number of topics is far smaller than the number of documents
B. It produces more accurate embeddings
C. It removes the need for a clustering step at all
D. It guarantees the same label every time

**H4.** A plot of 2D UMAP-reduced embeddings shows two clusters sitting very close together. What is the most accurate conclusion?
A. These two clusters definitely represent the same topic
B. The 2D plot is an approximation, and the real, higher-dimensional relationship between the clusters needs direct inspection to confirm
C. UMAP always places unrelated clusters next to each other
D. The clustering algorithm made an error that must be fixed

## Very Hard

**V1.** A researcher proposes skipping clustering entirely and asking an LLM to group a small set of 50 documents directly through prompting. Based on the first-principles reasoning and Community perspective in the chapter note, what is the key trade-off they are making?
A. They lose all ability to generate topic keywords
B. They trade the deterministic, reproducible structure of the statistical pipeline for a potentially more readable, but run-to-run inconsistent, LLM-driven grouping
C. They gain a guarantee that every document gets a perfect label
D. They remove the need for an embedding model

**V2.** A topic contains both "summary" and "summaries" as top keywords, alongside several other near-duplicate terms. Which representation model directly addresses this specific redundancy, and how?
A. KeyBERTInspired, by comparing keyword embeddings to the topic's average document embedding
B. Maximal marginal relevance, by iteratively selecting a smaller set of keywords that stay diverse from one another
C. c-TF-IDF alone, since it already removes all redundant words
D. UMAP, by reducing the embedding dimensionality

**V3.** Combine the chapter's first-principles breakdown with the Community perspective section. Why does the "curse of dimensionality" argument for dimensionality reduction stay true even as embedding models improve over time?
A. Better embedding models eliminate the curse of dimensionality entirely
B. The curse of dimensionality is a property of clustering algorithms operating on high-dimensional spaces in general, independent of how good any specific embedding model becomes
C. The curse of dimensionality only affects image embeddings, not text embeddings
D. Newer embedding models no longer produce high-dimensional vectors
