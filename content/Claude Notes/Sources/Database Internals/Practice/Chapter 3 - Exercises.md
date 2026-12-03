---
title: "Chapter 3 - Exercises"
tags: [book-notes, practice, exercises]
---

# Chapter 3 — Exercises

No answers here — see [[Chapter 3 - Exercises - Answers]].

1. Encode the 32-bit integer 0x01020304 in both big-endian and little-endian byte order, writing out each as a sequence of 4 bytes.

2. Design a Pascal-string-style cell layout for a key-value pair where the key is a variable-length string and the value is a fixed-size 8-byte long. Specify the byte layout field by field.

3. A slotted page has cells for "Zoe," "Amy," and "Mia" inserted in that order. Walk through what the pointer array looks like after all three inserts, and what it looks like after "Amy" is deleted (pointer removed, not defragmented yet).

4. Explain why a database that stores a raw file offset (instead of a page ID resolved via a lookup table) as a cross-page pointer would have trouble supporting page defragmentation or relocation.

5. A page format uses first-fit for reclaiming freed space. Describe a sequence of inserts and deletes that would leave the page fragmented in a way that wastes significant space, even though the total free bytes would be enough for a new record.

6. Explain the practical difference between a CRC failure and a cryptographic hash mismatch in terms of what each one tells you about the cause of the discrepancy.
