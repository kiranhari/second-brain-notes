Unit note: [[Appendix B - The 20-Minute Vault Diagnostic]]

# Appendix B - Quiz - Answers

## Medium

**M1. Correct: B. More than 5.**
The appendix's B1 table gives "More than 5" as the threshold for dead wikilinks. A (3), C (10), and D (20) are thresholds from other checks or from the separate `link-check.sh` cadence (B3), not Q1.

**M2. Correct: B. Process the inbox now; route to real folders or `_archive/`.**
This is the exact named fix in the B1 table for Q2. A describes a destructive action never stated in the text. C is the fix for Q1 and Q4, not Q2. D contradicts the worksheet, which routes items to real folders, not wholesale into `_archive/`.

**M3. Correct: C. `_archive/diagnostics/<today>.md`.**
Stated directly: "Write it to `_archive/diagnostics/<today>.md` as a checklist." A is the CLAUDE.md freshness check's subject, not the output location. B and D are not mentioned anywhere in the source.

**M4. Correct: C. Ambiguous notes with two homes end up in neither, so pick one.**
Quoted directly from B2. A and B describe the opposite of the stated discipline (decide, don't duplicate or defer). D is not what the worksheet says — `_archive/` is explicitly for dormant material, not an ambiguity catch-all.

**M5. Correct: B. Dead `[[wikilink]]` references.**
The script's first section header is `=== Dead wikilinks ===`; the second pass (not asked about here) covers A. C and D are checks the script does not perform at all.

**M6. Correct: C. `chmod +x .claude/hooks/*.sh`.**
Listed under "Recovery commands when things stall" as the fix for non-executable hooks. A and D are listed under "Daily use" commands for a different purpose. B is the monthly link-check command, unrelated to hook permissions.

**M7. Correct: B. The vault is in good shape, and the run still has value as a periodic baseline.**
Quoted almost directly from the source. A contradicts the text's explicit statement that the run "still has value." C and D are not supported anywhere in the appendix.

## Hard

**H1. Correct: C. The target is extracted before the pipe; display text is irrelevant to the check.**
Stated directly: "Wikilinks with display text... have their target extracted before the `|`; the display text doesn't matter for the check." A, B, and D all misdescribe the extraction logic the `sed` command actually performs.

**H2. Correct: C. Because archived notes are allowed to reference each other and the live vault without needing bidirectional integrity.**
This is the appendix's own stated reasoning, verbatim in substance. A is false (archiving does not delete files). B is a fabricated technical claim `grep` has no such limitation. D is also fabricated; Obsidian's own search is irrelevant to this bash script's exclusion logic.

**H3. Correct: B. More than 10 suggestions -> spend an hour reviewing and applying high-confidence ones.**
This is the exact Q4 entry in the B1 table. A mismatches the threshold and the fix. C contradicts the instruction to review before applying ("high-confidence" implies selective, not blanket, application). D invents a threshold and action not in the text.

**H4. Correct: B. Quarterly.**
Stated directly: "Run quarterly." A, C, and D are not supported; note this is distinct from the script's role as the tool answering the monthly Q1 check.

**H5. Correct: B. Over 20: schedule a 30-minute cleanup. Between 5 and 20: fold fixes into the next weekly review.**
This is the exact two-tier rule given for the `link-check.sh` script's quarterly run. A, C, and D all invent thresholds, numbers, or actions not present in the source.

**H6. Correct: C. Dormant projects (should move to `_archive/`).**
The B2 table lists dormant projects under "What does NOT go here" for `projects/<name>/`. A, B, and D are all explicitly listed as things that DO belong there (README, decisions.md, notes.md).

**H7. Correct: B. `session-start.sh`, `user-prompt-submit.sh`, `stop.sh`.**
The B4 card's hooks list under `.claude/hooks/` is: `session-start.sh`, `user-prompt-submit.sh`, `post-tool-use.py`, `pre-compact.sh`, `stop.sh` — so the three not named in the question are these. A is the commands list (not hooks). C is the agents list (not hooks). D is also part of the commands list.

## Very Hard

**V1. Correct: C. Right after the single "recovery commands when things stall" entry about executable hooks.**
The extracted text for this unit ends mid-word directly after the `chmod +x .claude/hooks/*.sh` line, on the fragment "Hooks not..." A, B, and D all describe sections that are fully present and intact in the extracted text.

**V2. Correct: B. Chapter 11 previews the same five-question diagnostic in narrative form; Appendix B is the fuller copy-paste version adding the worksheet, full script, and reference card.**
Confirmed by direct comparison of the two chapters' text: both give the identical five questions and thresholds, but only Appendix B adds B2, the full B3 script, and B4. A is contradicted by the identical question set. C and D both misstate which one is fuller and invent a deletion recommendation not supported by either text.

**V3. Correct: B. Because indecision (leaving a note "ambiguous" between two folders) is the actual failure mode being prevented, not miscategorization into the wrong single folder.**
This follows directly from the quoted line "ambiguous notes that have two homes always end up in neither" — the risk named is notes falling through the cracks entirely, not ending up in a slightly wrong folder. A overstates the claim into something the text never argues. C and D are unsupported inventions.

**V4. Correct: B. The diagnostic only measures structural/metadata signals, so passing it is a floor, not a guarantee of content quality.**
This is the explicit boundary condition raised in this unit's first-principles breakdown: the five checks measure link rot, file ages, and folder staleness, not content accuracy or usefulness. A overclaims what the checks can verify. C contradicts the appendix's own statement that a clean run "still has value" as an ongoing baseline. D wrongly generalizes one vault's year of clean runs into a universal claim about threshold correctness for all users.

**V5. Correct: B. Running the diagnostic monthly and overwriting the previous month's file each time with the same filename, so no history accumulates.**
The entire purpose of the `<today>.md` dated filename is to preserve a distinct file per run so health can be tracked as a trend over months; overwriting defeats that purpose even though it still "writes a fix plan." A, C, and D are all actions consistent with, not violating, the stated purpose.

**V6. Correct: B. They are the book's own calibration for its own five-folder schema, a reasonable default rather than a measured optimum.**
This is the honest, defensible position taken in this unit's first-principles section: the general checklist-over-ad-hoc-debugging claim has outside support, but these specific five numbers are the book's own defaults, not independently validated. A overclaims external validation that was not found in research. C and D are fabricated claims not present in the source text.

---
Unit note: [[Appendix B - The 20-Minute Vault Diagnostic]]
