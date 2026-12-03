Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]

# Chapter 6 — Quiz

## Medium

**M1.** Where does a Claude Code hook actually get configured?
A. In a special `.claude/hooks/` folder that the runtime scans automatically
B. As an event trigger inside `.claude/settings.json`
C. Inside CLAUDE.md under a `## Hooks` heading
D. In a separate `hooks.yaml` file at the vault root

**M2.** Which hook fires after every successful `Edit` or `Write` tool call in this chapter's setup?
A. SessionStart
B. UserPromptSubmit
C. PostToolUse
D. Stop

**M3.** What is the purpose of the `matcher` field in a hook configuration?
A. It sets a timeout for how long the handler script can run
B. It is a regex that filters which tool names or subevents the hook fires on
C. It names the folder the handler script must live in
D. It specifies which version of Claude Code the hook is compatible with

**M4.** Why do the PostToolUse examples in this chapter skip the `Bash` and `Read` tools?
A. Bash and Read tool calls are not supported by the hooks system
B. Bash is too noisy (many commands are read-only) and Read would log every file Claude opens
C. Bash and Read calls never succeed, so PostToolUse would never fire for them
D. Logging Bash and Read would require a different handler language

**M5.** What does the SessionStart hook's handler read in this chapter's example?
A. Every file in the `projects/` folder
B. The full transcript of the previous session
C. CLAUDE.md
D. Only the `daily/` folder's most recent file

**M6.** Which two hooks in this chapter's configuration have no `matcher` specified at all?
A. SessionStart and PreCompact
B. PostToolUse and Stop
C. UserPromptSubmit and Stop
D. SessionStart and UserPromptSubmit

**M7.** What does `additionalContext` in a hook's JSON output actually do?
A. It gets written permanently into CLAUDE.md
B. It is discarded unless the user explicitly asks to see it
C. It lands in Claude's context window, effectively injecting information into the session
D. It replaces the user's next prompt before Claude sees it

## Hard

**H1.** The chapter states SessionStart only supports two handler types. What are they?
A. `prompt` and `agent`
B. `command` and `mcp_tool`
C. `command` and `prompt`
D. `agent` and `mcp_tool`

**H2.** Why can't a plain shell script do what the PreCompact handler's directive asks Claude to do?
A. Shell scripts cannot write to markdown files
B. Only Claude, from inside the live session, has the context needed to judge what counts as a "decision" worth preserving
C. PreCompact hooks are restricted to read-only operations by the runtime
D. Shell scripts cannot run before compaction, only after it

**H3.** In the Stop hook's handler, what condition causes the script to exit silently without injecting any directive?
A. The user has not typed a message in over ten minutes
B. CLAUDE.md does not contain a Session Closing section
C. Today's daily file has zero logged lines under `## Vault Activity`
D. The session has not yet reached its first compaction

**H4.** What is the described dependency relationship between the PostToolUse and Stop hooks?
A. They are entirely independent; removing one has no effect on the other
B. Stop's activity check relies on PostToolUse having already logged entries, so disabling PostToolUse makes Stop silently do nothing
C. PostToolUse cannot fire unless Stop has fired first in the same turn
D. Stop overwrites whatever PostToolUse wrote earlier in the session

**H5.** According to the chapter, what is the actual difference between a "hook" and a slash command or skill that does similar work?
A. There is no real difference; they are two names for the same mechanism
B. Hooks fire automatically on lifecycle events; slash commands/skills are manually invoked on demand
C. Hooks can only read files; slash commands can only write files
D. Slash commands run before the session starts, while hooks only run after it ends

**H6.** What specifically does the UserPromptSubmit handler's `awk` pipeline extract from CLAUDE.md?
A. The full text of the most recent daily note
B. The first project slug listed under the `## Active Projects` heading
C. A list of every folder name mentioned anywhere in the file
D. The timestamp of the last time CLAUDE.md was edited

**H7.** Why does the chapter recommend keeping the UserPromptSubmit reminder to about five lines?
A. Claude Code enforces a hard five-line limit on `additionalContext` for this event
B. Longer reminders would need to be stored in a separate file, which the event does not support
C. A long reminder re-creates CLAUDE.md's own "gets too big to be effective" problem at a smaller scale
D. Five lines is the minimum needed for valid JSON output from `jq`

## Very Hard

**VH1.** The chapter frames the five hooks as answering a reader's objection about "progressive disclosure" in doc-based context systems. What is the actual mechanism that makes this true?
A. Each hook compresses the entire vault into a shorter summary before injecting it
B. Each hook reads or writes only the slice of the vault relevant to the current moment, so the full vault is never held in context at once
C. The hooks run on a separate thread so vault size never affects context window usage
D. Only SessionStart ever touches the vault; the other four hooks operate purely on in-memory session data

**VH2.** A reader asks whether hooks solve the "context-window blowout" problem over a long session. What is the chapter's own honest answer?
A. Yes, fully: with all five hooks installed, long sessions never degrade
B. No: hooks provide no benefit at all for long-session degradation
C. Hooks handle the start and end of a session; a very long session will still degrade in the middle, since that reflects how attention budgets work in long-context models
D. Only PreCompact addresses this, and only if compaction is manually triggered every ten minutes

**VH3.** What does the chapter say happens if CLAUDE.md does not yet exist when SessionStart's handler runs?
A. The hook throws a fatal error and the session fails to start
B. The script falls through silently and emits an empty context block; the session still loads without schema preloaded
C. The runtime automatically creates a default CLAUDE.md before continuing
D. SessionStart is skipped entirely for that session

**VH4.** Regarding `github.com/breferrari/obsidian-mind`, what does this note's own research process establish, beyond what the book states?
A. The repository does not actually exist
B. The repository is real, but its star count has grown past the book's cited figure, and the specific Reddit post by u/gawein could not be independently confirmed
C. The repository has since been taken down and is no longer accessible
D. The book's star count and the independently found star count match exactly

**VH5.** Why does the chapter instruct the PreCompact directive to avoid asking for "open questions, action items, every TODO" in addition to decisions?
A. Claude Code hooks have a hard character limit that would be exceeded
B. The wider the extraction net, the more the daily note fills with low-value entries; decisions specifically are what's worth preserving
C. Those categories are already captured automatically by the Stop hook
D. PreCompact is not permitted to write anything except a single heading

**VH6.** What is the described relationship between `CLAUDE_PROJECT_DIR` and the hook scripts in this chapter?
A. It is a variable the hook scripts must define themselves before use
B. It is exported by Claude Code into every hook handler and points at the directory `claude` was launched from; scripts default to `.` if unset
C. It only applies to the SessionStart hook and no others
D. It is set manually by the user inside `.claude/settings.json`

**VH7.** Based on the chapter's own candid framing, which statement best characterizes the limits of this chapter's five-hook system?
A. It completely replaces the need for a well-written CLAUDE.md
B. It eliminates all need for Chapter 10's later discussion of vault scale
C. It mitigates specific session boundaries (start, tool-use, pre-compaction, end) but does not prevent all forms of in-session context degradation, and depends on an already well-structured CLAUDE.md to reference correctly
D. It requires no maintenance once installed and works identically regardless of CLAUDE.md's content

Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]
