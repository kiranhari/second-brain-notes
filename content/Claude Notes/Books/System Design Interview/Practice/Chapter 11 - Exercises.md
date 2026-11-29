---
title: "Chapter 11 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 11 exercises

Applied, open-ended questions. No answers here, see [[Chapter 11 - Exercises - Answers]].

1. A user with 50 friends posts a photo. Walk through, component by component, exactly what happens between the post hitting the API and that photo appearing in a friend's feed, assuming the friend is online and refreshes their feed a minute later.

2. A user with 3 million followers posts an update. Explain specifically why the book's hybrid model routes this post differently than the 50-friend user's post in question 1, and trace what a follower's feed-load request actually does differently as a result.

3. A team builds the feed cache to store full post objects (text, image URLs, like counts) instead of just `<post_id, user_id>` pairs. A week later, editing a popular post's text requires updating thousands of cached feed entries. Diagnose the design mistake and explain, from the chapter's own reasoning, what should have been cached instead.

4. A user mutes a friend. Using the fanout service's own internal steps, explain exactly where in the pipeline the muted friend's future posts get filtered out, and why filtering there (rather than at read time) is the design the book chooses.

5. Your product manager asks: "can we just always use fanout-on-write for every user, including huge accounts, if we throw enough servers at it?" Using this chapter's own first-principles breakdown (the celebrity problem as a write-amplification problem, not a caching problem), explain why adding more servers does not actually fix the underlying issue.

6. Design a one-sentence rule for when a system should switch a given account from push to pull, grounded in this chapter's own stated tradeoffs (not an arbitrary follower-count guess).
