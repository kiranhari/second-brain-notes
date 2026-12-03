---
title: "Chapter 12 - Exercises"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 12
tags: [book-notes, exercises, ddia]
status: done
---

# Chapter 12 - Exercises

Work through these before checking [[Chapter 12 - Exercises - Answers]]. Chapter note: [[Chapter 12 - Stream Processing]].

1. Explain why polling a datastore for new events becomes expensive as polling frequency increases, and explain why push-based notification avoids this problem.

2. Explain the difference between load balancing and fan-out when multiple consumers read from the same topic, and give one scenario where each is the better choice.

3. A team uses a traditional JMS-style broker with load balancing across consumers. Explain, using the chapter's own example, how message redelivery after a consumer crash can cause messages to be processed out of order.

4. Explain why a log-based message broker like Kafka can support replaying old messages, while a traditional AMQP/JMS broker generally cannot.

5. A team has two systems (a database and a search index) kept in sync via dual writes. Explain the two distinct problems this creates, and explain precisely how change data capture (CDC) fixes the race condition specifically.

6. Explain the difference between event time and processing time, and explain why confusing the two can make a stream processor restart look like a traffic spike.
