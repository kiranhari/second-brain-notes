---
title: "Chapter 8 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 8 - Exercises - Answers

Worked answers for [[Chapter 8 - Exercises]].

## 1. A legal search tool trained on the wrong domain
A retrieval model learns which words and phrases tend to appear near each other inside its training data. Legal language uses specialized terms and phrasing that rarely appear in Wikipedia or general web text. The model has no training signal that teaches it what counts as similar inside legal documents, so its embeddings fail to capture legal-domain meaning well. The chapter's suggested fix: fine-tune the embedding model on in-domain query and relevant-document pairs, the same fine-tuning process described for dense retrieval.

## 2. A single averaged vector misses page-15 detail
Averaging every chunk's embedding into one vector compresses the whole 20-page document into one point in space. A detail specific to page 15 gets diluted by the other 19 pages of unrelated content, since the averaging step treats every part of the document equally. The resulting single vector represents the document's overall topic, not any one specific fact inside it. A query about that one detail sits closer, in vector space, to other documents that share the overall topic than to this document's buried detail. This is exactly the failure case the chapter uses to motivate chunking a document into multiple vectors instead of one.

## 3. Why a reranker alone cannot serve a million-document archive
A cross-encoder reranker scores the query together with one candidate document at a time, which costs far more compute per comparison than a single embedding lookup. Running that full scoring step against every document in a million-document archive, for every query, is not practical. A reranker needs a first-stage retriever, keyword search, dense retrieval, or both, to narrow a million documents down to a shortlist of maybe 100 or 1,000 candidates first. Only then does scoring each shortlisted candidate against the query stay affordable.

## 4. Why position matters for mean average precision
Average precision rewards placing a relevant result at an earlier position. Precision at position 1 equals the number of relevant results found by that position divided by the position number, so a relevant result at position 1 gives a precision of 1.0, the maximum possible score. The same relevant result sitting at position 3 forces the calculation to count two nonrelevant results ahead of it, which lowers the computed precision. System 1 scores higher because mean average precision specifically rewards how early a relevant result appears, not merely whether it appears somewhere in the top three.

## 5. Where a speculative detail enters a RAG answer
The retrieval stage worked correctly here: the system found the right source document and the cited facts match it. The failure sits in the generation stage. The LLM added one extra claim that the retrieved context never supported, meaning the model's own generative tendency to extend an answer with plausible-sounding text overrode the grounding the retrieved context was meant to provide. This matches the first-principles point in the chapter note: grounded generation reduces hallucination, it does not eliminate the model's capacity to add ungrounded content on top of a mostly correct, well-grounded answer.

## 6. Routing HR and CRM questions
Query routing fits this requirement directly. The system first classifies an incoming question by which data source it needs, HR questions route to the HR wiki, customer questions route to the CRM, then only searches the correct source for that specific question. This avoids wasting a retrieval pass searching the wrong data source, and avoids the risk of an HR question accidentally retrieving an unrelated CRM record purely because the two archives happen to share some vocabulary.
