import pytest

from counting import counting_sort


# 1. Normal test cases

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([], []),
        ([50], [50]),
        ([1, 2, 3, 4], [1, 2, 3, 4]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([5, 2, 5, 1, 2], [1, 2, 2, 5, 5]),
        ([0, 100, 50], [0, 50, 100]),
        ([7, 7, 7, 7], [7, 7, 7, 7]),
    ],
)
def test_counting_sort(scores, expected):
    assert counting_sort(scores) == expected


# 2. Invalid values

@pytest.mark.parametrize("score", [-1, 101])
def test_counting_sort_invalid_values(score):
    with pytest.raises(ValueError):
        counting_sort([10, score, 20])


# 3. Input immutability

def test_counting_sort_does_not_modify_input():
    scores = [50, 20, 80, 10]
    original = scores.copy()

    counting_sort(scores)

    assert scores == original