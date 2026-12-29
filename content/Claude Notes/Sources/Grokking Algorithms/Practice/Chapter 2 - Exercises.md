---
title: "Chapter 2 - Exercises"
tags: [book-notes, algorithms, practice]
---

# Chapter 2 — Exercises

Applied practice questions for [[Chapter 2 - Selection Sort]]. No answers here — see [[Chapter 2 - Exercises - Answers]].

1. You're building a personal-finance app. Every day you write down everything you spent money on (lots of inserts), and once a month you review and sum up your expenses (a few reads). Should you use an array or a linked list, and why?

2. You're building a restaurant order queue: servers add orders to the back of the queue, and the chef takes the first order off the front and cooks it. Would you implement this with an array or a linked list? (Hint: think about which end(s) of the structure each operation touches.)

3. Facebook needs to search a list of usernames at login time using binary search, which requires random access to the middle of the remaining list on every step. Knowing this, should the username list be implemented as an array or a linked list? Justify your answer using what you know about each structure's O(1)-access guarantees.

4. Suppose you used an array to store Facebook's usernames (per question 3) so binary search stays fast. New users sign up constantly. What specifically goes wrong — and how expensive is it — every time a new user is added, if the list must stay sorted for binary search to keep working?

5. Facebook actually uses neither a pure array nor a pure linked list — consider a hybrid: an array of 26 slots (one per starting letter), each slot pointing to a linked list of all usernames starting with that letter. Compare this hybrid to a pure array and a pure linked list for (a) searching and (b) inserting. You don't need Big O — just say faster or slower than each, and why.

6. Trace `selection_sort([9, 4, 7, 1])` by hand: for each pass, write out the current state of the remaining (unsorted) list, which element `find_smallest` picks, and the growing sorted output list.

7. A colleague claims: "Selection sort and insertion sort are both O(n²), so they'll always take about the same time on the same input." Is this claim accurate? What property of selection sort (from the chapter) and insertion sort (research this one) would you point to in your answer?

8. The chapter shows selection sort's cost as "O(n) work, done n times." Using that same style of reasoning, explain in plain English why reading a linked list's *last* element is O(n) rather than O(1), even though the list itself isn't being modified.
