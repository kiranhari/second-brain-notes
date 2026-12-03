Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]

# Chapter 8 - Quiz - Answers

## Medium

**M1. Correct: B.** `.claude/agents/<name>.md` is the exact path the chapter gives for project-scoped subagents; user-scoped ones live at `~/.claude/agents/<name>.md`.
- A is wrong: `.claude/skills/` is where skills live (Chapter 7's territory), a different mechanism.
- C is wrong: `.claude/hooks/` is not described as a markdown-file location for subagents in this chapter.
- D is wrong: Obsidian itself has no `agents` folder concept; subagents are a Claude Code feature, not an Obsidian plugin feature.

**M2. Correct: B.** The chapter states explicitly that `name` and `description` are the two required frontmatter fields.
- A, C, and D are wrong because `tools` and `model` are both described as optional fields for fine-tuning, not required ones.

**M3. Correct: B.** This is the chapter's central structural distinction: skills share the parent's context window and run sequentially, while subagents launch via the Task tool into a genuinely independent, isolated context.
- A is wrong: both skills and subagents can read and write depending on configuration; the chapter never claims this one-directional restriction.
- C is wrong: the chapter says subagents (not skills) require a restart or `/agents` reload to load a new file.
- D is wrong: both are markdown files with YAML frontmatter; neither uses JSON.

**M4. Correct: B.** The chapter specifies three H2 sections, each a bulleted list, with each item dated.
- A is wrong: brag-spotter extracts and writes wins, it does not copy whole notes verbatim.
- C is wrong: the output is sectioned and bulleted, not a single paragraph.
- D is wrong: the specified format is markdown, not JSON.

**M5. Correct: C.** The chapter is explicit: "If the daily/ files are sparse and you can't find at least three wins, say so honestly. Do not invent wins to fill space."
- A is wrong: this is the exact behavior the chapter forbids.
- B is wrong: the subagent still runs and reports honestly; it does not refuse outright.
- D is wrong: the definition of a "win" is fixed in the prompt, not adjustable to hit a quota.

**M6. Correct: C.** The chapter states cross-linker should skip `_archive/` entirely, since links there are "by definition not in the active workspace."
- A, B, and D are wrong: `daily/`, `people/`, and `projects/` are all explicitly included in cross-linker's read scope, along with `_inbox/`.

**M7. Correct: B.** `tools:` is the frontmatter field that restricts which tools (Read, Glob, Grep, Write, Edit, etc.) a subagent may use.
- A is wrong: Obsidian plugins are unrelated to this frontmatter field.
- C is wrong: invocation order is controlled by the parent's prompt and Task tool calls, not by `tools:`.
- D is wrong: that is the role of the `model:` field, a separate setting.

## Hard

**H1. Correct: B.** The chapter's reasoning is about context capacity: at 200 notes the parent can hold the relevant slice in its own context; at 2,000 it cannot, so offloading scans to a subagent (which reports back only a summary) becomes necessary rather than optional.
- A is wrong: subagents work at any note count; the chapter frames it as a growing necessity, not a functional cutoff.
- C and D are wrong: neither Obsidian's search indexing nor Claude Code's pricing tiers are mentioned anywhere in the chapter in connection with note count.

**H2. Correct: B.** The chapter states directly that false positives are worse than missed links because the user spends review time on them; a guessed wrong link is the concrete version of that risk.
- A is wrong: speed is not the concern raised; correctness and review burden are.
- C is wrong: guessing wrong does not involve exceeding the tools allowlist, which governs write targets, not reasoning accuracy.
- D is wrong: this isn't related to date-range re-invocation at all.

**H3. Correct: C.** The chapter states plainly that subagents load at session start, and a new file added mid-session is not visible to the parent until a restart or an `/agents` reload.
- A is wrong: this is precisely what does not happen automatically, per the chapter.
- B is wrong: no error is described; the subagent is simply not visible yet.
- D is wrong: nothing in the chapter describes overwriting another subagent.

**H4. Correct: C.** The chapter calls the append-only discipline "load-bearing" precisely because it preserves a dated history you can read backward, rather than risking a rewrite based on incomplete information from one thread.
- A is wrong: this is a design choice in the prompt, not a technical limitation of Obsidian's markdown format.
- B is wrong: speed is not the stated rationale.
- D is wrong: the `Edit` tool is capable of overwriting text; the restriction is a deliberate instruction in the subagent's prompt, not a tool limitation.

**H5. Correct: B.** This is the chapter's exact rule, quoted directly: "if you have a job that runs more than once a month, takes more than ten minutes by hand, and benefits from a fresh context, write a subagent."
- A, C, and D all substitute different (unstated) criteria not found in the chapter's actual test.

**H6. Correct: B.** The chapter states Explore "runs on Haiku for cost efficiency" given its read-only scanning mandate.
- A, C, and D all name models or logic not stated in the text; only Haiku is mentioned for Explore.

**H7. Correct: C.** The chapter's fix for this exact mistake: "delete the subagent; trust the hook. Hooks fire automatically and cheaply; subagents launch on demand and burn a context window."
- A is wrong: narrowing tools doesn't address true duplication of effort, it only limits scope.
- B is wrong: the chapter recommends deletion of the redundant subagent, not merging the two mechanisms.
- D is wrong: this reverses the chapter's actual recommendation.

## Very Hard

**VH1. Correct: B.** The chapter states parallel behavior is controlled at the Task-tool invocation level by the parent, and to be sure, the user should ask explicitly, e.g., "Run brag-spotter and cross-linker in parallel against the past 7 days."
- A is wrong: no `parallel:` frontmatter field is described in the chapter.
- C is wrong: nothing in the chapter suggests separate sessions are needed for parallelism.
- D is wrong: `model: inherit` concerns which model a subagent uses, not concurrency.

**VH2. Correct: B.** The Friday wrap-up example has brag-spotter and cross-linker running as parallel subagents while the parent session runs `/weekly-review` itself during the same window.
- A is wrong: slack-archaeologist is not part of this particular example; only brag-spotter and cross-linker are, alongside the parent's own `/weekly-review` run.
- C and D are wrong: the whole point of the example is that these run concurrently, not sequentially, to save wall-clock time.

**VH3. Correct: B.** "Subagent reads too much" is a cost and latency problem the chapter fixes by bounding scope in the prompt with a default window (e.g., past 30 days); "subagent writes to files the parent didn't expect" is a trust and safety problem fixed by an explicit `tools:` allowlist that restricts write targets. They are related but address different failure surfaces.
- A is wrong: the chapter lists these as two separate common mistakes with two separate fixes.
- C is wrong: neither `model` nor `description` are the fields controlling these behaviors; it's read-scope instructions in the prompt body and the `tools:` field respectively.
- D is wrong: read scope can be bounded too, just via prompt instructions rather than a frontmatter field.

**VH4. Correct: B.** This synthesizes the chapter's own parallel-execution claims with the community cost data in this unit's "What the source doesn't tell you" section: parallelism buys wall-clock speed, but each subagent is still a separately billed context window, so the aggregate token cost is not reduced and can be substantially higher.
- A is wrong: "no downside" contradicts the documented token-cost multiplier.
- C is wrong: no such numeric cutoff is stated anywhere.
- D is wrong: the tools allowlist remains necessary regardless of parallel or sequential execution; the two concerns are independent.

**VH5. Correct: B.** The chapter states plainly: "The line is whether the work fits in one prompt's worth of context-management." Plugin creation requires design-iterating across multiple turns, which does not fit a one-shot skill prompt.
- A is wrong: file count is not the stated criterion; a one-file task could still need a subagent if the work itself is iterative.
- C is wrong: prior usage history is not mentioned as a factor.
- D is wrong: needing `Write` is common to many skills and subagents alike and is not the distinguishing criterion given.

**VH6. Correct: B.** The chapter states this directly: a subagent needing a parent-loaded skill must declare it via `skills:` in its own frontmatter, or it will run but silently lack the expected tool, producing "a confusing partial output" — called one of the most common silent failures for new authors.
- A is wrong: that failure mode concerns hooks, not this specific skills-inheritance issue.
- C is wrong: the chapter's path-related warning is about working-directory state, not this skills-declaration issue, and is framed differently.
- D is wrong: name collisions with built-ins are not discussed in the chapter.

---
Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]
