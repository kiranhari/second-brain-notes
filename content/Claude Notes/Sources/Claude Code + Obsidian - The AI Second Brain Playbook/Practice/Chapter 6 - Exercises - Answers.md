Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]

# Chapter 6 — Exercises — Answers

**1. The full settings.json hooks block and matcher reasoning**

```json
{
  "hooks": {
    "SessionStart": [
      { "matcher": "startup|resume", "hooks": [{ "type": "command", "command": ".claude/hooks/session-start.sh" }] }
    ],
    "UserPromptSubmit": [
      { "hooks": [{ "type": "command", "command": ".claude/hooks/user-prompt-submit.sh" }] }
    ],
    "PostToolUse": [
      { "matcher": "Edit|Write", "hooks": [{ "type": "command", "command": ".claude/hooks/post-tool-use.py" }] }
    ],
    "PreCompact": [
      { "matcher": "manual|auto", "hooks": [{ "type": "command", "command": ".claude/hooks/pre-compact.sh" }] }
    ],
    "Stop": [
      { "hooks": [{ "type": "command", "command": ".claude/hooks/stop.sh" }] }
    ]
  }
}
```
UserPromptSubmit and Stop have no matcher block at all. The chapter states this is by design: UserPromptSubmit's docs explicitly say a matcher is not supported on that event, because every single prompt should trigger it. Stop similarly always fires, every time Claude finishes responding, with the filtering logic (did anything actually happen) handled inside the handler script itself rather than at the matcher level.

**2. Lifecycle trace of one Edit call**

Order: (a) SessionStart already fired once, at the start of the session, before any of this. (b) The user types a prompt — UserPromptSubmit fires first, injecting the 5-line reminder before Claude even sees the prompt content. (c) Claude processes the prompt and decides to call the Edit tool. (d) The Edit tool call succeeds — PostToolUse fires immediately after, matching `Edit|Write`, and appends a line to today's daily file. (e) Claude finishes composing its response to the user — Stop fires, checks whether today's daily file has any `## Vault Activity` entries (it does, because of step d), and injects the Session Closing directive. PreCompact does not fire in this trace unless the session's context also happens to hit a compaction trigger during or after this turn.

**3. Why PreCompact must delegate instead of writing directly**

PostToolUse's script has everything it needs in the tool-call JSON payload itself: the tool name and the file path are structured data a shell/Python script can parse directly, so the script can write the log line with zero interpretation. PreCompact's task is different: "extract the decisions made in this session" is not structured data sitting in a JSON payload — it requires reading and judging the unstructured conversation history, understanding which exchanges constituted an actual decision versus idle discussion, and summarizing each one in one line. A shell script has no access to that conversation content or the judgment needed to interpret it; only the model itself, mid-session, has both. So PreCompact's handler's real job is to hand the task to the party that can actually do it, by injecting a directive as context rather than attempting the extraction in bash.

**4. A hypothetical sixth hook**

One reasonable design: a `PostToolUse` hook matched on `Bash` specifically (the chapter's five deliberately skip Bash as "too noisy"), narrowed with a more specific regex or an internal filter inside the handler to only log Bash commands that look destructive (e.g. containing `rm`, `git reset --hard`, `DROP TABLE`). The handler would append a line to a separate `_archive/command-log.md` file rather than the daily note, keeping a security-flavored audit trail distinct from the general edit log, without reintroducing the noise problem the chapter explicitly avoided by excluding Bash wholesale.

**5. What happens to Stop if PostToolUse is removed**

Stop's script reads today's `daily/<date>.md` file and counts lines under `## Vault Activity`. If PostToolUse never runs, no `## Vault Activity` section ever gets written (or it exists but stays empty), so the `ACTIVITY` count computed by the `awk`/`grep -c` pipeline will always evaluate to zero. The script's `[[ "$ACTIVITY" -eq 0 ]] && exit 0` line then fires every single time, meaning Stop will exit silently on every turn, regardless of what actually happened in the session. The chapter calls this out directly: "the hooks are ordered for a reason," meaning Stop's usefulness is structurally dependent on PostToolUse already being wired up correctly.

**6. Progressive disclosure, worked through one hook**

Take SessionStart: rather than loading the entire vault (every project folder, every daily note, every person's log) into Claude's context at the start of a session, its handler reads exactly one file, CLAUDE.md, and emits that single block as `additionalContext`. That's the "slice": the policy document and whatever active-project pointer lives inside it, not the hundreds of other notes that might exist in `projects/`, `daily/`, or `people/`. The chapter's framing is that each of the five hooks reads or writes only the slice relevant to the moment it fires (SessionStart = CLAUDE.md; UserPromptSubmit = the folder-schema reminder; PostToolUse = the one file just edited), so the full vault is never held in context at once, only ever the part relevant to the current operation.

Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]
