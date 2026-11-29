---
title: "Chapter 10 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 10 quiz

Multiple choice, no answers here — see [[Chapter 10 - Quiz - Answers]].

## Medium

1. What three notification formats does the chapter name?
   - A. Push notification, SMS, email
   - B. Push notification, voicemail, fax
   - C. SMS, email, postal mail
   - D. Push notification, email, chat message

2. What service does the book name for Android push notifications, in place of APNs?
   - A. Twilio
   - B. Firebase Cloud Messaging (FCM)
   - C. Sendgrid
   - D. Nexmo

3. Why does the initial, single-server design fail at scale, per the book?
   - A. It uses too little encryption
   - B. It is a single point of failure, hard to scale independently, and a performance bottleneck
   - C. It cannot send emails
   - D. It has too many servers

4. What is the core fix the improved design applies to the single-server problem?
   - A. Removing the database entirely
   - B. Moving database/cache out, adding more stateless servers, and introducing per-type message queues
   - C. Switching every channel to email only
   - D. Removing all third-party services

5. What does the `notification_setting` table track, per the book's schema?
   - A. Only the user's phone number
   - B. user_id, channel, and an opt_in boolean
   - C. The content of every past notification
   - D. Server uptime statistics

## Hard

6. Why does the book assign each notification type its own distinct message queue?
   - A. To make the system look more complex
   - B. So an outage in one third-party service does not affect delivery through other channels
   - C. Because each queue requires a different programming language
   - D. To reduce the total number of servers needed

7. What does the book say about exactly-once delivery in a notification system?
   - A. It is guaranteed by using message queues
   - B. It is not achievable; duplicates can occur due to the system's distributed nature
   - C. It is only a concern for email, not push or SMS
   - D. It is solved entirely by the retry mechanism

8. What is the book's proposed mitigation for duplicate notifications?
   - A. Sending every notification three times to guarantee at least one arrives
   - B. A dedupe check based on whether an event ID has already been seen
   - C. Disabling retries entirely
   - D. Switching to a single shared queue

9. What authenticates push notification requests on iOS and Android, per the book?
   - A. A username and password pair
   - B. An appKey/appSecret pair
   - C. The user's device IMEI number
   - D. A CAPTCHA

10. Why does the book recommend monitoring the total count of queued, unprocessed notifications?
    - A. It has no operational value
    - B. A large, growing queue signals workers are not keeping pace, before users notice delivery delay
    - C. It is required by App Store policy
    - D. It replaces the need for a retry mechanism

## Very Hard

11. A system checks a user's notification settings (opt-in/opt-out) only after a notification has already been published to the per-channel queue and picked up by a worker, rather than before publishing. What cost does this ordering introduce that checking earlier would avoid?
    - A. No cost; the ordering does not matter
    - B. Wasted queue and worker capacity spent processing notifications that will ultimately be dropped anyway
    - C. The opt-out setting becomes permanently stuck
    - D. The third-party provider rejects all requests

12. Given the chapter's reasoning that exactly-once delivery is unachievable because a worker can crash after a third-party service accepts a notification but before the worker records that success, which single change would reduce (not eliminate) this specific failure window?
    - A. Persisting the "delivery accepted" acknowledgment immediately upon receiving it from the third-party service, before doing any other work
    - B. Adding more notification servers
    - C. Removing the retry mechanism
    - D. Switching from push notifications to SMS

13. A single shared message queue across all four channels is replaced with four per-channel queues, but all four channels' workers still read from and write to one shared database connection pool with a low connection limit. What problem from the original single-server design has only been partially solved?
    - A. None; the problem is fully solved
    - B. The database/cache layer can still become a shared bottleneck or point of contention across channels, even though the queues themselves are now isolated
    - C. Push notifications would stop working entirely
    - D. The appKey/appSecret authentication would fail

14. The book names rate limiting as a notification-overload prevention measure, distinct from per-channel opt-in settings. What failure mode does rate limiting catch that opt-in/opt-out alone does not?
    - A. A user who has NOT opted out, but is being sent notifications so frequently that they are likely to opt out soon or disable the app
    - B. A user who opted out of all channels
    - C. A third-party provider outage
    - D. A malformed email address

15. Suppose a team wants to add a fifth notification channel (e.g. WhatsApp) without changing any of the existing four channels' queues, workers, or third-party integrations. Which part of this chapter's design most directly supports adding a new channel this way?
    - A. The appKey/appSecret authentication scheme
    - B. The per-channel queue and worker pattern, since a new channel is simply a new queue plus a new worker pool pointed at a new third-party provider, independent of the existing four
    - C. The notification template system
    - D. The retry mechanism specifically
