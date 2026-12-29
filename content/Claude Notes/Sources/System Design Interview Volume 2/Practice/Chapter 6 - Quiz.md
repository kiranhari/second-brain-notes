---
title: "Chapter 6 - Quiz"
chapter: 6
tags: [practice, quiz, sources/system-design-interview-vol2, chapter/6]
---

See [[Chapter 6 - Aggregate Ad Click Events]]. Answers: [[Chapter 6 - Quiz - Answers]].

## Medium

**M1.** What does RTB stand for, and roughly how long does the auction take?
- A) Ranked Tag Bidding, ~1 second
- B) Real-Time Bidding, ~100 ms
- C) Rolling Token Billing, ~10 seconds
- D) Resource Throughput Balancing, ~1 ms

**M2.** Why does the design keep raw click event data instead of only aggregated counts?
- A) Raw data is cheaper to store than aggregated data
- B) To allow recomputation if an aggregation bug is found later
- C) Aggregated data cannot legally be stored
- D) Cassandra requires raw data as a precondition for writes

**M3.** In the Map/Aggregate/Reduce aggregation service, which node type holds the actual running counters?
- A) Map node
- B) Aggregate node
- C) Reduce node
- D) Log watcher

**M4.** Which window type is non-overlapping and fixed-size?
- A) Sliding window
- B) Tumbling window
- C) Session window
- D) Global window

## Hard

**H1.** Why is a second Kafka topic placed between the aggregation service and the database writer?
- A) To reduce the total number of Kafka partitions needed
- B) To allow the offset commit and the output write to be part of one atomic transaction
- C) Because Cassandra cannot accept writes from a stream processor directly
- D) To support multiple data centers

**H2.** What is the core drawback of Lambda architecture that leads this design to choose Kappa instead?
- A) Lambda cannot support real-time queries at all
- B) Lambda requires implementing the same business logic twice, across batch and speed layers
- C) Lambda is incompatible with Kafka
- D) Lambda cannot store raw data

**H3.** A click event arrives after its window's watermark has already passed. What is the system's choice in this case?
- A) It is always silently counted in the next open window
- B) It must cause the whole pipeline to restart
- C) It is dropped or routed to a separate late-data path, per the configured watermark policy
- D) It is automatically retried until it arrives on time

## Very Hard

**VH1.** In the four-iteration offset/duplication walkthrough, why does "save the offset only after the database acknowledges the write" (iteration 3) still fail to guarantee exactly-once?
- A) Because Cassandra never sends acknowledgments
- B) Because a crash between the ack and the offset-save still leaves the write already applied once, and reprocessing on restart would apply it again
- C) Because acks are sent before the write actually happens
- D) Because Kafka does not support any form of offset storage

**VH2.** Why does achieving exactly-once semantics specifically require atomicity across three operations (read offset, process, write) rather than just making each operation individually reliable/retried?
- A) Because retries always introduce duplicates no matter what
- B) Because each operation can succeed or fail independently on a different machine, and only wrapping all of them in one atomic unit removes every crash window that could otherwise produce a gap or a duplicate
- C) Because Kafka offsets cannot be retried
- D) Because the database writer is always the slowest component
