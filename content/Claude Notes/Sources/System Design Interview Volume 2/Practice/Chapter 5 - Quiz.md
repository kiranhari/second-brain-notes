---
title: "Chapter 5 — Quiz"
tags: [book-notes, practice, quiz]
---

# Chapter 5 — Quiz

Multiple choice, 4 options each. No answers in this file. Answers: [[Chapter 5 - Quiz - Answers]]

## Medium

**M1.** What uniquely identifies a time series in this chapter's data model?
A. Only the timestamp of its most recent value
B. The metric name, plus an optional set of labels/tags
C. The IP address of the collecting server
D. The total number of values ever recorded

**M2.** Why is the metrics workload described as "write-heavy, read-spiky"?
A. Reads never happen in a metrics system
B. Metrics are written constantly and at high frequency, while visualization/alert queries arrive in bursts depending on usage patterns
C. Writes only happen once per day
D. The read and write loads are always identical

**M3.** What is "cardinality" referring to in the context of time-series labels?
A. The number of servers in the cluster
B. The number of distinct possible values a label can take
C. The total size of the database in bytes
D. The number of alert channels configured

**M4.** Why does the chapter recommend inserting a queue (e.g., Kafka) between the metrics collector and the time-series database?
A. Queues are required by all time-series databases
B. It prevents data loss if the time-series database becomes temporarily unavailable, by durably buffering metrics in the queue
C. It eliminates the need for a metrics collector entirely
D. It converts push collection into pull collection automatically

## Hard

**H1.** Why does the chapter say a naive static file of server endpoints doesn't work well for pull-based collection at scale?
A. Static files cannot be read by metrics collectors
B. In an environment where servers are frequently added/removed, the file becomes stale, risking missed or wasted pulls — service discovery solves this dynamically
C. HTTP does not support reading from files
D. Pull-based collection cannot use configuration files under any circumstances

**H2.** What specific problem does consistent hashing solve when multiple metrics collectors are pulling from many source servers?
A. It encrypts the metrics data in transit
B. It ensures each source server is pulled by exactly one collector, avoiding duplicate data from multiple collectors pulling the same server
C. It eliminates the need for a time-series database
D. It guarantees alerts are never duplicated

**H3.** According to the Facebook research cited in the chapter, what property of query access patterns should influence time-series database design?
A. All queries access data uniformly across the full 1-year retention window
B. At least 85% of queries are for data from the past 26 hours, favoring storage designs that keep recent data fast to access
C. Queries never access data older than 1 hour
D. Write queries outnumber read queries by exactly 85%

## Very Hard

**V1.** Why does the chapter argue that aggregating metrics in the ingestion pipeline (before storage) trades data precision and flexibility for reduced write volume, in a way that query-side aggregation does not?
A. Ingestion-pipeline aggregation deletes the time-series database entirely
B. Once only the aggregated result is written to storage, the original raw values are gone permanently, whereas query-side aggregation always operates on preserved raw data and can be recomputed differently later
C. Query-side aggregation is always slower than ingestion-pipeline aggregation in every case
D. Ingestion-pipeline aggregation is only possible with SQL databases

**V2.** The chapter names Facebook's Gorilla as an alternative to the Kafka-buffered ingestion design. What does Gorilla's approach imply about when an intermediate queue's main reliability benefit becomes less necessary?
A. When the time-series database itself is engineered for high write availability even under partial network failure, reducing the specific risk (storage unavailability) the queue exists to mitigate
B. Queues are never necessary for any metrics system
C. Gorilla eliminates the need for metrics collection altogether
D. Kafka cannot be used with any time-series database

**V3.** Why does the chapter frame pull-vs-push metrics collection as having "no clear answer," rather than recommending one model as generally superior?
A. Because pull and push are functionally identical in every respect
B. Because each model has genuine, situational advantages (debuggability and health-check clarity for pull; short-lived job and restrictive-network support for push) that depend on the specific environment, not a universal ranking
C. Because push is always better for large organizations and pull is always better for small ones
D. Because the choice has no effect on system reliability
