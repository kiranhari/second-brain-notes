Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]

# Chapter 6 — Quiz — Answers

## Medium

**M1. B** — Hooks are event triggers configured inside `.claude/settings.json`. The chapter is explicit: "A hook is an event trigger configured in .claude/settings.json." (A) is the common misconception the chapter directly corrects: `.claude/hooks/` is only a convention for where to keep scripts, not a folder the runtime scans. (C) CLAUDE.md is a policy document Claude reads, not a config format the runtime parses for hooks. (D) No such file is mentioned anywhere in the chapter.

**M2. C** — PostToolUse, matched on `Edit|Write`, fires after a successful tool call and logs it. (A) SessionStart fires only at session start/resume. (B) UserPromptSubmit fires before a prompt is processed, not after a tool call. (D) Stop fires when Claude finishes responding, not immediately after each tool call.

**M3. B** — The matcher is described as a regex that decides which tool calls or subevents the hook fires on (e.g., `Edit|Write`). (A) Timeouts are not discussed as a matcher function. (C) The matcher has nothing to do with folder location — that's set by the `command` path. (D) Version compatibility isn't what a matcher controls.

**M4. B** — The chapter states plainly that Bash is skipped because "many bash commands are read-only" and Read is skipped because it "would log every file Claude opens." (A) Both tools work fine with hooks generally; they're just excluded from this specific matcher by choice. (C) Bash and Read calls succeed constantly; that's not the reason. (D) Handler language has nothing to do with which tools are matched.

**M5. C** — The SessionStart handler reads `CLAUDE.md` and composes it into the context block. (A) It does not read the whole `projects/` folder. (B) It doesn't read the prior session's transcript. (D) It doesn't read `daily/` at all in this hook's handler.

**M6. C** — UserPromptSubmit and Stop both have no matcher field; both always fire. (A) SessionStart has `startup|resume`; PreCompact has `manual|auto` — both have matchers. (B) PostToolUse has `Edit|Write` as its matcher. (D) SessionStart has a matcher, so this pairing is wrong.

**M7. C** — `additionalContext` is the field the runtime uses to inject text into Claude's context window, as shown in the SessionStart example landing "before the first user prompt." (A) It is not written into CLAUDE.md itself. (B) It is not discarded; it's actively injected. (D) It supplements context; it does not replace or alter the user's own prompt text.

## Hard

**H1. B** — The chapter states: "SessionStart only supports command and mcp_tool handler types per the docs. Don't try a prompt handler here." (A), (C), and (D) all include either `prompt` or `agent`, both of which are explicitly excluded for this event.

**H2. B** — The chapter's reasoning: "Only Claude knows what counted as a decision in the current session's context. A pure shell script could not." It's a visibility problem, not a technical restriction. (A) is false — scripts can and do write to markdown elsewhere in the chapter (e.g., PostToolUse). (C) No such read-only restriction is described. (D) PreCompact fires before compaction by definition; the issue isn't timing, it's what information the script has access to.

**H3. C** — The script computes an activity count from `## Vault Activity` lines in today's daily file; if that count is zero, it exits with `exit 0` and emits nothing. (A) No time-based condition is described. (B) A missing Session Closing section would make the directive confusing once injected, but it would not by itself prevent the directive from firing — the activity check is what gates that. (D) Compaction status plays no role in Stop's logic.

**H4. B** — The chapter states directly that Stop's activity count "is computed from today's daily file, which is created by Hook 3. If Hook 3 isn't running, Hook 5 will silently do nothing because the activity count will always be zero." (A) is directly contradicted by that statement. (C) The dependency runs the other direction — PostToolUse doesn't need Stop to fire first. (D) Stop does not overwrite anything PostToolUse wrote; it only reads and appends additional sections.

**H5. B** — "Hooks are lifecycle event handlers. They fire automatically when the runtime detects the event. You don't trigger a hook by typing a slash command; the slash command IS a different mechanism." (A) The chapter explicitly rejects the idea that they're interchangeable terms for the same thing. (C) No such read/write restriction is described for either mechanism. (D) Both slash commands and hooks can fire at various points; this isn't an accurate timing distinction the chapter makes.

**H6. B** — The handler extracts "the first slug listed under ## Active Projects from your CLAUDE.md." (A) It does not touch daily notes. (C) It targets one specific heading's first matching entry, not every folder name in the file. (D) No timestamp extraction is described.

**H7. C** — The chapter warns: "Twenty lines puts you back at the CLAUDE.md ceiling problem at a smaller scale." (A) No hard five-line technical limit is described as enforced by the runtime. (B) No such storage restriction is mentioned. (D) The five-line count is a style recommendation, not a `jq`/JSON requirement.

## Very Hard

**VH1. B** — The chapter's own description: "SessionStart loads the active project file, not the whole vault... The loop is read-the-slice, write-the-slice, read-the-slice. At no point does Claude hold the whole vault in context." (A) No compression step is described; it's selective reading, not summarization. (C) No threading mechanism is mentioned. (D) PostToolUse also writes to the vault (the daily file), so it's false that only SessionStart touches it.

**VH2. C** — The chapter's honest answer: "hooks handle the start and end. Structured prompts and slice-based reads handle the middle. A three-hour session that piles up new context will still degrade — that's how attention budgets work in long-context models. The hooks help; they don't make the problem disappear." (A) Overstates the claim; the chapter explicitly denies full resolution. (B) Understates it; the chapter says hooks do help at the boundaries. (D) No such ten-minute manual-trigger recommendation appears anywhere in the text.

**VH3. B** — "If CLAUDE.md doesn't exist yet, the script falls through silently and emits an empty context block. The session still loads; Claude just won't have schema preloaded." (A) No fatal error is described. (C) No auto-creation behavior is mentioned. (D) SessionStart still runs and still emits output, just an empty one.

**VH4. B** — Web research conducted for this chapter's note confirmed `breferrari/obsidian-mind` is real and public, but found its star count has grown considerably past the book's cited "~2,000," and could not locate or confirm the specific Reddit post attributed to u/gawein. (A) and (C) are both contradicted by the confirmed existence of the repo. (D) is contradicted by the explicitly noted discrepancy.

**VH5. B** — "Resist asking the directive to extract too much (open questions, action items, every TODO). The wider the ask, the more the daily note inflates with low-value entries. Decisions are what's worth preserving." (A) No character-limit reasoning is given. (C) Stop's directive is about Session Closing rules, not a substitute extraction of open questions during PreCompact specifically. (D) PreCompact's directive explicitly can write multiple bullets under one heading, not just the heading alone.

**VH6. B** — "the variable CLAUDE_PROJECT_DIR is exported by Claude Code into every hook handler. It points at the directory you launched claude from. The scripts below default to . if it is unset." (A) The scripts read it, they don't define it. (C) All five scripts in the chapter reference it, not just SessionStart's. (D) It's exported by the runtime automatically, not something the user sets in settings.json.

**VH7. C** — This best matches the chapter's own candid admissions: hooks "handle the start and end," don't eliminate mid-session degradation, explicitly reference and depend on CLAUDE.md sections existing correctly (e.g., the Session Closing section named by Stop), and Chapter 10 is explicitly deferred to for scale-related mitigation. (A) The hooks are built to reinforce CLAUDE.md, not replace it — several hooks read it directly. (B) The chapter explicitly defers scale issues to Chapter 10 rather than claiming to solve them. (D) Several gotchas (missing CLAUDE.md sections, dependency between hooks) show real maintenance and content dependencies exist.

Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]
