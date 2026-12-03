Chapter note: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]

# Chapter 5 — First-Principles Assignments

For each assignment: (1) restate the claim in one jargon-free sentence, (2) name one assumption behind it and what happens if that assumption is false, (3) identify the ground truths required for the claim to hold, (4) rebuild the argument in your own words without using the book's branding or terminology, (5) find one realistic boundary case where the advice breaks.

**Assignment 1 — The length claim.**
Claim: a CLAUDE.md between 80 and 150 lines is followed more reliably than one that is much longer, because every extra line competes for a shrinking share of the model's attention.

**Assignment 2 — The vagueness claim.**
Claim: a rule phrased as "follow the project conventions" is functionally useless compared to a rule that names an exact path or file, because only the latter gives the model something concrete to check itself against.

**Assignment 3 — The over-prescription claim.**
Claim: a CLAUDE.md with twenty equal-weight NEVER-rules produces worse behavior than one with three ranked priorities and a handful of soft defaults, because an undifferentiated list gives the model no way to resolve conflicts between rules.

**Assignment 4 — The load-order claim.**
Claim: the order of sections in a CLAUDE.md changes not just what Claude knows, but how it interprets everything that follows, specifically because Anti-Patterns first makes Claude read the rest defensively.

**Assignment 5 — The ceiling claim.**
Claim: no amount of rewriting a CLAUDE.md fixes the fact that its influence fades as a session gets longer, because the fix for that problem is architectural (hooks), not textual (a better policy file).

Chapter note: [[Chapter 5 - The CLAUDE.md That Doesn't Get Ignored]]
