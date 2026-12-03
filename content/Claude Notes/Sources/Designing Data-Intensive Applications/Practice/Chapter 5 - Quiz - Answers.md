---
title: "Chapter 5 - Quiz - Answers"
book: "[[Designing Data-Intensive Applications - MOC|Designing Data-Intensive Applications]]"
chapter: 5
tags: [book-notes, quiz, answers, ddia]
status: done
---

# Chapter 5 - Quiz - Answers

Answer key and explanations for [[Claude Notes/Sources/Designing Data-Intensive Applications/Practice/Chapter 5 - Quiz]].

## Medium

**M1. Correct: B.** Backward compatibility means newer code can read data written by older code. (A) describes forward compatibility instead. (C) and (D) are unrelated, invented definitions.

**M2. Correct: B.** A field tag is the compact numeric alias (1, 2, 3...) that stands in for a field's name in the encoded data. (A) is the opposite, protobuf specifically omits field names. (C) and (D) are invented, unrelated mechanisms.

**M3. Correct: B.** Avro decoding requires the exact writer's schema, since the encoding contains no field names, tags, or type markers at all, only a reader with that same schema can know how to interpret the concatenated values. (A) is false, that's closer to how binary JSON variants work, not Avro. (C) and (D) are invented, unrelated requirements.

**M4. Correct: B.** The chapter specifically calls out that these encodings tie you to one language and create serious security risks (arbitrary class instantiation during decoding, potentially enabling remote code execution). (A) is an overgeneralized, unsupported claim. (C) is false, these can represent nested structures. (D) is an invented, unrelated requirement.

**M5. Correct: B.** A message broker temporarily holds and forwards messages between sender(s) and receiver(s). (A), (C), and (D) are unrelated, invented functions never attributed to brokers in the chapter.

**M6. Correct: B.** Durable execution's core guarantee is exactly-once effects across a workflow, even through task failures, achieved by logging and replaying RPCs/state changes. (A), (C), and (D) are invented, unsupported claims.

## Hard

**H1. Correct: B.** Adding a required field with no default breaks backward compatibility specifically: new code expecting that field has no way to fill in a value when reading old data that predates the field's existence. (A) is false, the chapter is explicit this breaks compatibility. (C) misidentifies which direction breaks. (D) understates the issue, this is a genuine compatibility break, not just a performance concern.

**H2. Correct: B.** The chapter states this directly: integers beyond 2^53 lose precision when parsed by languages using IEEE 754 double-precision floats (JavaScript being the named example), which is why X's API sends large post IDs as both a JSON number and a string. (A) is an absurd, invented threshold. (C) and (D) are invented, unsupported claims about JSON/JSON Schema behavior.

**H3. Correct: B.** A timeout means the caller genuinely doesn't know whether the original request succeeded, so retrying risks performing the action twice unless idempotence is built in. (A) is false, a timeout specifically means the outcome is unknown, not that failure is guaranteed. (C) is an invented, irrelevant claim. (D) is false, the chapter's idempotence discussion applies to RPC and REST-style APIs alike.

**H4. Correct: A.** Avro's schema has no tag numbers a human must hand-assign and never reuse, letting schemas be mechanically regenerated from, say, a changing database schema with no manual bookkeeping. (B) is an invented, false claim about Avro's schema language (it's JSON-based or Avro IDL, not XML). (C) is false, the chapter never makes this claim. (D) inverts the actual relationship, described backwards.

**H5. Correct: B.** Replay assumes identical inputs produce identical outputs; a raw random-number call or unguarded system clock read could produce a different result on replay than what actually happened and was logged originally, breaking the replay's correctness. (A) and (C) are invented, unsupported claims. (D) is false, determinism matters for the workflow code generally, including individual tasks' logic.

## Very Hard

**V1. Correct: B.** This is exactly Figure 5-1's scenario: because the model object the old code decodes into doesn't explicitly preserve fields it doesn't recognize, that data is gone the moment decoding happens, there's nothing left to write back, regardless of what the encoding format itself could have supported. (A) is false and is precisely the failure mode the chapter uses this example to warn against. (C) and (D) are invented, unsupported behaviors.

**V2. Correct: B.** The chapter states this directly: because a service mesh's load balancer runs locally alongside both client and server (as an in-process library or sidecar), encryption can be handled entirely at that local load-balancer level, shielding application code on both sides from directly managing certificates or TLS complexity. (A) is false, encryption still happens, just handled elsewhere. (C) is false, sidecars run alongside the application, not on a separate machine. (D) is an invented, false claim.

**V3. Correct: B.** This is the chapter's own direct point: full-dataset rewrites are expensive, so migrations are commonly deferred, handled incrementally (LSM-tree compaction naturally rewrites into the current format) or lazily (filling in defaults for missing columns at read time), rather than touching every historical record immediately. (A) contradicts the chapter's explicit point about deferring expensive rewrites. (C) and (D) are invented, unsupported claims.

**V4. Correct: B.** The chapter states this directly: because durable execution expects to replay the same sequence of logged RPC calls, simply reordering function calls in the workflow's code can introduce undefined behavior relative to what was previously logged. (A) contradicts this explicit warning. (C) is an invented, unsupported restriction. (D) is false, the chapter frames this as a subtle correctness risk, not something that reliably crashes immediately and is therefore easy to catch.

**V5. Correct: B.** This is the chapter's own stated advantage: a broker can buffer a message and redeliver it once an unavailable or crashed recipient recovers, so that failure is absorbed by the broker rather than surfacing directly to the sender as an unanswered, timed-out request the way plain RPC would. (A) overclaims, brokers don't eliminate network failures, they absorb and buffer against one specific category of them. (C) and (D) are invented, unsupported claims.
