from patterns import (
    is_anagram,
    remove_duplicates_sorted,
    longest_unique_substring,
)


# is_anagram tests

def test_is_anagram():
    assert is_anagram("listen", "silent") is True


def test_is_anagram_case_insensitive():
    assert is_anagram("Hello", "hello") is True


def test_is_anagram_ignores_spaces():
    assert is_anagram("dormitory", "dirty room") is True


def test_is_anagram_different_lengths():
    assert is_anagram("cat", "cats") is False


def test_is_anagram_different_characters():
    assert is_anagram("apple", "apply") is False


def test_is_anagram_empty_strings():
    assert is_anagram("", "") is True


# remove_duplicates_sorted tests

def test_remove_duplicates_sorted():
    assert remove_duplicates_sorted(
        [1, 1, 2, 2, 3, 4, 4]
    ) == [1, 2, 3, 4]


def test_remove_duplicates_empty_list():
    assert remove_duplicates_sorted([]) == []


def test_remove_duplicates_single_element():
    assert remove_duplicates_sorted([5]) == [5]


def test_remove_duplicates_all_same():
    assert remove_duplicates_sorted([3, 3, 3, 3]) == [3]


def test_remove_duplicates_no_duplicates():
    assert remove_duplicates_sorted([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_remove_duplicates_negative_numbers():
    assert remove_duplicates_sorted(
        [-3, -3, -1, 0, 0, 2]
    ) == [-3, -1, 0, 2]


# longest_unique_substring tests

def test_longest_unique_substring():
    assert longest_unique_substring("abcabcbb") == 3


def test_longest_unique_substring_empty():
    assert longest_unique_substring("") == 0


def test_longest_unique_substring_all_same():
    assert longest_unique_substring("aaaa") == 1


def test_longest_unique_substring_all_unique():
    assert longest_unique_substring("abcdef") == 6


def test_longest_unique_substring_repeated_pattern():
    assert longest_unique_substring("pwwkew") == 3


def test_longest_unique_substring_last_character_repeat():
    assert longest_unique_substring("abca") == 3