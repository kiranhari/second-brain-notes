Chapter note: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]

# Chapter 5 — Quiz

## Medium

**M1.** According to the Anthropic documentation quoted in the chapter, what do they say Claude treats CLAUDE.md files as?
A. A hard contract Claude must execute literally
B. Context, not enforced configuration
C. A compiled configuration file parsed before the system prompt
D. A deprecated feature replaced by hooks

**M2.** What is the book's own tighter line-count recommendation for a main CLAUDE.md, as distinct from Anthropic's broader under-200-line guidance?
A. 10-30 lines
B. 80-150 lines
C. 150-200 lines exactly
D. 300-500 lines

**M3.** Which of the following is the first of the three named failure modes for why a CLAUDE.md won't stick?
A. Over-prescription
B. Length
C. Wrong file location
D. Missing frontmatter

**M4.** The chapter's fix for "vagueness" as a failure mode is to:
A. Add more ALL-CAPS emphasis to the vague rule
B. Delete the rule entirely and let Claude infer it
C. Point the rule at a specific path, file, or example
D. Move the rule into `CLAUDE.local.md`

**M5.** What is the correct first section in the chapter's seven-section template?
A. Anti-Patterns
B. Folder Schema
C. Identity
D. Active Projects

**M6.** In the chapter's worked example CLAUDE.md, how many lines does the complete file run to?
A. 42 lines
B. 109 lines
C. 200 lines
D. 285 lines

**M7.** What does the chapter say `_archive/` should never have written to it directly, according to the worked example's Anti-Patterns section?
A. New files
B. Old decisions
C. Session summaries
D. People profiles

**M8.** Which section of the seven-section template does the chapter say "goes stale fastest, which is fine"?
A. Identity
B. Active Projects
C. Decision Log Pointer
D. Anti-Patterns

## Hard

**H1.** The chapter states there's no hard truncation point for CLAUDE.md files. What does it say actually happens as a file grows very long instead of being cut off?
A. It gets compressed automatically by Claude Code
B. It gets split into multiple files automatically
C. It simply gets less effective as it grows
D. It triggers a warning dialog in the terminal

**H2.** Per the chapter, why does over-prescription (many equal-weight NEVER rules) specifically fail?
A. Claude Code has a hard limit on the number of NEVER statements it will parse
B. It doesn't establish priority, so Claude can't tell which rule matters most when two conflict
C. ALL-CAPS text is stripped by the Claude Code parser before reaching the model
D. Anti-Patterns sections are ignored entirely by design

**H3.** What is the chapter's stated maximum import depth for the `@path/to/file.md` import syntax?
A. Two hops
B. Three hops
C. Five hops
D. Ten hops

**H4.** According to the chapter, what should the user-scoped `~/.claude/CLAUDE.md` file be kept under, in line count, as a target?
A. Under 10 lines
B. Under 30 lines
C. Under 80 lines
D. Under 150 lines

**H5.** What is the stated load cascade order when `CLAUDE.md`, `CLAUDE.local.md`, and `~/.claude/CLAUDE.md` are all present?
A. local → project → user
B. user → local → project
C. user → project → local
D. project → user → local

**H6.** The chapter explains the "ceiling" CLAUDE.md hits in long sessions. What does it say is actually happening, in terms of the model's behavior?
A. The model literally forgets the file once the context window fills past capacity
B. The file gets silently deleted from context during compaction
C. The recent conversation tokens carry more relative weight than the earlier policy tokens
D. Claude Code deprioritizes CLAUDE.md after exactly ten user turns

**H7.** Which lifecycle hook does the chapter say is responsible for triggering the Session-Closer Rules even if the user forgets to invoke them?
A. SessionStart
B. UserPromptSubmit
C. Stop
D. PreCompact

## Very Hard

**V1.** The chapter opens with a Reddit comment from u/fredjutsu about a 285-line operating manual. Whose operating manual was that comment responding to?
A. fredjutsu's own
B. gawein's
C. Karpathy's
D. The book author's own example

**V2.** The chapter states the load-order rule explains why putting Anti-Patterns first produces a specific kind of model behavior. What behavior does it specifically name?
A. The model becomes more concise in its responses
B. The model hedges constantly
C. The model refuses to answer most prompts
D. The model starts asking for API keys

**V3.** Per the chapter's build step, what should a reader do if they list more than five active projects in the Active Projects section?
A. Split Active Projects into two separate CLAUDE.md sections
B. Move the extra projects into Anti-Patterns as exceptions
C. Archive the projects that haven't moved in two weeks before continuing
D. Leave all of them in place since more detail is always better

**V4.** The chapter distinguishes direct content from pointers across the seven sections. Which section is the chapter explicit is the only one carrying direct content, with everything else functioning as a forwarding address?
A. Folder Schema
B. Identity
C. Decision Log Pointer
D. Session-Closer Rules

**V5.** According to the chapter, what specifically happens to CLAUDE.md and the active project file at `SessionStart`?
A. They are summarized by a smaller model before being shown to the user
B. They are loaded before the first prompt
C. They are validated against a JSON schema and rejected if invalid
D. They are merged into a single temporary file for that session only

**V6.** The chapter gives a real (if truncated) Reddit quote about CLAUDE.md files hitting a ceiling. What word was the quote truncated mid-word at?
A. "configuration"
B. "ceiling"
C. "adherence"
D. "suggestion"

**V7.** Per the chapter's sequencing advice, which specific trigger justifies finally adding `~/.claude/CLAUDE.md` rather than deferring it?
A. The main CLAUDE.md exceeds 200 lines
B. The user opens Claude Code in three different directories and wants all three to know their name
C. The user wants to gitignore an API key
D. The user adds a sixth active project

Chapter note: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]
