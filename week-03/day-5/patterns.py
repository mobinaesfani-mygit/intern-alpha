from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    """
    Check whether two strings are anagrams.
    Ignore spaces and letter case.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    a = a.replace(" ", "").lower()
    b = b.replace(" ", "").lower()

    return Counter(a) == Counter(b)


def remove_duplicates_sorted(nums: list[int]) -> list[int]:
    """
    Remove duplicates from a sorted list using Two Pointers.
    Does not use a set.

    Time Complexity: O(n)
    Space Complexity: O(n) for the returned list.
    """
    if not nums:
        return []

    result = [nums[0]]
    write = 0

    for read in range(1, len(nums)):
        if nums[read] != result[write]:
            result.append(nums[read])
            write += 1

    return result


def longest_unique_substring(text: str) -> int:
    """
    Return the length of the longest substring
    without repeating characters.

    Uses Sliding Window and a dictionary
    to store the last index of each character.

    Time Complexity: O(n)
    Space Complexity: O(min(n, k))

    n: length of the input string
    k: size of the character set
    """
    last_seen = {}
    left = 0
    max_length = 0

    for right, char in enumerate(text):

        if char in last_seen and last_seen[char] >= left:
            left = last_seen[char] + 1

        last_seen[char] = right

        current_length = right - left + 1

        max_length = max(max_length, current_length)

    return max_length