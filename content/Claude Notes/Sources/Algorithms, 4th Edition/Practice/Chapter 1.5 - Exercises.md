---
tags: ["algorithms", "practice", "exercises"]
---

# Chapter 1.5 — Exercises

1. **Quick-find trace.** Show the contents of the `id[]` array (10 sites, 0–9) and count the total array accesses when processing this sequence with quick-find: `9-0 3-4 5-8 7-2 2-1 5-7 0-3 4-2`.

2. **Quick-union trace.** Redo Exercise 1 using quick-union instead, and draw the forest of trees represented by `id[]` after each pair is processed.

3. **Weighted quick-union trace.** Redo Exercise 1 using weighted quick-union, tracking both `id[]` and `sz[]`.

4. **Counterexample.** This "intuitive" quick-find `union()` is incorrect:
   ```java
   public void union(int p, int q)
   {
       if (connected(p, q)) return;
       for (int i = 0; i < id.length; i++)
           if (id[i] == id[p]) id[i] = id[q];
       count--;
   }
   ```
   What's wrong? (Hint: think about what the line computing `id[q]` could evaluate to partway through the loop, versus what `id[p]` means at the start of the loop.)

5. **Infeasibility estimate.** Quick-find processes a dynamic connectivity problem with 10⁹ sites and 10⁶ input pairs on a computer executing 10⁹ instructions/second, where each inner-loop iteration takes 10 instructions. Roughly how many days would this take, assuming most of the 10⁶ pairs trigger a full union() scan of the whole array?

6. **Tree validity.** Given `id[] = [1, 1, 3, 1, 5, 6, 1, 3, 4, 5]` for sites 0–9, draw the tree(s) this represents. Could this array have resulted from running weighted quick-union from the start? Why or why not.

7. **Height bound check.** For N = 16 sites, what is the maximum possible tree height guaranteed by Proposition H for weighted quick-union? Give a sequence of unions that actually achieves (or comes close to) that bound.

8. **Reversed weighted union.** In weighted quick-union, suppose you set `id[find(p)] = q` instead of correctly checking sizes and linking the smaller root under the larger. Is the resulting algorithm still *correct* (i.e., does it still answer `connected()` queries accurately)? Does it preserve the O(log N) performance guarantee?
