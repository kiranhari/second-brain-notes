---
title: "Chapter 5 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 5 - Exercises - Answers

Worked answers for [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 5 - Exercises]].

## 1. Clustering raw 384-dimensional embeddings
High-dimensional data makes clustering harder. As dimensions grow, the possible value combinations grow fast, and distance measures between points become less meaningful at the same time. A clustering algorithm can fail to find real structure, or find weaker, noisier clusters. Dimensionality reduction compresses the embeddings first, keeping their overall structure, so the clustering step has a better chance of finding genuine groups.

## 2. The `-1` label
The `-1` label marks outliers, documents HDBSCAN did not assign to any cluster, since none of the clusters fit them well. To reduce the outlier count, lower the `min_cluster_size` setting. A smaller minimum lets HDBSCAN form more, smaller clusters, which can absorb documents that previously had no close match.

## 3. Keywords full of stop words
This points to a pipeline that used plain bag-of-words counts, c-TF without the IDF weighting, or ran with the IDF step misconfigured. Stop words like "the" and "of" appear often across every cluster, so a plain frequency count ranks them high. The fix is to apply the IDF weighting (c-TF-IDF), which downweights words common across many clusters and upweights words specific to one cluster.

## 4. KeyBERTInspired versus MMR
KeyBERTInspired targets topic keywords that carry little real meaning, often stop words or generic terms, by reranking keywords based on their embedding similarity to the topic's average document. MMR targets redundancy, near-duplicate keywords like "summary" and "summaries" appearing together, by picking a smaller, more diverse keyword subset instead of the full ranked list. The two solve different problems and often get used together.

## 5. Reproducible labels for a compliance report
Plain c-TF-IDF keywords fit a regulated reporting use case better. GPT-3.5-based labeling, or any generative-model labeling, can produce a different label on a rerun, since the underlying model is generative rather than deterministic. A compliance report needs the same output every time it runs, which only the deterministic c-TF-IDF method guarantees.

## 6. Swapping the embedding model mid-project
Changing the embedding model invalidates the embeddings, and therefore the dimensionality reduction and clustering steps built on top of them, since both depend directly on the specific embedding values. The team needs to rerun embedding, dimensionality reduction, and clustering from scratch. The c-TF-IDF and representation-model stages (KeyBERTInspired, MMR, or LLM labeling) do not need a code change, since they only read whatever clusters exist, but they do need to rerun on the new clusters to produce fresh keywords and labels.
