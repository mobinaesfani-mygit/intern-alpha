import random
import pytest

from algos import (
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
    binary_search_first,
)


SORT_FUNCTIONS = [
    bubble_sort,
    selection_sort,
    insertion_sort,
    merge_sort,
]


# 1. Sort test cases (20 tests)

SORT_CASES = [
    ([], []),
    ([5], [5]),
    ([1, 2, 3, 4], [1, 2, 3, 4]),
    ([4, 3, 2, 1], [1, 2, 3, 4]),
    ([3, 2, 2, 1], [1, 2, 2, 3]),
]

@pytest.mark.parametrize("sort_func", SORT_FUNCTIONS)
@pytest.mark.parametrize("items, expected", SORT_CASES)
def test_sort_cases(sort_func, items, expected):
    assert sort_func(items) == expected


# 2. Input immutability (4 tests)

@pytest.mark.parametrize("sort_func", SORT_FUNCTIONS)
def test_sort_does_not_modify_input(sort_func):
    items = [5, 2, 8, 1, 3]
    original = items.copy()

    sort_func(items)

    assert items == original


# 3. Randomized tests (2 tests)

@pytest.mark.parametrize("sort_func", SORT_FUNCTIONS[:2])
def test_sort_random_lists(sort_func):
    rng = random.Random(42)

    for _ in range(20):
        items = [
            rng.randint(-100, 100)
            for _ in range(rng.randint(0, 30))
        ]

        original = items.copy()

        assert sort_func(items) == sorted(original)
        assert items == original


# 4. Binary Search (4 tests)

@pytest.mark.parametrize(
    "items, target, expected",
    [
        ([1, 2, 3, 4, 5], 1, 0),
        ([1, 2, 3, 4, 5], 5, 4),
        ([1, 2, 3, 4, 5], 8, -1),
        ([1, 2, 2, 2, 3], 2, 1),
    ],
)
def test_binary_search_first(items, target, expected):
    assert binary_search_first(items, target) == expected