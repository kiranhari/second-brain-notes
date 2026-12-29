---
title: "Lecture 4 - Quiz"
tags: [practice, quiz, cs329z, lecture4]
---

# Lecture 4 — Quiz

No answers here — see [[Lecture 4 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what shape does the "lost in the middle" accuracy curve take as a function of the correct document's position in the retrieved sequence?
A. A straight line, declining steadily from first position to last
B. A U-shape — high accuracy at the top and bottom, low accuracy in the middle
C. A flat line — position has no measurable effect on accuracy
D. An inverted U — accuracy peaks in the middle and drops at both ends

**M2.** What are the two words the lecture highlights as central to its definition of a "tool" for LLM agents?
A. "Fast" and "cheap"
B. "External" and "function interface"
C. "Trained" and "validated"
D. "Physical" and "digital"

**M3.** In Toolformer's original setup, how many tools did the system have access to?
A. 5
B. 16
C. 1,600
D. 16,000

**M4.** What is the key architectural idea behind ToolkenGPT's approach to tool use?
A. It treats each tool as a learned embedding ("toolken") triggered during generation like any other token
B. It requires every tool call to be manually inserted by a human annotator
C. It only works with tools that return numeric values
D. It replaces the LLM entirely with a rule-based lookup table

**M5.** Per the lecture's three-generation framework, which interface generation is described as "written for humans" with the model needing to know the exact URL parameters and response shape?
A. Function calling
B. Model Context Protocol (MCP)
C. REST API
D. ToolkenGPT

## Hard

**H1.** A support agent is asked "What's the weather like on the moon?" and no weather tool actually covers non-Earth locations. According to the lecture's discussion of BFCL's test design, what is the behavior being tested for in this type of scenario, and what is it called?
A. Multiplication — testing whether the model can perform arithmetic within the tool call
B. Relevance detection — testing whether the model recognizes no available tool actually applies and responds accordingly
C. Parallel function calling — testing whether the model can call two tools simultaneously
D. State-based evaluation — testing whether the model remembers prior turns in the conversation

**H2.** Gorilla's evaluation method distinguishes a "hallucination" from an "error." Based on the lecture's description, which of the following best characterizes an "error" (as opposed to a hallucination)?
A. The model invents a tool name that does not exist anywhere in the real API database
B. The model calls a real, existing tool but supplies an argument that does not belong to that tool's schema
C. The model refuses to call any tool at all
D. The model's tool call times out due to a server outage

**H3.** In the Toolformer loss-filtering example from the lecture ("Pittsburgh is known by..."), the losses were: no API call = 2.5, API call with no answer = 2.1, API call with the answer ("Steel City") = 0.8. What is the resulting "usefulness" score, and what does it represent?
A. 2.5 − 0.8 = 1.7, representing the total loss reduction from any kind of tool interaction
B. 2.1 − 0.8 = 1.3, representing the loss improvement specifically attributable to the tool's returned answer, isolated from merely attempting a call
C. 0.8 − 2.1 = −1.3, representing a negative usefulness that should be discarded
D. 2.5 − 2.1 = 0.4, representing how much the model benefits merely from recognizing an API call is needed

**H4.** A company adopts function calling (JSON-schema tool descriptions) for ten different internal tools, then grows to two hundred tools. According to the lecture's own argument for moving toward MCP, what specific scaling problem does this growth create under the function-calling approach that MCP is designed to solve?
A. Function calling cannot represent numeric arguments, only strings
B. Each new or changed tool requires its own JSON schema to be written, maintained, and fed into every application's context individually, rather than being discoverable through one shared protocol
C. JSON schemas are not human-readable, making debugging impossible
D. Function calling requires retraining the base model from scratch for every new tool

**H5.** The lecture explains why ToolkenGPT performs far worse on multi-hop tool use (sequences of tool calls) than single-hop tool use. Which of the following best matches the two reasons given?
A. Multi-hop tasks require more GPU memory, and GPUs were scarce at the time
B. The combinatorial space of possible tool-call sequences grows quickly, and multi-hop ground-truth training examples are comparatively sparse
C. Multi-hop tool use was not supported by any existing tool APIs at the time
D. Multi-hop tasks always require human intervention, which the model cannot simulate

## Very Hard

**V1.** Consider a model-generated tool call that is syntactically well-formed, calls a real existing function with all the correct argument *names*, but passes a nonsensical value for one argument (e.g., `get_weather(city="Atlantis")`). Based on the lecture's description of AST-based (syntax-tree) matching and the boundary this note's first-principles breakdown draws out, how would Gorilla's AST-based evaluation most likely classify this call, and why is that classification potentially misleading?
A. It would classify this as a hallucination, because "Atlantis" does not exist as a real place
B. It would classify this as valid, because AST-based matching only checks structural correctness (function name and argument names/shape) against the schema, not the semantic correctness of argument values — so a structurally perfect but practically wrong call can pass
C. It would classify this as an error, because the argument type does not match the schema's expected type
D. AST-based matching cannot process this call at all and would throw a parsing exception

**V2.** A team wants to apply the lecture's three-generation framework (REST → function calling → MCP) to argue that MCP makes fine-tuning a model on a fixed set of tools (the Toolformer/ToolkenGPT/Gorilla lineage) entirely unnecessary going forward. Based on this note's first-principles breakdown of this exact claim, what is the strongest counterargument?
A. MCP is slower than function calling at runtime, so fine-tuning remains necessary purely for latency reasons
B. MCP only standardizes how tools describe and expose themselves (the interface problem); it does not solve the separate problem of a model judging *which* tool is relevant to a given task or recognizing when no tool applies — a problem Toolformer-lineage training specifically targets and that persists even with perfectly MCP-described tools
C. MCP cannot be used with any model larger than GPT-J, so fine-tuning is the only option for modern frontier models
D. Fine-tuning and MCP solve the exact same problem, so adopting MCP makes fine-tuned tool-selection training completely redundant with no remaining gap

**V3.** The lecture argues that pass-hat-k is a more appropriate metric than pass@k for evaluating multi-turn, tool-using agents. Suppose a tool-using agent scores 90% on pass@5 (succeeds at least once in 5 tries) but only 35% on pass-hat@5 (succeeds in all 5 tries). What does this gap most plausibly indicate about the agent, and why would a deployment decision based only on the pass@5 number be risky?
A. The gap indicates a bug in the evaluation harness, since pass@k and pass-hat@k should always be equal for a deterministic model
B. The gap indicates the agent is highly inconsistent — it can succeed, but not reliably on repeated identical attempts — so a real user who tries the task once (not five times) has a much lower realistic chance of success than the 90% figure suggests, meaning pass@5 alone would make the system look far more production-ready than it is
C. The gap indicates the agent is perfectly reliable, since any pass@5 score above 50% implies strong consistency
D. The gap is only possible if the evaluation used different test cases for pass@5 versus pass-hat@5
