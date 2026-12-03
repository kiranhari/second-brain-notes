---
title: "Chapter 7 - Quiz - Answers"
tags: [book-notes, practice, quiz, answers]
---

# Chapter 7 - Quiz - Answers

Answer key and explanations for [[Chapter 7 - Quiz]].

## Medium

**M1. Correct: B.** Quantization reduces the number of bits used to store each parameter, trading precision for speed and lower VRAM use. A, C, and D describe unrelated concepts.

**M2. Correct: B.** Phi-3 needs its specific prompt template, and LangChain's raw `LlamaCpp` wrapper does not apply it automatically, unlike `transformers.pipeline`. A, C, and D are not the stated cause in the chapter.

**M3. Correct: B.** A chain connects an LLM with another component, most often a prompt template, memory, or another chain. A, C, and D describe unrelated pairings.

**M4. Correct: B.** The chapter states directly that these models are stateless and carry no memory of previous conversation. A, C, and D are false or unsupported claims.

**M5. Correct: C.** The full conversation history gets appended to every new prompt, so the prompt keeps growing until it exceeds the context window. A is false, buffer memory loses no information. B describes ConversationSummaryMemory. D is unrelated.

## Hard

**H1. Correct: B.** ConversationSummaryMemory keeps token cost low by summarizing rather than retaining full history, at the cost of potentially losing exact wording. A keeps full wording but grows unbounded. C removes useful functionality entirely. D does not solve the underlying token-growth problem at the prompt-engineering level the chapter addresses.

**H2. Correct: B.** The ReAct loop runs Thought, then Action, then Observation, so the preceding Thought step is what triggers the Action. A, C, and D misstate the mechanism.

**H3. Correct: B.** The book states directly that the small local model was not sufficient to follow the ReAct example's complex instructions reliably. A, C, and D are not reasons the book gives.

**H4. Correct: B.** Summarization paraphrases the conversation into main points, which can drop or alter an exact detail like a specific number. A, C, and D misstate how the memory type actually works.

## Very Hard

**V1. Correct: B.** The Community perspective section states that LangGraph's checkpointer and stateful graph model specifically solve `AgentExecutor`'s inability to pause and resume a run, a real gap in the book's own implementation. A, C, and D overstate or misstate what LangGraph changes.

**V2. Correct: B.** With `k=2`, only the last 2 turns stay in the window at any point, so by turn 6, turn 1's order number has long since fallen outside the retained window and is forgotten. A contradicts how windowed memory works. C describes summary memory, a different type. D invents an unsupported behavior.

**V3. Correct: B.** The chapter explicitly states that no human is in the loop checking each intermediate step, so a model's stated Thought is useful for debugging and understanding behavior, but it is still generated text, not a guaranteed accurate account of a correct process. A, C, and D overstate the guarantee ReAct's Thought step actually provides.
