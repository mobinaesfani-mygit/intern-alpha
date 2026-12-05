import csv
from collections import Counter


class InvalidScoreRowError(ValueError):
    def __init__(self, line_number):
        self.line_number = line_number
        super().__init__(f"Invalid score at line {line_number}")


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def gcd(a, b):
    while b:
        a, b = b, a % b

    return abs(a)


def binary_search(items, target):
    left, right = 0, len(items) - 1

    while left <= right:
        mid = (left + right) // 2

        if items[mid] == target:
            return mid
        elif items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def insertion_sort(items):
    result = items.copy()

    for i in range(1, len(result)):
        key = result[i]
        j = i - 1

        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = key

    return result


def word_frequencies(text):
    return Counter(text.lower().split())


def top_k(freq, k):
    return sorted(freq.items(),key=lambda item: (-item[1], item[0]))[:k]


def read_scores_csv(path):
    results = []

    with open(path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["score"] = int(row["score"])
            except (ValueError, TypeError, KeyError):
                raise InvalidScoreRowError(reader.line_num)

            results.append(row)

    return results