---
title: "Chapter 11 - Quiz"
tags: [book-notes, claude-code, obsidian, ai-memory, practice]
---

Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]

# Chapter 11 - Quiz

## Medium

**M1.** According to the chapter, which of these four is explicitly named as a mature-vault wear-and-tear failure mode (as opposed to a setup-time problem covered elsewhere)?
A. CLAUDE.md drift from Chapter 5
B. Context blowout from Chapter 6
C. Schema decay
D. The $600-DIY trap from Chapter 1

**M2.** Roughly how many dead links does the chapter say an unmaintained vault accumulates after three months of normal use?
A. Zero to five
B. Fifteen to fifty
C. One hundred to two hundred
D. It stays constant regardless of use

**M3.** In the quarterly schema review, what is the rule for deciding whether a `projects/` subfolder is "active"?
A. It has more than ten notes in it
B. It was created less than a month ago
C. It has been touched within the last two weeks
D. It is linked from CLAUDE.md

**M4.** Per the chapter's diagnostic, what is the threshold for `_inbox/` staleness that triggers "process the inbox now"?
A. More than one file older than a day
B. More than three files older than seven days
C. More than ten files total
D. Any file older than thirty days

**M5.** Which statement best matches the chapter's precise framing of the privacy question?
A. Vault files and session content are both always local
B. Vault files and session content both always leave the machine
C. Vault files are local at rest; content Claude reads in a session is sent to Anthropic's API
D. Only hook scripts, not vault notes, ever reach Anthropic's servers

**M6.** What does the chapter recommend for someone whose concern is "I don't want any of my content ever touching Anthropic's API"?
A. Turn off internet access during Claude Code sessions
B. Use a local model such as Ollama for that content instead of Claude Code
C. Encrypt the vault folder before opening Obsidian
D. There is no solution; Claude Code requires API access for all content

**M7.** Which of the following is one of the three named triggers for vault abandonment?
A. Running out of disk space
B. No daily ritual
C. Obsidian releasing a breaking update
D. Choosing the wrong folder names in Chapter 4

## Hard

**H1.** The chapter attributes the "dead links I have to script to fix" complaint to which source?
A. A YouTuber named Jonathan McLemore
B. A Reddit user, u/houska1, on a 150-upvote ObsidianMD thread
C. A user named @sharbel on X
D. The book's own author, J. Cook

**H2.** What two-part fix does the chapter prescribe specifically for dead-link accumulation?
A. A nightly full-vault rebuild plus a weekly backup
B. A weekly cross-linker subagent run plus a monthly dead-link checker script
C. Deleting any note that accumulates more than two dead links
D. Switching from wikilinks to plain markdown links

**H3.** In the diagnostic's cross-link gap check, what does a count of more than ten missing-link suggestions indicate, per the chapter?
A. The cross-linker subagent is broken and needs to be rebuilt
B. Structural drift, warranting an hour reviewing the suggestions
C. The vault is too small to need cross-linking
D. CLAUDE.md needs to be deleted and rewritten

**H4.** Which recommendation does the chapter make for someone who needs to keep highly-sensitive material out of any Claude Code session entirely?
A. Store it in `_archive/` with a special tag
B. Keep it in a separate vault never opened with Claude Code, alongside a main vault for everything else
C. Password-protect individual notes within the same vault
D. Disable the cross-linker subagent only for that folder

**H5.** What is named as the single most reliable ritual for preventing abandonment in the first four weeks?
A. A nightly full vault backup
B. `/daily` every morning plus a Friday `/weekly-review`
C. A monthly subagent audit
D. Disabling all skills until week four

**H6.** According to the chapter, what should happen to a `.claude/commands/schema-review.md` skill, if built?
A. It makes the active-vs-archive decisions automatically so the user doesn't have to
B. It only runs the dead-link checker and nothing else
C. It walks the user through the five review steps interactively, without making the archive/active decisions for them
D. It replaces the need for a quarterly calendar invite entirely

## Very Hard

**V1.** The chapter states the diagnostic and schema review together cost roughly how much time per year?
A. About one hour per year
B. About six hours per year
C. About twenty hours per year
D. About fifty hours per year

**V2.** Which of the following is explicitly scoped OUT of this chapter as "addressed elsewhere," per its opening framing?
A. Dead-link accumulation
B. The skeptic-reset and $600-DIY trap from Chapter 1
C. Privacy and trust concerns
D. Abandonment

**V3.** Per abandonment Trigger Three, what specific moment does the chapter say makes the vault "load-bearing" rather than optional?
A. Finishing the initial five-folder setup
B. Writing the first 100 notes
C. Claude answering a specific question correctly by reading a decisions file the user processed earlier
D. Installing the cross-linker subagent

**V4.** Which combination correctly matches a Reddit/X source to the concern they raised in the chapter?
A. u/houska1 — privacy; u/ubermonkey — dead links
B. u/houska1 — dead links; u/ubermonkey — privacy
C. @sharbel — dead links; u/houska1 — abandonment
D. u/ubermonkey — abandonment; @sharbel — privacy

**V5.** The chapter says schema decay is best described as:
A. Entirely avoidable with correct initial setup
B. Not avoidable, but manageable via a recurring review
C. A rare edge case affecting few vaults
D. Solved automatically by the cross-linker subagent

**V6.** What does the chapter say happens after the first four weeks of disciplined `/daily` and `/weekly-review` use?
A. The rituals can be safely dropped entirely
B. The rituals become habits and the system becomes self-sustaining
C. The vault should be rebuilt from scratch with lessons learned
D. A new set of five folders should be created

---
Chapter: [[Chapter 11 - When It Breaks, And the 20-Minute Diagnostic]]
