Back to chapter: [[Chapter 7 - Skills That Pay Rent (-capture, -daily, -plan, -process-inbox)]]

# Chapter 7 - Quiz

No answers in this file. Answers: [[Chapter 7 - Quiz - Answers]]

## Medium

**M1.** What are the five skills this chapter ships?
A. /inbox, /today, /priority, /sort, /review
B. /capture, /daily, /plan, /process-inbox, /weekly-review
C. /note, /journal, /rank, /file, /summarize
D. /add, /open, /order, /triage, /recap

**M2.** Where does the chapter say to save all five skill files?
A. `.claude/skills/<name>/SKILL.md`
B. `.obsidian/commands/<name>.md`
C. `.claude/commands/<name>.md`
D. `_inbox/skills/<name>.md`

**M3.** What does `/capture` do with the user's one-line input?
A. Summarizes it into a shorter version before saving
B. Writes it, largely as-is, into a dated, slugged file in `_inbox/`
C. Appends it directly to today's daily file
D. Emails it to the user as a reminder

**M4.** What are the three H2 sections in the `/daily` template?
A. Intent, Done, Open
B. Plan, Log, Review
C. Goals, Tasks, Notes
D. Morning, Afternoon, Evening

**M5.** Where does `/plan`'s output go?
A. To a new file in `projects/`
B. To `daily/<monday>.md` automatically
C. To stdout only; it writes no file
D. To `_archive/weekly-reviews/`

**M6.** What does `/process-inbox` do when it is unsure of a file's destination?
A. It guesses the most likely folder and moves the file anyway
B. It deletes the file to be safe
C. It marks the row "needs review" and explains why, without inventing a destination
D. It leaves the file where it is and skips mentioning it

**M7.** What are the three H2 sections `/weekly-review` outputs?
A. Decisions, Work shipped, Open
B. Wins, Losses, Lessons
C. Monday, Wednesday, Friday
D. Projects, People, Priorities

**M8.** According to the chapter, what field in a skill's frontmatter matters most for most skills?
A. `model`
B. `allowed-tools`
C. `description`
D. `argument-hint`

## Hard

**H1.** What naming rule does the chapter give for skill slash-command names?
A. Lowercase letters, numbers, and hyphens only, max 64 characters
B. Any characters allowed except spaces, max 32 characters
C. Must start with a verb, max 20 characters
D. CamelCase required, no length limit stated

**H2.** Per the chapter, what happens if a workflow needs to read many files, hold a long context, or run several back-and-forth steps?
A. It should still be written as one large skill file
B. It stops being a skill and becomes a subagent
C. It should be split across exactly two hook events
D. It requires the SKILL.md format instead of the legacy format

**H3.** What two specific instructions did the author add to fix `/plan`'s early, hedged output?
A. "Use bullet points" and "Keep it under 100 words"
B. "Be opinionated about priority" and an instruction to name obvious conflicts
C. "Write in second person" and "Always recommend the newest project first"
D. "Cite a source for every ranking" and "Avoid naming specific projects"

**H4.** Why does `/process-inbox` explicitly avoid moving files automatically?
A. Claude Code lacks the file-system permissions to move files
B. Moving files would violate the five-folder naming convention
C. Auto-moving on AI judgment risks losing notes when Claude misroutes a file; the friction is the safety
D. Obsidian cannot detect file moves made outside its own UI

**H5.** What does the chapter say determines whether a repeated prompt should become a new skill?
A. Whether it has been typed in a similar shape more than twice
B. Whether it takes longer than 10 seconds to type
C. Whether a teammate has requested the same workflow
D. Whether the prompt involves more than one folder

**H6.** What two things does `/weekly-review` read to build its summary, according to the chapter?
A. The project READMEs and decisions.md files
B. The past seven days of `daily/<date>.md` files
C. The `_inbox/` routing table and the prior week's summary
D. The CLAUDE.md file and the hooks configuration

**H7.** What does the chapter say happens to `/weekly-review`'s output file?
A. It is appended to the current day's daily file
B. It is written to `_archive/weekly-reviews/<this-friday>.md`
C. It is printed to stdout only, same as `/plan`
D. It overwrites the previous week's summary file each time

## Very Hard

**V1.** What two Reddit threads/users does the chapter quote directly, and what does each one ask or report?
A. u/One_Interaction_149 reports not knowing what he wants the system to do; u/YouWillConcur asks the author to describe the playbook/heuristics in depth
B. u/One_Interaction_149 asks about sync options; u/YouWillConcur reports a failed install
C. Both users ask the same question about PARA method folder naming
D. u/YouWillConcur reports the smoke test failing; u/One_Interaction_149 asks about weekly-review scheduling

**V2.** Which of the following is explicitly named as something skills will NOT do for the user?
A. Produce markdown output
B. Accept arguments via `$ARGUMENTS`
C. Enforce schedules, since the runtime fires hooks on lifecycle events, not skills on cron schedules
D. Read files from a specified folder

**V3.** The chapter states a specific precedence/relationship between the legacy format and the new format when both exist for a skill with the same name. What does the chapter say about why it chose the legacy format for this chapter specifically?
A. The new SKILL.md format was not yet supported at the time of writing
B. The legacy format is the simpler one and matches the chapter's own outline phrasing
C. The new format requires a paid Claude Code plan
D. The legacy format is required for any skill that writes files to disk

**V4.** What is the chapter's stated estimate for how much of the vault's daily friction the five skills, together, are meant to eliminate?
A. Roughly 80%
B. Exactly 50%
C. Nearly 100%
D. The chapter gives no numeric estimate

**V5.** According to the chapter, what should a reader do instead of writing a `/decide-architecture` skill for a hard, non-routine architectural call?
A. Write it anyway, but mark the skill's frontmatter as `experimental`
B. Delegate the decision entirely to `/plan`'s opinionated output
C. Write down the context and think it through directly, since novel work is still the user's job
D. Convert the decision into a hook that fires on the next `git commit`

**V6.** The chapter frames the discipline of writing a good skill prompt as identical to the discipline behind which other artifact discussed earlier in the book?
A. The README files in each of the five folders
B. CLAUDE.md sections
C. The weekly sync cron job
D. The underscore-prefix naming convention

Back to chapter: [[Chapter 7 - Skills That Pay Rent (-capture, -daily, -plan, -process-inbox)]]
