def evens_squared(nums: list[int]) -> list[int]:
    """Return the squares of all even numbers."""
    return [num ** 2 for num in nums if num % 2 == 0]


def index_of_long_words(words: list[str], min_len: int) -> list[int]:
    """Return indexes of words with length at least min_len."""
    return [
        index
        for index, word in enumerate(words)
        if len(word) >= min_len
    ]


def pair_up(keys: list, values: list) -> dict:
    """Create a dictionary by pairing keys and values."""
    return dict(zip(keys, values))


def has_negative(nums: list[int]) -> bool:
    """Return True if at least one number is negative."""
    return any(num < 0 for num in nums)


def longest_word(words: list[str]) -> str:
    """Return the longest word, or an empty string if the list is empty."""
    return max(words, key=len, default="")


def char_positions(text: str) -> dict[str, list[int]]:
    """Return the positions of each character in the text."""
    positions = {}

    for index, char in enumerate(text):
        positions.setdefault(char, []).append(index)

    return positions