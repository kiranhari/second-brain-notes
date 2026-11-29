---
title: "Chapter 10 Exercises"
tags: [book-notes, exercises, system-design]
---

# Chapter 10 exercises

Applied, open-ended questions. No answers here, see [[Chapter 10 - Exercises - Answers]].

1. A team ships a notification system with one shared queue for all four channels. FCM, Android's push provider, goes down for two hours. Trace exactly what happens to email and SMS notifications during that outage, and explain why.

2. A user complains they received the same "your order shipped" push notification five times in a row. Using this chapter's own reasoning, explain the most likely root cause and the fix.

3. Design, in your own words, what should happen when a user opts out of SMS notifications but a billing service tries to send them an SMS payment reminder five minutes later. Trace exactly where in the pipeline this gets caught.

4. The book's retry mechanism returns a failed notification to the queue "for a predefined number of times" before alerting engineers. Explain why an unbounded retry would be a worse design, using this chapter's own reasoning about queues and failure isolation.

5. A notification template contains "[ITEM NAME] is back, only until [DATE]." Explain the benefit of using a template here instead of hand-writing every notification, specifically in terms of the three benefits the chapter names.

6. Trace the six-step send flow for a scenario where the user is confirmed offline for push notifications. What should happen differently, if anything, compared to the flow for an online user?
