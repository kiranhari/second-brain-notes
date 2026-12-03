Unit note: [[Appendix B - The 20-Minute Vault Diagnostic]]

# Appendix B - First-Principles Assignments - Answers

### 1. "A structured, timed diagnostic catches issues faster than ad-hoc debugging."

1. **Plain sentence:** Checking a fixed short list of things on a schedule finds problems sooner than waiting to notice them by accident.
2. **Assumption:** The five chosen questions actually correlate with the problems that matter most in a vault. If false — if the real failure modes are things like inaccurate content or duplicate notes, which the five questions don't measure — the diagnostic could pass every month while the vault still degrades in ways that matter more.
3. **Ground truths required:** decay is usually gradual rather than sudden; a fixed time box gets run more reliably than an open-ended review; numeric thresholds remove ambiguity about whether something counts as "bad enough."
4. **Rebuilt, unbranded:** If you write down a short list of numbers worth watching and check them on a calendar, you catch drift while it's still small, instead of only noticing once it's already annoying to fix.
5. **Boundary case:** A vault that is actively being misused in a way the five questions can't see — for example, notes containing increasingly stale or wrong information despite perfect link hygiene and active folders — would sail through every diagnostic run while quietly becoming untrustworthy. This matches the boundary condition flagged in the unit note's first-principles section: the diagnostic is a floor on structure, not a ceiling on quality.

### 2. "Crossing the threshold means fix this now; staying under means monitor and address at next weekly review."

1. **Plain sentence:** A number above the line gets fixed immediately; a number below it just gets watched until the next regular check-in.
2. **Assumption:** The gap between "now" and "next weekly review" is short enough that a below-threshold problem won't get meaningfully worse in the interim. If false — if weekly reviews get skipped or pushed out for weeks — items just under threshold can quietly accumulate past it before anyone looks again.
3. **Ground truths required:** a weekly review actually happens on a predictable cadence; the five numeric thresholds are calibrated such that "under threshold" genuinely correlates with "low urgency," not just "arbitrarily under a round number."
4. **Rebuilt, unbranded:** Not every problem deserves the same urgency — a clear numeric line lets you separate "deal with this today" from "keep an eye on it," so you don't spend your limited attention equally on everything.
5. **Boundary case:** If someone skips several weekly reviews in a row (a common real-world failure, per Chapter 11's point about the first four weeks requiring discipline), everything parked in the "monitor" bucket silently ages past the point where "wait until next review" was ever a safe plan — the two-tier system assumes the second tier (weekly review) is actually reliable, which it may not be for every reader.

### 3. "The output of the diagnostic is a one-page fix plan, written to a dated file, acted on at your next session."

1. **Plain sentence:** Each time you run the check, save what you found as a dated to-do list, and actually do those items the next time you sit down to work.
2. **Assumption:** The person running the diagnostic will actually open and act on that file at their next session rather than letting it sit unread. If false, the dated file becomes a graveyard of unactioned fix plans that provides a historical record but no real behavior change.
3. **Ground truths required:** writing something down increases the odds of acting on it compared to only noticing it mentally; a dated, append-only file format allows trend comparison across months in a way a single overwritten file cannot.
4. **Rebuilt, unbranded:** A checklist you write down and revisit is worth more than a mental note, both because you're more likely to act on it and because you can look back later and see whether the same problem keeps recurring.
5. **Boundary case:** For someone who runs the diagnostic but genuinely never returns to old `_archive/diagnostics/` files, the historical-trend benefit this unit's note emphasizes never materializes — the file-writing step still forces the fix plan into existence, but the compounding value described depends on a review habit the appendix assumes but can't enforce.

### 4. "Ambiguous notes that have two homes always end up in neither — so pick one folder, don't agonize."

1. **Plain sentence:** If you can't decide between two folders for a note, picking either one is better than leaving it undecided, because undecided notes get lost.
2. **Assumption:** Every note genuinely has exactly one "best" folder once you force a decision, even if the choice feels arbitrary. If false — if a note truly belongs equally in two places on an ongoing basis (for example, a decision that is both a daily log entry and a permanent project record) — forcing a single folder loses real information about the note's dual nature.
3. **Ground truths required:** an unsorted or ambiguous state has a cost (it becomes invisible to search and review flows that only check "proper" folders); a single-location rule is simpler to maintain than a dual-location or tagging-based rule.
4. **Rebuilt, unbranded:** When you're not sure where something goes, don't let that uncertainty become an excuse to put it nowhere — just choose, because choosing even "wrong" beats disappearing into limbo.
5. **Boundary case:** Notes that structurally deserve to exist in two places at once (a meeting note that is both a daily log and permanent project history) are exactly where the single-folder-only version of this advice breaks down; the fix in practice is usually a link from one location to the other rather than true duplication, which the appendix's wording doesn't explicitly address.

### 5. "Paths inside `_archive/` are skipped because archived notes don't need bidirectional link integrity with the rest of the vault."

1. **Plain sentence:** Once something is filed away as old and inactive, its links aren't held to the same "must still work" standard as the active vault's links.
2. **Assumption:** Archived material is genuinely inactive and rarely revisited, so broken links inside it have low real-world cost. If false — if archived notes are actually consulted regularly for historical reference — their broken links become a real, recurring annoyance that the default script configuration never surfaces.
3. **Ground truths required:** there is a meaningful and stable distinction between "active" and "archived" content in this vault's usage pattern; the cost of extending the check to cover `_archive/` (longer runtime, more noise in the report) outweighs the benefit for most users most of the time.
4. **Rebuilt, unbranded:** It's reasonable to hold your current, active files to a higher standard of upkeep than your old, filed-away ones — but that's a default, not a law, and you can turn the stricter check back on if your archive actually matters to you.
5. **Boundary case:** As surfaced in Exercise 5 of this unit's companion exercises, a user who regularly returns to `_archive/` for historical research is exactly the case where this default quietly under-serves them — the appendix itself anticipates this by naming the exact line to delete (`-not -path "./_archive/*"`) for anyone who needs the stricter check.

---
Unit note: [[Appendix B - The 20-Minute Vault Diagnostic]]
