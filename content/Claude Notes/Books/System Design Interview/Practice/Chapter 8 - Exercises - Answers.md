---
title: "Chapter 8 Exercises — Answers"
tags: [book-notes, exercises, answers, system-design]
---

# Chapter 8 exercises — answers

Questions: [[Chapter 8 - Exercises]].

## 1. Truncated MD5 collisions

MD5 produces a 128-bit (32 hex character) output, far longer than the 7 characters the book's capacity math requires. Truncating to the first 7 characters throws away most of that output's uniqueness, so two different long URLs can easily produce the same 7-character prefix even though their full MD5 hashes differ completely. When this happens, the book's own fix runs: the system detects the shortURL already exists in the database (mapped to a different longURL), appends a predefined string to the original long URL, rehashes the combined string, and checks again, repeating until a 7-character prefix with no existing collision is found. Each attempt costs a database lookup, which is exactly why the book recommends a Bloom filter in front of this check.

## 2. 301 redirects breaking analytics

Once a user's browser receives a 301 for a given short URL, the browser caches that redirect locally and, per the chapter's own description, every subsequent visit to that same short URL skips the shortening service entirely, going straight to the long URL's server. This means the shortening service's own servers never see most of the clicks after the first one, so any click-count or click-timestamp analytics built on server-side logging massively undercounts real usage. The fix is switching that link's redirect type to 302, so every click still passes through the shortening service first; the cost is giving up the server-load reduction 301 provided, since now every click, not just the first, hits the shortening servers.

## 3. Sharding the mapping table

A natural sharding key is the `shortURL` itself (or a hash of it), since every read and write in this system's hot path is keyed by `shortURL` (the redirect lookup) or by generating one (the write path); sharding by `shortURL` means both the common read and the common write land on a single shard without needing to consult multiple shards. This reuses Chapter 5's consistent hashing: hashing `shortURL` onto a ring, with virtual nodes to keep load even. Sharding by `longURL` instead would be a worse choice, since the service's actual hot-path lookups are by shortURL, not longURL, so that choice would force most real queries to search across every shard.

## 4. Predictable IDs from a global counter

Because base62 conversion operates on a strictly incrementing number, consecutive URLs get consecutive, predictable encoded values; anyone can walk through every short URL ever created just by incrementing the decoded ID and re-encoding it, exposing potentially private or unlisted links. The fix, reported in community practice, passes the counter's raw value through a reversible, collision-free permutation (for example a Feistel cipher, or a library like Hashids or Sqids) before base62-encoding the result. Because the permutation is a one-to-one, invertible mapping, uniqueness is fully preserved (two different counter values still always produce two different permuted values, so collisions stay structurally impossible), while the output no longer reveals the original counter's sequential order to an outside observer.

## 5. Tracing a new long URL end to end

1. The client sends the long URL to the API server via `POST api/v1/data/shorten`.
2. The API server checks the database for that longURL; assume it is genuinely new, so this is a miss.
3. The unique ID generator (Chapter 7's design) returns a new globally unique ID.
4. The API server base62-encodes that ID into a shortURL.
5. A new row (id, shortURL, longURL) is written to the database.
6. The shortURL is returned to the client.
7. Later, the user (or anyone) visits the shortURL. The request hits the load balancer, which forwards it to a web server.
8. The web server checks the cache for that shortURL; since it was never cached before, this is a miss.
9. The web server queries the database, finds the longURL, and (per the design) stores it in the cache for next time.
10. The server issues an HTTP redirect (301 or 302, per the chosen policy) to the longURL, and the user's browser navigates there.

## 6. What deletion would change

Allowing deletion breaks the "every hash value maps back to its original long URL" assumption silently baked into the redirect flow's error handling: currently, a shortURL missing from the database is treated as "likely invalid or mistyped" (a user error). Once deletion is a real feature, a missing shortURL could equally mean "this link existed and was deliberately deleted," which is a materially different situation a user-facing error message should probably distinguish (a clearer "this link has been removed" versus a generic "invalid link"). This would require either a soft-delete flag kept in the row (rather than physically removing it) or a separate record of deleted IDs, neither of which the chapter's current three-column schema (`id`, `shortURL`, `longURL`) accounts for.
