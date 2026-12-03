---
title: "Hands-On Large Language Models - MOC"
tags: [moc, book-notes]
---

# Hands-On Large Language Models: MOC

Map of content for *Hands-On Large Language Models: Language Understanding and Generation* (Jay Alammar and Maarten Grootendorst, O'Reilly, 2024). Complete: all 12 chapters, each with original book figures, a runnable example, exercises, a tiered quiz, first-principles assignments, and flashcards. Cheat Sheet, Links note, MOC, and Canvas are built. Study Plan is not yet built, pending your goal, timeline, and pace.

## Part I: Understanding Language Models
- [[Chapter 1 - An Introduction to Large Language Models]]: the history from bag-of-words to the Transformer, and the representation-versus-generative split.
- [[Chapter 2 - Tokens and Embeddings]]: how tokenizers split text, and what token, contextualized, and text embeddings each represent.
- [[Chapter 3 - Looking Inside Large Language Models]]: the forward pass, attention internals, and efficiency tricks like the KV cache and RoPE.

## Part II: Using Pretrained Language Models
- [[Chapter 4 - Text Classification]]: classification across the full label-availability spectrum, from fine-tuned models to zero-shot prompting.
- [[Chapter 5 - Text Clustering and Topic Modeling]]: the embed-reduce-cluster pipeline, and BERTopic's modular topic labeling.
- [[Chapter 6 - Prompt Engineering]]: prompt structure, sampling parameters, and reasoning techniques like chain-of-thought.
- [[Chapter 7 - Advanced Text Generation Techniques and Tools]]: LangChain chains, memory, and the ReAct agent loop.
- [[Chapter 8 - Semantic Search and Retrieval-Augmented Generation]]: dense retrieval, reranking, and grounding generation in retrieved evidence.
- [[Chapter 9 - Multimodal Large Language Models]]: CLIP's shared embedding space and BLIP-2's frozen-model bridge.

## Part III: Training and Fine-Tuning Language Models
- [[Chapter 10 - Creating Text Embedding Models]]: contrastive learning, loss functions, and training SBERT-style embedding models.
- [[Chapter 11 - Fine-Tuning Representation Models for Classification]]: full fine-tuning, layer freezing, SetFit, and named-entity recognition.
- [[Chapter 12 - Fine-Tuning Generation Models]]: the pretrain, SFT, preference-tuning pipeline, plus LoRA, QLoRA, PPO, and DPO.

## How the chapters build on each other

```mermaid
flowchart TD
    C1[Ch1: History and\nrepresentation vs generative] --> C2[Ch2: Tokens\nand embeddings]
    C2 --> C3[Ch3: Inside the\nTransformer]
    C3 --> C4[Ch4: Text\nclassification]
    C3 --> C5[Ch5: Clustering and\ntopic modeling]
    C4 --> C6[Ch6: Prompt\nengineering]
    C6 --> C7[Ch7: Chains,\nmemory, agents]
    C2 --> C8[Ch8: Semantic search\nand RAG]
    C7 --> C8
    C3 --> C9[Ch9: Multimodal\nLLMs]
    C2 --> C10[Ch10: Creating\nembedding models]
    C10 --> C8
    C4 --> C11[Ch11: Fine-tuning\nfor classification]
    C10 --> C11
    C6 --> C12[Ch12: Fine-tuning\ngeneration models]
    C11 --> C12
```

## Vault structure built from this source

```
Claude Notes/Sources/Hands-On Large Language Models/
  Chapter 1 - An Introduction to Large Language Models.md ... Chapter 12 - Fine-Tuning Generation Models.md
  Hands-On Large Language Models - MOC.md               (this file)
  Hands-On Large Language Models - Cheat Sheet.md        (every term, by chapter, plus a goal-to-technique table)
  Hands-On Large Language Models - Links.md              (every external link, by chapter)
  Hands-On Large Language Models - Canvas.canvas          (curated visual board)
  Examples/            12 runnable scripts, one per chapter
  Images/               54 original figures extracted from the book
  Practice/             72 files: Exercises, Quiz, First-Principles Assignments, each with a separate Answers file, per chapter
  Flashcards/
    Hands-On Large Language Models - Flashcards.md        (one running deck, all 12 chapters, Obsidian Spaced Repetition syntax)
```

## Study coverage overview

| Chapter | Exercises | Quiz questions | First-principles assignments | Flashcards |
|---|---|---|---|---|
| 1 | 6 | 12 | 5 | 26 |
| 2-12 | 3-6 each | roughly 12-19 each, across Medium/Hard/Very Hard | 3-5 each | roughly 10-20 each |

Exact per-chapter counts live in each chapter's own Practice files and flashcard section. See [[Hands-On Large Language Models - Flashcards]] for the full deck, and [[Hands-On Large Language Models - Links]] for every external citation.

## Open decisions, consolidated across chapters
- Local GPU access and VRAM amount, versus running every example through Google Colab, decides whether `Examples/` scripts stay as plain `.py` files or become notebooks.

## The recurring theme across the community research
Across nearly every chapter's Community perspective section, the same pattern holds: the 2024-era book correctly describes a method, but by 2025-2026 a hybrid or more efficient successor has taken over production use, while the pure, simpler method the book teaches stays the right way to learn the underlying mechanism first. Mamba and RWKV becoming hybrid attention stacks (Chapter 1), chain-of-thought's shrinking benefit on newer reasoning-native models (Chapter 6), and DPO's own successors like ORPO and KTO (Chapter 12) all follow this same shape.

## Most important first-principles insight across chapters
Several chapters' first-principles breakdowns converge on one point: a technique's stated benefit (parallel attention, retrieval grounding, parameter-efficient fine-tuning) almost always trades away a different cost (quadratic attention cost, retrieval quality as a new failure mode, a small but real accuracy gap versus full fine-tuning). Reading for that hidden trade-off, not just the stated benefit, is the single habit worth carrying from this book into any new LLM technique you meet later.

## Study Plan
Built: [[Hands-On Large Language Models - Study Plan]]. Goal: general mastery, no deadline, 2 to 4 hours a week, starting from zero. A 26-week schedule covering a first pass, spaced review at day 7 and day 30 per chapter, and a final mastery checkpoint.
