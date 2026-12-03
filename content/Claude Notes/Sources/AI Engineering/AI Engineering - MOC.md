---
title: "AI Engineering — MOC"
tags: [moc, book-notes, ai-engineering]
---

# AI Engineering — MOC

*AI Engineering: Building Applications with Foundation Models* — Chip Huyen (O'Reilly, 2025). A technical reference on building applications on top of foundation models: foundation models themselves, evaluation, prompt engineering, RAG and agents, finetuning, dataset engineering, inference optimization, and production architecture. Source: user's uploaded PDF. Status: **complete** — all 10 chapters plus the Epilogue, each with original book figures, direct quotes, exercises, a tiered quiz, first-principles assignments, and flashcards.

## Chapters

- [[Chapter 1 - Introduction to Building AI Applications with Foundation Models]] — Why AI engineering exists: self-supervision scaled language models into foundation models, use-case patterns, the build-vs-prompt-first-then-adapt workflow, and the three-layer AI stack.
- [[Chapter 2 - Understanding Foundation Models]] — Training data curation, the transformer/attention mechanism and alternatives, scaling laws, post-training (SFT/RLHF), and sampling — the probabilistic root of both creativity and hallucination.
- [[Chapter 3 - Evaluation Methodology]] — Language modeling metrics (perplexity), exact evaluation (functional correctness, similarity), embeddings, AI-as-a-judge (and its biases), and comparative/ranking evaluation.
- [[Chapter 4 - Evaluate AI Systems]] — Evaluation-driven development, the four criteria buckets (domain capability, generation quality, instruction-following, cost/latency), model selection workflow, open-vs-proprietary tradeoffs, public benchmarks and contamination, and designing an evaluation pipeline.
- [[Chapter 5 - Prompt Engineering]] — In-context learning, prompt structure, context length/efficiency, best practices (clarity, decomposition, CoT), prompt tooling and versioning, and defensive prompt engineering against extraction/jailbreaking/injection.
- [[Chapter 6 - RAG and Agents]] — Retrieval algorithms (term-based and embedding-based), chunking and hybrid search, RAG beyond text, and the agentic pattern: tools, planning, reflection, memory, and failure-mode evaluation.
- [[Chapter 7 - Finetuning]] — Transfer learning, memory bottlenecks and quantization, PEFT/LoRA (and why it works), model merging, and the RAG-vs-finetuning decision framework ("finetuning is for form, RAG is for facts").
- [[Chapter 8 - Dataset Engineering]] — Data curation (quality, coverage, quantity), data augmentation and AI-powered synthesis, synthetic data's real limits (model collapse, superficial imitation), model distillation, and data processing (inspect, deduplicate, clean, format).
- [[Chapter 9 - Inference Optimization]] — Compute-bound vs. memory-bandwidth-bound workloads, latency/throughput/goodput/MFU/MBU metrics, AI accelerators, speculative/parallel decoding, KV cache optimization, batching, prompt caching, and parallelism strategies.
- [[Chapter 10 - AI Engineering Architecture and User Feedback]] — The five-step production architecture (context → guardrails → router/gateway → caching → agent patterns), monitoring and observability, orchestration, and designing a user-feedback system (and its biases/risks).
- [[Epilogue]] — The author's closing reflection: the book as a set of frameworks for asking better questions, not just supplying answers.

## How the book builds (dependency map)

```mermaid
flowchart TD
    C1["Ch1: Why AI engineering"] --> C2["Ch2: Foundation models\n(training, architecture, sampling)"]
    C2 --> C3["Ch3: Evaluation methods"]
    C3 --> C4["Ch4: Evaluating & selecting models"]
    C4 --> C5["Ch5: Prompt engineering"]
    C5 --> C6["Ch6: RAG and agents\n(context construction)"]
    C6 --> C7["Ch7: Finetuning\n(changes model weights)"]
    C7 --> C8["Ch8: Dataset engineering\n(data for finetuning)"]
    C8 --> C9["Ch9: Inference optimization\n(serving the result)"]
    C9 --> C10["Ch10: Architecture & feedback\n(assembling everything)"]
    C10 --> Epi["Epilogue"]

    C2 -.->|"post-training SFT/RLHF"| C7
    C3 -.->|"embeddings, similarity"| C6
    C3 -.->|"AI-judge biases"| C10
    C4 -.->|"evaluation pipeline"| C8
    C5 -.->|"prompt attacks"| C10
    C6 -.->|"agent tool-use data"| C8
    C7 -.->|"quantization"| C9
    C9 -.->|"KV cache, attention"| C2
```

Chapters 1-6 are prompt-based (no model weights touched); Chapter 7 is the pivot to techniques that do change weights; Chapter 8 supplies the data those techniques need; Chapter 9 makes the result affordable to serve; Chapter 10 assembles everything into one production system.

## Vault structure built from this source

```
Claude Notes/Sources/AI Engineering/
  Chapter 1 - Introduction to Building AI Applications with Foundation Models.md
  Chapter 2 - Understanding Foundation Models.md
  Chapter 3 - Evaluation Methodology.md
  Chapter 4 - Evaluate AI Systems.md
  Chapter 5 - Prompt Engineering.md
  Chapter 6 - RAG and Agents.md
  Chapter 7 - Finetuning.md
  Chapter 8 - Dataset Engineering.md
  Chapter 9 - Inference Optimization.md
  Chapter 10 - AI Engineering Architecture and User Feedback.md
  Epilogue.md
  AI Engineering - MOC.md                 ← this file
  AI Engineering - Canvas.canvas           ← skimmable visual board (chapter gist cards)
  AI Engineering - Cheat Sheet.md          ← one-page quick reference, all 10 chapters
  AI Engineering - Links.md                ← every external link used, by chapter
  Images/                                   ← 150+ original figures extracted from the book
  Examples/
    Chapter2-text-to-constrained-output-prompt.md
  Flashcards/
    AI Engineering - Flashcards.md          ← one running spaced-repetition deck, ~150 cards
  Practice/
    Chapter N - Exercises.md / - Answers.md             (×10 chapters)
    Chapter N - Quiz.md / - Answers.md                   (×10 chapters, Medium/Hard/Very Hard)
    Chapter N - First-Principles Assignments.md / - Answers.md   (×10 chapters)
```

## Study coverage overview

| Chapter | Original figures | Exercises | Quiz questions (M/H/VH) | First-principles assignments |
|---|---|---|---|---|
| 1 | 15 | 6 | 17 (6/5/4+2) | 3 |
| 2 | 26 | 6 | 17 (6/5/6) | 3 |
| 3 | 10 | 6 | 11 (6/5) | 3 |
| 4 | 10 | 6 | 15 (6/5/3) | 3 |
| 5 | 16 | 6 | 17 (6/5/3+3) | 3 |
| 6 | 15 | 6 | 11 (6/5) | 3 |
| 7 | 20 | 6 | 13 (6/5/2) | 3 |
| 8 | 7 | 6 | 11 (6/5) | 3 |
| 9 | 19 | 6 | 11 (6/5) | 3 |
| 10 | 21 | 6 | 11 (6/5) | 3 |

Total: ~159 original figures preserved, 60 exercises, ~134 quiz questions, 30 first-principles assignments, ~150 flashcards across the running deck — see [[AI Engineering - Flashcards]], [[AI Engineering - Cheat Sheet]], and [[AI Engineering - Links]] for the cross-chapter reference artifacts.

## Recurring themes across the book

- **Evaluation is the real bottleneck.** Named explicitly in Chapter 1, demonstrated in Chapters 3-4's depth, and recurring as the first step in Chapter 7's RAG-vs-finetuning decision and Chapter 10's whole observability section — nearly every chapter eventually returns to "how do you know this actually worked."
- **Prompt-based methods before weight-changing methods.** Chapters 1 and 5-7 repeatedly state the same ordering: exhaust prompting, then RAG, then finetuning — never skip straight to the most expensive option.
- **Everything probabilistic traces back to sampling (Chapter 2).** Hallucination, inconsistency, AI-judge unreliability, and even data-synthesis quality all connect back to the fact that foundation models sample rather than compute deterministically.
- **The biggest first-principles insight that recurred across chapters**: adaptation techniques (PEFT, RAG, prompting) all work because foundation models compress enormous capability into forms that are cheap to *redirect* — whether that's LoRA's low-rank intrinsic dimension (Ch7), RAG's selective retrieval instead of brute-force context (Ch6), or prompting's reliance on "unlocking" latent post-training capability (Ch2) — the recurring idea is that the hard, expensive work already happened during pre-training, and nearly every technique in this book is about cheaply pointing that capability somewhere specific.

## Open decisions consolidated across all chapters

- Whether to establish a standing "AI feature intake/evaluation criteria" template note in this vault (raised in Chapters 1 and 4).
- Whether to build a dedicated "Where Does This Go" Quick Reference note for recurring decision points this book raises repeatedly (RAG vs. finetuning, which evaluation method for which criterion, guardrail placement) — see Step 5 of the book-to-obsidian-notes skill.
- Cross-links to [[Hands-On Large Language Models - MOC|Hands-On Large Language Models]] flagged at the chapter level (tokenization/embeddings in Ch1-3, transformer internals in Ch2, RAG implementation in Ch6, finetuning code in Ch7) — worth adding bidirectionally once both MOCs exist side by side.
- Whether to build the Canvas board (built — see below) and, pending your answer, the Study Plan.

## Archived source material
No archived snapshot was needed for this source — the book was processed directly from your own uploaded PDF file, not fetched from a live URL (Step 1 Branch B's archiving concern doesn't apply here).

## Related
- Canvas: [[AI Engineering - Canvas]]
- Cheat Sheet: [[AI Engineering - Cheat Sheet]]
- Links: [[AI Engineering - Links]]
- Flashcards: [[AI Engineering - Flashcards]]
- Study Plan: not yet built — pending your goal/timeline/pace answers
- Sources index: [[Sources - Index]]
