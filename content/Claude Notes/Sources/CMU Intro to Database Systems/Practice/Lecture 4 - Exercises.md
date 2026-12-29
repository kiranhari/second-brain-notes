# Lecture 4 - Exercises

1. Explain, in your own words, the "contract" the buffer pool manager makes with the execution engine the moment it hands back a page pointer. What mechanism enforces that contract?
2. Describe the difference between the page directory (Lecture 3) and the page table (Lecture 4). Which one needs to be durable, and why?
3. Walk through what happens, step by step, when the execution engine asks for a page that is (a) already resident, and (b) not resident and the buffer pool is full of clean pages.
4. Explain the difference between a lock and a latch. Give one example of each from this lecture.
5. List the four problems with using `mmap` for database memory management, in your own words.
6. Why is Clock considered an "approximation" of LRU rather than an equivalent algorithm? What does it trade away, and what does it gain?
7. What is "sequential flooding," and why does it affect both LRU and Clock equally?
8. Explain why LFU (Least Frequently Used) alone is not a safe replacement policy, using the "cat account accessed overnight" scenario from the lecture.
9. In LRU-K, what value do you use for a page that has been accessed fewer than K times, and why does that specific choice matter for correctness?
10. What is a "ghost cache" and what problem does it solve that plain LRU-K does not solve by itself?
11. Why did PostgreSQL abandon its original ARC implementation, and what does that tell you about the difference between "best algorithm" and "algorithm you can actually ship"?
12. Explain why Postgres recommends sizing `shared_buffers` to roughly 25% of RAM while most other systems recommend roughly 80%.
13. What is direct I/O, and what specific problem does it solve that a database's own buffer pool cannot solve by itself?
14. Describe the fsync-gate bug in your own words: what did `fsync()` appear to guarantee, and what did it actually do on failure?
15. Why does the lecture argue that "retry on fsync failure" is actually *more* dangerous than crashing?
