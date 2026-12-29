---
title: "Lecture 3 - Exercises"
tags: [practice, exercises, cs329z, lecture3]
---

# Lecture 3 — Exercises

No answers here — see [[Lecture 3 - Exercises - Answers]].

1. You're building a RAG system over a company's internal legal contracts, where exact clause numbers and dollar figures matter a lot, but users also ask broad conceptual questions ("what are our termination rights?"). Design a chunking + retrieval strategy for this corpus, naming which specific techniques from the lecture you'd use and why.

2. The lecture says contextual retrieval costs "a prompt per chunk" at indexing time. Estimate, in plain terms, how this cost scales as a document collection grows from 1,000 to 1,000,000 documents, and propose one concrete way to make it more tractable at the larger scale.

3. Explain, in your own words, why GraphRAG's community-detection/clustering step is necessary for cross-document synthesis questions but would be wasted overhead for simple factual lookup questions. Give one example question of each type.

4. The lecture's bi-encoder vs. cross-encoder comparison hinges on what can be precomputed offline. Walk through, step by step, why a cross-encoder's score cannot be precomputed before the query arrives, while a bi-encoder's passage vector can.

5. Design an evaluation plan for your own RAG system (real or hypothetical) using at least three of the five retrieval metrics covered in the lecture (Hit@k, Fail@k, NDCG@k, MRR, Recall@k). For each metric, state what question it answers that the others don't.

6. CRAG inserts an evaluator between retriever and generator; Self-RAG trains critique directly into the generator. Argue for which design you'd pick for a production customer-support RAG system, and identify one concrete scenario where your choice would outperform the other.
