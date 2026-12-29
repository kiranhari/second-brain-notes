---
title: "Lecture 4 - Quiz"
tags: [practice, quiz, mit-6824, lecture4]
---

# Lecture 4 — Quiz

No answers here — see [[Lecture 4 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what defines a "fail-stop" failure?
A. The computer continues running but produces incorrect results
B. The computer simply stops executing, without computing or returning wrong results
C. The computer's network connection slows down significantly
D. The computer restarts automatically and resumes from its last checkpoint

**M2.** Which of the following does the lecture explicitly say replication-based fault tolerance (of the kind discussed in this lecture) cannot protect against?
A. A server losing power
B. A network cable being unplugged
C. A software bug present in the replicated server's own code
D. A CPU overheating and shutting itself down

**M3.** In the state-transfer replication strategy, what does the primary periodically send to the backup?
A. Only the external inputs it has received
B. A copy of its entire state (e.g., the contents of memory)
C. A list of client IP addresses
D. A hash of its current configuration file

**M4.** Why does the lecture say replicated state machine (RSM) schemes are usually preferred over state transfer?
A. RSM schemes require no backup server at all
B. Operations are typically much smaller than the full state they operate on, making them cheaper to transmit
C. RSM schemes never need to synchronize primary and backup
D. State transfer cannot work over a network

**M5.** What specific limitation does the lecture say the VMware FT paper's design has regarding multi-core machines?
A. It requires at least 4 cores to function
B. It only supports single-core (uniprocessor) virtual machines
C. It automatically load-balances across all available cores
D. It disables multi-core support only on the backup, not the primary

## Hard

**H1.** A primary and backup VM are both executing what should be identical instruction streams. Suddenly, one of them executes a "get unique processor ID" instruction. According to the lecture, what must happen for the two replicas to avoid diverging?
A. Both replicas execute the instruction independently and compare results afterward
B. The primary executes the instruction for real and sends its result to the backup, which fakes the same result instead of executing the instruction itself
C. Only the backup is allowed to execute this type of instruction
D. The instruction is simply skipped on both replicas

**H2.** In VMware FT, why does the primary's VMM route incoming network packets through a private "bounce buffer" instead of letting the NIC DMA them directly into guest memory?
A. To compress the packet data before processing it
B. To prevent the guest OS from possibly observing packet data in memory before the officially-simulated arrival interrupt fires, which could otherwise vary between primary and backup
C. To encrypt the packet contents for security
D. Because the guest OS cannot process packets larger than the bounce buffer's fixed size

**H3.** Two replicas lose the ability to communicate with each other due to a network problem, but each can still reach clients. Based on the lecture's discussion, what is the most likely immediate risk if no additional mechanism is used?
A. Both replicas shut themselves down automatically
B. Both replicas conclude the other is dead and both attempt to go live, causing a split-brain divergence
C. The clients automatically detect the partition and stop sending requests
D. Nothing — RSM schemes are immune to network partitions by design

**H4.** A client receives a reply from the primary, and then the primary crashes. According to the output rule, what must already be true at the moment the client received that reply?
A. The backup must have already received and buffered the log entry for the request that produced that reply
B. The client's TCP connection must have been closed
C. The backup must already have independently computed the exact same reply through its own non-deterministic instructions
D. The primary must have already written the reply to its local disk

## Very Hard

**V1.** Suppose a primary crashes immediately after its VMM releases an output packet to a client, but the backup has only buffered (not yet executed/delivered to its guest) the corresponding log entry. When the backup goes live, what does the lecture say must happen, and why is the resulting behavior still considered acceptable?
A. The backup discards the buffered entry since the primary is dead, and the client simply never gets a second reply
B. The backup must first consume the buffered entry, re-executing it and potentially regenerating the identical output; this is acceptable because the backup's identical state means it reproduces the same TCP sequence number, which the client's TCP stack recognizes as a duplicate and silently discards
C. The backup immediately requests a retransmission from the client to figure out what happened
D. The backup rolls back its state to before the lease was granted and waits for manual intervention

**V2.** The lecture states that the test-and-set server used to resolve split-brain scenarios is itself a potential single point of failure for a system built to eliminate single points of failure. Given everything else the lecture explains about VMware FT's design philosophy and economics, which of the following best characterizes Morris's own resolution of this tension?
A. He claims the paper proves the test-and-set server cannot fail
B. He concedes it is a real weakness ("a bit of a bummer") and speculates, without the paper confirming it, that VMware's own test-and-set server is itself built as a replicated, fault-tolerant service — and notes that the Raft-based system built in Labs 2-3 is powerful enough to build such a service yourself
C. He argues the test-and-set server doesn't need to be reliable because it is rarely used
D. He states that VMware eliminated the test-and-set server entirely in later versions mentioned in the lecture

**V3.** Consider a hypothetical variant of VMware FT in which the output rule is enforced, but the logging channel delivers log entries to the backup in a different order than the primary generated them (no ordering guarantee). Based on everything the lecture establishes about what the replicated state machine approach requires, why would this break the system even though the output rule itself is still being followed correctly?
A. It wouldn't break anything, since the output rule alone guarantees correctness regardless of delivery order
B. Out-of-order delivery would only affect performance, not correctness, since TCP already handles reordering
C. The entire RSM approach depends on primary and backup executing identical instructions in identical order at identical instruction numbers; delivering events out of order means the backup could deliver an interrupt or apply a non-deterministic instruction's result at the wrong point in its own instruction stream, causing its state to diverge from the primary's even though every individual log entry eventually arrived and was acknowledged
D. It would only matter if the events were non-deterministic instructions, not network packets
