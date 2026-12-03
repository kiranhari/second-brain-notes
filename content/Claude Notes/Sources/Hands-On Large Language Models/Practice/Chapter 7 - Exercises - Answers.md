---
title: "Chapter 7 - Exercises - Answers"
tags: [book-notes, practice, exercises, answers]
---

# Chapter 7 - Exercises - Answers

Worked answers for [[Chapter 7 - Exercises]].

## 1. Empty output from a raw LangChain model
Phi-3 needs its own specific prompt template (`<s>`, `<|user|>`, `<|assistant|>`, `<|end|>`) to produce output. Unlike `transformers.pipeline`, LangChain's raw `LlamaCpp` wrapper does not apply this template automatically. Calling `invoke` with plain text sends the model a format it was never trained to respond to directly, producing an empty result. The chapter's fix: build a `PromptTemplate` with the exact expected template, and chain it to the LLM (`prompt | llm`), so every call gets properly formatted first.

## 2. Single chain versus a multi-prompt chain
Beyond matching the book's own example, the multi-prompt version gives direct access to each intermediate output, the title alone, the character description alone, without needing to parse them back out of one combined block of text. This matters whenever a downstream system needs just one piece (for example showing only the title in a user interface), since a single combined prompt needs extra parsing to extract it reliably.

## 3. A chatbot that fails on long conversations
`ConversationBufferMemory` appends the entire raw conversation history to every new prompt, so the prompt grows with every turn until it exceeds the model's context window. Two fixes from this chapter: switch to `ConversationBufferWindowMemory`, which keeps only the last `k` turns, capping growth at the cost of forgetting older turns, or switch to `ConversationSummaryMemory`, which uses a second LLM call to keep a running summary instead of the full history, at the cost of an extra call per turn and reliance on summarization quality.

## 4. A support bot losing an exact dollar amount
`ConversationSummaryMemory` compresses the conversation into a paraphrased summary rather than keeping exact wording, so a specific number mentioned earlier can get dropped or altered when the summarization model condenses the conversation. A better fit here is `ConversationBufferMemory` (if the conversation stays short enough to fit the context window) or `ConversationBufferWindowMemory` with a large enough `k` to keep the turn containing that dollar amount, since both preserve exact wording rather than a paraphrase.

## 5. A ReAct example of your own
Example: asking an agent "What is today's weather in Paris, and should I bring an umbrella?" Thought: "I need today's weather in Paris before I can answer." Action: call a weather API tool with the query "Paris weather today." Observation: the tool returns "60% chance of rain." Thought: "A 60% chance of rain means an umbrella is a good idea." Final answer: "There is a 60% chance of rain in Paris today. Bring an umbrella."

## 6. The risk of an unreviewed autonomous agent
The chapter raises the risk directly: with no human in the loop at each intermediate step, nobody checks whether a given thought, action, or observation is correct before the agent moves to the next step, so an early mistake can compound silently into a confidently wrong final answer. One concrete mitigation the chapter names: have the agent return its source (for example a URL it used), so a human can verify the claim afterward, or ask the agent to self-check its own output at each step before continuing.
