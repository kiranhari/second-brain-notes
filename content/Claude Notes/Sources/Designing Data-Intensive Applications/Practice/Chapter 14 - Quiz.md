---
title: "Chapter 14 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 14
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 14 - Quiz

Multiple choice. No answers here, check [[Chapter 14 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 14 - Doing the Right Thing]].

## Medium

**M1.** Per the chapter, what does "algorithmic prison" refer to?
A. A literal prison that uses algorithms for scheduling
B. Being systematically excluded from jobs, housing, insurance, and other key aspects of society by automated decisions, with little chance of appeal
C. A programming exercise about sorting algorithms
D. A database access-control feature

**M2.** Per the chapter, why can a predictive system amplify bias even without being told to?
A. Because it infers rules from historical data, and if that data reflects past discrimination, the system learns and reproduces that same pattern
B. Because all algorithms are programmed with explicit discriminatory rules
C. Because predictive systems never use historical data
D. Because bias only occurs in rule-based systems, never in learned ones

**M3.** What does the chapter mean by reframing "data" as "surveillance"?
A. That all data collection is illegal
B. A thought experiment substituting the word to reveal how differently ordinary data-industry language sounds when its less flattering implications are made explicit
C. A technical term for encrypted data
D. A requirement under GDPR

**M4.** Per the chapter, what is the difference between privacy and secrecy?
A. They are identical concepts
B. Privacy is the freedom to choose what to reveal, to whom, and in what context; secrecy means keeping everything hidden
C. Secrecy is a legal right; privacy is not
D. Privacy only applies to financial data

**M5.** What does the GDPR require for consent to be considered "freely given," per the chapter?
A. A single checkbox is sufficient regardless of wording
B. Consent must be specific, informed, and unambiguous, with the ability to refuse or withdraw without detriment; silence or pre-ticked boxes do not count
C. Consent is not required under GDPR at all
D. Consent only applies to financial institutions

**M6.** Per the chapter, why might "data exhaust" be a misleading term for behavioral tracking data?
A. Because it implies the data is worthless byproduct, when it can instead be understood as a valuable asset or a form of user labor
B. Because exhaust data is always deleted immediately
C. Because the term only applies to car sensors
D. Because tracking data cannot be stored long-term

## Hard

**H1.** Per the chapter, why doesn't removing a protected trait like race from a model's input features guarantee the model is free of racial discrimination?
A. Because protected traits cannot legally be removed from any dataset
B. Because other, seemingly neutral features (like postal code) can be strongly correlated with the protected trait, letting the model reconstruct its effect indirectly
C. Because machine learning models always include every available field regardless of configuration
D. Because discrimination law only applies to explicitly labeled data

**H2.** Per the chapter's credit-score feedback loop example, what makes this problem specifically a feedback loop rather than a one-time error?
A. The algorithm's decision actively worsens the very conditions that influence its future decisions about the same person, creating a self-reinforcing spiral
B. The credit score resets automatically every year regardless of behavior
C. Feedback loops only occur in stream processing systems, not credit scoring
D. The person's actual creditworthiness genuinely declines independent of the algorithm's actions

**H3.** Per the chapter, why is "the user agreed to the terms of service" considered a weak ethical defense for data collection?
A. Because terms of service are not legally binding anywhere
B. Because genuine consent requires real understanding, real alternatives, and real negotiation, and the chapter argues all three are routinely absent in practice
C. Because users always read every word of every privacy policy
D. Because terms of service only apply to paid services

**H4.** Per the chapter's Industrial Revolution analogy, what is the parallel being drawn to data collection today?
A. That both eras involve factories
B. That both introduced real benefits alongside serious, initially unregulated harms, requiring safeguards that took considerable time to establish and that society ultimately benefited from
C. That both problems were solved within a single decade
D. That the Industrial Revolution and data collection are entirely unrelated phenomena

**H5.** Per the chapter, why does the book argue that "privacy is dead" is a false claim based on a misunderstanding?
A. Because no one has ever shared personal information publicly
B. Because the claim conflates privacy with secrecy, when privacy is actually about having the freedom to choose, per situation, what to reveal and to whom
C. Because privacy laws make the claim illegal to state
D. Because social media does not involve any real privacy choices

## Very Hard

**V1.** Per the chapter, why does the book argue that organizations must consider not just today's government but all possible future governments when deciding what data to collect?
A. Because data retention laws require predicting future legislation exactly
B. Because data collected today could later be compelled, stolen, or exploited by a future regime with different values, so installing surveillance-capable infrastructure carries risk beyond the current political context
C. Because governments change every four years in all countries
D. Because future governments cannot legally access any previously collected data

**V2.** Per the chapter, why is population-level statistical accuracy not sufficient justification for an individual predictive decision?
A. Because population statistics are always wrong
B. Because an aggregate probability distribution being correct on the whole says very little about whether any single individual's case was predicted correctly, the same way an average life expectancy says nothing about any one person's actual lifespan
C. Because predictive systems never use population-level data
D. Because individual predictions are always more accurate than population statistics

**V3.** Per the chapter, why does the book describe the transfer of privacy rights from individuals to corporations as "historically unprecedented," rather than simply a continuation of past trust relationships like patient-doctor confidentiality?
A. Because patient-doctor relationships never involved any data sharing at all
B. Because past trust relationships were narrow in scope and tightly bound by specific ethical, legal, and regulatory constraints, while internet-scale data collection operates at a scale and with a lack of comparable constraint that has no real historical precedent
C. Because doctors are legally required to share all patient data with corporations today
D. Because historical trust relationships were always between corporations, not individuals
