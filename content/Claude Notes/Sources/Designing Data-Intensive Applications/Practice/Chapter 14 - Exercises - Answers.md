---
title: "Chapter 14 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 14
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 14 - Exercises - Answers

Detailed answers to [[Chapter 14 - Exercises]]. Try each question yourself first.

## 1. Algorithmic prison and presumption of innocence

Algorithmic prison describes what happens when someone labeled risky by an algorithm, correctly or not, finds themselves systematically excluded from jobs, air travel, insurance, housing, and financial services all at once, a constraint on their freedom the chapter considers severe enough to compare to actual imprisonment. This inverts presumption of innocence because criminal justice systems built on human rights require proof of guilt before someone's freedom is restricted, while an automated system can exclude a person from ordinary participation in society based purely on a predicted risk score, with no proof of any actual wrongdoing and often little or no real chance to appeal the decision. The person is effectively treated as guilty by algorithmic suspicion alone, the opposite of the legal standard societies claim to uphold for actual criminal proceedings.

## 2. Why removing a protected trait doesn't remove discrimination

A model trained without race as an explicit input feature can still discriminate by race if other features in the data are themselves strongly correlated with race. The chapter's own example is postal code in a racially segregated area, even though race itself was never fed into the model, the postal code field quietly carries nearly the same information, letting the model reconstruct and act on racial patterns indirectly. Removing the explicit label doesn't remove the underlying statistical relationship between the remaining features and the excluded trait, so the model can still produce racially discriminatory outcomes while technically never having "seen" race at all, which is exactly why the chapter calls this pattern "money laundering for bias."

## 3. The credit-score feedback loop

A person with a genuinely good credit score can be hit with a piece of bad luck entirely outside their control, say a medical emergency or a sudden job loss, that causes them to miss a few bill payments. Those missed payments lower their credit score. If employers use credit scores to screen job candidates, that lower score now makes it harder for this person to get hired, even though the original cause had nothing to do with their reliability as a worker. Remaining unemployed deepens their financial hardship, which causes further missed payments, which lowers the score even further, making future employment even harder to find. Each step in this loop makes the next step worse, turning one unlucky event into a self-reinforcing downward spiral that an algorithm, mathematically, simply sees as "this person's score keeps declining," with no visibility into the fact that its own earlier decisions helped cause that decline.

## 4. Tracking for the user vs. tracking for advertisers

Tracking that serves the user directly improves something the user themselves experiences and benefits from, the chapter's example is tracking which search results people click on, which helps improve the ranking and relevance of future search results for everyone, including that same user. Tracking that serves advertisers instead builds detailed behavioral profiles primarily so ads can be targeted more precisely and sold at a higher price, a purpose that exists mainly to benefit the advertisers paying for the service, not the user being tracked. The chapter considers this distinction ethically significant because the first kind of tracking is close to a genuine, reciprocal exchange, your data improves your own experience, while the second kind extracts value from the user for a third party's benefit, with the user's own interests only incidentally served, if at all, by the product remaining free.

## 5. Why privacy is not secrecy

The chapter frames privacy as a decision right, specifically, the freedom to choose what you reveal, to whom, and in what context, rather than a blanket requirement to keep everything hidden. Under this framing, someone can be highly open about one aspect of their life while being fiercely private about another, and both choices are equally expressions of the same underlying right, the right to decide for themselves, situation by situation, where they want to sit on the spectrum between secrecy and openness. The chapter's own example makes this concrete, a person with a rare medical condition might willingly share their data with researchers who could help develop treatments, while wanting that same information kept strictly away from an employer or insurer who might use it against them, the same data, deliberately revealed in one context and deliberately withheld in another, both expressions of genuine privacy, not a contradiction of it.

## 6. Why clicking "I agree" rarely means genuine consent

Genuine consent requires that the person actually understands what they're agreeing to, that they have a real, viable alternative to agreeing, and that the arrangement is something close to a negotiated exchange rather than a unilaterally imposed term. The chapter argues all three conditions routinely fail in practice, privacy policies are written and structured in ways that obscure more than they clarify, so almost no one who clicks "I agree" actually understands what they've consented to. Opting out is often not a real option either, once a service becomes socially or professionally necessary for ordinary participation in life, declining to use it carries a real cost that most people cannot simply absorb. And there's no negotiation at all, the terms are set entirely by the service, with no mechanism for a user to propose a different trade of less data for less service, or more money for more privacy. Given all three conditions failing simultaneously, the chapter's conclusion is that clicking "agree" is, in most real cases, a formality rather than a meaningful ethical act of consent.
