---
title: "Chapter 4 - Exercises - Answers"
tags: [book-notes, algorithms, practice]
---

# Chapter 4 — Exercises — Answers

Full worked answers for [[Chapter 4 - Exercises]].

### 1. Recursive `sum()` and a trace of `sum([2, 4, 6])`
```python
def sum(arr):
    if len(arr) == 0:
        return 0
    return arr[0] + sum(arr[1:])
```
Trace: `sum([2,4,6])` → `2 + sum([4,6])` → `2 + (4 + sum([6]))` → `2 + (4 + (6 + sum([])))` → `2 + (4 + (6 + 0))` → `2 + (4 + 6)` → `2 + 10` → `12`.

### 2. Recursive `count(list)`
```python
def count(list):
    if list == []:
        return 0
    return 1 + count(list[1:])
```
Base case: an empty list has 0 items. Recursive case: 1 (for the first element) plus the count of everything after it.

### 3. Recursive `max_num(list)` using D&C
```python
def max_num(list):
    if len(list) == 1:
        return list[0]
    sub_max = max_num(list[1:])
    return list[0] if list[0] > sub_max else sub_max
```
Base case: a single-element list's max is that element. Recursive case: compare the first element against the max of the rest, and keep whichever is bigger.

### 4. Binary search as D&C — base case and recursive case
**Base case**: the remaining search range is empty (`low > high`) → return `None`; or the middle element equals the target → return its index.
**Recursive case**: compute `mid`; if the target is less than `arr[mid]`, recurse on the left half (`low` to `mid - 1`); if greater, recurse on the right half (`mid + 1` to `high`). Each recursive call operates on a range half the size of the previous one, shrinking toward the base case exactly the way the chapter's farmland and `sum()` examples do.

### 5. Trace of `quicksort([5, 2, 9, 1, 7])`
- `quicksort([5, 2, 9, 1, 7])`: pivot = `5`. Remaining `[2, 9, 1, 7]` → `less = [2, 1]` (≤5), `greater = [9, 7]` (>5).
  - `quicksort([2, 1])`: pivot = `2`. Remaining `[1]` → `less = [1]`, `greater = []`.
    - `quicksort([1])` → base case → `[1]`
    - `quicksort([])` → base case → `[]`
    - Combine: `[1] + [2] + [] = [1, 2]`
  - `quicksort([9, 7])`: pivot = `9`. Remaining `[7]` → `less = [7]`, `greater = []`.
    - `quicksort([7])` → base case → `[7]`
    - `quicksort([])` → base case → `[]`
    - Combine: `[7] + [9] + [] = [7, 9]`
  - Combine: `[1, 2] + [5] + [7, 9] = [1, 2, 5, 7, 9]`

Final result: `[1, 2, 5, 7, 9]`.

### 6. Descending array, pivot = last element
This still hits the **worst case**. In a descending array, the last element is always the *smallest* remaining value at every level (by definition of descending order). Picking it as the pivot means every other remaining element is greater than it — so `less` is always empty and `greater` always contains everything else minus the pivot. Exactly like the book's own first-element-pivot-on-ascending-sorted-array worst case (just mirrored), this peels off exactly one element per recursive call, producing an O(n)-deep call stack and O(n²) total time. The specific *position* of the pivot (first vs. last) doesn't matter — what matters is whether the pivot is consistently the extreme (min or max) of whatever's left, which happens whenever the chosen position's value is guaranteed to be sorted-extreme by the input's own order.

### 7. Big O practice
a. **O(n)** — one print per element, loop once over the array.
b. **O(n)** — one multiply-and-store per element, loop once over the array.
c. **O(1)** — a fixed amount of work (updating one element) regardless of how large the array is.
d. **O(n²)** — for each of the n elements used as a multiplier, you loop over all n elements again to build that row of the table, giving n × n = n² total operations.

### 8. Why two O(n log n) algorithms can still run at meaningfully different real speeds
Big O notation deliberately discards the **constant factor** — the fixed per-operation cost hidden inside "O(n log n)" (the book writes this as `c * n log n` for some constant `c`). Two algorithms in the *same* Big O class can have different constants: quicksort's typical implementation does less overhead per comparison/swap than merge sort's typical implementation (which needs extra array allocation/copying for merging), so even though both are O(n log n), quicksort usually wins in practice. The chapter's own pair illustrating this is **quicksort vs. merge sort**.

### 9. All-identical-value array through the book's exact quicksort code
With `array = [4, 4, 4, 4, 4, 4]` and the book's partition rule (`less = [i for i in array[1:] if i <= pivot]`, `greater = [i for i in array[1:] if i > pivot]`): pivot = `4`, and **every** remaining element is `<= 4` (since they're all exactly `4`), so `less` always contains *all* the other elements and `greater` is always empty — at every single level, only one element (the pivot) is removed from the problem. This produces the same O(n)-deep call stack as the worst case, giving **O(n²)** total time. Randomizing the pivot does **not** fix this: no matter *which* of the identical elements you randomly pick as pivot, every other element is still `<= pivot` (they're all equal), so `less` still absorbs everything and `greater` is still empty regardless of which position was chosen — the degenerate partition is a property of the *values*, not of *which position* was picked. (The book flags this exact exception directly: "if all the elements in your array are the same, you will always hit the worst-case run time without some additional logic" — the standard fix, not covered in this chapter, is a 3-way/Dutch-national-flag partition that buckets "equal to pivot" separately.)
