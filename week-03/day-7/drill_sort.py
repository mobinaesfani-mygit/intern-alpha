# big O(n)
def linear_search(items, target):
    """Index of the first item equal to target, or -1."""
    for i, item in enumerate(items):
        if item == target:
            return i
    return -1

assert linear_search([10, 20, 30, 40], 30) == 2
assert linear_search([10, 20, 30, 40], 50) == -1

  

# big O(log n)
def binary_search(items, target):
    """items is sorted. Index of target, or -1 """
    lo, hi = 0, len(items) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if items[mid] == target:
            return mid
        elif items[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

assert binary_search([10, 20, 30, 40, 50], 30) == 2
assert binary_search([10, 20, 30, 40, 50], 15) == -1



# big O(n^2)
def insertion_sort(items):
    """Return a NEW sorted list."""
    hand = []
    for card in items:
        i = 0
        while i < len(hand) and hand[i] <= card:
            i += 1
        hand.insert(i, card)
    return hand

assert insertion_sort([5, 2, 4, 1, 3]) == [1, 2, 3, 4, 5]
assert insertion_sort([]) == []    
