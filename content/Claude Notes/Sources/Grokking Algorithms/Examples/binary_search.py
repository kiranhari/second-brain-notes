# Examples/binary_search.py
# Reproduces Grokking Algorithms, 2nd Ed., Chapter 1's binary_search() verbatim,
# plus a simple_search() for direct comparison, with boundary-case checks.
# shortcut: demo only, not production-hardened (no type validation on arr/item).

def binary_search(arr, item):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]
        if guess == item:
            return mid
        elif guess > item:
            high = mid - 1
        else:
            low = mid + 1
    return None


def simple_search(arr, item):
    for i, guess in enumerate(arr):
        if guess == item:
            return i
    return None


if __name__ == "__main__":
    my_list = [1, 3, 5, 7, 9]
    assert binary_search(my_list, 3) == 1
    assert binary_search(my_list, -1) is None
    assert binary_search([], 5) is None          # boundary: empty list
    assert binary_search(my_list, 9) == 4        # boundary: last element
    assert simple_search(my_list, 3) == 1
    print("All binary_search / simple_search checks passed.")
