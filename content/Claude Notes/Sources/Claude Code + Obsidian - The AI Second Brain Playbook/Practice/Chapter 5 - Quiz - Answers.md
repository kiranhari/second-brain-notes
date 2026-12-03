Chapter note: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]

# Chapter 5 — Quiz — Answers

## Medium

**M1. Correct: B — Context, not enforced configuration.** The chapter quotes this exact phrase from the Anthropic docs. (A) is wrong because the chapter is explicit that this is the opposite of a hard contract — that's the whole point of the section. (C) invents a parsing mechanism never described anywhere in the chapter. (D) is wrong because hooks are a complement to CLAUDE.md starting next chapter, not a replacement.

**M2. Correct: B — 80-150 lines.** The chapter states this explicitly as "the book's tighter recommendation," distinct from Anthropic's broader under-200 guidance. (A) is too short even by the chapter's own under-80-is-too-vague standard. (C) confuses the book's number with Anthropic's separate 200-line figure. (D) is the range the chapter explicitly warns against as bloated.

**M3. Correct: B — Length.** The chapter lists the three failure modes in this order: length, vagueness, over-prescription. (A) is the third failure mode, not the first. (C) and (D) are not named failure modes in the chapter at all.

**M4. Correct: C — Point the rule at a specific path, file, or example.** This is the chapter's explicit fix for vagueness, illustrated with the "follow the project conventions" to "`_archive/conventions.md`" rewrite. (A) is the fix the chapter rejects for over-prescription, not vagueness. (B) contradicts the chapter's whole argument that concrete rules are needed. (D) misapplies the local-override file to an unrelated problem.

**M5. Correct: C — Identity.** The chapter's seven-section order starts with Identity, specifically so Claude knows who's asking before seeing project details. (A) is the last section, and the chapter argues explicitly against putting it first. (B) and (D) are real sections but come second and third, respectively.

**M6. Correct: B — 109 lines.** The chapter states this exact figure for the worked example. (A) is too short to match any stated figure. (C) is Anthropic's general target, not the worked example's actual length. (D) is the length of the Reddit user gawein's unrelated operating manual mentioned at the chapter's opening.

**M7. Correct: A — New files.** The worked example's Anti-Patterns explicitly says "Do not write directly into `_archive/`. Archive is for moved files, not new ones." (B), (C), and (D) are not what that specific rule addresses.

**M8. Correct: B — Active Projects.** The chapter states this section "goes stale fastest, which is fine — it's supposed to." (A) is meant to be stable (edited roughly quarterly in the worked example). (C) and (D) are pointer/priority sections, not fast-changing ones.

## Hard

**H1. Correct: C — It simply gets less effective as it grows.** The chapter is explicit there is no hard truncation point; files don't get cut off, they just lose effectiveness. (A), (B), and (D) all describe mechanisms the chapter never claims exist.

**H2. Correct: B — It doesn't establish priority, so Claude can't tell which rule matters most when two conflict.** This is the chapter's stated reason for failure mode 3. (A) and (C) invent parsing limits never mentioned. (D) contradicts the chapter's entire argument for why Anti-Patterns sections matter when done right (short and ranked).

**H3. Correct: C — Five hops.** The chapter states this exact number for `@import` depth. (A), (B), and (D) are not the stated figure.

**H4. Correct: B — Under 30 lines.** The chapter gives this exact target for the user-scoped file, since it loads on every single session regardless of project. (A) is stricter than stated. (C) and (D) are the targets for other things (the main CLAUDE.md's lower/upper bounds), not this file.

**H5. Correct: C — user → project → local.** The chapter states this cascade explicitly, with project overriding user, and local winning over both on direct conflicts. (A), (B), and (D) all reverse or scramble this stated order.

**H6. Correct: C — The recent conversation tokens carry more relative weight than the earlier policy tokens.** The chapter frames this precisely: "the model isn't ignoring the file; it's that the recent few thousand tokens are louder than the policy in the first thousand." (A) and (B) describe mechanisms (hard forgetting, silent deletion) the chapter never claims. (D) invents a specific turn-count threshold not in the text.

**H7. Correct: C — Stop.** The chapter states the `Stop` hook triggers the session-closer rules "whether you remember to invoke them or not." (A) is responsible for loading CLAUDE.md at the start, a different job. (B) validates prompts mid-session. (D) is a real Claude Code hook type but is never mentioned in this chapter at all.

## Very Hard

**V1. Correct: B — gawein's.** The chapter specifically names "the 112-upvote thread about gawein's 285-line operating manual," which fredjutsu's comment responds to. (A) confuses the commenter with the subject of the thread. (C) and (D) are unrelated to this specific Reddit exchange.

**V2. Correct: B — The model hedges constantly.** The chapter's exact phrasing: putting Anti-Patterns first produces "a model that hedges constantly." (A) is the opposite of what the chapter describes. (C) and (D) are not behaviors the chapter attributes to this ordering mistake.

**V3. Correct: C — Archive the projects that haven't moved in two weeks before continuing.** This is the chapter's explicit build-step instruction. (A) and (B) invent restructuring approaches never suggested. (D) directly contradicts the chapter's stance that more than five active projects is "too many."

**V4. Correct: B — Identity.** The chapter states plainly that "Identity is the only direct content; everything else is a forwarding address." (A), (C), and (D) are all explicitly described as pointer sections in the chapter.

**V5. Correct: B — They are loaded before the first prompt.** The chapter states `SessionStart` "loads CLAUDE.md and the active project file before the first prompt." (A), (C), and (D) all describe mechanisms the chapter never attributes to `SessionStart`.

**V6. Correct: B — "ceiling."** The chapter quotes the comment as truncated mid-word at "c[eiling]" — literally the word "ceiling" cut off. (A), (C), and (D) are other words that appear elsewhere in the chapter but are not the truncation point of this specific quote.

**V7. Correct: B — The user opens Claude Code in three different directories and wants all three to know their name.** This is the chapter's exact stated trigger in its sequencing advice. (A) is the trigger for `@import`, not for the user-scoped file. (C) is the trigger for `CLAUDE.local.md`. (D) is not a stated trigger for any extension in the chapter.

Chapter note: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]
