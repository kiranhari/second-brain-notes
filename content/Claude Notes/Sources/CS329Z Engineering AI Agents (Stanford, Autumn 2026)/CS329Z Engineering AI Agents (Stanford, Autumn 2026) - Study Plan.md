---
title: "CS329Z Engineering AI Agents - Study Plan"
tags: [study-plan, cs329z]
---

# CS329Z Engineering AI Agents — Study Plan

Built for: **general mastery**, no hard deadline, **~2–3 hours/week**, **full-stack review** (quiz + exercises + flashcards + first-principles assignments), **starting from zero**.

> [!note] Honesty check on pace
> Each unit is a ~1.1–1.4 hour lecture plus a "bible"-depth note, a quiz, 6 exercises, and 4–5 first-principles assignments. Watching + reading + the quiz alone runs ~2.5–3 hours for a dense unit — at 2–3 hrs/week that's **roughly one unit every 7–10 days**, not one a week with room to spare. This plan paces accordingly: **20 weeks**, not 18, so spaced review and the exercises/FP assignments actually fit without burning you out. If you find you have more time some weeks, pull a later week forward — there's no deadline to protect.

## Plan at a glance

```mermaid
timeline
    title CS329Z Study Plan (20 weeks)
    Weeks 1-5 : L1-L5 : Foundations + single-agent skeleton (Agent anatomy, context, RAG, tools/MCP, frameworks)
    Weeks 6-10 : L6-L9 + Guest Lecture : Design patterns, memory, multi-agent, optimization, Terminal-Bench
    Weeks 11-15 : L10-L13 + Fireside Chat : Data arc + evaluation (data needs, data quality, benchmarks, judges) + Andrew Ng
    Weeks 16-18 : L14-L16 : Safety, coding agents, proactivity (capstone)
    Weeks 19-20 : Final mastery checkpoint : Very-Hard quiz tier across all units + toughest FP assignments + full flashcard review
```

## Weekly schedule

Each week: **(a) new unit** (watch lecture, read the note's "chapter in full" once, do the Medium+Hard quiz tiers, do 2–3 of the 6 exercises), plus **(b) a spaced-review slot** (~20–30 min) covering whatever earlier unit(s) hit a 1/3/7/14/30-day checkpoint that week — per the table below. First-principles assignments and the remaining exercises get folded into the review slot of the *following* week for that unit, so you're applying what you already half-forgot, not just re-reading.

| Week | New unit (watch + note + Medium/Hard quiz + 2-3 exercises) | Review slot (spaced checkpoints landing this week) | Est. time |
|---|---|---|---|
| 1 | [[Lecture 1 - What Are AI Agents]] | — | ~3.0 hr |
| 2 | [[Lecture 2 - LLMs for Agent Builders, Context Engineering]] | L1 @ 1-day: remaining 3 exercises + FP assignments | ~3.0 hr |
| 3 | [[Lecture 3 - RAG Explained, From BM25 to Agentic RAG]] | L1 @ 7-day quiz re-run (incl. Very Hard tier); L2 @ 1-day | ~3.0 hr |
| 4 | [[Lecture 4 - How AI Agents Use Tools, Function Calling and MCP]] | L2 @ 7-day; L3 @ 1-day | ~3.0 hr |
| 5 | [[Lecture 5 - DSPy vs. LangGraph, AI Agent Frameworks Explained]] | L1 @ 14-day; L3 @ 7-day; L4 @ 1-day | ~3.0 hr |
| 6 | [[Lecture 6 - AI Agent Design Patterns, ReAct, CodeAct and More]] | L2 @ 14-day; L4 @ 7-day; L5 @ 1-day | ~3.0 hr |
| 7 | [[Lecture 7 - How AI Agent Memory Works, MemGPT and Memory Types]] | L1 @ 30-day; L3 @ 14-day; L5 @ 7-day; L6 @ 1-day | ~3.0 hr |
| 8 | [[Lecture 8 - Multi-Agent Systems, When More Agents Help or Hurt]] | L4 @ 14-day; L6 @ 7-day; L7 @ 1-day | ~3.0 hr |
| 9 | [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)]] | L2 @ 30-day; L5 @ 14-day; L7 @ 7-day; L8 @ 1-day | ~3.0 hr |
| 10 | [[Guest Lecture - Terminal-Bench, Evaluating AI Agents]] | L6 @ 14-day; L8 @ 7-day; L9 @ 1-day | ~2.5 hr |
| 11 | [[Lecture 10 - What Data Do AI Agents Need]] | L3 @ 30-day; L7 @ 14-day; L9 @ 7-day; Guest @ 1-day | ~3.0 hr |
| 12 | [[Lecture 11 - Better Data for AI Agents, Data Selection and Quality]] | L8 @ 14-day; Guest @ 7-day; L10 @ 1-day | ~3.0 hr |
| 13 | [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design]] | L4 @ 30-day; L9 @ 14-day; L10 @ 7-day; L11 @ 1-day | ~3.0 hr |
| 14 | [[Fireside Chat - Andrew Ng on Building AI Agents]] | Guest @ 14-day; L11 @ 7-day; L12 @ 1-day | ~2.0 hr |
| 15 | [[Lecture 13 - LLM-as-a-Judge, How to Grade AI Agents]] | L5 @ 30-day; L10 @ 14-day; L12 @ 7-day; Fireside @ 1-day | ~3.0 hr |
| 16 | [[Lecture 14 - AI Agent Safety, Prompt Injection and Guardrails]] | L11 @ 14-day; Fireside @ 7-day; L13 @ 1-day | ~3.0 hr |
| 17 | [[Lecture 15 - How Coding Agents Work, SWE-agent and Claude Code]] | L6 @ 30-day; L12 @ 14-day; L13 @ 7-day; L14 @ 1-day | ~3.0 hr |
| 18 | [[Lecture 16 - Proactive AI Agents, When Should AI Act on Its Own]] | Fireside @ 30-day; L13 @ 14-day; L14 @ 7-day; L15 @ 1-day | ~3.0 hr |
| 19 | — (no new unit) | L7–L12 @ 30-day batch; L14 @ 14-day; L15 @ 7-day; L16 @ 1-day | ~2.5 hr |
| 20 | **Final mastery checkpoint** (see below) | L13–L16 @ 30-day batch | ~3.0 hr |

**Daily, every day of the 20 weeks**: 5–10 minutes of flashcard review from [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]] using the Obsidian Spaced Repetition plugin (install it yourself — Settings → Community plugins → browse → "Spaced Repetition" — the deck file works as plain Markdown even without it, just without automated scheduling). This is the one piece of the plan that doesn't fit into a weekly slot, because spaced repetition only works run daily.

## Interleaving

From Week 5 onward, every week's review slot deliberately mixes in 2–4 *different* earlier units rather than one block — this is interleaving, and the table above is already built that way (e.g. Week 9 touches L2, L5, L7, L8 in one sitting). Don't "fix" this into reviewing one unit at a time; the mixing is what makes the spaced checkpoints work harder than simple re-reading.

## Final mastery checkpoint (Week 20)

One consolidated session:
1. Re-take every unit's **Very Hard** quiz tier only (skip Medium/Hard — you've already passed those on first exposure and at 7/14-day checkpoints). That's roughly 3–5 Very Hard questions × 18 units ≈ 65–75 questions.
2. Pick the single hardest first-principles assignment from each of these four units, which carry the course's most load-bearing claims per the MOC's recurring-theme analysis: [[Lecture 1 - What Are AI Agents|Lecture 1]] (capability-vs-reliability), [[Lecture 9 - Optimizing AI Agents, Prompts vs. Weights (GEPA, GRPO)|Lecture 9]] or [[Lecture 12 - How to Evaluate AI Agents, Benchmark Design|Lecture 12]] (measurement-intent gap / reward hacking), and [[Lecture 16 - Proactive AI Agents, When Should AI Act on Its Own|Lecture 16]] (the capstone synthesis).
3. Do a full flashcard deck pass in one sitting (not just the day's scheduled cards) to surface anything that's quietly gone stale.
4. Write one paragraph, from memory, answering: *"What is the one idea that showed up in almost every lecture of this course, and why does it matter?"* — before checking it against the MOC's own answer. This is the single highest-value self-test in the whole plan; don't skip it by jumping straight to the MOC.

## If you get busier or less busy

- **Busier**: don't drop new units — drop exercises first (keep the quiz and flashcards, they're the fastest-to-do, highest-retention items), then drop the "remaining 3 exercises" review-slot items before dropping the spaced quiz re-runs.
- **Less busy**: pull a future week's new-unit forward, but keep the review slots on their original calendar spacing (1/3/7/14/30 days) rather than compressing them — the spacing is what makes them work, not the content.

## Cross-links

- MOC: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - MOC]]
- Cheat Sheet: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Cheat Sheet]]
- Flashcards: [[CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Flashcards]]
- Canvas: `CS329Z Engineering AI Agents (Stanford, Autumn 2026) - Canvas.canvas`
