Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]

# Chapter 6 — First-Principles Assignments

For each assignment: (1) restate the claim in one plain sentence, (2) name one assumption behind it and what breaks if that assumption is false, (3) identify the ground truths the claim actually requires, (4) rebuild the argument in your own words, with no book branding, (5) find one realistic boundary case where the advice breaks down.

**Assignment 1 — "Hooks fire whether Claude is paying attention or not"**
The chapter's central pitch is that hooks succeed where CLAUDE.md alone fails because they are triggered by the runtime, not by the model's own discretion. Work through the five steps above for this specific claim, focusing on what "attention" actually means for a language model reading a long context, and whether a hook genuinely removes that dependency or just relocates it.

**Assignment 2 — "PreCompact must delegate to Claude because only Claude has the context"**
The PreCompact handler injects a directive instead of writing the daily note directly. Work through the five steps for this design choice. Consider: is this true for every possible kind of information you might want preserved before compaction, or only for information that requires judgment rather than structured extraction?

**Assignment 3 — "A five-line reminder prevents drift across a long session"**
The UserPromptSubmit hook re-injects a short reminder on every single prompt. Work through the five steps for the claim that repeated short reinforcement beats a single large one-time instruction. Think about what would have to be true about how a model weighs recent context versus older context for this to actually work.

**Assignment 4 — "Hooks are the progressive-disclosure answer to doc-based context bloat"**
The chapter answers a reader's objection by claiming the five hooks, together, keep Claude from ever holding the whole vault in context at once. Work through the five steps for this claim. Consider whether this holds at every vault size, or whether it's an assumption that degrades as the vault (and therefore each "slice") grows.

**Assignment 5 — "Stop's activity check turns an always-firing hook into a true session-closer"**
Stop fires after every turn, but its handler is designed so it only does anything meaningful when PostToolUse has already logged activity. Work through the five steps for this specific filtering design. Consider what happens to this logic under unusual usage patterns (e.g., a session that only ever reads files and never edits anything).

Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]
