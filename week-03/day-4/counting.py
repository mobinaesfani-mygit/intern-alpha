def counting_sort(scores: list[int]) -> list[int]:
    """
    Return a sorted copy of scores using Counting Sort.

    Valid scores are integers from 0 to 100.

    Time: O(n + k), where k is the range size (101).
    Space: O(n + k).
    """
    counts = [0] * 101

    for score in scores:
        if not isinstance(score, int) or isinstance(score, bool):
            raise ValueError("score must be an integer")

        if score < 0 or score > 100:
            raise ValueError("score out of range")

        counts[score] += 1

    result = []

    for score, frequency in enumerate(counts):
        result.extend([score] * frequency)

    return result