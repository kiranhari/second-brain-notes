---
title: "Chapter 12 - Exercises - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 12
tags: [book-notes, exercises, answers, ddia]
status: done
---

# Chapter 12 - Exercises - Answers

Detailed answers to [[Chapter 12 - Exercises]]. Try each question yourself first.

## 1. Why polling gets expensive, and why push avoids it

Every poll request has a fixed overhead, regardless of whether it actually finds any new data. As you poll more frequently to reduce latency, an ever-shrinking fraction of those requests actually return something new, so the overhead-to-useful-work ratio keeps getting worse, you pay the same fixed cost per poll far more often, for diminishing returns. Push-based notification flips this relationship entirely, the datastore or broker only ever sends a message when there genuinely is something new, so there is no wasted work spent checking "is there anything yet?" The cost becomes proportional to actual events, not to how often you happen to ask.

## 2. Load balancing vs. fan-out

Load balancing delivers each message to exactly one consumer in a group, splitting the total workload across them, this is the right choice when messages are individually expensive to process and you want to add more consumers purely to parallelize that cost, such as a task queue of expensive image-processing jobs. Fan-out delivers every message to every consumer independently, which is the right choice when several entirely separate systems each need their own full, complete view of the same stream, such as a search index and a data warehouse both needing every single database change event, where neither can afford to see only a fraction of the stream.

## 3. Redelivery causing out-of-order processing

In the chapter's own example, two consumers are sharing the load of one topic, consumer 2 crashes partway through processing message m3, while consumer 1 is already busy processing the later message m4. Since consumer 2 never acknowledges m3, the broker eventually redelivers it, but by this point consumer 1 is the one available to receive it, not a brand-new instance of consumer 2. Consumer 1 therefore ends up processing messages in the order m4, then m3, then m5, even though m3 was originally sent before m4. This reordering happens specifically because load balancing and redelivery interact, redelivery alone (without load balancing) wouldn't cause this, and load balancing alone (without crashes) wouldn't either, it's the combination that breaks ordering.

## 4. Why log-based brokers support replay, but traditional brokers don't

A traditional AMQP/JMS broker treats consuming a message as destructive, once a consumer acknowledges a message, the broker deletes it, so there is nothing left to replay later, and a newly added consumer only ever sees messages sent after it started listening. A log-based broker treats reading as a purely read-only operation, consuming a message never deletes it from the log, the only thing that changes is the consumer's own offset, which is entirely under that consumer's control. This means you can start a brand-new consumer at an old offset, or rewind an existing one, and replay however much history is still retained on disk, as many times as you like, with different processing logic each time, exactly the way a batch job can be rerun against the same input file.

## 5. Dual writes' two problems, and how CDC fixes the race

Dual writes suffer from two genuinely separate problems. First, a race condition, since each system has its own independent write order, two concurrent updates can arrive at the database and the search index in opposite orders, leaving the two systems silently and permanently disagreeing with no error raised at all. Second, a fault-tolerance problem, since one of the two writes can simply fail while the other succeeds, again leaving the systems inconsistent, this time because of a crash or network issue rather than unlucky timing. CDC fixes the race condition specifically by removing the idea that there are two independent orderings in the first place, the database itself decides the one true order in which the two concurrent writes are applied, records that order in its own replication log, and every downstream system (the search index included) consumes and applies changes in that exact same order, so there is no longer any possibility of the two systems disagreeing about which write happened first.

## 6. Event time vs. processing time, and the restart-spike artifact

Event time is when something actually happened, taken from a timestamp embedded in the event itself. Processing time is when the stream processor happens to get around to handling that event, which can lag behind event time by an unpredictable amount depending on queuing, network delays, or the processor's own availability. If you measure something like request rate using processing time, you are really measuring "how fast is the processor currently working through its queue," not "how fast are requests actually arriving." After a stream processor restarts and has a backlog to clear, it will rapidly process a large pile of old events in a short burst of real time, which, measured by processing time, looks exactly like a sudden spike in request rate, even though the true, event-time request rate was perfectly steady the entire time, the backlog was simply a side effect of the restart, not evidence of any real change in traffic.
