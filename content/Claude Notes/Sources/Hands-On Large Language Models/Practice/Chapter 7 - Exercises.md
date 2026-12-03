---
title: "Chapter 7 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 7 - Exercises

Applied questions. Answers live in a separate file: [[Chapter 7 - Exercises - Answers]].

1. A teammate asks why `llm.invoke("Hi!")` returns an empty string when loading a raw LangChain `LlamaCpp` model directly. Diagnose the likely cause, and name the fix the chapter uses.

2. Compare a single chain against a chain with multiple prompts (title, character, story) for generating a short story. State one advantage of the multi-prompt version beyond matching the book's example.

3. A chatbot built with `ConversationBufferMemory` starts failing once conversations grow long. Diagnose the cause, and propose two different fixes from this chapter.

4. A support bot using `ConversationSummaryMemory` loses the exact dollar amount a customer mentioned earlier in a long conversation. Explain why this happens, and recommend a different memory type better suited to this use case.

5. Explain the Thought, Action, Observation loop in ReAct using a concrete example of your own choosing, different from the book's MacBook Pro example.

6. A team deploys an autonomous ReAct agent with no human review step. Identify the specific risk the chapter raises about this design, and propose one concrete mitigation.
