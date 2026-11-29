---
title: "Chapter 7 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 7 quiz

Multiple choice, no answers here — see [[Chapter 7 - Quiz - Answers]].

## Medium

1. Why doesn't a traditional database `auto_increment` work for a distributed ID generator, per the book?
   - A. It produces IDs that are too short
   - B. A single database server runs out of room, and coordinating increments across multiple databases with minimal delay is hard
   - C. It only works with NoSQL databases
   - D. It cannot produce numeric values

2. How many bits does a UUID use?
   - A. 32 bits
   - B. 64 bits
   - C. 128 bits
   - D. 256 bits

3. What is the main weakness of the ticket server approach?
   - A. It cannot produce numeric IDs
   - B. It is a single point of failure
   - C. It requires 128-bit storage
   - D. It cannot scale past 1,000 IDs per second

4. In the snowflake bit layout, what does the sign bit do?
   - A. Indicates whether the ID is valid
   - B. Is always 0, reserved for potential future use
   - C. Encodes the datacenter ID
   - D. Flags whether the ID was generated during a clock error

5. How many bits does the snowflake timestamp field use, and what does it measure?
   - A. 32 bits, seconds since Unix epoch
   - B. 41 bits, milliseconds since a chosen epoch
   - C. 64 bits, nanoseconds since server boot
   - D. 12 bits, minutes since midnight

## Hard

6. What is the maximum number of IDs a single machine can generate in one millisecond, per the book's bit layout?
   - A. 32
   - B. 1,024
   - C. 4,096
   - D. Unlimited

7. Why does multi-master replication (auto_increment by k) handle adding or removing servers badly?
   - A. Because it requires rebuilding the entire ID space from scratch
   - B. Because changing the number of servers changes the increment step k, which was baked into previously generated IDs' relationships
   - C. Because it only works with exactly 2 servers
   - D. Because it cannot use the numeric data type

8. What specific problem does the book explicitly decline to solve within this chapter's scope?
   - A. How to choose an epoch
   - B. Clock synchronization across ID-generation servers
   - C. How many bits to allocate to the sequence number
   - D. How to convert a timestamp to UTC

9. Roughly how long until a snowflake ID's 41-bit timestamp field overflows, from its chosen epoch?
   - A. About 7 years
   - B. About 69 years
   - C. About 690 years
   - D. It never overflows

10. Why are UUIDs not sortable by time, per this chapter?
    - A. Because they are too large to compare
    - B. Because they do not encode time information in a way that increases monotonically with creation order
    - C. Because UUIDs are always stored as strings
    - D. Because UUID generation requires a central server

## Very Hard

11. A system needs strict 64-bit numeric IDs sortable by creation time, generated independently by many servers with no shared state. Why does UUID fail this requirement even though it needs zero coordination?
    - A. UUID generation is too slow
    - B. UUID is 128 bits and not reliably time-ordered, failing both the size and sortability requirements
    - C. UUID cannot be generated on more than one server
    - D. UUID requires a database connection to generate

12. Per this chapter's first-principles breakdown, what is the structural difference between how UUID achieves uniqueness and how snowflake achieves uniqueness?
    - A. They use the identical mechanism, just at different bit widths
    - B. UUID achieves uniqueness through randomness and a large space making collision improbable; snowflake achieves uniqueness through disjoint, structured bit ranges making collision impossible by construction
    - C. UUID requires a central authority; snowflake does not
    - D. Snowflake uses randomness; UUID uses structure

13. A Kubernetes-based deployment dynamically creates and destroys snowflake ID generator pods. What coordination problem does this introduce that the book's static datacenter ID and machine ID design assumes away?
    - A. None; snowflake requires no coordination at any point
    - B. Each new pod needs a uniquely assigned machine ID for its lifetime, commonly leased from a coordination service like ZooKeeper or etcd, reintroducing a coordination step at startup
    - C. Kubernetes pods cannot generate 64-bit integers
    - D. The sign bit must be recalculated for each pod

14. Why does the book frame section-length tuning (41/5/5/12) as adjustable rather than fixed?
    - A. Because the total must always stay at exactly 64 bits regardless of allocation, and different systems have different relative needs for lifespan versus per-millisecond throughput
    - B. Because the sign bit can be removed entirely for additional capacity
    - C. Because the datacenter ID field is never actually used in practice
    - D. Because 64 bits is merely a suggestion, not a real constraint

15. ULID uses 48 bits of millisecond timestamp plus 80 bits of random data, Base32-encoded into a 26-character string. Compared to snowflake, what specific coordination problem does ULID avoid, and what does it give up to avoid it?
    - A. ULID avoids clock synchronization issues entirely; it gives up numeric-only IDs
    - B. ULID avoids needing a machine ID at all, since uniqueness comes from random bits instead of a fixed machine identity; it gives up snowflake's compact 64-bit size
    - C. ULID avoids timestamp ordering; it gives up uniqueness guarantees
    - D. ULID avoids the need for any random component; it gives up time-sortability
