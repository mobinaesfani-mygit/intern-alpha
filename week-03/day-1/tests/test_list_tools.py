import pytest

from list_tools import (find_max, second_largest, reverse_copy,remove_all, chunk, rotate)


# find_max

def test_find_max():
    assert find_max([3, 8, 2, 10, 5]) == 10


def test_find_max_negative():
    assert find_max([-5, -2, -9]) == -2


def test_find_max_empty():
    assert find_max([]) is None


# second_largest

def test_second_largest():
    assert second_largest([5, 8, 3, 10, 7]) == 8


def test_second_largest_duplicates():
    assert second_largest([5, 5, 3]) == 3


def test_second_largest_empty():
    assert second_largest([]) is None


def test_second_largest_one_distinct_value():
    assert second_largest([4, 4, 4]) is None


# reverse_copy

def test_reverse_copy():
    assert reverse_copy([1, 2, 3]) == [3, 2, 1]


def test_reverse_copy_empty():
    assert reverse_copy([]) == []


def test_reverse_copy_original_unchanged():
    items = [1, 2, 3]

    result = reverse_copy(items)

    assert items == [1, 2, 3]
    assert result == [3, 2, 1]
    assert result is not items


# remove_all

def test_remove_all():
    assert remove_all([1, 2, 3, 2, 4], 2) == [1, 3, 4]


def test_remove_all_not_found():
    assert remove_all([1, 2, 3], 5) == [1, 2, 3]


def test_remove_all_original_unchanged():
    items = [1, 2, 2, 3]

    result = remove_all(items, 2)

    assert items == [1, 2, 2, 3]
    assert result == [1, 3]
    assert result is not items


# chunk

def test_chunk():
    assert chunk([1, 2, 3, 4, 5], 2) == [
        [1, 2],
        [3, 4],
        [5]
    ]


def test_chunk_empty():
    assert chunk([], 2) == []


def test_chunk_invalid_size():
    with pytest.raises(ValueError):
        chunk([1, 2, 3], 0)


# rotate

def test_rotate():
    assert rotate([1, 2, 3, 4, 5], 2) == [4, 5, 1, 2, 3]


def test_rotate_negative():
    assert rotate([1, 2, 3, 4, 5], -2) == [3, 4, 5, 1, 2]


def test_rotate_large_k():
    assert rotate([1, 2, 3], 5) == [2, 3, 1]


def test_rotate_original_unchanged():
    items = [1, 2, 3, 4]

    result = rotate(items, 2)

    assert items == [1, 2, 3, 4]
    assert result == [3, 4, 1, 2]
    assert result is not items


def test_rotate_empty():
    assert rotate([], 2) == []