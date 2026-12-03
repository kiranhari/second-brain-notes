---
title: "Chapter 5 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 5 quiz

Multiple choice, no answers here — see [[Claude Notes/Books/System Design Interview/Practice/Chapter 5 - Quiz - Answers]].

## Medium

1. What problem does consistent hashing primarily solve?
   - A. Slow database queries
   - B. Nearly all keys remapping when the server count changes under modulo hashing
   - C. The need for a load balancer
   - D. Network latency between data centers

2. On the hash ring, how is a key's server found?
   - A. By computing the key's hash modulo the number of servers
   - B. By walking clockwise from the key's position until the first server is found
   - C. By asking every server in turn
   - D. By always using the server nearest the start of the ring

3. What is a virtual node?
   - A. A backup server that only activates during failures
   - B. One of several points on the ring representing the same physical server
   - C. A server that does not store any data
   - D. A temporary server created only during resharding

4. When a server is added to the ring, which keys get redistributed?
   - A. All keys in the entire system
   - B. Only the keys between the new server and the previous server clockwise
   - C. Exactly half of all keys
   - D. No keys; the new server starts empty permanently

5. What hash function does the book's example use for the ring?
   - A. MD5
   - B. CRC32
   - C. SHA-1
   - D. bcrypt

## Hard

6. Why do uneven partition sizes occur on a basic ring with no virtual nodes?
   - A. Because the hash function is not deterministic
   - B. Because server placement depends on where their hashes happen to land, which can be uneven by chance
   - C. Because keys are not hashed at all
   - D. Because the ring has a fixed maximum size

7. What happens to standard deviation of load as virtual node count increases, per the book's cited research?
   - A. It increases
   - B. It stays exactly the same
   - C. It decreases
   - D. It becomes undefined

8. A server is removed from the ring. Which keys move, and to where?
   - A. All keys move, to a randomly chosen server
   - B. Only the removed server's keys move, to the next server clockwise
   - C. Only the removed server's keys move, to the previous server counter-clockwise
   - D. No keys move; they become permanently inaccessible

9. Which of these is NOT one of the five real-world systems the chapter names as using consistent hashing?
   - A. Amazon's Dynamo
   - B. Apache Cassandra
   - C. Discord
   - D. PostgreSQL's query planner

10. What is the main cost of adding more virtual nodes per server?
    - A. Slower hash computation
    - B. More memory needed to store virtual-node metadata
    - C. Reduced fault tolerance
    - D. Fewer servers can join the ring

## Very Hard

11. A ring uses virtual nodes, and a lookup for key k0 resolves, going clockwise, to virtual node `s1_1`. What server actually owns key k0?
    - A. A new server called s1_1
    - B. Server 1, since s1_1 is one of server 1's virtual nodes
    - C. No server; s1_1 indicates an error state
    - D. The server physically closest to s1_1's data center

12. Why does the chapter describe virtual nodes as a "tuning knob" rather than a separate correctness fix, per this chapter note's first-principles breakdown?
    - A. Because virtual nodes are optional and do nothing
    - B. Because virtual nodes do not change the ring's locality-of-change property; they only reduce variance in how evenly load is distributed
    - C. Because virtual nodes replace the need for a hash function entirely
    - D. Because virtual nodes only work with SHA-1 specifically

13. Rendezvous (HRW) hashing achieves arbitrary node removal with zero stored ring state. What is its reported major cost at scale, per the community research?
    - A. It cannot handle more than 10 nodes total
    - B. Lookup cost grows with the number of nodes, since it hashes the key against every node on every lookup
    - C. It requires a centralized coordinator server
    - D. It cannot be used for caching, only for databases

14. A system wants a sharding mechanism that only ever grows (nodes are only ever added, never removed from the middle of the list) and needs no stored state at all. Which alternative algorithm, from this chapter's community research, fits best?
    - A. Rendezvous hashing
    - B. Jump consistent hash
    - C. Maglev
    - D. MD5-based modulo hashing

15. Two servers, s0 and s1, both exist as virtual nodes `s0_0, s0_1, s0_2` and `s1_0, s1_1, s1_2` on a ring. Why does the book specifically note that the walk for data replication must select unique physical servers, not just unique ring positions, when choosing N replicas?
    - A. Because ring positions are always unique by definition, making this unnecessary
    - B. Because the first N ring positions encountered could belong to fewer than N distinct physical servers, due to virtual nodes, which would defeat the purpose of replicating across N different physical machines
    - C. Because virtual nodes cannot store data at all
    - D. Because physical servers must always replicate to themselves first
