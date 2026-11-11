# Linear Search

def linear_search(items: list, target) -> int:
    """
    Return the index of the first occurrence of target,
    or -1 if not found.
    Time: O(n)
    Space: O(1)
    """
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1


# Binary Search

def binary_search_first(items: list, target) -> int:
    """
    Return the index of the FIRST occurrence of target
    in a sorted list, or -1 if not found.

    Time: O(log n)
    Space: O(1)
    """
    lo = 0
    hi = len(items) - 1
    result = -1

    while lo <= hi:
        mid = (lo + hi) // 2

        if items[mid] == target:
            result = mid
            hi = mid - 1

        elif items[mid] < target:
            lo = mid + 1

        else:
            hi = mid - 1

    return result


def binary_search(items: list, target) -> int:
    """
    Return the index of the first occurrence of target.
    Time: O(log n)
    Space: O(1)
    """
    return binary_search_first(items, target)


# Bubble Sort

def bubble_sort(items: list) -> list:
    """
    Return a new sorted list using bubble sort.

    Best: O(n)
    Worst: O(n^2)
    Space: O(n) for the copied list.
    Stable: Yes.
    """
    a = items[:]
    n = len(a)

    for end in range(n - 1, 0, -1):
        swapped = False

        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True

        if not swapped:
            break

    return a


# Selection Sort

def selection_sort(items: list) -> list:
    """
    Return a new sorted list using selection sort.

    Best: O(n^2)
    Worst: O(n^2)
    Space: O(n) for the copied list.
    Stable: No.
    """
    a = items[:]
    n = len(a)

    for start in range(n - 1):
        smallest = start

        for i in range(start + 1, n):
            if a[i] < a[smallest]:
                smallest = i

        a[start], a[smallest] = a[smallest], a[start]

    return a


# Insertion Sort

def insertion_sort(items: list) -> list:
    """
    Return a new sorted list using insertion sort.

    Best: O(n)
    Worst: O(n^2)
    Space: O(n) for the copied list.
    Stable: Yes.
    """
    a = items[:]

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


# Merge

def merge(left: list, right: list) -> list:
    """
    Merge two sorted lists into a new sorted list.

    Time: O(n + m)
    Space: O(n + m)
    Stable: Yes.
    """
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Merge Sort

def merge_sort(items: list) -> list:
    """
    Return a new sorted list using merge sort.

    Best: O(n log n)
    Worst: O(n log n)
    Space: O(n) auxiliary space.
    Stable: Yes.
    """
    if len(items) <= 1:
        return items[:]

    mid = len(items) // 2

    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])

    return merge(left, right)