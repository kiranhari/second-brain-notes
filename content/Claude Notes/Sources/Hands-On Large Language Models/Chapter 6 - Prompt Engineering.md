---
title: "Chapter 6: Prompt Engineering"
book: "[[Hands-On Large Language Models - MOC|Hands-On Large Language Models]]"
chapter: 6
tags: [book-notes, llm, nlp, prompt-engineering, reasoning]
status: done
---

# Chapter 6: Prompt Engineering

> [!cite] Source reference
> *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Chapter 6: "Prompt Engineering." Source: user's uploaded PDF, pages 235 to 278.

> [!summary] One-line takeaway
> A prompt is a modular, iterative piece of text built from swappable components (instruction, context, format, persona, examples), and techniques like chain-of-thought, self-consistency, and tree-of-thought push a generative model toward step-by-step reasoning instead of an instant, unexamined answer.

## Why this matters
Chapters 1 through 5 worked mostly with representation models or with generative models used in a narrow role. This chapter teaches how to drive a generative model directly, through the prompt alone. Chapter 7 builds on this by chaining prompts together with memory and external tools.

## Direct quotes from the source
> [!quote] On what prompt engineering is for, beyond writing good prompts
> "Prompt engineering is more than designing effective prompts. It can be used as a tool to evaluate the output of a model as well as to design safeguards and safety mitigation methods."

> [!quote] On there being no perfect prompt
> "This is an iterative process of prompt optimization and requires experimentation. There is not and unlikely will ever be a perfect prompt design."

> [!quote] On why chain-of-thought helps
> "Adding this reasoning step allows the model to distribute more compute over the reasoning process. Instead of calculating the entire solution based on a few tokens, each additional token in this reasoning process allows the LLM to stabilize its output."

> [!quote] On whether LLM "reasoning" is true reasoning
> "We highlight 'resemble' as these models, at the time of writing, are generally considered to demonstrate this behavior through memorization of training data and pattern matching."

> [!quote] On specificity as a prompting technique
> "Instead of asking the LLM to 'Write a description for a product' ask it to 'Write a description for a product in less than two sentences and use a formal tone.'"

## The chapter in full (so you never need to go back to the source)

### Choosing and loading a model, and controlling its output
The chapter opens by picking a text generation model. The authors favor open source models for flexibility and cost, even though proprietary models often perform better, and recommend starting small, continuing with Phi-3-mini (3.8 billion parameters, runnable on 8GB of VRAM), since scaling up later tends to go more smoothly than scaling down.

Loading the model uses the same `AutoModelForCausalLM`, `AutoTokenizer`, and `pipeline` pattern from earlier chapters. New in this chapter: looking under the hood at `apply_chat_template()`, which converts a list of role and content messages into the exact text format, with special tokens like `<|user|>`, `<|assistant|>`, and `<|end|>`, that the model saw during its own training.

Beyond prompt wording, two sampling parameters shape the output directly:

**Temperature.** Controls how much weight less-probable tokens get. A temperature of 0 always picks the single most likely token, giving the same output every run. A higher temperature (for example 0.8) increases the chance of less probable tokens, giving more varied, creative output. A lower temperature (for example 0.2) gives more consistent, deterministic output.

**top_p (nucleus sampling)** and **top_k**. `top_p` restricts token choice to the smallest set of tokens whose combined probability reaches a threshold (for example 0.1 considers only enough top tokens to reach 10% cumulative probability). `top_k` instead restricts choice to a fixed number of top tokens (for example the 100 most probable). The book gives a table of use-case settings: high temperature and top_p for brainstorming, low and low for email generation, high and low for creative writing that still stays coherent, low and high for translation.

### The basic ingredients of a prompt
A prompt needs no more than a few words to get a generation out of the model, but a bare, unstructured prompt only completes a sentence. Getting a model to do a specific task needs more structure. The book builds this up piece by piece:
1. **Instruction plus data**: the task itself, plus the text it applies to.
2. **Output indicators**: text like "Sentiment:" that primes the model toward a specific output shape (for example only "positive" or "negative"), even when the model never saw that exact format during training.

This is called **instruction-based prompting**, and it covers common use cases: supervised classification, generation, summarization, and more, each needing its own instruction phrasing.

Three techniques improve instruction-based prompts generally:
- **Specificity.** State constraints directly (length, tone, format) rather than leaving the model to guess.
- **Reducing hallucination.** Ask the model to say "I don't know" rather than confidently invent an answer when it lacks the information.
- **Order.** Models tend to focus on information at the start (primacy effect) or end (recency effect) of a prompt, and long prompts can lose information placed in the middle, so put the instruction at the start or end.

### Advanced prompt engineering: more components, built iteratively
A prompt can grow to include a **persona** (the role the model plays, for example "You are an expert in astrophysics"), **context** (why the task matters), a specified **format**, an **audience** (for example ELI5 for a 5-year-old-level explanation), a **tone**, plus the core **instruction** and **data**. The book builds a six-component research-summary prompt as a worked example, and stresses building it up piece by piece, testing the effect of each addition or removal, since prompting stays an iterative, experimental process with no fixed recipe.

### In-context learning: showing, not just describing
Rather than only describing the task, you can show the model examples of the exact input-output pattern you want. This is **in-context learning**: zero-shot (no examples), one-shot (one example), or few-shot (two or more examples). The book's worked example teaches the model a made-up word, "screeg," through one example ("Gigamuru"), and the model then correctly uses "screeg" in a new sentence. This technique still depends on the model choosing to follow the pattern. A model can still ignore the instruction through random sampling.

### Chain prompting: splitting the problem across prompts, not within one
Instead of cramming every requirement into a single prompt, chain prompting splits a task into a sequence, where each prompt's output feeds the next prompt's input. The book's worked example: generate a product name and slogan first, then feed that output into a second prompt that writes a sales pitch. This lets each step use different generation parameters (for example a short output for the name, a longer one for the pitch), and supports further patterns: response validation (asking the model to double-check its own earlier output), parallel prompts merged afterward, and structured long-form writing (summary, then characters, then story beats, then dialogue).

### Reasoning with generative models
The chapter frames human reasoning using Kahneman's system 1 (fast, automatic, intuitive) and system 2 (slow, deliberate, self-reflective) distinction. Plain next-token generation resembles system 1. The following techniques try to make a generative model behave more like system 2, while the authors explicitly flag that this behavior resembles reasoning through pattern matching and memorization of training data, not necessarily reasoning in the human sense.

**Chain-of-thought.** Shows the model worked examples that reason step by step before giving a final answer (for example solving an arithmetic word problem by working through intermediate sums), rather than jumping straight to the answer. This spreads computation across more generated tokens, which the book states helps the model's output stabilize, and it helps most on tasks with real complexity, like math word problems. **Zero-shot chain-of-thought** gets a similar effect with no worked examples at all, just by appending a phrase like "Let's think step-by-step" to the prompt.

**Self-consistency.** Runs the exact same prompt multiple times (varying temperature and top_p for diversity) and takes the majority answer, to counteract the randomness that sampling introduces. This can improve accuracy, but it costs roughly n times the compute and time for n samples.

**Tree-of-thought.** Extends chain-of-thought by exploring multiple candidate reasoning paths at each step, voting on the most promising ones, and pruning the rest, rather than committing to one linear chain. A simplified, single-prompt version asks the model to simulate a discussion between several "experts" who check each other's work and drop out if they find an error, producing much of tree-of-thought's benefit without needing multiple separate model calls.

### Output verification
Production systems need the model's output to be valid, not just plausible. The chapter names four reasons to verify or constrain output: a need for **structured output** (for example JSON), a need for genuinely **valid output** (the model sticking to an allowed set of choices), **ethics** (avoiding profanity, personal data, bias), and **accuracy** (avoiding hallucinated facts).

Three ways to control output, with the third, fine-tuning, deferred to Chapter 12:
1. **Examples (few-shot for structure).** Showing the model one example of the exact output structure wanted (a specific JSON schema, say) tends to produce far more reliable structured output than asking in plain language with no example, though the model can still ignore the suggested format.
2. **Grammar (constrained sampling).** Rather than validating output after the fact, this restricts the token sampling process itself so the model can only produce tokens that fit a defined grammar, for example a JSON schema, or exactly one of three allowed labels ("positive," "negative," "neutral"). The book demonstrates this with `llama-cpp-python` loading a GGUF (quantized) version of Phi-3 and setting `response_format={"type": "json_object"}`, producing output that parses as valid JSON every time.

## Core concepts (quick-scan version)

| Concept | One-line definition | Chapter role |
|---|---|---|
| Temperature | A sampling parameter that controls how much weight less-probable tokens get | Lower is more deterministic, higher is more varied |
| top_p (nucleus sampling) | Restricts token choice to the smallest set reaching a cumulative probability threshold | Lower is more focused, higher allows more tokens |
| top_k | Restricts token choice to a fixed number of top tokens | An alternative or complement to top_p |
| Instruction-based prompting | Prompting built around a specific task or question, not free-form chat | The chapter's core prompting pattern |
| In-context learning | Giving the model examples of the input-output pattern wanted, instead of only describing it | Zero-shot, one-shot, few-shot |
| Chain prompting | Splitting a task across multiple prompts, feeding one's output into the next | Used for multi-stage generation tasks |
| Chain-of-thought | Prompting the model to show step-by-step reasoning before its final answer | Helps most on complex, multi-step tasks |
| Zero-shot chain-of-thought | Chain-of-thought triggered by a phrase like "Let's think step-by-step," with no worked examples | A lighter-weight version of chain-of-thought |
| Self-consistency | Sampling the same prompt multiple times and taking the majority answer | Trades compute for more reliable answers |
| Tree-of-thought | Exploring and voting on multiple reasoning paths at each step, not just one linear chain | A further extension of chain-of-thought |
| Grammar (constrained sampling) | Restricting which tokens a model can generate next, enforcing a format during generation itself | The strongest form of output control covered here |

## Explain it in plain words (the Feynman test)
Picture asking a very capable but very literal assistant to do a task. If you say only "write something," you get something, but probably not what you wanted. If you say "write a two-sentence, formal product description," you get much closer to what you wanted. That is prompt engineering: giving the assistant exactly the right amount of detail, structure, and examples, so it lands on what you actually meant.

Now picture asking that same assistant a tricky math question. If you ask for just the final number, it can blurt out a wrong guess. If you instead say "show your work, step by step," it slows down, works through the problem piece by piece, and tends to land on the right answer more often. That is chain-of-thought. Asking the question several times and going with the most common answer, instead of trusting the first try, is self-consistency. Having several "assistants" check each other's work and call out mistakes along the way, instead of relying on just one, is tree-of-thought.

Finally, picture asking for an answer in one of exactly three categories. If you only ask nicely, the assistant can improvise a fourth. If instead you physically hand it only three labeled cards to pick from, it can only ever hand one of those three back to you. That last version is grammar-constrained sampling, controlling the choice at the moment it happens, not fixing a mistake after the fact.

## First-principles breakdown
The chapter's central claim: step-by-step reasoning techniques (chain-of-thought, self-consistency, tree-of-thought) improve a generative model's output on complex tasks because they let the model spread computation across more generated tokens before committing to a final answer.

**Ground truths this depends on.** First, a generative model computes a roughly fixed amount of processing per generated token. Asking directly for a final answer limits the model to whatever a small number of tokens can compute. Forcing intermediate tokens to appear first gives the model strictly more total computation before it must commit. Second, each generated token conditions on every token generated before it, so an intermediate correct sub-result, once generated, becomes available context the model can build on for the next step, the same way a person writing down a sub-total while doing long division does not have to hold that number in their head.

**What is backed by evidence versus asserted.** The "more tokens before the answer equals more compute, equals better results on complex tasks" claim is a real property of how these models generate text, not merely a rhetorical frame, and the book's own worked math examples support it directly: the model gets the apple-counting problem right with chain-of-thought and also right with zero-shot chain-of-thought. The chapter is more careful, and correctly so, about calling this "reasoning": it explicitly flags that current models are generally considered to produce this behavior through memorization and pattern matching, not whatever "reasoning" means for a human. That caveat is not just politeness. It matters for how far you should expect these techniques to generalize beyond problems that resemble patterns in the training data.

**A hidden assumption worth flagging.** Chain-of-thought's apparent benefit assumes the model's intermediate "thoughts" are even causally linked to the final answer, rather than being a stylistically plausible but post hoc explanation the model generates alongside an answer it reaches anyway. The book does not test this distinction directly. As the Community perspective section below shows, later research measured this gap directly, and found it narrower, and more model-dependent, than the chapter's presentation alone suggests.

**A boundary condition.** Self-consistency and tree-of-thought both trade compute for reliability, in the most literal sense: self-consistency costs roughly n times as much compute for n samples, as the book states directly. This trade-off only makes sense when the cost of a wrong answer clearly outweighs the cost of running the model several extra times. For a low-stakes, high-volume use case, this trade can fail to pay for itself.

## Visual representation

![Building up a complex, multi-component prompt](../Hands-On%20Large%20Language%20Models/Images/Fig6-11-complex-prompt-components.png)
*Figure 6-11 (original figure from the book): a complex prompt built from persona, instruction, context, format, audience, tone, and data components.*

```mermaid
flowchart LR
    A[Instruction] --> E[Full prompt]
    B[Context] --> E
    C[Format] --> E
    D[Persona, audience, tone] --> E
    F[Data] --> E
    E --> G[Generated output]
```

![Chain-of-thought prompting with worked reasoning examples](../Hands-On%20Large%20Language%20Models/Images/Fig6-15-chain-of-thought-prompting.png)
*Figure 6-15 (original figure from the book): reasoning examples in the prompt persuade the model to show its own reasoning before answering.*

```mermaid
flowchart TB
    A[Prompt with reasoning examples] --> B[Model generates\nstep-by-step thoughts]
    B --> C[Model generates\nfinal answer]
```

![Self-consistency: sampling multiple reasoning paths and voting](../Hands-On%20Large%20Language%20Models/Images/Fig6-17-self-consistency-voting.png)
*Figure 6-17 (original figure from the book): the same prompt run multiple times, with the majority answer kept as the final result.*

![Tree-of-thought: exploring and pruning multiple reasoning branches](../Hands-On%20Large%20Language%20Models/Images/Fig6-18-tree-of-thought.png)
*Figure 6-18 (original figure from the book): intermediate thoughts are generated, rated, kept, or pruned at each step of a tree-structured search.*

![Grammar-constrained sampling restricts valid next tokens](../Hands-On%20Large%20Language%20Models/Images/Fig6-21-grammar-constrained-sampling.png)
*Figure 6-21 (original figure from the book): token sampling constrained to only three allowed labels, "positive," "neutral," and "negative."*

## Worked example: built directly in your vault
Saved a runnable script at [Examples/ch6_prompting_techniques.py](Examples/ch6_prompting_techniques.py). It runs a small local model through four of the chapter's patterns: a plain instruction prompt, zero-shot chain-of-thought, one-shot in-context learning, and a temperature comparison, confirming each produces non-empty, differing output. Needs `pip install transformers torch accelerate`.

## Real-world implementation guide
1. Install `transformers`, `torch`, and `accelerate`, or reuse the environment from Chapter 1.
2. Run [Examples/ch6_prompting_techniques.py](Examples/ch6_prompting_techniques.py) to see the same prompt behave differently under plain instruction, zero-shot chain-of-thought, and a worked in-context example.
3. Take a real task of your own (a question you normally ask an LLM for), and build its prompt up piece by piece, the way the chapter's six-component example does, testing the effect of each added component (persona, context, format, audience, tone).
4. On a task with a numeric or multi-step answer, compare a plain instruction prompt against a zero-shot chain-of-thought version ("Let's think step-by-step") on the exact same question, and judge whether you still see the benefit the chapter describes, keeping the Community perspective's caveat about reasoning models in mind.
5. If you need structured output (for example JSON) from a model, try the one-shot format-example approach first, since it needs no extra library, before reaching for a constrained-sampling tool.

- [ ] Built a multi-component prompt piece by piece and compared outputs
- [ ] Compared a plain-instruction prompt against zero-shot chain-of-thought on a multi-step question
- [ ] Got valid, parseable structured output (for example JSON) from a local model using a one-shot format example

## What the source does not tell you: community perspective (2026)
- **Chain-of-thought's benefit on dedicated reasoning models has shrunk close to zero.** By 2026, dedicated reasoning models (GPT-5-class, Claude's extended thinking mode, Gemini deep think, DeepSeek R1) internalize step-by-step reasoning as part of how they generate by default, rather than needing it coaxed out through prompt phrasing. Research from Wharton's Prompting Science Report found explicit chain-of-thought prompting gave only marginal gains (roughly 3 percent) on these reasoning models, while adding 20 to 80 percent more response time, a cost the gain rarely justifies.
- **Chain-of-thought still helps on smaller or non-reasoning models, and for a different reason: auditability.** The same 2026 research line finds real, if modest, average gains from chain-of-thought specifically on models with no built-in reasoning mode, and flags that chain-of-thought can also increase variability, occasionally causing an error on a question the model would otherwise answer correctly. A separate, often-cited reason to keep using it: a visible reasoning trace lets a human audit how an answer was reached, which matters independent of whether the trace improves accuracy at all.
- **Recent research also undercuts the idea that chain-of-thought's worked examples are what provide its benefit.** A 2026 paper found that strong models already reason well under plain zero-shot chain-of-thought, and that the real role of few-shot chain-of-thought examples is mainly to align the model's output format with what the user expects, not to improve the underlying reasoning quality itself. This directly updates the hidden-assumption point raised in the First-principles breakdown above, that the link between a model's stated "thoughts" and its real internal process is looser than the chapter's presentation implies. (See [Wharton Generative AI Labs, "The Decreasing Value of Chain of Thought in Prompting"](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/) and [arXiv, "Revisiting Chain-of-Thought Prompting: Zero-shot Can Be Stronger than Few-shot"](https://arxiv.org/html/2506.14641v3).)

## Deeper commentary: how this applies to your setup specifically
You stated this is general LLM and NLP learning rather than a specific project. The one habit worth carrying forward from this chapter: treat every prompt as a first draft in an experiment, not a final answer, and change one component at a time so you can tell which change actually caused a difference in output.

## In your own words (fill this in yourself)
Before you move on, write 2 to 4 sentences here that summarize this chapter from memory, without looking back at the sections above.

## Practical / actionable takeaways
- [ ] State the difference between temperature and top_p from memory.
- [ ] Name the six advanced prompt components (persona, instruction, context, format, audience, tone) and what each one controls.
- [ ] Explain chain-of-thought, self-consistency, and tree-of-thought, and how each one trades compute for improved output.
- [ ] Get working structured (JSON) output from a local model, using either a one-shot format example or a grammar-constrained library.

## Questions / things to decide for your own vault
- Do you mainly use a dedicated reasoning-capable model day to day, where explicit chain-of-thought prompting adds little per the Community perspective research, or a smaller or non-reasoning model, where it still helps?

## Practice
- Exercises: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Exercises]], Answers: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Exercises - Answers]]
- Quiz: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Quiz]], Answers: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Quiz - Answers]]
- First-principles assignments: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - First-Principles Assignments]], Answers: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - First-Principles Assignments - Answers]]
- Flashcards for this chapter sit in the source-wide deck, tagged `#flashcards/hands-on-llm/ch6`. See [[Hands-On Large Language Models - Flashcards]]

## Sources (external, beyond the original material)
- [Wharton Generative AI Labs: The Decreasing Value of Chain of Thought in Prompting](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/)
- [arXiv: Revisiting Chain-of-Thought Prompting, Zero-shot Can Be Stronger than Few-shot](https://arxiv.org/html/2506.14641v3)

## Footnotes
Full chapter reference list, using the book's own numbering:
- Liu et al. (2023), "Lost in the middle: How language models use long contexts," arXiv:2307.03172
- Li et al. (2023), "EmotionPrompt: Leveraging psychology for large language models enhancement via emotional stimulus," arXiv:2307.11760
- Brown et al. (2020), "Language models are few-shot learners," NeurIPS 33
- Kahneman (2011), *Thinking, Fast and Slow*, Macmillan
- Wei et al. (2022), "Chain-of-thought prompting elicits reasoning in large language models," NeurIPS 35
- Kojima et al. (2022), "Large language models are zero-shot reasoners," NeurIPS 35
- Yang et al. (2023), "Large language models as optimizers," arXiv:2309.03409
- Wang et al. (2022), "Self-consistency improves chain of thought reasoning in language models," arXiv:2203.11171
- Yao et al. (2023), "Tree of thoughts: Deliberate problem solving with large language models," arXiv:2305.10601
- "Using tree-of-thought prompting to boost ChatGPT's reasoning"

## Claude's pick: what matters most
- Treating a prompt as a set of modular, swappable components, rather than one block of text you either get right or do not, is the single most durable habit this chapter teaches.
- The distinction the authors draw between "resembles reasoning" and "is reasoning" is worth holding onto specifically, since it shapes how much trust you place in a model's stated reasoning trace as a genuine explanation of how it reached an answer.
- Grammar-constrained sampling (restricting what the model can generate at the token level) is a stronger guarantee than every other technique in this chapter, since it changes what the model can produce, not just what it tends to produce.

## Related
- Previous: [[Chapter 5 - Text Clustering and Topic Modeling]]
- Next: [[Chapter 7 - Advanced Text Generation Techniques and Tools]]
- MOC: [[Hands-On Large Language Models - MOC]]
- Cheat Sheet: [[Hands-On Large Language Models - Cheat Sheet]]
