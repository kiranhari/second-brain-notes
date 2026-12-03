---
title: "Chapter 8 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 8 - Quiz - Answers

Answer key and explanations for [[Chapter 8 - Quiz]].

## Medium

**M1. Correct: A.** Dense retrieval finds documents by embedding similarity, so it matches meaning, not exact words. The chapter's own example query, "how precise was the science," surfaces a relevant result with no shared keywords. B, C, and D state claims the chapter does not make.

**M2. Correct: B.** A reranker is the second stage, reordering a shortlist that a first-stage retriever already produced. A and D contradict the chapter's own pipeline description. C confuses a reranker with a vector database.

**M3. Correct: A.** RAG adds a generative LLM at the end of a search pipeline, answering using retrieved documents. B, C, and D describe unrelated or contradictory claims.

**M4. Correct: B.** Grounded generation means prompting the LLM to answer using only the retrieved context, which grounds it in a specific domain. A, C, and D contradict this definition directly.

**M5. Correct: B.** Mean average precision averages each query's average precision score across the whole test suite. A, C, and D describe unrelated system properties.

## Hard

**H1. Correct: B.** The chapter states directly that dense retrieval systems find it challenging to work properly outside their training domain, since the model never learned the target domain's semantic relationships. A, C, and D contradict this stated limitation.

**H2. Correct: B.** Chunking lets each vector capture one specific concept, while averaging compresses a whole document into one vector that dilutes every individual detail. A, C, and D are not reasons the chapter gives.

**H3. Correct: B.** Query rewriting turns a verbose or conversational message into a cleaner query, which helps the retrieval step match the archive more precisely. A, C, and D misstate the purpose.

**H4. Correct: A.** Multi-query RAG issues independent queries for separate pieces of one question. Multi-hop RAG issues queries in sequence, where a later query needs information from an earlier query's result, for example learning which companies are the largest car manufacturers before asking about each one's electric vehicles. B, C, and D state claims the chapter does not make.

## Very Hard

**V1. Correct: B.** High citation precision with low citation recall means the system's citations, when present, genuinely support their claims, but a substantial share of claims carry no citation at all, meaning they likely lack retrieved support entirely. This matches the chapter's own definitions of the two metrics applied together. A, C, and D misread what the two metrics measure.

**V2. Correct: A.** The chapter note's first-principles breakdown argues that grounded generation reduces hallucination by making the correct answer easier to reproduce, but it does not fully stop the model's own generative tendency to extend an answer with plausible but unsupported detail, exactly what the local RAG example in the chapter demonstrated. B, C, and D state claims not supported by the chapter or its analysis.

**V3. Correct: B.** The community perspective section cites a peer review finding pairwise agreement (Cohen's kappa) as low as 0.072 between different LLM judges, and hallucination rates differing by up to a factor of nine depending on which judge scored the output. A, C, and D contradict this finding directly.
