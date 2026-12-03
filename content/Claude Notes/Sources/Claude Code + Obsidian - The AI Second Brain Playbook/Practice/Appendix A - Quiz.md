Unit note: [[Appendix A - The Copy-Paste Artifacts Pack]]

# Appendix A - Quiz

## Medium

**1.** Where does the A1 CLAUDE.md template say it should be saved?
A. Inside `.claude/commands/`
B. At the root of the vault
C. Inside `_archive/config/`
D. Inside `people/me/`

**2.** Which hook event injects the full contents of CLAUDE.md into Claude's context?
A. `UserPromptSubmit`
B. `PostToolUse`
C. `SessionStart`
D. `Stop`

**3.** According to A2, where do the handler scripts conventionally live?
A. `.claude/scripts/`
B. `.claude/hooks/`
C. `.claude/handlers/`
D. Vault root, alongside CLAUDE.md

**4.** What does `/process-inbox` do when it finishes analyzing `_inbox/`?
A. Moves every file to its recommended destination automatically
B. Deletes files it can't classify
C. Outputs a table of current path, recommended destination, and reason, without moving anything
D. Archives the entire `_inbox/` folder

**5.** What tool list does the `brag-spotter` subagent use?
A. Read, Edit, Write, Glob
B. Read, Glob, Grep, Write
C. Read, Bash, Write
D. Edit, Write, Grep

**6.** Per A2, which hook explicitly exits silently if today's daily note has zero logged `## Vault Activity` entries?
A. `pre-compact.sh`
B. `session-start.sh`
C. `stop.sh`
D. `user-prompt-submit.sh`

**7.** What does the `weekly-review.md` generic skill (A3) write its output to?
A. `daily/<today>.md`
B. `_archive/weekly-reviews/<this-friday>.md`
C. `people/me/wins.md`
D. `_inbox/weekly-review.md`

**8.** Where should the three A4 subagent definition files be placed?
A. `.claude/commands/`
B. `.claude/agents/`
C. `.claude/subagents/`
D. `.claude/hooks/`

## Hard

**9.** The `user-prompt-submit.sh` hook extracts information from CLAUDE.md using which tool?
A. `jq`
B. `grep -P`
C. `awk`
D. `python3`

**10.** Which statement correctly distinguishes `cross-linker.md` from `slack-archaeologist.md`?
A. Both may freely edit any file they find a match in
B. `cross-linker` only proposes additions in a separate file and never modifies source files, while `slack-archaeologist` appends (never overwrites) directly into `people/<name>/profile.md`
C. `slack-archaeologist` only proposes additions in a separate file; `cross-linker` appends directly to source files
D. Neither subagent is allowed to write any file

**11.** According to the book's A2 description, what happens to `pre-compact.sh`'s output relative to a normal "context injection" hook?
A. It is identical in effect to `session-start.sh`'s context injection
B. It issues a directive instructing Claude to actively extract and write decisions to the daily note before compaction happens
C. It silently deletes the oldest daily note
D. It has no described effect; the book leaves it unspecified

**12.** Which weekly-review role variant explicitly reads per-client `scope.md` and `changes.md` files?
A. `weekly-review-pm.md`
B. `weekly-review-founder.md`
C. `weekly-review-freelancer.md`
D. `weekly-review-kw.md`

**13.** What does the book say should happen if the `brag-spotter` subagent finds fewer than 3 wins in the past 14 days?
A. It should invent plausible wins to fill out the three sections
B. It should say so honestly rather than invent wins
C. It should extend the search window to 30 days automatically
D. It should skip writing `people/me/wins.md` entirely

**14.** In the Session-Closer Rules section of A1, what is the explicit first action listed if active project work happened during a session?
A. Update people/ logs
B. Append a one-paragraph summary to daily/<today>.md
C. Archive the project folder
D. Run the cross-linker subagent

**15.** Per A2, which hook is matched specifically to `Edit|Write` tool calls (not all tool calls)?
A. `session-start.sh`
B. `stop.sh`
C. `post-tool-use.py`
D. `pre-compact.sh`

## Very Hard

**16.** The book states the three A4 subagents were "Adapted from" which published repository?
A. `github.com/regardo911/claude-obsidian-second-brain`
B. `github.com/breferrari/obsidian-mind`
C. `github.com/anthropics/claude-code`
D. `github.com/karpathy/llm-wiki`

**17.** In the companion repo's directory layout (A6), which chapter folder holds `vault-diagnostic.sh` and the link checker?
A. `chapters/09-role-weekly-reviews/`
B. `chapters/10-semantic-search/`
C. `chapters/11-diagnostic/`
D. `chapters/12-thirty-day-plan/`

**18.** According to A6, what happens with "Question 4" of the Appendix B1 diagnostic questions when the companion repo's diagnostic script runs?
A. It is answered automatically using only `awk` and `grep`
B. It prints "unknown" and tells the reader to run the cross-linker subagent instead
C. It is skipped silently with no output
D. It causes the script to exit with an error

**19.** Comparing the A1 CLAUDE.md template to the filled-in example already built in this vault for Chapter 5, which statement is most accurate?
A. They are unrelated artifacts with no structural connection
B. The Chapter 5 file is a separate, newer template that replaces A1
C. The Chapter 5 file is the same template instantiated with real example content (freelance backend developer); A1 is the blank version
D. A1 supersedes and should replace the Chapter 5 file entirely because it is more recent

**20.** Why does this unit's note describe the extracted source text as ending mid-sentence ("It will never print a count it did...")?
A. Because the appendix is intentionally written with an unfinished ending as a stylistic device
B. Because the available extracted text cuts off at the source page boundary before the sentence completes, and the note explicitly avoids inventing the missing words
C. Because the book was never finished and Appendix A is a draft
D. Because the sentence was a deliberate redaction by the publisher

**21.** Which of the following is true about overlap between Appendix A and earlier chapters' built examples in this vault, as identified in the unit note?
A. A5's four role-specific weekly-review variants are entirely new; no earlier chapter example folder contained them
B. A4's three subagents are new in Appendix A and did not exist in any earlier chapter's examples
C. A2's hooks are functionally different from Chapter 6's hooks, with new logic added
D. A1's CLAUDE.md template is identical in content (not just structure) to Chapter 5's worked example

---
Unit note: [[Appendix A - The Copy-Paste Artifacts Pack]]
