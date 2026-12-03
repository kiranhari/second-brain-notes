Back to chapter: [[Chapter 7 - Skills That Pay Rent (-capture, -daily, -plan, -process-inbox)]]

# Chapter 7 - Quiz - Answers

## Medium

**M1.** Correct: **B**. The chapter names exactly `/capture, /daily, /plan, /process-inbox, /weekly-review`.
Wrong: A, C, D invent plausible-sounding but unquoted command names; none match the chapter's own list.

**M2.** Correct: **C**. The chapter uses `.claude/commands/<name>.md` for all five skills.
Wrong: A is the newer, recommended format the chapter mentions but does not use here. B and D are fabricated locations never named in the text.

**M3.** Correct: **B**. The skill writes the H1, a "Captured:" date line, and then the original `$ARGUMENTS` text again as a paragraph — it does not summarize.
Wrong: A contradicts the explicit instruction not to embellish or summarize. C and D describe behaviors never mentioned for `/capture`.

**M4.** Correct: **A**. The template's three H2 headings are Intent, Done, Open.
Wrong: B, C, D are plausible daily-note structures but not the ones given verbatim in the chapter.

**M5.** Correct: **C**. The chapter states output goes to stdout only, with no file write.
Wrong: A and D confuse `/plan` with `/weekly-review`'s archived output. B describes an optional manual copy step the user may choose, not something the skill does automatically.

**M6.** Correct: **C**. The prompt instructs Claude to mark the row "needs review," explain in one line, and never invent a destination.
Wrong: A and D contradict the chapter's explicit anti-hallucination instruction. B is never mentioned as a behavior.

**M7.** Correct: **A**. The three sections are Decisions, Work shipped, Open.
Wrong: B, C, D are plausible-sounding review categories but not the chapter's actual headings.

**M8.** Correct: **C**. The chapter says `description` is the one field that "genuinely matters for most skills," since Claude uses it for automatic invocation.
Wrong: A, B, D are real frontmatter fields mentioned in community research on the format, but the chapter itself singles out `description`, not these.

## Hard

**H1.** Correct: **A**. Lowercase letters, numbers, hyphens only; max 64 characters; no underscores or spaces.
Wrong: B, C, D state incorrect or invented limits and rules not found in the chapter.

**H2.** Correct: **B**. The chapter states this exact ceiling turns a workflow into a subagent, the subject of the next chapter.
Wrong: A contradicts the stated ceiling directly. C and D invent mechanisms (hook-event splitting, mandatory SKILL.md) never mentioned as the fix.

**H3.** Correct: **B**. The chapter names these two instructions verbatim as the fix for hedged output.
Wrong: A, C, D are plausible prompt-engineering tweaks but not the two the chapter actually quotes.

**H4.** Correct: **C**. The chapter states this directly: "Auto-moving inbox items based on AI judgment is the kind of thing that loses notes when Claude misroutes a file. The friction is the safety."
Wrong: A and D state false technical limitations never claimed in the text. B invents a naming-convention rule unrelated to the actual stated reason.

**H5.** Correct: **A**. The chapter's rule: "anything you find yourself typing into Claude more than twice in a similar shape becomes a skill."
Wrong: B, C, D invent alternate thresholds (time, teammate requests, folder count) not stated in the chapter.

**H6.** Correct: **B**. `/weekly-review` reads `daily/<date>.md` files across the past seven days.
Wrong: A describes what `/plan` reads. C and D describe inputs never mentioned for this skill.

**H7.** Correct: **B**. The skill writes to `_archive/weekly-reviews/<this-friday>.md`.
Wrong: A and C confuse this skill with `/daily` and `/plan` respectively. D is never stated; each week's file is separately dated, not overwritten.

## Very Hard

**V1.** Correct: **A**. u/One_Interaction_149 is quoted admitting he built the system but didn't know what he wanted it to do; u/YouWillConcur is quoted asking the author to describe the playbook and heuristics in depth.
Wrong: B, C, D misattribute or invent the content of each quote; neither user is quoted discussing sync, install failures, or weekly-review scheduling in this chapter.

**V2.** Correct: **C**. The chapter states explicitly: "Skills won't enforce schedules. The runtime fires hooks on lifecycle events; it does not fire skills on cron schedules."
Wrong: A, B, D describe things skills demonstrably do throughout the chapter (produce markdown, accept `$ARGUMENTS`, read a specified folder), not limitations.

**V3.** Correct: **B**. The chapter states it chose `.claude/commands/` "because it's the simpler format and matches the outline phrasing."
Wrong: A is factually false per the chapter, which says both formats are "still supported by the docs." C and D invent constraints never mentioned.

**V4.** Correct: **A**. The chapter states the five skills "account for roughly 80% of the daily friction the vault is supposed to eliminate."
Wrong: B, C state different, unquoted numbers. D is false; the chapter does give a specific figure.

**V5.** Correct: **C**. The chapter states plainly: "you don't write /decide-architecture; you write down your context and think it through. ... Novel work is still your job."
Wrong: A, B, D invent mechanisms (experimental flag, delegating to /plan, a git-commit hook) the chapter never proposes as alternatives for non-routine judgment calls.

**V6.** Correct: **B**. The chapter states: "There is a discipline to writing skill prompts that earn their keep, and it's the same discipline as writing CLAUDE.md sections."
Wrong: A, C, D name other real artifacts from the book, but the chapter draws its explicit parallel to CLAUDE.md specifically, not to these.

Back to chapter: [[Chapter 7 - Skills That Pay Rent (-capture, -daily, -plan, -process-inbox)]]
