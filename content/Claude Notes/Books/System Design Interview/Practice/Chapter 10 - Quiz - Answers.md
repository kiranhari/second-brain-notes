---
title: "Chapter 10 Quiz — Answers"
tags: [book-notes, quiz, answers, system-design]
---

# Chapter 10 quiz — answers

Quiz: [[Chapter 10 - Quiz]].

## Medium

1. **A.** The book names push notification, SMS message, and email as the three formats. (B), (C), (D) include formats the chapter does not cover.

2. **B.** FCM is Android's equivalent of iOS's APNs, per the book. (A) and (D) are SMS providers; (C) is an email provider.

3. **B.** The book names exactly these three problems with the single-server design. (A), (C), (D) are not the stated reasons.

4. **B.** The improved design removes the database/cache from the notification server, adds stateless horizontally-scaled servers, and adds per-type message queues. (A), (C), (D) misdescribe the fix.

5. **B.** The book's schema is user_id, channel, and opt_in. (A), (C), (D) are not part of this specific table.

## Hard

6. **B.** Per-type queues isolate failure domains, so one provider's outage cannot block other channels. (A), (C), (D) are not the book's stated reasoning.

7. **B.** The book states plainly that exactly-once delivery is not achievable due to the system's distributed nature. (A), (C), (D) misstate the book's position.

8. **B.** A dedupe check based on event ID is the book's stated mitigation. (A), (C), (D) are not proposed and would not solve the problem (or would make things worse).

9. **B.** An appKey/appSecret pair authenticates push notification API requests, per the book. (A), (C), (D) are not the mechanism described.

10. **B.** Monitoring queue depth catches a growing backlog before it becomes a user-visible delivery delay, letting the team add workers proactively. (A), (C), (D) are not the book's reasoning.

## Very Hard

11. **B.** Checking opt-in/opt-out only after publishing to the queue means queue space and worker time get spent processing a notification that will ultimately be discarded anyway, pure waste that an earlier check (before publishing) would have avoided entirely, exactly as this chapter note's own commentary on settings-checking order argues.

12. **A.** Persisting the acknowledgment the instant it is received, before doing any other work (further processing, updating other records, and so on), shrinks the window of time during which a crash could occur after the third-party accepted the notification but before that success is durably recorded; it does not eliminate the window entirely, since persistence itself takes nonzero time and could theoretically still fail, but it meaningfully reduces how long the dangerous window stays open.

13. **B.** Splitting into per-channel queues isolates the queue/worker layer specifically, but if every channel's workers still compete for a shared, limited database connection pool, that shared resource can still become a bottleneck or point of contention across channels, reintroducing a milder version of the original single-point-of-bottleneck problem, just at a different layer than before.

14. **A.** Opt-in/opt-out is a binary, all-or-nothing setting per channel; it does nothing to prevent a user who has not opted out from being bombarded with an excessive frequency of notifications on a channel they do technically still want, which rate limiting specifically addresses by capping volume regardless of opt-in status.

15. **B.** Because each channel already has its own independent queue, workers, and third-party integration, adding a new channel is structurally just adding one more parallel instance of that same pattern (a new queue, a new worker pool, a new provider integration), without needing to touch or modify any of the existing four channels' infrastructure at all.
