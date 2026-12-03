---
title: "Chapter 11 - First-Principles Assignments - Answers"
tags: [book-notes, claude-code, obsidian, ai-memory, practice]
---

Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]

# Chapter 11 - First-Principles Assignments - Answers

## Assignment 1: Dead links grow because renaming doesn't rewrite references
1. **One-sentence restatement:** When you rename a note, every other note still pointing to its old name silently breaks, and the breaks pile up over time.
2. **Key assumption, and what if false:** Assumes Obsidian's wikilinks are plain-text string matches, not managed pointers with automatic rename-propagation. If this were false (if Obsidian auto-rewrote every backlink on rename), dead-link accumulation as described would not happen at all — this is exactly why newer Obsidian versions do offer automatic link updating on rename within the same vault, which somewhat narrows the real-world size of this problem compared to the chapter's framing.
3. **Ground truths required:** Markdown files use string-based wikilink syntax; notes get renamed over the life of a vault; nothing by default re-scans the whole vault to fix references unless a tool explicitly does so.
4. **Rebuilt in plain language:** A link is just a filename written inside another file. If you change the filename, every place the old filename was written stays unchanged, because nothing is watching for that change and fixing it automatically — the fix has to be a script or feature that explicitly re-scans everything.
5. **Boundary case:** This matches the chapter's own boundary flagged in the first-principles breakdown above — the 15-50 figure assumes Obsidian's default rename behavior. If a reader's Obsidian build has "automatically update internal links" enabled (a real, available setting), dead links will accumulate far more slowly, since the main remaining cause becomes cross-vault references or manually typed links rather than renames within the app.

## Assignment 2: Schema decay is inevitable without a scheduled review
1. **One-sentence restatement:** Folder structure drifts on its own over months of real use, so only a recurring, scheduled check, not good intentions, keeps it matching the original plan.
2. **Key assumption, and what if false:** Assumes the vault owner is the only one adding structure and won't remember every small folder they created in passing. If a reader has unusually strong organizational habits and reliably files everything correctly every single time, the review becomes lower-value maintenance rather than a necessity — though the chapter would likely argue nobody sustains this for months without a check.
3. **Ground truths required:** Folder structure in Obsidian has no enforced schema (any folder can be created anywhere); human memory of past structural decisions degrades over months; new projects and needs arise faster than cleanup happens by default.
4. **Rebuilt in plain language:** Nothing stops you from making a new folder whenever you feel like it, and nothing reminds you to clean up the ones you stop using, so unless you set a recurring appointment with yourself to look at the whole structure, it only ever grows messier, never cleaner.
5. **Boundary case:** A single-project, low-note-volume vault (a student tracking one class, for instance) may simply never accumulate enough structural complexity in three months for a formal 60-minute review to be worth scheduling — the review's value scales with vault size and project turnover rate, which the chapter doesn't explicitly address.

## Assignment 3: Vault files are local, but session content is not
1. **One-sentence restatement:** Your notes sit only on your own computer, but anything Claude reads from them during a session gets sent to Anthropic's servers to be processed.
2. **Key assumption, and what if false:** Assumes a standard Claude Code setup talking to Anthropic's hosted API. If the reader is instead on an enterprise deployment routing through AWS Bedrock or Google Vertex, the data still leaves the local machine, but under a different vendor's terms and infrastructure — the chapter's "Anthropic's terms govern" framing wouldn't directly apply.
3. **Ground truths required:** The language model itself runs on Anthropic's infrastructure, not on the user's laptop; any operation the model performs on file content requires that content to reach the model; network requests to a remote API are visible as data leaving the local machine during the time they occur.
4. **Rebuilt in plain language:** Your notes are like paper in a locked drawer at home. The moment you hand a page to someone else to read and summarize for you, that page has left your hands, even though the drawer is still locked and still yours. The reading happens during the handoff, not while the page sits in the drawer.
5. **Boundary case:** Running a fully local model (Ollama, as the chapter itself suggests for sensitive content) removes this concern entirely for that session, since no API call to Anthropic occurs. The claim only holds for Claude Code sessions specifically, not for any Obsidian-plus-AI workflow in general.

## Assignment 4: Abandonment has three distinct, separable triggers
1. **One-sentence restatement:** People quit their vault for three different reasons, so a single generic fix like "just use it more" won't address all three.
2. **Key assumption, and what if false:** Assumes these three triggers are the dominant causes and are reasonably independent of each other. If, in practice, they're actually tangled together (e.g., over-engineering early directly causes no daily ritual, because the system is too complex to open casually), then treating them as three separate fixes risks missing the actual root cause, which might be upstream of all three.
3. **Ground truths required:** New habits need both a frequent trigger and an early reward to stick (general behavior-change principle); complexity added before a system is used raises the chance of failure points; a system with no felt value will lose a competition against any easier, already-habitual alternative (like not using it at all).
4. **Rebuilt in plain language:** Some people quit because they built too much too fast and it fell over under its own weight; some quit because they never made opening it a habit; and some quit because even when they did use it, it never once gave them anything back worth the effort — these are three separate problems, not one.
5. **Boundary case:** A reader who is already a committed daily-journaling habit-haver, with an established writing ritual predating the vault, may fully skip Trigger Two by default — the fix (forcing a new daily ritual) would be redundant for them, since the habit infrastructure already exists and just needs to be redirected.

## Assignment 5: A 20-minute monthly diagnostic is sufficient maintenance
1. **One-sentence restatement:** Five quick, specific checks, run once a month, catch most of what goes wrong with a vault before it becomes a serious problem.
2. **Key assumption, and what if false:** Assumes the five chosen questions (dead links, inbox staleness, stale projects, cross-link gaps, CLAUDE.md freshness) actually cover the failure surface for a typical single-user vault. If a reader's real risk is something the five questions don't check (say, duplicate near-identical notes, or a hook silently failing for weeks), the diagnostic would report "all clear" while a real problem goes undetected — the diagnostic's thresholds are also the author's own prescription, not derived from a controlled study across many vaults.
3. **Ground truths required:** The five symptoms chosen are genuinely the most common and highest-impact decay patterns for this kind of vault; the thresholds (5, 3, 2, 10, 90 days) are reasonably matched to typical single-person usage volume; running the checks monthly is frequent enough that problems are caught before compounding significantly.
4. **Rebuilt in plain language:** Instead of vaguely worrying about whether your system is healthy, you check five specific numbers against five specific trip-wires once a month, and if none trip, you trust the system for another month; if one trips, you already know exactly what to do about it because the fix is baked into the check.
5. **Boundary case:** A vault shared across multiple collaborators, or one ingesting automated data feeds at high volume, would likely blow past these solo-user thresholds constantly regardless of actual health (e.g., ten active projects and daily new folders might be completely normal for a team), making the fixed numeric thresholds unreliable without per-vault recalibration — a boundary condition the chapter's first-principles section above also flags.

---
Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
