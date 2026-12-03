Unit note: [[Appendix A - The Copy-Paste Artifacts Pack]]

# Appendix A - Quiz - Answers

## Medium

**1. B — At the root of the vault.** The book's instruction says explicitly "Save at the root of your vault as CLAUDE.md." (A) confuses it with the skill files, which do live in `.claude/commands/`. (C) and (D) are fabricated locations not mentioned anywhere in the text.

**2. C — `SessionStart`.** `session-start.sh` reads CLAUDE.md and emits it as `additionalContext` with `hookEventName: "SessionStart"`. (A) `UserPromptSubmit` only injects a short condensed reminder, not the full file. (B) `PostToolUse` only logs edits/writes. (D) `Stop` only triggers the session-closer directive.

**3. B — `.claude/hooks/`.** The text states "Handler scripts live at .claude/hooks/ by convention." (A), (C), and (D) are not the stated convention; (D) is explicitly wrong since CLAUDE.md lives at the vault root, not alongside hook scripts.

**4. C — Outputs a table... without moving anything.** The skill text is explicit: "Do NOT move files automatically. Wait for confirmation." (A) directly contradicts that instruction. (B) and (D) describe destructive actions never mentioned in the skill.

**5. B — Read, Glob, Grep, Write.** This is `brag-spotter`'s exact frontmatter `tools` line. (A) is actually `slack-archaeologist`'s tool list. (C) and (D) are not any of the three subagents' actual tool lists.

**6. C — `stop.sh`.** It checks the Vault Activity count and does `[[ "$ACTIVITY" -eq 0 ]] && exit 0`. (A) `pre-compact.sh` has its own "if no decisions were made, do nothing" instruction but doesn't check Vault Activity counts via that mechanism. (B) and (D) don't contain this exit-silently logic at all.

**7. B — `_archive/weekly-reviews/<this-friday>.md`.** Stated directly in the skill: "Output to _archive/weekly-reviews/<this-friday>.md." (A), (C), (D) are destinations used by other artifacts (daily note, brag-spotter, and a fabricated path respectively), not this skill.

**8. B — `.claude/agents/`.** The book states "Drop into .claude/agents/<name>.md" for A4. (A) is where skills go, not subagents. (C) and (D) are not real conventions used in the text.

## Hard

**9. C — `awk`.** The script literally begins its extraction with `ACTIVE=$(awk '/^## Active Projects/...`. (A) `jq` is used afterward only to format the final JSON output, not to parse CLAUDE.md. (B) and (D) are not used in this script at all.

**10. B.** `cross-linker.md` says "Do NOT modify source files" and writes only to `_archive/cross-link-suggestions.md`; `slack-archaeologist.md` says "Do NOT modify existing content; only append" directly into `people/<name>/profile.md`. (A) is false — neither may freely edit anything they want. (C) reverses the two subagents' actual behavior. (D) is false since both subagents do write files (just differently scoped).

**11. B.** The book's description frames `pre-compact.sh` as issuing a `DIRECTIVE` telling Claude to scan for decisions and write them to the daily note before compaction — an active instruction, not passive context. (A) is wrong because `session-start.sh` just dumps CLAUDE.md verbatim, a different mechanism. (C) and (D) are not described anywhere in the text.

**12. C — `weekly-review-freelancer.md`.** Its steps explicitly say "Read scope.md (original agreement)" and "Read changes.md (scope deltas over time)" per client. None of the other three variants reference `scope.md`/`changes.md` at all.

**13. B — It should say so honestly rather than invent wins.** Direct quote: "If fewer than 3 wins found, say so honestly. Do not invent wins." (A) is the opposite of the instruction. (C) and (D) are not mentioned as fallback behaviors anywhere in the text.

**14. B — Append a one-paragraph summary to daily/<today>.md.** This is listed first under Session-Closer Rules in A1. (A) and (B)-adjacent items (updating people/ logs) appear in `stop.sh`'s directive, not as A1's first listed rule. (C) and (D) aren't part of the Session-Closer Rules at all.

**15. C — `post-tool-use.py`.** Its settings.json matcher is explicitly `"Edit|Write"`. (A) `session-start.sh` matches `"startup|resume"`. (B) `stop.sh` has no matcher (fires on all Stop events). (D) `pre-compact.sh` matches `"manual|auto"`, which are compaction trigger types, not tool names.

## Very Hard

**16. B — `github.com/breferrari/obsidian-mind`.** The text states directly: "Adapted from the published obsidian-mind repo at github.com/breferrari/obsidian-mind (MIT-licensed)." (A) is the companion repo for the whole book, a different project. (C) and (D) are not mentioned as the subagents' source anywhere in the appendix.

**17. C — `chapters/11-diagnostic/`.** The directory tree lists it directly: "chapters/11-diagnostic/ — vault-diagnostic.sh and the link checker." The other three options hold different content per the same tree (role-weekly-reviews, semantic-search install steps, and the 30-day plan template, respectively).

**18. B.** The text states: "Question 4 needs the cross-linker subagent, so it prints unknown and asks you to run it." (A) is wrong — it's explicitly the one question the script can't answer with simple text parsing. (C) and (D) contradict the stated behavior (it prints something, and doesn't error out).

**19. C.** Confirmed by direct comparison: Chapter 5's `Ch5-CLAUDE.md` in this vault is the same six-section structure with the bracketed placeholders replaced by the book's own worked freelancer example; A1 is the blank, bracket-intact version of the identical template. (A) is false given the identical structure. (B) and (D) incorrectly claim one artifact replaces or supersedes the other — the unit note treats them as complementary (template vs. filled instance), not as competing versions.

**20. B.** The unit note is explicit that the extracted source text (a plain-text file derived from a page-range-limited PDF excerpt) cuts off mid-sentence at the available material's boundary, and states plainly it could not be completed "without inventing text." (A), (C), and (D) are speculative explanations not supported by anything in the available source — the note deliberately avoids claiming a reason beyond the page-boundary cutoff.

**21. A.** The unit note's overlap analysis states A5's four role variants are new because "no `Ch9-*` example folder existed in this vault before this appendix." (B) is false — A4's three subagents were already built and identical in `Examples/Ch8-Subagents/`. (C) is false — the note states A2's hooks are "byte-for-byte the same hook logic" as Chapter 6's. (D) is false — A1 and Chapter 5 share structure, but Chapter 5's content (the filled freelance example) differs from A1's bracketed placeholder content.

---
Unit note: [[Appendix A - The Copy-Paste Artifacts Pack]]
