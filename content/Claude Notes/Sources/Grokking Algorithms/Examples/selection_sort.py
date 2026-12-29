# Examples/selection_sort.py
# Reproduces Grokking Algorithms, 2nd Ed., Chapter 2's findSmallest()/selectionSort()
# (renamed to snake_case; logic identical), plus boundary-case checks.
# shortcut: O(n^2), not production-hardened (no type validation on arr).
# upgrade: for real code, use Python's built-in sorted()/list.sort() (Timsort, O(n log n)).

def find_smallest(arr):
    smallest = arr[0]
    smallest_index = 0
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index


def selection_sort(arr):
    new_arr = []
    copied_arr = list(arr)  # copy array before mutating
    for i in range(len(copied_arr)):
        smallest = find_smallest(copied_arr)
        new_arr.append(copied_arr.pop(smallest))
    return new_arr


if __name__ == "__main__":
    # The book's own worked trace
    assert selection_sort([5, 3, 6, 2, 10]) == [2, 3, 5, 6, 10]

    # Boundary cases the book's own listing doesn't test
    assert selection_sort([]) == []                      # empty list
    assert selection_sort([42]) == [42]                   # single element
    assert selection_sort([1, 2, 3, 4]) == [1, 2, 3, 4]   # already sorted
    assert selection_sort([5, 5, 1, 5]) == [1, 5, 5, 5]   # duplicate values
    assert selection_sort([3, 2, 1]) == [1, 2, 3]         # reverse sorted

    print("All selection_sort / find_smallest checks passed.")
