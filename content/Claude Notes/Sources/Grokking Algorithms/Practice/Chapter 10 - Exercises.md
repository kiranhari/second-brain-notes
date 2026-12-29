---
title: "Chapter 10 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 10 — Exercises

Applied practice questions for [[Chapter 10 - Greedy Algorithms]]. No answers here — see [[Chapter 10 - Exercises - Answers]].

1. Define, in your own words, what a greedy algorithm is, using the chapter's own "locally optimal" / "globally optimal" vocabulary. Then name the one thing a greedy algorithm never does once it's made a choice.

2. Trace the classroom-scheduling greedy algorithm (pick the class ending soonest, repeat) over this new list of classes, and state the exact final schedule:
   ```
   Biology:  9:00 - 10:30
   Chemistry: 9:30 - 11:00
   Physics:  10:00 - 11:15
   Art:      11:00 - 12:00
   Gym:      11:30 - 12:30
   ```

3. The chapter's own knapsack counter-example shows the "pick the most expensive item first" rule failing on a stereo/laptop/guitar example. Using these numbers — Item A: 20 lbs, $2,000; Item B: 15 lbs, $1,800; Item C: 15 lbs, $1,700; knapsack capacity 30 lbs — show what the greedy "most expensive first" rule picks, what it's worth, and whether a different combination would have been worth more.

4. Using the chapter's own exact algorithm (pick the station covering the most not-yet-covered states, repeat), hand-trace `greedy_set_cover` over this smaller instance and state the final chosen station set:
   ```
   states_needed = {"ca", "nv", "or", "wa"}
   stations = {
       "s1": {"ca", "nv"},
       "s2": {"or", "wa"},
       "s3": {"nv", "or"},
   }
   ```

5. Explain, in your own words, why the set-covering problem's brute-force approach (checking the entire power set) costs O(2ⁿ), and compute roughly how many subsets would need to be checked for n = 15 stations.

6. The chapter names the set-covering problem as NP-hard and explicitly defers full explanation to Appendix B. Using only what this chapter itself tells you (not Appendix B), explain what "approximation algorithm" means and the two criteria the book says approximation algorithms are judged by.

7. Exercise 10.1 from the book (shipping boxes to maximize truck space) and exercise 10.2 (sightseeing in Europe to maximize points within 7 days) both ask you to propose a greedy strategy and judge whether it's optimal. Pick one of the two and write out a specific greedy rule, then argue (using the knapsack-vs-scheduling distinction from this chapter) whether your rule is likely to be exact or merely approximate.

8. A colleague claims "greedy algorithms are always a weaker, worse version of the 'correct' solution; you should never actually use one in production unless you're forced to." Using the chapter's own framing (particularly its closing recap), explain where this claim is right and where it's wrong.
