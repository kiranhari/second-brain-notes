Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]

# Chapter 8 - Quiz

## Medium

**M1.** Where does a Claude Code subagent file live for a project-scoped agent?
A. `.claude/skills/<name>.md`
B. `.claude/agents/<name>.md`
C. `.claude/hooks/<name>.md`
D. `~/.obsidian/agents/<name>.md`

**M2.** Which two frontmatter fields are required for every subagent?
A. `tools` and `model`
B. `name` and `description`
C. `name` and `tools`
D. `description` and `model`

**M3.** What is the main structural difference between a skill and a subagent, per the chapter?
A. Skills can only read files, subagents can only write files
B. Skills run in the parent's context window sequentially; subagents run in their own isolated context window
C. Skills require a restart to load; subagents load instantly
D. Skills are written in YAML; subagents are written in JSON

**M4.** What does brag-spotter write to `people/me/wins.md`?
A. A raw copy of every daily note from the past 14 days
B. A three-section, dated, bulleted markdown document of extracted wins
C. A single paragraph summarizing the whole month
D. A JSON array of win objects

**M5.** What should brag-spotter do if it finds fewer than three wins in the daily notes?
A. Invent plausible wins to reach the three-item minimum
B. Refuse to run and ask the user to add more notes first
C. Say so honestly rather than inventing wins to fill space
D. Lower the bar for what counts as a win until three are found

**M6.** Which folder does cross-linker explicitly skip when scanning for missing wikilinks?
A. `daily/`
B. `people/`
C. `_archive/`
D. `projects/`

**M7.** What does the `tools:` frontmatter field control?
A. Which Obsidian plugins the vault uses
B. Which subset of available tools the subagent is allowed to use
C. The order in which subagents run
D. Whether the subagent runs on Haiku or Sonnet

## Hard

**H1.** Why does the chapter say subagents are useful once a vault reaches roughly 2,000 notes, in contrast to 200 notes?
A. Subagents only function correctly above a note-count threshold
B. At 2,000 notes the parent session can no longer hold the relevant slice of the vault in its own context, but a subagent can still scan it without loading those files into the parent's context
C. Obsidian's search index only updates automatically past 2,000 notes
D. Claude Code's pricing tier changes at 2,000 notes

**H2.** What is the specific risk the chapter identifies if cross-linker guessed instead of skipping an ambiguous noun match?
A. It would run more slowly than scanning sequentially
B. It could propose a wrong-but-plausible link, and false positives cost more review time than missed links
C. It would exceed its tools allowlist and fail
D. It would need to be re-invoked with a narrower date range

**H3.** According to the chapter, what happens to a subagent file added mid-session, before any reload action is taken?
A. It is picked up automatically on the next Task tool call
B. It causes an error on the next tool invocation
C. The parent session does not see it until a restart or an `/agents` reload
D. It silently overwrites the most recently used subagent

**H4.** Why is slack-archaeologist restricted to append-only behavior on profile files rather than allowed to rewrite them?
A. Obsidian's file format does not support partial rewrites
B. Appending is faster than rewriting for large files
C. A dated, append-only history lets the user read backward and see how understanding of a colleague evolved, rather than risking an overwrite from partial information
D. The `Edit` tool in Claude Code cannot overwrite existing text

**H5.** What is the chapter's three-part test for deciding whether a recurring job deserves its own subagent?
A. Takes more than an hour, runs daily, and needs the Opus model
B. Runs more than once a month, takes more than ten minutes by hand, and benefits from a fresh context
C. Has more than three steps, needs Write access, and touches more than one folder
D. Is requested by the user, has existing precedent in `obsidian-mind`, and fits in one file

**H6.** What does the built-in Explore subagent run on, and why?
A. Opus, for maximum reasoning quality on complex refactors
B. Haiku, for cost efficiency on a read-only scanning mandate
C. Sonnet, to match the parent's default model
D. Whichever model the user's last subagent used, for consistency

**H7.** Per the chapter's "Common Mistakes" section, what is the fix when a subagent duplicates work a hook already does?
A. Give the subagent a narrower tools allowlist
B. Merge the subagent and the hook into one file
C. Delete the subagent and trust the hook, since hooks fire automatically and cheaply
D. Convert the hook into a subagent for consistency

## Very Hard

**VH1.** The chapter says not every Claude Code release exposes a `background: true` field in subagent frontmatter. Given that, how does the book say a user should ensure two subagents actually launch concurrently?
A. Add `parallel: true` to both subagent frontmatters
B. Explicitly ask the parent to run them in parallel, since parallel behavior is controlled at the Task-tool invocation level
C. Launch them from two separate Claude Code sessions
D. Set `model: inherit` on both subagents

**VH2.** In the Friday wrap-up example, what three things run concurrently or near-concurrently, and what does the parent do itself during that window?
A. brag-spotter, cross-linker, and slack-archaeologist all run in parallel while the parent idles
B. brag-spotter and cross-linker run as subagents in parallel while the parent itself runs `/weekly-review`
C. brag-spotter runs first, then cross-linker, then the parent runs `/weekly-review` last
D. All three subagents run sequentially while the parent writes the daily note

**VH3.** Why does the chapter treat "subagent reads too much" as a distinct failure mode from "subagent writes to files the parent didn't expect," even though both stem from an under-specified prompt?
A. They don't differ; the chapter treats them as the same mistake
B. One is a cost/speed problem solved by bounding read scope with a default window; the other is a trust/safety problem solved by an explicit tools allowlist restricting write targets
C. Read scope is controlled by the `model` field, while write scope is controlled by the `description` field
D. Only writes can be restricted via frontmatter; reads cannot be bounded at all

**VH4.** Based on the chapter and the community research on subagent cost reported in this unit's notes, which statement best characterizes the actual trade-off of running subagents in parallel?
A. Parallel subagents are strictly cheaper and faster than sequential ones, with no downside
B. Parallel subagents trade wall-clock time for token cost — faster in real time, but not cheaper, since each context window is billed independently
C. Parallel subagents are only useful when fewer than three are run at once
D. Parallel subagents eliminate the need for an explicit tools allowlist

**VH5.** The chapter distinguishes plugin creation (a "long-shot") from a skill (a "one-shot"). What is the specific criterion given for which bucket a workflow like plugin-scaffolding falls into?
A. Whether the output is a single file or multiple files
B. Whether the work fits in one prompt's worth of context management, versus requiring design iteration across multiple turns
C. Whether the user has used the workflow before
D. Whether the workflow needs the `Write` tool

**VH6.** Per the chapter's loading-and-discovery notes, what is "one of the most common silent failures for new subagent authors"?
A. Forgetting to restart the session after editing a hook
B. A subagent needing a skill the parent has loaded, but not declaring it via `skills:` in its own frontmatter, so it runs but lacks the expected capability
C. Using relative paths in the parent's prompt instead of the subagent's
D. Naming a subagent the same as a built-in subagent like Explore

---
Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]
