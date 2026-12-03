---
title: "Chapter 7 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 7 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Chapter 7 - Quiz - Answers]].

## Medium

**M1.** What does quantization reduce?
A. The number of tokens in a prompt
B. The number of bits used to store each model parameter
C. The number of attention heads in a Transformer
D. The number of tools an agent can use

**M2.** What is the main reason a raw LangChain `LlamaCpp` model can return an empty string?
A. The GPU ran out of memory
B. The model never received its expected prompt template
C. The tokenizer failed to load
D. The model only accepts JSON input

**M3.** What does a LangChain "chain" connect?
A. Two separate GPUs
B. An LLM with another component, like a prompt template or memory
C. Two different tokenizers
D. A dataset with a dimensionality reduction method

**M4.** Why does an LLM forget a name given earlier in a conversation, with no memory added?
A. The model is too small
B. The model is stateless and carries no information between separate calls
C. The tokenizer removes names automatically
D. The model only remembers numbers, not names

**M5.** What is the main downside of `ConversationBufferMemory`?
A. It loses information immediately
B. It requires an extra LLM call for every turn
C. The prompt grows with every turn, eventually exceeding the context window
D. It only works with OpenAI models

## Hard

**H1.** A team needs a memory type that keeps token cost low across a very long conversation, and can tolerate some loss of exact wording from older turns. Which memory type fits best?
A. ConversationBufferMemory
B. ConversationSummaryMemory
C. No memory at all
D. A larger context window with no memory system

**H2.** In the ReAct loop, what triggers the "Action" step?
A. A fixed schedule set by the developer
B. The model's own preceding "Thought" about what to do next
C. A random selection among all available tools
D. The end of the conversation

**H3.** The book switches from its small local Phi-3 model to GPT-3.5 specifically for the ReAct agent example. What is the stated reason?
A. Phi-3 cannot run on a GPU
B. The small local model was not reliable enough to follow the complex, multi-step ReAct instruction format
C. GPT-3.5 is the only model LangChain supports
D. Phi-3 does not support English

**H4.** Why does `ConversationSummaryMemory` risk losing a specific detail like an exact dollar figure?
A. It deletes all numbers from the conversation
B. It compresses the conversation into a paraphrased summary, which can drop or alter specific wording
C. It only remembers the most recent turn
D. It requires the user to manually re-enter all numbers

## Very Hard

**V1.** Combine the chapter's own candor about agent risk with the Community perspective section. Why does the shift from `AgentExecutor` to LangGraph address a real limitation the book's own ReAct example has?
A. LangGraph removes the need for tools entirely
B. LangGraph's stateful, resumable execution addresses the inability to pause a multi-step agent run and resume it later, a limitation the book's `AgentExecutor`-based example has
C. LangGraph makes agents fully immune to incorrect tool use
D. LangGraph eliminates the need for an underlying LLM

**V2.** A system uses `ConversationBufferWindowMemory` with `k=2` for a customer-support bot. A customer states their order number in turn 1, then has 4 more unrelated exchanges before asking about that order again in turn 6. What happens, and why?
A. The bot still remembers the order number, since windowed memory never forgets anything
B. The bot has lost the order number, since the window only keeps the last 2 turns and turn 1 has long since fallen outside it
C. The bot automatically summarizes turn 1 instead of forgetting it
D. The bot will refuse to answer without the order number

**V3.** A researcher argues that ReAct's Thought step makes the agent's behavior fully transparent and auditable. Using the chapter's own stated risk about agent autonomy, what is the most defensible response?
A. The Thought step is a free, perfect record of the model's true internal computation, so the researcher is correct
B. The Thought step is generated text, not a verified log of ground truth, so it helps auditing but does not guarantee the reasoning or final answer is correct, since no human checks each step
C. The Thought step is irrelevant to understanding agent behavior
D. ReAct agents never need auditing, since they are always correct
