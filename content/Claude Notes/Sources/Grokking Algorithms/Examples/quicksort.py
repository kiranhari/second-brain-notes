# Examples/quicksort.py
# Reproduces the book's quicksort (Lomuto-style, pivot = first element) plus a
# self-check covering the boundary cases the book's own snippet doesn't test.
# shortcut: pivot is always array[0] (as in the book) -> O(n^2) worst case on
# sorted/reverse-sorted input; see Chapter 4 note for randomized-pivot fix.


def quicksort(array):
    if len(array) < 2:
        return array  # base case: 0 or 1 element is already sorted
    else:
        pivot = array[0]
        less = [i for i in array[1:] if i <= pivot]
        greater = [i for i in array[1:] if i > pivot]
        return quicksort(less) + [pivot] + quicksort(greater)


if __name__ == "__main__":
    # The book's own worked trace
    assert quicksort([10, 5, 2, 3]) == [2, 3, 5, 10]

    # Boundary cases
    assert quicksort([]) == []                       # empty list
    assert quicksort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]   # already sorted
    assert quicksort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]   # reverse sorted
    assert quicksort([7, 7, 7, 7]) == [7, 7, 7, 7]         # all duplicates
    assert quicksort([1]) == [1]                      # single element
    assert quicksort([2, 1]) == [1, 2]                # two elements

    # Larger random-ish check against Python's built-in sort
    sample = [9, 1, 8, 2, 7, 3, 6, 4, 5, 0, -3, 15]
    assert quicksort(sample) == sorted(sample)

    print("All quicksort checks passed.")
