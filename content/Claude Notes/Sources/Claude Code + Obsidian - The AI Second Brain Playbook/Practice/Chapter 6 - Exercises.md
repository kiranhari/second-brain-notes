Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]

# Chapter 6 — Exercises

1. Write the full `.claude/settings.json` `hooks` block from memory (or by checking your own vault's copy) for all five hooks in this chapter, including the correct matcher for each. Which two hooks have no matcher at all, and why does the chapter say a matcher isn't supported on them?

2. Trace the exact lifecycle of a single `Edit` tool call in a session that is using all five hooks. Which hook(s) fire as a direct result of that one Edit, and in what order relative to the user's prompt that caused it?

3. The PreCompact handler in this chapter does not write to the daily note directly — it injects a directive asking Claude to do the writing. Explain, in your own words, why a pure shell script could not do PreCompact's job the way PostToolUse's script can do its own job directly.

4. Design a sixth, hypothetical hook for your own vault (using any of the documented Claude Code lifecycle events, including ones not covered in this chapter) that would catch a gap the five hooks here don't cover. State the event name, the matcher you'd use, and what the handler would do.

5. The Stop hook's activity check depends entirely on the PostToolUse hook having already logged something. If you removed PostToolUse from your settings.json but left Stop in place, what would actually happen the next time Claude finishes a turn? Be specific about what the script checks and why it would behave the way it does.

6. The chapter claims hooks are "the progressive-disclosure mechanism" that answers a reader's objection about doc-based context systems getting too big. Pick one of the five hooks and explain specifically which "slice" of the vault it reads or writes, and why that's smaller than the whole vault.

Back to chapter: [[Chapter 6 - Five Hooks That Make CLAUDE.md Stick]]
