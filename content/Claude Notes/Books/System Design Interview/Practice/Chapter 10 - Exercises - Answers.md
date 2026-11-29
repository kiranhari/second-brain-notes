---
title: "Chapter 10 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 10 exercises — answers

Questions: [[Chapter 10 - Exercises]].

## 1. Shared queue, FCM outage

With one shared queue for all four channels, every notification, regardless of type, sits in the same line. Once FCM starts failing, Android push notifications begin failing and retrying, backing up at the front of that shared queue (or interleaved throughout it, depending on queue implementation). Because email and SMS notifications are sitting in the exact same queue, waiting their turn behind the stuck Android pushes, their delivery gets delayed too, even though email and SMS providers are both working perfectly fine. This is precisely the failure the book's per-channel-queue design exists to prevent: with separate queues, the FCM outage would only ever back up the Android PN queue, leaving the SMS and email queues, and their workers, completely unaffected.

## 2. Five duplicate push notifications

The most likely root cause, per the book's own explicit reasoning, is that exactly-once delivery is not achievable in a distributed system; something (a worker crash and restart, a network timeout causing a retry of a request that actually succeeded, a queue redelivering an unacknowledged message) caused the same underlying event to be processed multiple times. The fix is the dedupe mechanism the chapter describes: check whether the notification's event ID has already been seen before sending; if the dedupe check were missing, or if it were not consulted on every single send attempt (for example, if a crashed worker retried the whole pipeline from scratch rather than resuming after the dedupe check), five sends of the same event ID would all pass through undetected.

## 3. User opts out of SMS, then a reminder is triggered

The opt-out should be caught at the earliest possible point in the pipeline: when the billing service's send request reaches the notification server, before anything is queued. The notification server fetches the user's notification settings (the `notification_setting` table, keyed by user_id and channel) and checks the `opt_in` boolean for the SMS channel specifically; finding it false, the notification server should drop the request immediately rather than publishing it to the SMS queue at all. This matches the chapter's own reasoning that settings should be checked before sending, not after, so an opted-out user's request never consumes queue or worker resources in the first place.

## 4. Why not unbounded retry

An unbounded retry risks exactly the failure-propagation problem the per-channel-queue design is built to prevent: if a third-party provider is genuinely down for an extended period, notifications destined for it would retry forever, continuously re-entering that channel's queue and consuming worker capacity indefinitely, which could eventually exhaust resources even within that one isolated channel. Bounding the retry count, and alerting engineers once the bound is hit, converts an indefinite, silent resource drain into a finite cost plus an actionable signal, letting a human intervene (fix the provider integration, or decide the notification is simply undeliverable) rather than letting the system quietly retry a lost cause forever.

## 5. Why use a template

The template buys exactly the three benefits the chapter names: a consistent format across every notification using that template, so customers see a predictable, professional-looking message every time; reduced margin for error, since a single, reviewed template is far less likely to contain a typo or broken formatting than hand-writing each individual notification's text; and significant time savings at scale, since filling in `[ITEM NAME]` and `[DATE]` slots in an existing template is far cheaper than composing new wording for every one of millions of daily notifications.

## 6. Send flow for an offline user, push notifications

The first four steps of the six-step flow are unchanged: the service calls the notification server's API, the server fetches metadata, the event publishes to the matching per-type queue, and a worker pulls it. The difference surfaces at the delivery step itself: when the worker calls the third-party service (APNs or FCM), delivery to a currently offline device typically cannot succeed immediately. Both APNs and FCM are designed to hold the notification and attempt delivery again once the device reconnects, rather than the notification system itself needing to detect offline status and hold the notification locally; the provider handles that retry window. The chapter's own retry mechanism, returning a failed notification to the queue for a bounded number of attempts, is the notification system's own backstop in case the provider itself reports a failure, distinct from the provider's own internal offline-device handling.
