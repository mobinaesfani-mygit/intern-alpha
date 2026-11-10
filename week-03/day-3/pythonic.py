def evens_squared(nums):
    result = []
    for i in range(len(nums)):
        if nums[i] % 2 == 0:
            result.append(nums[i] ** 2)
    return result


def index_of_long_words(words, min_len):
    result = []
    for i in range(len(words)):
        if len(words[i]) >= min_len:
            result.append(i)
    return result


def pair_up(keys, values):
    result = {}
    for i in range(len(keys)):
        result[keys[i]] = values[i]
    return result


def has_negative(nums):
    for n in nums:
        if n < 0:
            return True
    return False


def longest_word(words):
    best = ""
    for w in words:
        if len(w) > len(best):
            best = w
    return best


def char_positions(text):
    positions = {}
    for i in range(len(text)):
        ch = text[i]
        if ch not in positions:
            positions[ch] = []
        positions[ch].append(i)
    return positions