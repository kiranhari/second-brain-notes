---
title: "Chapter 5 - Quiz"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, quiz, ddia]
status: done
---

# Chapter 5 - Quiz

Multiple choice. No answers here, check [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Quiz - Answers]] once you've picked an answer for each. Chapter note: [[Chapter 5 - Encoding and Evolution]].

## Medium

**M1.** Per the chapter, what does backward compatibility mean?
A. Older code can read data written by newer code
B. Newer code can read data written by older code
C. Two services can call each other over a network
D. Data can be compressed without losing information

**M2.** What is a field tag in Protocol Buffers?
A. A human-readable field name stored in every record
B. A compact numeric alias for a field, used instead of its name
C. A timestamp marking when a field was last changed
D. A checksum verifying a field wasn't corrupted

**M3.** What must be true for Avro to decode a piece of encoded data correctly?
A. The data must include a field name for every value
B. The reader must have access to the exact schema used to write the data
C. The data must be encoded in JSON first
D. The reader and writer must use the same programming language

**M4.** Per the chapter, why are language-specific encodings like Java's Serializable generally a bad choice for long-term storage?
A. They are always slower than JSON to encode
B. They tie you to one language and often create serious security risks
C. They cannot represent nested data structures
D. They require a schema registry to function

**M5.** What is a message broker's role in an event-driven architecture?
A. It compiles application code into machine code
B. It temporarily holds and forwards messages between a sender and one or more receivers
C. It converts REST APIs into RPC calls
D. It enforces a fixed schema on every message

**M6.** Per the chapter, what is the core guarantee a durable execution framework like Temporal provides?
A. Every network call completes in under one millisecond
B. Exactly-once effects across a multi-step workflow, even if a task fails partway through
C. Automatic translation between any two programming languages
D. Elimination of the need for a message broker

## Hard

**H1.** A service adds a new required field (no default) to its Avro schema. What compatibility problem does this create?
A. None, required fields are always safe to add
B. It breaks backward compatibility, since new readers can't fill in a value for old data lacking that field
C. It breaks forward compatibility only, not backward compatibility
D. It only affects performance, not compatibility

**H2.** Why does the chapter say JSON's handling of large integers (beyond 2^53) causes real problems in practice?
A. JSON cannot represent numbers larger than 100
B. Languages using IEEE 754 doubles (like JavaScript) lose precision parsing such large integers, forcing workarounds like sending the value as a string too
C. JSON requires all numbers to be written in scientific notation
D. JSON Schema automatically rejects numbers that large

**H3.** A client retries a network request after receiving no response (a timeout). Per the chapter, what is the specific risk this creates?
A. The request is guaranteed to have failed, so retrying is always safe
B. The original request may have actually succeeded, so retrying without idempotence could duplicate the action
C. Retrying always causes a compile-time error
D. This risk only applies to RPC, never to REST APIs

**H4.** Per the chapter, why is Avro considered friendlier than Protocol Buffers to dynamically generated schemas (e.g. auto-exporting a changing database schema)?
A. Avro schemas have no field tag numbers that a human must manually assign and never reuse
B. Avro schemas are written only in XML, which is easier to generate
C. Protocol Buffers cannot be used with relational databases at all
D. Avro requires manual field numbering, while Protobuf does not

**H5.** A workflow engine replays a workflow's logged steps after a crash. Why must the workflow code be deterministic for this to work correctly?
A. Determinism makes the code run faster
B. Replay assumes the same inputs produce the same outputs, so nondeterministic code (like a raw random number call) could diverge from what was originally logged
C. Nondeterministic code is illegal in most programming languages
D. Determinism is only required for the orchestrator, never for individual tasks

## Very Hard

**V1.** A team's old code reads a record written by new code containing an unrecognized field, decodes it into a model object that does not explicitly preserve unknown fields, then writes the record back. What does the chapter say happens, and why?
A. The unrecognized field is preserved automatically by all encoding formats
B. The unrecognized field is silently lost, because the model object never captured it, so there was nothing to write back
C. The write-back operation fails with an error
D. The database automatically merges the old and new versions of the field

**V2.** Per the chapter's own reasoning, why does a service mesh's sidecar deployment pattern enable simpler TLS handling for application developers, compared to traditional software load balancers?
A. Service meshes eliminate the need for encryption entirely
B. Encryption is handled at the local load balancer level on both ends, so client and server application code never has to deal with certificates directly
C. Sidecars run on a separate physical machine from the application
D. Service meshes only work with unencrypted traffic by design

**V3.** A database holds records written five years ago under an old schema alongside records written five milliseconds ago under the current schema. Per the chapter's "data outlives code" principle, what does this imply about schema migrations at scale?
A. Migrations should always rewrite every historical record immediately upon any schema change
B. Full migrations are often deferred and performed incrementally or lazily (e.g. during compaction, or by filling defaults on read) because rewriting a large dataset all at once is expensive
C. Old records become permanently unreadable once the schema changes
D. Application code must be reverted to match the oldest record's schema

**V4.** A durable execution framework expects to replay logged RPC calls in the same order on re-execution. What specific risk does this create for ordinary code changes, per the chapter?
A. None, code can be freely reordered at any time with no consequence
B. Simply reordering function calls in workflow code can introduce undefined behavior, since replay assumes the same call sequence as originally logged
C. This risk only applies to the orchestrator component, never to tasks
D. Reordering code always causes an immediate crash, making the risk easy to detect

**V5.** Combining the chapter's RPC critique with its event-driven architecture discussion, what is the most precise reason a message broker reduces one specific class of failure that plain RPC exposes directly to the caller?
A. Message brokers eliminate network failures entirely across the whole system
B. A broker can buffer messages and redeliver them to a recipient that was temporarily unavailable or crashed, instead of the sender directly experiencing that failure as a timeout
C. Message brokers guarantee messages are processed in under one millisecond
D. Message brokers remove the need for any data encoding at all
