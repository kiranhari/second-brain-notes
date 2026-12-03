---
title: "AI Engineering — Study Plan"
tags: [book-notes, ai-engineering, study-plan]
---

# AI Engineering — Study Plan

Built for: a work project (applying this directly to a real AI application), open-ended pace, ~30-45 minutes/day, mostly new to foundation models and this stack. No hard deadline, so this plan favors spaced retention over speed.

## How this plan works
Each chapter gets 3 short daily sessions rather than one long one, since 30-45 min/day isn't enough to read, practice, and review a 1,500-3,500-word technical chapter in one sitting:
1. **Read day** — "The chapter in full" + "Core concepts" table + "Explain it simply." ~35-40 min.
2. **Practice day** — Exercises (not the answers yet) + the Quiz's Medium tier. ~30 min.
3. **Apply day** — First-Principles Assignment #1 (pick the one closest to your work project) + check Exercises/Quiz answers + skim "Real-world implementation guide." ~35-45 min.

Interleaving: every 3rd chapter block, instead of starting the next chapter immediately, spend one session re-doing a prior chapter's Hard/Very Hard quiz tier cold (no notes) — this is what actually builds retention, not just rereading.

## Phase schedule

| Phase | Days | Chapters | Focus |
|---|---|---|---|
| 1 — Foundations | 1-9 | Ch 1-2-3 | Why AI engineering exists, how foundation models actually work, how to measure anything about them |
| Interleave check 1 | 10 | — | Cold Hard-tier quiz: Ch 1-3 |
| 2 — Evaluation & prompting | 11-19 | Ch 4-5-6 | Evaluating systems end-to-end, prompt engineering, RAG/agents |
| Interleave check 2 | 20 | — | Cold Hard-tier quiz: Ch 4-6 |
| 3 — Adaptation | 21-29 | Ch 7-8-9 | Finetuning vs. RAG, the data finetuning needs, making it affordable to serve |
| Interleave check 3 | 30 | — | Cold Hard-tier quiz: Ch 7-9 |
| 4 — Production | 31-33 | Ch 10 | Assembling the full architecture, observability, user feedback |
| 5 — Close-out | 34 | Epilogue | Short read, no practice needed |
| Mastery checkpoint | 35-36 | — | See below |

This is ~5 weeks at 30-45 min/day, 7 sessions/week. If you only study on weekdays, stretch this to ~7 weeks — the phase order and interleave checkpoints don't change, just the calendar dates around them.

## Spaced review checkpoints
Standard spaced-repetition intervals, applied to whatever you finished most recently rather than the whole book at once:

- **+1 day** after finishing a chapter: re-read only its "Core concepts" table and "Claude's pick" section (5 min).
- **+3 days**: redo that chapter's Exercises from memory, check against the answer key.
- **+7 days**: redo the Quiz's Hard tier cold.
- **+14 days**: redo one First-Principles Assignment you haven't done yet for that chapter.
- **+30 days**: flip through that chapter's flashcard section in [[AI Engineering - Flashcards]] (filter by `#flashcards/ai-engineering/chN`).

Because chapters finish roughly every 3 days, these checkpoints overlap in practice — just run through whichever chapters are due before starting that day's new material. If overlap is 10+ minutes some days, skip the +1-day pass (least valuable interval) rather than skip +7 or +30.

## Applying this to your work project
Since the stated goal is a real work project, bias toward chapters most likely to matter immediately once you hit Phase 2-3: if your project is retrieval-heavy, read Ch 6 closely and treat its First-Principles Assignments as real design work, not just practice. If it's about model choice/cost, slow down on Ch 4's model-selection framework and Ch 9's serving-cost metrics. Use the "Real-world implementation guide" section of whichever chapter maps closest to your actual system as a working checklist, not just reading material — check its boxes against your project as you go.

## Mastery checkpoint (end of plan)
Two parts, ~45-60 min combined:
1. **Full cold quiz**: one Very-Hard-tier question from every chapter (10 questions total), no notes. Target: 7/10 or better without needing to check "Core concepts" tables mid-quiz.
2. **Synthesis exercise** (no answer key — this is yours to judge): pick one real feature idea from your work project and walk it through the book's own decision frameworks in order — Ch1's build-vs-buy, Ch4's model selection, Ch5 vs Ch6 vs Ch7 (prompt vs. retrieve vs. finetune), Ch9's serving cost, Ch10's architecture steps. If you can answer each step concretely for your actual project, the material has transferred from notes to working knowledge.

## Timeline

```mermaid
gantt
    title AI Engineering — 5-week study plan
    dateFormat  YYYY-MM-DD
    axisFormat  %d
    section Phase 1 — Foundations
    Ch1 Read/Practice/Apply       :p1, 2026-12-01, 3d
    Ch2 Read/Practice/Apply       :p2, after p1, 3d
    Ch3 Read/Practice/Apply       :p3, after p2, 3d
    Interleave check 1            :milestone, after p3, 1d
    section Phase 2 — Evaluation & Prompting
    Ch4 Read/Practice/Apply       :p4, after p3, 3d
    Ch5 Read/Practice/Apply       :p5, after p4, 3d
    Ch6 Read/Practice/Apply       :p6, after p5, 3d
    Interleave check 2            :milestone, after p6, 1d
    section Phase 3 — Adaptation
    Ch7 Read/Practice/Apply       :p7, after p6, 3d
    Ch8 Read/Practice/Apply       :p8, after p7, 3d
    Ch9 Read/Practice/Apply       :p9, after p8, 3d
    Interleave check 3            :milestone, after p9, 1d
    section Phase 4-5 — Production & Close
    Ch10 Read/Practice/Apply      :p10, after p9, 3d
    Epilogue                      :epi, after p10, 1d
    Mastery checkpoint            :milestone, after epi, 2d
```

## Related
- MOC: [[AI Engineering - MOC]]
- Cheat Sheet: [[AI Engineering - Cheat Sheet]]
- Flashcards: [[AI Engineering - Flashcards]]
- Links: [[AI Engineering - Links]]
