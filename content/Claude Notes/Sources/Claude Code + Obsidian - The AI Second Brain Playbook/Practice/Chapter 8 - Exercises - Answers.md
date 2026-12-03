Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]

# Chapter 8 - Exercises - Answers

**1. Applying the three-part test to a recurring task**

Example worked answer (adapt to your own task): take "every Monday I scan last week's calendar and write a one-paragraph summary of what I was busy with." Frequency: weekly, which is more than monthly — condition one passes. Time by hand: roughly 15-20 minutes of scrolling and summarizing — condition two passes (over ten minutes). Benefit from fresh context: yes, because it requires reading potentially dozens of calendar entries that would otherwise bloat the main session's context with low-value raw text, when only the summary matters — condition three passes. All three conditions pass, so this is a good subagent candidate, not a skill or manual prompt. If any one condition failed — say, the task only came up once a quarter — the book's rule says to leave it manual, since the thirty-minute setup cost of a subagent doesn't pay back on an infrequent job.

**2. Full subagent design**

A model answer, for a "contract-reader" subagent:

```yaml
---
name: contract-reader
description: Reads a pasted or linked contract document and writes a structured risk summary to contracts/<name>/summary.md.
tools: Read, Write, Glob
model: sonnet
---
You are a contract-review agent. Your job is to read a contract document
and produce a structured summary, not legal advice.

Steps:
1. Read the contract text provided by the parent prompt.
2. Identify the parties, effective date, and term length.
3. Extract any clauses relating to termination, liability caps, and renewal.
4. Write the result to contracts/<name>/summary.md with four H2 sections:
   Parties & Dates, Termination, Liability, Renewal.
5. Reply with a one-line count of flagged clauses.

If a clause is ambiguous or missing, say so explicitly rather than guessing
its meaning. Do not provide legal advice or a recommendation to sign.
```
This satisfies the single-sentence output contract test: "reads a contract and writes a four-section risk summary to one file." That's stateable in one sentence, which is the chapter's bar for a subagent being ready to ship.

**3. Why brag-spotter's write access is scoped to one file**

Brag-spotter is given `Write` because it must create a new file (`people/me/wins.md` likely doesn't exist on first run), but the chapter never gives it a broad target — only ever "write to `people/me/wins.md`." If the tool scope were broader (say, write access to all of `people/` or the whole vault), a bug in the subagent's reasoning, a malformed prompt, or an edge case in parsing daily notes could cause it to overwrite or corrupt unrelated files the user never asked it to touch. Because the instruction (and the enforced `tools:` allowlist mechanism itself) confines it to one path, the worst-case failure is a bad write to one recoverable file, not vault-wide damage. This is the chapter's "narrower write scope, easier to trust" principle in action.

**4. Ambiguity scenario for cross-linker**

Scenario: a vault has two separate `people/` profiles, `people/jamie-chen/profile.md` and `people/jamie-patel/profile.md`. A daily note contains the line "Jamie approved the budget today." Cross-linker sees "Jamie" matching two different note titles and cannot tell which Jamie is meant. If it guessed and linked to the wrong Jamie, the user would see a plausible-looking but factually wrong link in their notes — and because the link looks confident and correct at a glance, they might not notice the error for a long time, silently corrupting their own record of who did what. A missed link, by contrast, is just an absence; the user notices nothing is linked and can fix it manually with full information. That asymmetry (a wrong-looking-right link versus a visible gap) is why the chapter insists false positives are worse than misses, and why cross-linker is told to skip ambiguous nouns rather than guess.

**5. Skills versus subagents, three contrasts**

- *Context handling*: a skill runs inside the parent's own context window and every file it reads adds to that same working memory, while a subagent runs in a completely separate context window and only its final summary crosses back to the parent.
- *Invocation style*: a skill is invoked with a slash command and runs sequentially, blocking the parent session until it finishes before the next command can be typed, while a subagent is invoked via the Task tool and multiple subagents can be launched together to run in parallel.
- *Failure mode*: a skill's failure is visible immediately in the parent's own transcript since it shares that context, while a subagent's failure is only visible through its final report, so a subagent that fails silently or returns an unexpected format can be harder to catch (as the community research on output reliability notes).

**6. The hidden trade-off in parallel subagent invocation**

The book's narrative presents the Friday wrap-up as a clean win: three artifacts in the time it takes to produce one, with the parent's context staying clean. What it doesn't foreground is token cost: each subagent is a fully separate context window and therefore a fully separate cost, so running brag-spotter and cross-linker in parallel does not make the combined job cheaper than running them sequentially — it only makes it faster in wall-clock time. Community reports cited in this chapter's note describe multipliers as high as roughly 15x the token cost of a single chat for a coordinated agent fleet, in exchange for a large wall-clock speedup. The trade the book is actually making is time for money (API cost), not time for free.

---
Chapter note: [[Chapter 8 - Three Subagents That Pay Rent]]
