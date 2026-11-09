def word_frequencies(text: str) -> dict[str, int]:
    """Count lowercase words after removing punctuation."""
    frequencies = {}

    for word in text.lower().split():
        word = word.strip(".,!?;:،؛؟")
        if word:
            frequencies[word] = frequencies.get(word, 0) + 1

    return frequencies


def top_words(freq: dict[str, int], n: int) -> list[tuple[str, int]]:
    """Return the top n words by frequency, then alphabetically."""
    return sorted(
        freq.items(),
        key=lambda kv: (-kv[1], kv[0])
    )[:max(0, n)]


def unique_words(text: str) -> set[str]:
    """Return all unique lowercase words."""
    return set(word_frequencies(text))


def common_words(text_a: str, text_b: str) -> set[str]:
    """Return words that appear in both texts."""
    words_a = unique_words(text_a)
    words_b = unique_words(text_b)

    return words_a & words_b


def group_by_length(text: str) -> dict[int, list[str]]:
    """Group unique words by length and sort each group."""
    groups = {}

    for word in unique_words(text):
        length = len(word)
        groups.setdefault(length, []).append(word)

    for words in groups.values():
        words.sort()

    return dict(sorted(groups.items()))


def first_repeated_word(text: str) -> str | None:
    """Return the first word that appears for the second time.

    Time complexity: O(n)
    """
    seen = set()

    for word in text.lower().split():
        word = word.strip(".,!?;:،؛؟")

        if not word:
            continue

        if word in seen:
            return word

        seen.add(word)

    return None