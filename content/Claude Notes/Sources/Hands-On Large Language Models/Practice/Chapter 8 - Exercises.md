---
title: "Chapter 8 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 8 - Exercises

Applied questions. Answers live in a separate file: [[Chapter 8 - Exercises - Answers]].

1. A legal document search tool uses a dense retrieval model trained only on Wikipedia and web text. Explain why this model is likely to underperform on legal queries, and name one fix the chapter suggests.

2. You index a 20-page document as one single averaged vector, instead of chunking it. A user asks about a detail from page 15. Trace through why this system likely fails to retrieve the right document, even though the document actually contains the answer.

3. A reranker needs a first-stage retriever to supply its candidates. Explain why a reranker alone, with no retriever in front of it, cannot serve as a full search system on a million-document archive.

4. Two search systems each retrieve exactly one relevant document in their top three results for the same query, but system 1 places it first and system 2 places it third. Explain, using the ideas behind mean average precision, why system 1 scores higher, and roughly what that score difference reflects.

5. A RAG chatbot answers a factual question correctly, cites the right source, but also adds one speculative detail that is not actually in the retrieved document. Using the distinction between retrieval quality and generation quality, explain what went wrong and which stage of the pipeline is responsible.

6. A company wants a chatbot that can answer questions from both its HR wiki and its CRM data. Design, at a high level, which advanced RAG technique from this chapter fits this requirement, and explain why.
