---
title: "The One Thing - MOC"
tags: [moc, the-one-thing]
---

# The One Thing — Map of Content

> [!summary] What this is
> A single hub note for the full vault treatment of *The ONE Thing* (Gary Keller with Jay Papasan, 2013) — 18 chapter notes, an appendix, a cheat sheet, flashcards, per-chapter practice (exercises/quiz/first-principles assignments with separate answer files), a links note, and (linked below once built) a Canvas board and a Study Plan.

## How the book is structured

The book has three parts. Part dividers are not separate notes — their framing is folded into the "Why this matters" section of each part's first chapter.

- **Part 1 — The Lies** (Chapters 1–9): clears six psychological obstacles (everything matters equally, multitasking works, willpower is always available, a balanced life is achievable, big is dangerous, discipline is a lifestyle) before introducing the book's actual method.
- **Part 2 — The Truth** (Chapters 10–12): the Focusing Question itself, turning it into a habit, and the method (benchmark and trend) for finding genuinely great answers.
- **Part 3 — Extraordinary Results** (Chapters 13–18): purpose → priority → productivity, the three commitments that sustain it, the four thieves that undermine it, and the closing chapter tying it back to the book's opening imagery.

## Chapter list

| # | Chapter | One-line gist |
|---|---|---|
| 1 | [[Chapter 1 - The ONE Thing]] | Extraordinary results come from going small — doing fewer things, not more |
| 2 | [[Chapter 2 - The Domino Effect]] | Success is sequential, not simultaneous — line up and tip dominoes one at a time |
| 3 | [[Chapter 3 - Success Leaves Clues]] | High achievers' patterns are worth studying, but survivorship bias limits how far to generalize |
| 4 | [[Chapter 4 - Everything Matters Equally]] | The lie that all tasks deserve equal weight; the 80/20 principle argues otherwise |
| 5 | [[Chapter 5 - Multitasking]] | Multitasking is a myth — the brain task-switches, with a real cognitive cost |
| 6 | [[Chapter 6 - A Disciplined Life]] | "Selected discipline" (one habit at a time) beats trying to be generally disciplined |
| 7 | [[Chapter 7 - Willpower Is Always on Will-Call]] | Willpower depletes through the day — though the book's cited mechanism (ego depletion) has since failed replication |
| 8 | [[Chapter 8 - A Balanced Life]] | Balance is a myth; "counterbalancing" (long cycles at work, short cycles in personal life) is the real pattern |
| 9 | [[Chapter 9 - Big Is Bad]] | Fear of "big" quietly caps what you attempt; thinking bigger grows the capability to match it |
| 10 | [[Chapter 10 - The Focusing Question]] | The book's central tool: "What's the ONE Thing I can do such that by doing it everything else will be easier or unnecessary?" |
| 11 | [[Chapter 11 - The Success Habit]] | Turning the Focusing Question into a daily habit across seven life cornerstones, in order |
| 12 | [[Chapter 12 - The Path to Great Answers]] | Great questions are Big AND Specific; the best answers come from benchmark-and-trend |
| 13 | [[Chapter 13 - Live with Purpose]] | Purpose determines priority, which determines productivity — happiness follows engagement and meaning, not acquisition |
| 14 | [[Chapter 14 - Live by Priority]] | "Goal Setting to the Now" chains a someday goal down to your single present-moment priority |
| 15 | [[Chapter 15 - Live for Productivity]] | Time blocking — protect a daily appointment (time off, then ONE Thing, then planning) for at least four hours |
| 16 | [[Chapter 16 - The Three Commitments]] | Mastery (never-ending), moving from "E" to "P," and living the accountability cycle sustain time blocking long-term |
| 17 | [[Chapter 17 - The Four Thieves]] | Four forces steal productivity: can't say no, fear of chaos, poor health habits, an unsupportive environment |
| 18 | [[Chapter 18 - The Journey]] | Think as big as possible, still go small to act, feed faith over fear, aim at a life with no regrets |

Also: [[Putting The ONE Thing to Work (Appendix)]] — the book's own worksheets appendix, lighter-template notes.

## How the chapters actually depend on each other

Unlike a flat linear read, several chapters build directly on earlier ones rather than just following them in sequence:

```mermaid
flowchart TD
    C1[Ch1: Going Small] --> C2[Ch2: Domino Effect]
    C2 --> C4[Ch4: 80/20 vs Equal Weight]
    C4 --> C10[Ch10: Focusing Question]
    C5[Ch5: Multitasking] --> C15[Ch15: Time Blocking]
    C6[Ch6: Selected Discipline\n66-day habit research] --> C11[Ch11: Success Habit]
    C7[Ch7: Willpower] --> C17[Ch17: Four Thieves\nDaily Energy Plan]
    C8[Ch8: Counterbalancing] --> C17
    C9[Ch9: Big Is Bad] --> C18[Ch18: Doubling Heuristic]
    C10 --> C11
    C11 --> C12[Ch12: Great Answers]
    C12 --> C13[Ch13: Purpose]
    C13 --> C14[Ch14: Priority]
    C14 --> C15
    C15 --> C16[Ch16: Three Commitments\nmastery + accountability]
    C16 --> C17
    C17 --> C18
    C3[Ch3: Success Leaves Clues] -.survivorship-bias caveat.-> C9
    C6 -.66-day figure reused.-> C16
    C14 -.written-goals research.-> C16
```

## Vault structure built

```
Claude Notes/Sources/The One Thing/
├── Chapter 1-18 - [title].md          (18 full chapter notes)
├── Putting The ONE Thing to Work (Appendix).md
├── The One Thing - MOC.md             (this note)
├── The One Thing - Cheat Sheet.md
├── The One Thing - Links.md
├── The One Thing - Canvas.canvas
├── The One Thing - Study Plan.md
├── The One Thing - Practical Setup Guide.md
├── The One Thing - Use-Case Guide.md
├── Examples/                          (12 worked-example templates)
├── Flashcards/
│   └── The One Thing - Flashcards.md
└── Practice/
    └── Chapter 1-18 - {Exercises, Exercises - Answers,
                         Quiz, Quiz - Answers,
                         First-Principles Assignments,
                         First-Principles Assignments - Answers}.md
        (108 files: 18 chapters x 6 files each)
```

## Study resources

- **Cheat Sheet**: [[The One Thing - Cheat Sheet]] — the Focusing Question, the Six Lies, core concepts with chapter links, key figures/statistics, and a dedicated 2026 science-update flag section.
- **Flashcards**: [[The One Thing - Flashcards]] — ~4 Obsidian Spaced Repetition cards per chapter, tagged `#flashcards/the-one-thing/chN`.
- **Links**: [[The One Thing - Links]] — every external URL cited across the chapter notes, organized by chapter.
- **Practice**: each chapter has its own Exercises, Quiz, and First-Principles Assignments, each with a separate Answers file (`Practice/` folder) — 108 files total, covering all 18 chapters.
- **Canvas**: [[The One Thing - Canvas]] — a skimmable board with a gist card + file-node pair per chapter, plus a "Guides & Trackers" group.
- **Practical Setup / Action-Plan Guide**: [[The One Thing - Practical Setup Guide]] — a phased sequencing of the book's content into an actual action plan.
- **Use-Case Guide**: [[The One Thing - Use-Case Guide]] — the Focusing Question/time-blocking system adapted to several concrete personas/situations.
- **Study Plan**: [[The One Thing - Study Plan]] — a ~3-week spaced-review plan with default assumptions stated up front (adjustable).

## Consolidated list of open decisions flagged across chapters

- Ch.1/Ch.3/Ch.9: survivorship bias in the book's success-story examples — the denominator of people who tried the same big swing and failed is never addressed.
- Ch.8: no precise rule for how long "long counterbalancing" at work can run before it causes real personal-life damage.
- Ch.10: the Focusing Question's leverage test ("easier or unnecessary") can be gamed by motivated reasoning; no built-in check.
- Ch.11: the seven-cornerstone *order* (spiritual first) is Keller's personal framework, not a validated sequence — feel free to re-order it.
- Ch.14: the six-step "Goal Setting to the Now" chain is one workable instance of a general principle, not the only valid structure.
- Ch.15: "four hours a day minimum" is an aspirational heuristic from someone with unusual schedule control, not a scientifically validated threshold.
- Ch.17: the Three-Foot Rule and "say no aggressively" advice assumes a degree of social/organizational power not every reader has.
- Ch.18: the doubling heuristic has no built-in check against setting a goal so large the gap becomes demoralizing rather than motivating.

## The single recurring theme the research surfaced

Across nearly every chapter with a specific psychological-research citation from the book's 2013 publication year, the softer, mechanism-independent practical advice has aged better than the specific scientific mechanism cited to justify it. Ego depletion (Ch.7) and growth mindset (Ch.9) have both been substantially undermined or shrunk by large replication studies since 2016, while hyperbolic discounting (Ch.14), goal-setting theory (Ch.12), and deliberate practice (Ch.16) have held up well. The book's genuinely durable contributions — the Focusing Question's three-clause structure, time blocking, the domino-effect framing, counterbalancing — are closer to well-engineered practical tools and personal heuristics than to claims resting on contested psychology, and they survive the 2026 science update largely intact even where their original citations don't.

## Related
- Cheat Sheet: [[The One Thing - Cheat Sheet]]
- Flashcards: [[The One Thing - Flashcards]]
- Links: [[The One Thing - Links]]
- Sources index: [[Sources - Index]]
