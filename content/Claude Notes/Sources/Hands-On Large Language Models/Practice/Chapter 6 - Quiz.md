---
title: "Chapter 6 - Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 6 - Quiz

Multiple choice. No answers here. Answers and explanations: [[Claude Notes/Sources/Hands-On Large Language Models/Practice/Chapter 6 - Quiz - Answers]].

## Medium

**M1.** What does setting `temperature=0` do to a model's output?
A. It makes the model refuse to answer
B. It always selects the single most probable next token, giving deterministic output
C. It disables the tokenizer
D. It forces the model to use grammar-constrained sampling

**M2.** What is `top_p` (nucleus sampling)?
A. A setting that restricts token choice to the smallest set reaching a cumulative probability threshold
B. A setting that controls how many GPUs run the model
C. A method for converting output into JSON
D. A synonym for chain-of-thought prompting

**M3.** What are the two basic components the chapter builds a prompt from, before adding output indicators?
A. Persona and tone
B. Instruction and data
C. Context and audience
D. Format and grammar

**M4.** What is few-shot prompting?
A. Giving the model two or more examples of the input-output pattern wanted
B. Running the same prompt multiple times and voting
C. Restricting token sampling to a fixed grammar
D. Asking the model to generate code

**M5.** What is chain prompting?
A. Running the same prompt multiple times for diversity
B. Splitting a task across multiple prompts, where one prompt's output feeds the next prompt's input
C. Adding chain-of-thought reasoning examples to a single prompt
D. Constraining token sampling with a grammar

## Hard

**H1.** A developer needs a model's sentiment classification output to always be exactly one of three words, with no exceptions. Which technique from this chapter gives the strongest guarantee?
A. Specificity in prompt wording
B. One-shot examples of the expected format
C. Grammar-constrained sampling
D. Raising the temperature

**H2.** Why does chain-of-thought tend to help most on complex, multi-step tasks like math word problems, according to the chapter's own explanation?
A. It makes the model's vocabulary larger
B. It spreads computation across more generated tokens before the model commits to a final answer
C. It disables sampling entirely
D. It reduces the number of tokens the model needs to generate

**H3.** A team runs self-consistency with 10 samples per question. What is the most direct trade-off they are making?
A. Lower accuracy for lower cost
B. Roughly 10 times the compute and time, for a chance at a more reliable answer through majority voting
C. No trade-off, since self-consistency is free
D. Lower accuracy for the same cost

**H4.** Why does the book recommend starting with a small foundation model like Phi-3-mini rather than a much larger one?
A. Small models are always more accurate
B. Scaling up later tends to go more smoothly than scaling down, and a small model fits modest hardware
C. Large models cannot run with prompt engineering
D. Small models do not need a tokenizer

## Very Hard

**V1.** A researcher claims chain-of-thought's worked examples prove the model is reasoning the way a human does. Using the chapter's own framing of system 1 versus system 2 thinking, and its explicit caveat about "resembles reasoning," what is the most defensible position?
A. The claim is fully correct, since the output looks like step-by-step reasoning
B. The behavior resembles system 2 style reasoning in its output pattern, but the chapter attributes it to pattern matching and memorization, not necessarily genuine reasoning
C. LLMs can only perform system 1 thinking and never anything resembling system 2
D. The chapter asserts LLMs definitely reason exactly like humans

**V2.** Combine the chapter's self-consistency explanation with the Community perspective section on reasoning models. Why does self-consistency's benefit shrink on a 2026-era dedicated reasoning model, compared to the non-reasoning model the book uses?
A. Reasoning models already spend extra computation internally before answering, narrowing the gap that sampling-and-voting is meant to close
B. Reasoning models cannot be sampled multiple times at all
C. Self-consistency only works on encoder-only models
D. Reasoning models do not support temperature settings

**V3.** A one-shot example successfully teaches a model to use a made-up word in a new sentence. Based on the chapter's explanation of in-context learning and sampling, why can the exact same one-shot example still fail on a different, harder prompt?
A. One-shot examples always fail on harder prompts
B. Sampling still selects from a probability distribution, so a harder prompt's correct continuation can carry a lower probability and lose out to another token
C. The tokenizer changes between prompts
D. In-context learning only works with exactly one example, never zero or multiple
