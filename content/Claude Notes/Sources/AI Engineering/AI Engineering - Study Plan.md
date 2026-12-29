---
title: "AI Engineering — Study Plan"
tags: [study-plan, book-notes, ai-engineering]
---

# AI Engineering — Study Plan

Goal: apply this book to a current work project. Starting point: zero prior background in foundation models. Budget: 2-3 hours per week. Review depth: full stack (quiz + exercises + flashcards + first-principles assignments).

> [!warning] Your stated 4-week timeline is not realistic at 2-3 hours/week
> Ten dense technical chapters, starting from zero, with full-stack review, need roughly 20-24 hours for a first pass alone, before any spaced review. At 2-3 hours/week that is 8-9 weeks just to read everything once. Compressing it into 4 weeks would mean skipping either chapters or the review layer — this plan keeps the full content and review stack and stretches the timeline to **9 weeks** instead. If you want to hit 4 weeks specifically, the honest trade is either doubling your weekly time to 5-6 hours, or dropping the first-principles assignments and exercises from the weekly schedule (keep them as optional, reviewed only at the final checkpoint).

## Why the order is weighted this way

Because the goal is a work project, Chapters 5, 6, and 10 (prompt engineering, RAG/agents, and production architecture) are the sections you will actually build from — they get a little extra time. Chapters 7-9 (finetuning, dataset engineering, inference optimization) matter but are usually not the first thing a new AI feature needs, so they are scheduled but kept lighter unless your project turns out to need them.

```mermaid
timeline
    title AI Engineering — 9-week plan
    Week 1 : Ch1 Introduction : Ch2 Foundation Models
    Week 2 : Ch3 Evaluation Methodology : Spaced review (Ch1, day 7)
    Week 3 : Ch4 Evaluate AI Systems : Spaced review (Ch2, day 7)
    Week 4 : Ch5 Prompt Engineering (extra time) : Spaced review (Ch3, day 7)
    Week 5 : Ch6 RAG and Agents (extra time) : Spaced review (Ch4-5)
    Week 6 : Ch7 Finetuning : Spaced review (Ch6, day 7)
    Week 7 : Ch8 Dataset Engineering : Spaced review (Ch7)
    Week 8 : Ch9 Inference Optimization : Ch10 Architecture and Feedback (extra time)
    Week 9 : Epilogue : Final mastery checkpoint
```

## Phase / calendar table

| Week | Units | Practice this week | Goal for the week |
|---|---|---|---|
| 1 | [[Chapter 1 - Introduction to Building AI Applications with Foundation Models\|Ch1]], [[Chapter 2 - Understanding Foundation Models\|Ch2]] | Ch1 Exercises + Medium quiz; Ch2 Exercises + Medium quiz | Understand why AI engineering exists and how foundation models are built, trained, and sampled |
| 2 | [[Chapter 3 - Evaluation Methodology\|Ch3]] | Ch3 Exercises + Medium/Hard quiz; **Ch1 day-7 review**: re-skim note, Hard quiz, flashcards | Learn the metrics (perplexity, embeddings, AI-as-judge) evaluation is built on |
| 3 | [[Chapter 4 - Evaluate AI Systems\|Ch4]] | Ch4 Exercises + quiz; **Ch2 day-7 review**: Hard quiz, 1 first-principles assignment, flashcards | Build a working evaluation pipeline mental model: criteria, model selection, benchmarks |
| 4 | [[Chapter 5 - Prompt Engineering\|Ch5]] (extra time) | Ch5 full practice set: Exercises, all 3 quiz tiers, 2 first-principles assignments; **Ch3 day-7 review** | Get fluent in prompt structure, best practices, and defensive prompting — directly usable this week |
| 5 | [[Chapter 6 - RAG and Agents\|Ch6]] (extra time) | Ch6 full practice set: Exercises, all 3 quiz tiers, 2 first-principles assignments; **Ch4 day-14 + Ch5 day-7 review** | Understand retrieval, chunking, and the agent loop (tools, planning, memory) well enough to sketch a RAG/agent design for your project |
| 6 | [[Chapter 7 - Finetuning\|Ch7]] | Ch7 Exercises + Medium/Hard quiz; **Ch6 day-7 review**: Very Hard quiz, flashcards | Know when finetuning beats RAG, and the PEFT/LoRA mechanics well enough to evaluate a vendor's claims |
| 7 | [[Chapter 8 - Dataset Engineering\|Ch8]] | Ch8 Exercises + quiz; **Ch7 day-7 + Ch1 day-30 review** | Understand data curation and synthesis tradeoffs (and synthetic data's real limits) |
| 8 | [[Chapter 9 - Inference Optimization\|Ch9]], [[Chapter 10 - AI Engineering Architecture and User Feedback\|Ch10]] (extra time) | Ch9 Exercises + Medium quiz; Ch10 full practice set; **Ch2, Ch3 day-30 review** | Learn serving-cost tradeoffs and assemble the full five-step production architecture |
| 9 | [[Epilogue]] | Final mastery checkpoint (below) | Consolidate everything into the shape of a real system design for your work project |

## Spaced review checkpoints

Each chapter gets re-touched at roughly **day 1, day 3, day 7, day 14, and day 30** after you first read it, same spacing the flashcard deck's scheduler (SM-2/FSRS) would use — so this plan and [[AI Engineering - Flashcards]] reinforce each other rather than competing for separate sessions.

- **Day 1-3**: covered implicitly — you are still inside that chapter's own week.
- **Day 7**: built into the following week's table above (e.g. Ch1's day-7 review lands in Week 2).
- **Day 14 / day 30**: layered into later weeks (e.g. Ch4's day-14 review lands in Week 5; Ch1-3's day-30 reviews land in Weeks 8-9). These are short — a quiz re-run and a flashcard pass, not a full re-read.

## Interleaving

From Week 5 onward, every week's "practice" column mixes in at least one older chapter's review rather than only the new chapter's material — Week 5 touches Ch4 and Ch5, Week 7 touches Ch7 and Ch1, Week 8 touches Ch2 and Ch3. This is deliberate: interleaving old and new material is what makes the day-14/day-30 checkpoints actually test retention instead of short-term fluency.

## Final mastery checkpoint (Week 9)

One consolidated session, after the Epilogue:
1. Run every chapter's **Very Hard** quiz tier back to back, cold, no notes open.
2. Pick the 3 toughest first-principles assignments across all chapters (one good candidate each from Ch5, Ch6, and Ch7, where the RAG-vs-finetuning and prompting-vs-weight-change boundaries are sharpest) and redo them from scratch.
3. Without opening [[AI Engineering - Cheat Sheet]], write from memory: the five-step production architecture (Ch10), the RAG-vs-finetuning decision rule (Ch7), and the four evaluation-criteria buckets (Ch4). Then check yourself against the Cheat Sheet.
4. Sketch, on paper or in a new vault note, how your actual work project maps onto the five-step architecture from Ch10 — this is the concrete deliverable this whole plan was aimed at.

## Related
- MOC: [[AI Engineering - MOC]]
- Cheat Sheet: [[AI Engineering - Cheat Sheet]]
- Flashcards: [[AI Engineering - Flashcards]]
- Links: [[AI Engineering - Links]]
