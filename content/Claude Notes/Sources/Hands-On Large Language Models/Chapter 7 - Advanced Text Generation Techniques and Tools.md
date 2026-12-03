---
title: "Chapter 7: Advanced Text Generation Techniques and Tools"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 7
tags: [book-notes, llm, langchain, agents, memory, react]
status: done
---

# Chapter 7: Advanced Text Generation Techniques and Tools

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 7: "Advanced Text Generation Techniques and Tools." Source: user's uploaded PDF, pages 279 to 313.

> [!summary] One-line takeaway
> Without any fine-tuning, LangChain's chains, memory, and agents let a generative model hold a prompt template, remember a conversation, and choose its own tools through a Thought, Action, Observation loop called ReAct, turning a single stateless model call into a real system.

## Why this matters
Chapter 6 improved output through prompt wording alone. This chapter connects an LLM to external components (templates, memory, tools), building the plumbing that Chapter 8's retrieval-augmented systems sit on top of.

## Direct quotes from the source
> [!quote] On why these techniques matter together, not alone
> "Each of these techniques has significant strengths by themselves but their true value does not exist in isolation. It is when you combine all of these techniques that you get an LLM-based system with incredible performance."

> [!quote] On why models forget a conversation
> "The reason for this forgetful behavior is that these models are stateless—they have no memory of any previous conversation!"

> [!quote] On the trade-off between memory types
> "Often, it is a trade-off between speed, memory, and accuracy. Where ConversationBufferMemory is instant but hogs tokens, ConversationSummaryMemory is slow but frees up tokens to use."

> [!quote] On what an agent is
> "This idea is often called agents, systems that leverage a language model to determine which actions they should take and in what order."

> [!quote] On the risk of autonomous agent behavior
> "By creating this relatively autonomous behavior, we are not involved in the intermediate steps. As such, there is no human in the loop to judge the quality of the output or reasoning process."

## The chapter in full (so you never need to go back to the source)

### Loading a quantized model through LangChain
The chapter introduces LangChain, a framework built around modular, chainable components for LLM systems (newer frameworks it names: DSPy, Haystack). The worked example loads a GGUF (quantized) version of Phi-3 through `llama-cpp-python` and LangChain's `LlamaCpp` wrapper.

**Quantization**, covered here at an intuitive level (Chapter 12 goes deeper), reduces the number of bits used to store each parameter, trading some precision for speed and lower VRAM use, while keeping most of the original information. The book's own analogy: saying the time as "14:16" instead of "14:16 and 12 seconds" drops precision that rarely matters while keeping the part that does. The book moves from a 16-bit to an 8-bit Phi-3 variant, roughly halving memory needs, and recommends at least 4-bit quantization as a floor, since going lower (3-bit or 2-bit) causes a noticeable quality drop.

Calling `llm.invoke(...)` directly on the raw LangChain-loaded model returns an empty string, since Phi-3 needs its specific prompt template (the same `<s>`, `<|user|>`, `<|assistant|>`, `<|end|>` tokens from Chapter 1 and Chapter 6), and LangChain, unlike `transformers.pipeline`, does not apply this automatically. This gap is exactly what LangChain's "chains" solve.

### Chains: connecting a template, and connecting prompts
A **chain** connects an LLM with another component, most often just a prompt template. The book builds `PromptTemplate` with Phi-3's exact template, then creates a chain with `basic_chain = prompt | llm`, so future calls only need to supply the `input_prompt` variable, with no need to retype the full template each time.

A **chain with multiple prompts** splits a complex generation task into smaller, sequential subtasks, where each step's output becomes the next step's input. The book's worked example generates a story in three linked steps: a title (from a summary), a character description (from the summary and title), then the story itself (from summary, title, and character). Each step uses `LLMChain` with its own prompt and `output_key`, and the three link together as `title | character | story`. This needs more total model calls than one giant prompt, but it keeps each individual prompt simpler, and gives direct access to each intermediate component (for example extracting just the title) rather than only a single combined block of text.

### Memory: giving a stateless model a conversation history
Out of the box, an LLM remembers nothing between calls: tell it your name in one call, and the next call has no idea. The chapter covers two LangChain memory types that fix this, each trading differently between speed, token cost, and accuracy:

**ConversationBufferMemory.** Appends the entire raw conversation history to every new prompt. Simple, loses no information, but the prompt (and therefore the token cost and compute time) grows with every turn, and eventually hits the model's context limit.

**ConversationBufferWindowMemory.** Keeps only the last `k` conversation turns, capping prompt growth. The book demonstrates this directly: after 3 turns with `k=2`, the model still remembers a name given in turn 2 but has already lost an age given in turn 1, since that turn fell outside the retained window.

**ConversationSummaryMemory.** Instead of keeping raw turns, this asks a second LLM call to summarize the conversation so far, then feeds that running summary into the next prompt instead of the full history. This keeps the context small regardless of conversation length, but costs an extra model call per turn (summarization is slower), and risks losing a specific exact detail if the summarization step compresses it away or paraphrases it, since the book's own example shows the model inferring "what's 1 + 1?" back out of a summary that never stated the question verbatim.

The book frames the real choice as a three-way trade-off: ConversationBufferMemory is fast but token-hungry, ConversationBufferWindowMemory is a crude fix for token growth that discards older turns outright, and ConversationSummaryMemory controls token growth at the cost of an extra call and summarization quality becoming a dependency.

### Agents: letting the model choose its own actions
A **chain** follows a path the developer sets up in advance. An **agent** instead uses the LLM itself to decide what to do, and in what order, typically by choosing from a set of **tools** (a calculator, a web search, a weather API) that let it act on the world beyond generating text alone. The book's example: an LLM is bad at arithmetic on its own, but an agent that can call a calculator tool when it recognizes a math task performs far better.

**ReAct (Reasoning and Acting)** is the framework the book builds its agent on. It runs an iterating three-step loop:
1. **Thought**: the model reasons about what to do next, and why.
2. **Action**: based on that thought, the model triggers an external tool.
3. **Observation**: the model receives and reads the tool's result, typically as a short summary.

This cycle repeats until the model decides it has enough information to give a final answer. The book's worked example builds a ReAct agent with `create_react_agent` and `AgentExecutor`, equipped with a DuckDuckGo search tool and a calculator tool, and asks it to find a MacBook Pro's USD price and convert it to EUR. The agent correctly searches for the price, then calculates the conversion, producing a final combined answer with no further human input at each step.

The book is candid about the real risk here: running an agent this way removes a human from the loop of individual reasoning and tool-use steps, so nobody directly checks whether each intermediate step, or the final answer, is actually correct. The authors suggest concrete mitigations, for example having the agent also return its source URL, or asking it to self-check its own output at each step.

Note also a practical limitation the book names directly: the small, local Phi-3 model used throughout most of the chapter was not reliable enough to run this agent example well, so the book switches to GPT-3.5-turbo specifically for the ReAct agent, since following a complex, multi-step instruction format reliably needs a more capable model.

## Core concepts (quick-scan version)

| Concept | One-line definition | Chapter role |
|---|---|---|
| Quantization | Reducing the number of bits used to store a model's parameters, trading precision for speed and lower memory use | Used to load a GGUF Phi-3 variant |
| Chain | A connection between an LLM and another component, like a prompt template or memory | LangChain's core building block |
| Chain with multiple prompts | A sequence of chains, where one step's output feeds the next step's input | Used to generate a title, character, then story |
| ConversationBufferMemory | Appends the full raw conversation history to every new prompt | Loses no information, but grows unbounded |
| ConversationBufferWindowMemory | Keeps only the last `k` conversation turns | Caps growth, but discards older turns |
| ConversationSummaryMemory | Uses a second LLM call to summarize history into a running summary | Controls token growth, costs an extra call |
| Agent | A system where the LLM itself decides which actions or tools to use, and in what order | Goes beyond a fixed, developer-defined chain |
| Tool (agent context) | An external capability (search, calculator, API) an agent can call | What makes an agent able to act, not just generate text |
| ReAct | A Thought, Action, Observation loop that lets reasoning and acting inform each other | The framework behind the chapter's agent example |

## Explain it in plain words (the Feynman test)
Picture a very capable assistant who forgets everything the moment you stop talking to them, every single time. A **chain** is like handing that assistant a pre-filled form each time, so they do not need you to re-explain the whole task from scratch. **Memory** is like handing them your conversation notes before each new question, so they can act like they remember you, even though underneath they still start fresh every time. A full transcript is the most complete version of this (ConversationBufferMemory), keeping only your last couple of exchanges is a shorter version that drops older details (the windowed memory), and handing them a short summary instead of the full transcript is a third version that saves the assistant reading time but risks losing an exact detail in the summarizing (the summary memory).

An **agent** is a step further: instead of only answering from memory, this assistant can pick up a calculator or make a phone call when the question needs it, think out loud about what to do next, actually do it, look at what came back, and decide what to do after that, repeating until they are ready to give you a final answer. **ReAct** is just a name for that specific loop: think, act, look at the result, repeat.

## First-principles breakdown
The chapter's central claim: combining prompt templates, memory, and agentic tool use turns a single, stateless, text-in-text-out model call into a system capable of holding a conversation and acting on the world, with no fine-tuning needed.

**Ground truths this depends on.** First, an LLM call is a pure function of its input text. It carries no hidden state between calls on its own, so any apparent memory or persistence must come from text fed back into the prompt by something outside the model. Second, a model that only ever generates text cannot directly search the web or run a calculator. The only way for it to "act" is to generate text that some external system interprets as an instruction to run a real action, then feeds the result back in as more text. Third, every added piece of context (conversation history, a tool's returned result) competes for the same fixed context window, so any method of adding memory necessarily trades off against the token budget left over for everything else.

**What is backed by evidence versus asserted.** The claim that quantization keeps "most of the original information" while improving speed and memory is well-supported in general, and the book's own time-precision analogy captures the idea correctly, though the book is also honest that this has real, measurable limits (3-bit and 2-bit quantization cause a noticeable quality drop). The claim that ReAct's Thought-Action-Observation loop produces more reliable behavior than asking a model to act in one shot is demonstrated concretely in the chapter's own MacBook Pro example, but the chapter is careful not to claim the final answer is guaranteed correct, explicitly flagging that no human checks each intermediate step.

**A hidden assumption worth flagging.** The whole memory and agent architecture assumes the model reliably reads and acts on whatever gets placed back into its context, rather than ignoring it, as Chapter 6 already flagged can happen even with a plain instruction. An agent that misreads an observation, or a memory system that summarizes away a needed detail (as the chapter's own "what's 1+1" example shows happening, even if recovered correctly there), can silently produce a wrong answer that looks just as confident as a right one.

**A boundary condition.** The chapter states plainly that its small local model (Phi-3) could not reliably run the ReAct agent example, and a larger, more capable model (GPT-3.5) was needed instead. This points to a real boundary: agentic, multi-step tool-use reasoning needs more capability from the underlying model than a simple chain or memory setup does, so these techniques stay out of reach at some model sizes.

## Visual representation

![LangChain's modular, chainable components](../Hands-On%20Large%20Language%20Models/Images/Fig7-1-langchain-overview.png)
*Figure 7-1 (original figure from the book): LangChain as a framework of modular components that chain together into complex LLM systems.*

```mermaid
flowchart LR
    A[Prompt template] --> B[LLM]
    B --> C[Output]
    D[Memory] -.injects context into.-> A
```

![A sequential chain generating a title, then a character, then a story](../Hands-On%20Large%20Language%20Models/Images/Fig7-8-sequential-chain-story.png)
*Figure 7-8 (original figure from the book): the output of the title prompt feeds the character prompt, and both feed the final story prompt.*

![Summarizing conversation history instead of passing it in full](../Hands-On%20Large%20Language%20Models/Images/Fig7-12-conversation-summary-memory.png)
*Figure 7-12 (original figure from the book): a second LLM call summarizes the conversation history before it reaches the main prompt.*

![An agent choosing which tool to use for a given problem](../Hands-On%20Large%20Language%20Models/Images/Fig7-14-agent-tool-selection.png)
*Figure 7-14 (original figure from the book): giving an LLM the ability to choose its own tools produces more complex, accurate behavior than the model acting alone.*

![Two cycles of the Thought, Action, Observation loop](../Hands-On%20Large%20Language%20Models/Images/Fig7-16-react-cycle-example.png)
*Figure 7-16 (original figure from the book): the ReAct agent searches for a price, then calculates a currency conversion, across two Thought-Action-Observation cycles.*

```mermaid
flowchart TD
    A[Thought: what should I do next?] --> B[Action: call a tool]
    B --> C[Observation: read the tool's result]
    C -->|not enough information yet| A
    C -->|enough information| D[Final answer]
```

## Worked example: built directly in your vault
Saved a runnable script at [Examples/ch7_chain_and_memory.py](Examples/ch7_chain_and_memory.py). It builds a small local chain (prompt template plus a distilgpt2 model, with no API key needed) and a `ConversationBufferWindowMemory`-based chat loop, confirming the chain produces output and that memory correctly drops an older turn once the window limit is exceeded. It needs `pip install langchain langchain-community transformers torch`.

## Real-world implementation guide
1. Install `langchain`, `langchain-community`, `transformers`, and `torch`.
2. Run [Examples/ch7_chain_and_memory.py](Examples/ch7_chain_and_memory.py) to see a basic chain and a windowed-memory conversation in action locally, with no API key.
3. Pick a real, repeated task you do with an LLM (for example always asking it to summarize an article in the same style), and wrap it in a `PromptTemplate` plus chain, so you stop retyping the same instruction text each time.
4. If you build anything conversational, decide up front which memory trade-off fits: full history for short conversations, a windowed buffer for long but simple chats, or summary memory for long chats where exact wording of older turns matters less than the gist.
5. If you have access to an LLM API capable of reliable multi-step instruction-following, try LangChain's current agent tooling (see Community perspective below for what replaced the book's `create_react_agent`) with a calculator and search tool, on a task that genuinely needs both.

- [ ] Built a chain connecting a prompt template to a local model
- [ ] Ran a short conversation through at least one memory type and confirmed what it remembers and forgets
- [ ] Read through the chapter's ReAct example closely enough to explain each Thought, Action, Observation step in your own words

## What the source does not tell you: community perspective (2026)
- **The book's own `create_react_agent` and `AgentExecutor` are now deprecated in favor of LangGraph.** As of 2026, LangChain has moved its default agent runtime to LangGraph, which models an agent as a stateful graph with typed state and explicit, resumable execution, specifically to fix `AgentExecutor`'s inability to pause a run and resume it later. LangChain also replaced `create_react_agent()` with `create_tool_calling_agent()` as the simpler, modern default, since it works better with current models' native tool-calling support, instead of relying purely on the book's text-based Thought/Action/Observation parsing.
- **ReAct survives as a concept, not as the book's specific API.** The underlying idea in this chapter, a loop where the model reasons, acts through a tool, and observes the result before continuing, still underlies most agent frameworks in 2026. What changed is the implementation: the loop is now typically built into a model's native tool-calling interface and orchestrated by a stateful graph runtime, rather than parsed out of free-form text the way the book's prompt template does.
- **LangChain remains widely used, but now sits in a crowded field of specialized frameworks.** By 2026, competing frameworks (LangGraph, CrewAI, Microsoft Agent Framework, PydanticAI, Google ADK, the OpenAI Agents SDK) have each carved out a niche, for example CrewAI for role-based "crews" of agents, LlamaIndex for retrieval-heavy use cases. LangChain itself remains the most widely adopted general-purpose framework by ecosystem size, but the chapter's own code (using `create_react_agent` directly) reflects an approach the framework itself has since moved past. (See [Speakeasy, "Choosing an agent framework in 2026"](https://www.speakeasy.com/blog/ai-agent-framework-comparison) and [Aspirii, "LangChain in 2026: Is It Still the Go-To Agent Framework?"](https://aspirii.com/langchain-2026-review/).)

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The transferable principle from this chapter, independent of which specific framework or API survives: any system that gives an LLM memory or tool access is really just deciding what text gets fed back into the next prompt, and every design choice here is a trade-off between how much context that costs and how much capability or accuracy it buys back.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] Explain what a LangChain "chain" is, and why `basic_chain = prompt | llm` removes the need to retype a template.
- [ ] State the trade-off between ConversationBufferMemory, ConversationBufferWindowMemory, and ConversationSummaryMemory from memory.
- [ ] Explain the Thought, Action, Observation loop in ReAct, and why it needs a human-review strategy rather than full trust in the final answer.
- [ ] Set up a working local chain with memory, done via [Examples/ch7_chain_and_memory.py](Examples/ch7_chain_and_memory.py).

## Questions / things to decide for your own vault
- If you build an agent-based project later, will you start directly with LangGraph or a newer framework (per the Community perspective section), rather than the book's own, now-superseded `create_react_agent` approach?

## Practice
- Exercises: [[Chapter 7 - Exercises]], Answers: [[Chapter 7 - Exercises - Answers]]
- Quiz: [[Chapter 7 - Quiz]], Answers: [[Chapter 7 - Quiz - Answers]]
- First-principles assignments: [[Chapter 7 - First-Principles Assignments]], Answers: [[Chapter 7 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch7`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [Speakeasy: Choosing an agent framework in 2026](https://www.speakeasy.com/blog/ai-agent-framework-comparison)
- [Aspirii: LangChain in 2026, Is It Still the Go-To Agent Framework?](https://aspirii.com/langchain-2026-review/)

## Footnotes
Full chapter reference list, using the book's own numbering:
- Yao et al. (2022), "ReAct: Synergizing reasoning and acting in language models," arXiv:2210.03629

## Claude's pick: what matters most
- The memory trade-off table (speed versus token cost versus accuracy) is the single most reusable mental model in this chapter, since the same trade-off shows up in nearly every system that tries to give an LLM persistent state.
- The chapter's own honesty about agent risk, no human in the loop on intermediate steps, deserves to be taken as seriously as the capability it describes, especially given how quickly agent frameworks moved past this exact implementation (see Community perspective).
- The distinction between a chain (developer-defined path) and an agent (model-chosen path) is the cleanest way to reason about how much control you are giving up for how much flexibility you are gaining.

## Related
- Previous: [[Chapter 6 - Prompt Engineering]]
- Next: [[Chapter 8 - Semantic Search and Retrieval-Augmented Generation]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
