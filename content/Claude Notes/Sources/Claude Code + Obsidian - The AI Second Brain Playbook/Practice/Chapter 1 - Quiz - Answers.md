---
title: "Chapter 1 - Quiz - Answers"
tags: [book-notes, claude-code, obsidian, quiz, answers]
---

# Chapter 1 — Quiz — Answers

Chapter note: [[Chapter 1 - The Memory of a Goldfish]]

## Medium

1. **B — Each session starts from an empty context window with no built-in cross-session memory.** This is the chapter's foundational claim. A is wrong: there's no intentional hiding, the context simply isn't retained. C is wrong: there's no "mark as important" mechanism described. D is wrong: nothing is remembered in a hidden log by default.

2. **B — "Claude Code + Obsidian?"** That's the exact title given in the chapter. A is the junk-drawer line from a comment, not the thread title. C and D are plausible-sounding but not the actual title used.

3. **C — 235 upvotes, 108 comments.** Stated directly in the text. A swaps the numbers. B is actually the r/ObsidianMD thread's stats. D mixes in u/tensorfish's 41 upvotes and u/ch-12's 75 upvotes from elsewhere in the chapter.

4. **B — Raw conversation dumps are useless noise; you need structure and discipline.** This is u/adigrazia80's exact line, called "the rule the rest of this book is built on." A contradicts it. C and D aren't claims made by that comment.

5. **B — They are really just a filing cabinet with a smart assistant.** McLemore's exact framing, which the chapter partly concedes and partly rebuts. A, C, and D are not critiques attributed to him in the text.

6. **C — About 390 hours.** Directly stated (7.5 hrs/week x 52 ≈ 390). A and B are too low, D is too high relative to the chapter's math.

7. **B — About fifteen minutes a week.** Stated explicitly ("running /weekly-review on Friday afternoons"). A and D overstate the maintenance cost; C contradicts the chapter's point that discipline is required.

## Hard

1. **A — The r/ObsidianMD thread is more skeptical/cautious, questioning whether the setup is overkill.** Its opening line is literally "I don't see what the fuss is... total overkill at this stage." B is false (it has fewer upvotes: 150 vs 235). C is wrong — u/adigrazia80 posted in the r/ClaudeAI thread. D is false — both threads discuss the same tools.

8. **B — It pulls the active project file and reads CLAUDE.md, injecting both before the first prompt.** This is the mechanism described step by step in the "Saturday" section. A, C, and D describe capabilities not attributed to the SessionStart hook in this chapter.

9. **B — It could not be found because it was a DM, not searchable the same way.** Stated directly: "You search for it. You cannot find it because it was a DM." A describes the *with-vault* version, where it's captured via `/capture` instead. C and D are not in the text.

10. **B — breferrari/obsidian-mind.** Named directly as the source of the three Chapter 8 subagents (~2,000 GitHub stars). A is the source of the memory *pattern* discussed in Chapter 3, not the subagents. C and D are not named in the chapter.

11. **B — $34.99 in print and not available in Kindle Unlimited.** These are the two specific facts given about the 563-page book. A describes the 28-page book. C describes the 305-page book. D describes the obsidian-mind repo and Karpathy's gist, both unrelated to this book.

12. **A — They fire on SessionStart, UserPromptSubmit, PostToolUse, PreCompact, and Stop.** The five hooks are named explicitly in that order. B understates their frequency (they fire per-session/per-event, not weekly). C and D both contradict the chapter's framing that hooks work alongside CLAUDE.md, not instead of it.

## Very Hard

13. **B — The author stopped, revised the plan, and avoided roughly two days of dead-end work.** Stated directly: "I stopped, fixed the plan, and saved myself two days of dead-end work." A, C, and D are not described outcomes.

14. **A — Nate Herk 417K, KJ Rainey 45K, Cole Medin 55K.** These exact figures and names are given in sequence. B, C, and D scramble the names/numbers (McLemore and Karpathy are not given view counts for this section; the swapped numbers in C/D don't match the text).

15. **B — Karpathy showed the pattern; nobody published the working playbook, which is what this book claims to do.** This is the chapter's stated positioning, almost verbatim. A, C, and D are not claims the chapter makes about Karpathy's relationship to the book.

16. **A — $600, 25 comments.** Stated directly: "spent two months and six hundred dollars... got 25 comments." B, C, and D mix in unrelated numbers from other parts of the chapter ($6.17 is the 28-page book's price, $34.99 the 563-page book's price).

17. **B — It never publishes a CLAUDE.md template, names the five hooks, or gives a subagent definition.** This is the exact, specific critique leveled at the 305-page book. A is the critique more associated with the 563-page book's pricing. C is false — none of the three competitors has any written reviews. D is not mentioned as a critique of that book.

Chapter note: [[Chapter 1 - The Memory of a Goldfish]]
