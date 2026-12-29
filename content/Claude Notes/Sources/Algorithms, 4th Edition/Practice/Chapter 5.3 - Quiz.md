---
title: "Chapter 5.3 — Quiz"
tags: [book-notes, algorithms, quiz]
---

# Chapter 5.3 — Quiz
Unit note: [[Chapter 5.3 - Substring Search]] · Answers: [[Chapter 5.3 - Quiz - Answers]]

## Medium

**M1.** What is the worst-case running time of brute-force substring search for a pattern of length M in text of length N?
A. O(N)
B. O(M + N)
C. O(MN)
D. O(N log N)

**M2.** What does KMP's dfa[][] array fundamentally encode?
A. The alphabet size
B. For each pattern position and each possible next character, which pattern position to move to next
C. The hash value of the pattern
D. The positions where the pattern occurs in a fixed text

**M3.** In Boyer-Moore, what does the right[] array store?
A. The length of the pattern
B. For each possible character, the index of its rightmost occurrence in the pattern (or -1 if absent)
C. The number of times each character appears in the text
D. The hash value of each character

**M4.** What mathematical property makes Rabin-Karp's rolling hash update work in O(1) per position?
A. Modular arithmetic distributes over addition/subtraction/multiplication, so remainders can be maintained incrementally
B. All hash values are always zero
C. The pattern must be sorted first
D. Java's % operator is faster than other operators

## Hard

**H1.** Why does KMP never need to move the text pointer `i` backward, unlike brute force?
A. Because KMP only works on very short patterns
B. Because the dfa[][] table precomputes, purely from the pattern's own self-overlap structure, exactly which pattern position to resume at on any mismatch — making "backing up" unnecessary
C. Because KMP always finds a match on the first try
D. Because Java strings cannot be indexed backward

**H2.** Why is Boyer-Moore's mismatched-character heuristic typically sublinear (~N/M character compares) on natural-language text?
A. It uses a faster CPU instruction for string comparison
B. Most characters that appear in natural text don't appear in a short, specific search pattern, so most mismatches let the algorithm skip the entire pattern length at once
C. It pre-sorts the text before searching
D. It compresses the text before searching

**H3.** What is the practical significance of the distinction between Rabin-Karp's Monte Carlo and Las Vegas versions?
A. Monte Carlo is always faster and always correct; Las Vegas is slower and sometimes wrong
B. Monte Carlo guarantees linear time but has a tiny chance of an incorrect answer (hash collision treated as a match); Las Vegas guarantees correctness but has a tiny chance of degrading toward brute-force time
C. They are two names for the exact same algorithm
D. Monte Carlo only works on binary strings; Las Vegas works on any alphabet

**H4.** Why does the book say KMP is well-suited to streaming input (like standard input) while Boyer-Moore and brute-force (explicit-backup version) are not?
A. KMP uses less memory overall
B. KMP never needs to re-read text characters already consumed, while the others may need to move backward in the text, requiring buffering of arbitrary size for an unbounded stream
C. Boyer-Moore cannot handle text longer than a fixed size
D. Streaming input cannot contain the character used in KMP's algorithm

## Very Hard

**V1.** A text and pattern are both drawn from a binary alphabet (only '0' and '1'). Which algorithm's typical-case performance advantage is most eroded by this, and why?
A. KMP, because its DFA cannot be built for alphabets smaller than 4
B. Boyer-Moore, because its mismatched-character heuristic's biggest wins come from text characters that don't appear in the pattern at all — a case that becomes rare when the alphabet has only 2 possible characters
C. Rabin-Karp, because modular hashing requires at least 10 distinct characters
D. Brute force, because binary strings cannot be compared character by character

**V2.** Combining the book's Proposition N (KMP) and Property O (Boyer-Moore): for a pattern of length M=100 searched in text of length N=1,000,000 where nearly all characters in the pattern are distinct from the bulk of the text's alphabet, which algorithm is likely to examine fewer characters, and by roughly what factor?
A. KMP and Boyer-Moore examine exactly the same number of characters in all cases
B. Boyer-Moore, by roughly a factor of M (~N/M ≈ 10,000 character compares) compared to KMP's worst-case guarantee of ~M+N ≈ 1,000,100 — because Boyer-Moore's typical-case behavior is genuinely sublinear in N while KMP's is linear
C. KMP, because it has a smaller Big-O complexity class than Boyer-Moore
D. Neither — both are O(N log N) in this scenario
