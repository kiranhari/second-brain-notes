---
title: "Lecture 6 - Quiz"
tags: [practice, quiz, mit-6824, lecture6]
---

# Lecture 6 — Quiz

No answers here — see [[Lecture 6 - Quiz - Answers]].

## Medium

**M1.** According to the lecture, what single pattern do MapReduce's master, GFS's master, and VMware FT's test-and-set server all share?
A. They all use Raft internally already
B. Each is a single entity relied on to make a critical failover decision, outside the replicated part of the system
C. They are all implemented in the Go programming language
D. They all require a human operator to intervene on failure

**M2.** In Raft, what exactly counts as a "majority," per the lecture?
A. More than half of the servers that are currently reachable
B. More than half of all configured servers, whether or not they are currently alive or reachable
C. Exactly two servers, regardless of cluster size
D. Any single server that has the most recent term number

**M3.** What does the lecture identify as the actual mechanism underlying Raft's safety, more than anything else?
A. Encryption of all RPC messages
B. The fact that any two majorities, chosen at different times, are guaranteed to overlap in at least one server
C. A global synchronized clock across all servers
D. The use of TCP instead of UDP for RPCs

**M4.** Where does a newly committed entry's "commit" information get communicated to followers, per the lecture?
A. A dedicated, separate commit RPC sent immediately after the majority acknowledges
B. Piggybacked on the next `AppendEntries` RPC the leader sends anyway
C. Followers poll the leader's log directly over a shared filesystem
D. It is never explicitly communicated; followers infer it from timeouts alone

**M5.** What does Raft use to make split votes unlikely without eliminating the possibility entirely?
A. A fixed, identical election timeout value for every server
B. Randomized election timeouts, redrawn fresh each time a server's timer resets
C. A strict priority ordering by server ID, so ties are never possible
D. Requiring every server to wait for a human operator's confirmation before becoming a candidate

## Hard

**H1.** A 5-server Raft cluster is split by a network partition into a group of 2 servers and a group of 3 servers. Which statement is correct?
A. Neither group can make progress, since neither has all 5 servers
B. Only the 3-server group can assemble a majority (3 out of 5) and make progress; the 2-server group cannot
C. Both groups can make progress independently, since each has at least one server
D. The 2-server group can make progress because it has fewer servers to coordinate

**H2.** Why does the key-value (application) layer, upon calling `Start()`, NOT immediately reply to the client even though `Start()` has already returned?
A. Because `Start()` always returns an error on the first call
B. Because `Start()` returning only means the command was appended to the leader's own log, not that it's been committed — the leader could still crash before achieving majority replication
C. Because Go's RPC library requires a fixed delay before replying
D. Because the client's connection is always closed before `Start()` is called

**H3.** What genuine, acknowledged-in-lecture gap exists in base Raft regarding followers that execute client commands more slowly than the leader can commit them?
A. Raft automatically detects and removes slow followers from the cluster
B. There is no flow-control mechanism in base Raft; a follower's unexecuted backlog can grow unboundedly, eventually exhausting memory, without an additional message type to throttle the leader
C. Slow followers are required by the Raft paper to vote "no" on all future elections
D. The leader automatically reduces its own commit rate to match the slowest follower, with no extra messages needed

**H4.** Per the lecture, why can an old leader stranded alone with a minority of servers (after a partition) never fool a client into thinking it successfully executed a request?
A. Because the old leader immediately shuts itself down upon detecting the partition
B. Because the old leader can never assemble a majority of AppendEntries acknowledgments from only a minority partition, so it can never commit the entry or reply to the client
C. Because clients always retry on multiple leaders simultaneously and take the fastest reply
D. Because the new leader broadcasts a special "you are deposed" message to the old leader

## Very Hard

**V1.** Consider the lecture's "4 vs. 5" divergent-log puzzle: slot 12 shows server 2 with a term-4 entry and server 3 with a term-5 entry, after two successive leader crashes. Based on the ground rules the lecture establishes (but does not yet fully resolve), which statement is most defensible?
A. Both entries must have been committed, since they appear in the log at all
B. Neither entry could possibly have been committed, since no single server holds both, and Raft is entitled (though not required) to discard either
C. The term-5 entry must always be kept and the term-4 entry always discarded, with no further information needed
D. This configuration could never actually arise under any sequence of elections and crashes

**V2.** Why does the lecture argue that having a designated leader (as in Raft) makes the common, failure-free case roughly twice as efficient as a fully leaderless scheme (as in original Paxos)?
A. A leader-based system uses half as many bytes per RPC message
B. A leaderless scheme typically needs a first round of messages to establish a (possibly temporary) proposer/leader before a second round actually proposes the value, whereas with an already-known leader, agreement can be reached in one round
C. Leaderless systems require twice as many servers to tolerate the same number of failures
D. A leader-based system never needs to retry any RPC, while a leaderless one always does

**V3.** A cluster's minimum election timeout is set to exactly equal the heartbeat interval (not a multiple of it), with no other changes. What is the most likely practical consequence, based on the lecture's own reasoning about this tuning choice?
A. No consequence — equal values are the theoretically ideal choice
B. A single dropped or delayed heartbeat packet (which happens occasionally even with a healthy leader) can cause a follower's timer to expire and trigger an unnecessary election, since there's no safety margin
C. The system will refuse to start, since Raft requires the timeout to be strictly less than the heartbeat interval
D. This only matters for clusters larger than 7 servers
