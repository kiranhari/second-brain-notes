---
title: "Chapter 8 - Exercises"
chapter: 8
tags: [practice, exercises, sources/system-design-interview-vol2, chapter/8]
---

See [[Chapter 8 - Distributed Email Service]]. Answers: [[Chapter 8 - Exercises - Answers]].

1. Walk through the back-of-the-envelope calculation that shows email is a storage-heavy application, and explain what design decision this directly motivates.
2. Explain why MySQL/PostgreSQL and plain S3-only storage are both rejected as the metadata database, and what characteristics the chapter says a suitable database needs instead.
3. Design the NoSQL table(s) needed to support "fetch all unread emails in a folder, sorted chronologically," and explain why a naive single `emails_by_folder` table with an `is_read` column isn't sufficient at scale.
4. Describe the email sending flow's "same-domain shortcut," and explain under what condition an email skips the outgoing queue entirely.
5. Explain why email search is described as "more writes than reads," and how that shapes the choice between Elasticsearch and a custom LSM-tree-based search engine.
6. What is the role of Kafka in the Elasticsearch-based search design, and why is reindexing handled asynchronously rather than inline with the send/receive flow?
7. Describe the three outcomes (hard bounce, soft bounce, complaint) a failed/rejected delivery can produce, and why they're handled with separate queues.
8. Explain why a new mail server is likely to have its emails marked as spam by default, and list at least three concrete mitigations the chapter proposes.
9. Why does the design choose a single primary per mailbox rather than allowing multi-primary writes, and what does it give up by doing so?
10. Compare the Elasticsearch option and the custom LSM-tree search engine option using the chapter's own trade-off table (scalability, system complexity, data consistency, data loss risk, development effort).
