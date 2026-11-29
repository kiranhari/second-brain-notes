---
title: "Chapter 8 Quiz"
tags: [book-notes, quiz, system-design]
---

# Chapter 8 quiz

Multiple choice, no answers here — see [[Chapter 8 - Quiz - Answers]].

## Medium

1. What two properties must the URL shortener's hash function satisfy, per the book?
   - A. It must be reversible and encrypted
   - B. Each longURL maps to one hashValue, and each hashValue maps back to its longURL
   - C. It must run in constant time regardless of input length
   - D. It must produce a 128-bit output

2. Why is a 7-character hash value chosen, per the book's own math?
   - A. 7 is the shortest length users can memorize
   - B. 62^7 comfortably exceeds the 10-year, 365-billion-URL volume estimate
   - C. Most URLs are naturally 7 characters shorter than their original
   - D. Database column limits require exactly 7 characters

3. What does a 301 redirect cause the browser to do that a 302 does not?
   - A. Cache the redirect, so future visits skip the shortening service
   - B. Encrypt the request
   - C. Always re-fetch the long URL from the shortening service
   - D. Block the redirect until the user confirms

4. Where does the book ultimately store the `<shortURL, longURL>` mapping for the real design, not the naive starting point?
   - A. Only in an in-memory hash table
   - B. A relational database table with id, shortURL, longURL columns
   - C. Directly inside the load balancer
   - D. In the client's browser cache only

5. What is the core advantage of base62 conversion over hash-plus-collision-resolution, per the book?
   - A. It produces a fixed-length output regardless of ID size
   - B. It requires no unique ID generator
   - C. Collisions become impossible by construction, since IDs are already unique
   - D. It works without a database at all

## Hard

6. A system uses 301 redirects everywhere for cost reasons. What capability does it lose as a direct result?
   - A. The ability to serve international users
   - B. Accurate click-by-click analytics, since most repeat visits skip the shortening service
   - C. The ability to shorten URLs longer than 100 bytes
   - D. Database replication

7. Why does the book recommend a Bloom filter specifically for the hash-plus-collision-resolution strategy?
   - A. To encrypt the shortURL before storage
   - B. To speed up checking whether a candidate shortURL already exists, before hitting the database
   - C. To generate the hash value itself
   - D. To replace the need for a cache entirely

8. In the book's own worked example, longURL `https://en.wikipedia.org/wiki/Systems_design` produces ID `2009215674938`, which encodes to `zn9edcu`. What would happen if that same longURL were submitted again later?
   - A. A brand-new ID and shortURL would be generated
   - B. The existing shortURL (zn9edcu) would be looked up and returned, with no new row written
   - C. The system would return an error
   - D. The longURL would be rejected as a duplicate with no response

9. Why does the book explicitly reuse Chapter 7's unique ID generator rather than designing a new one for this chapter?
   - A. Chapter 7's generator already solves global uniqueness in a distributed environment without added coordination
   - B. Chapter 7's generator is required by law for URL shorteners
   - C. It is the only ID generator capable of producing 7-character strings
   - D. The book forgot to design a new one

10. What happens to the hash-plus-collision-resolution strategy's short URL length as more URLs are added, compared to base62 conversion's?
    - A. Both grow without bound
    - B. Hash-plus-collision-resolution stays a fixed length; base62's length can grow as the underlying ID grows
    - C. Base62 stays fixed length; hash-plus-collision-resolution grows
    - D. Neither has any relationship to ID or hash size

## Very Hard

11. A team wants to switch from base62 conversion to the hash-plus-collision-resolution strategy without changing anything else about the system. What property of the system's error handling and retry logic must now be added that base62 conversion never needed?
    - A. A rate limiter
    - B. A loop that detects a shortURL collision and retries with a modified input until no collision is found
    - C. A CDN for static assets
    - D. A load balancer

12. The book's capacity estimate assumes a 10:1 read-to-write ratio. If this ratio were instead 1000:1 (far more reads than writes), which design decision in this chapter becomes comparatively more important than the book's own emphasis suggests?
    - A. The choice between hash-plus-collision-resolution and base62 conversion
    - B. The caching layer in front of the database on the read path
    - C. The exact character alphabet used for hashValue
    - D. The number of columns in the database table

13. Suppose a malicious actor permutes a sequentially-assigned ID through a reversible cipher before base62-encoding it, specifically to prevent enumeration. Why does this not reintroduce the collision risk that hash-plus-collision-resolution has?
    - A. Because the permutation is one-to-one (invertible), so distinct inputs still always produce distinct outputs
    - B. Because permutation functions never produce the same output twice by luck alone
    - C. Because the permutation is applied before the ID generator runs
    - D. It does reintroduce collision risk, at the same rate as hashing

14. The book defers database replication and sharding to "techniques covered earlier in the book" rather than re-explaining them. Which single sharding key choice would best preserve the chapter's existing read-path design (cache, then database) without forcing most redirect lookups to query multiple shards?
    - A. Sharding by the longURL
    - B. Sharding by the shortURL (or its hash)
    - C. Sharding by the row's creation timestamp
    - D. Sharding by server rack location

15. If the unique ID generator (Chapter 7) ever produced a duplicate ID due to a bug, what would be the first observable failure in this chapter's specific design, given that this design performs no collision check at the point of use?
    - A. The system would silently overwrite or conflict on the existing shortURL's row, since nothing here re-validates uniqueness before writing
    - B. The cache would immediately detect and reject the duplicate
    - C. The load balancer would refuse the request
    - D. Nothing would go wrong, since base62 conversion prevents all duplicate IDs by design
