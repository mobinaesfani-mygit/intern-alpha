import random
import time
from statistics import median

from counting import counting_sort
from algos import (
    bubble_sort,
    insertion_sort,
    merge_sort,
)


SEED = 42
SIZES = [500, 1000, 2000, 4000]
RUNS = 3

ALGORITHMS = [
    ("sorted()", sorted),
    ("counting_sort", counting_sort),
    ("merge_sort", merge_sort),
    ("insertion_sort", insertion_sort),
    ("bubble_sort", bubble_sort),
]


def benchmark_algorithm(func, data, expected):
    times = []

    for _ in range(RUNS):
        start = time.perf_counter()
        result = func(data)
        end = time.perf_counter()

        if result != expected:
            raise AssertionError(
                f"{func.__name__} returned an incorrect result"
            )

        elapsed = (end - start) * 1000
        times.append(elapsed)

    return median(times)


def run_benchmark():
    results = []

    for size in SIZES:
        rng = random.Random(SEED + size)

        data = [
            rng.randint(0, 100)
            for _ in range(size)
        ]

        expected = sorted(data)

        row = {"size": size}

        for name, func in ALGORITHMS:
            elapsed = benchmark_algorithm(
                func,
                data,
                expected
            )

            row[name] = elapsed

            print(
                f"n={size}, {name}: "
                f"{elapsed:.3f} ms"
            )

        results.append(row)

    return results


def save_markdown(results):
    headers = [
        "Input Size",
        "sorted()",
        "counting_sort",
        "merge_sort",
        "insertion_sort",
        "bubble_sort",
    ]

    lines = [
        "# Task 03.4.C — Benchmark Results",
        "",
        f"- Random Seed: {SEED}",
        f"- Number of Runs: {RUNS}",
        "- Measurement: Median",
        "- Time Unit: milliseconds",
        "",
        "| " + " | ".join(headers) + " |",
        "|" + "|".join(["---"] * len(headers)) + "|",
    ]

    for row in results:
        values = [
            str(row["size"]),
            f'{row["sorted()"]:.3f}',
            f'{row["counting_sort"]:.3f}',
            f'{row["merge_sort"]:.3f}',
            f'{row["insertion_sort"]:.3f}',
            f'{row["bubble_sort"]:.3f}',
        ]

        lines.append("| " + " | ".join(values) + " |")

    lines.extend([
        "",
        "All algorithms were tested using the same input "
        "for each input size.",
        "Each measurement was repeated three times, "
        "and the median was recorded.",
        "",
        "## Analysis",
        "",
        "Bubble Sort and Insertion Sort have O(n^2) "
        "worst-case time complexity. Their execution time "
        "increases significantly as input size grows.",
        "",
        "Merge Sort has O(n log n) time complexity and "
        "performs better than quadratic algorithms on "
        "large inputs.",
        "",
        "Counting Sort has O(n + k) time complexity. "
        "Since the score range is fixed from 0 to 100, "
        "it can sort these scores efficiently.",
        "",
        "Python's sorted() uses Timsort, an optimized "
        "implementation written in C. This explains why "
        "it can be faster than a pure Python Merge Sort, "
        "even though both have O(n log n) worst-case "
        "complexity.",
        "",
        "Actual performance depends on the input data "
        "and the Python environment.",
    ])

    with open("benchmark.md", "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    results = run_benchmark()
    save_markdown(results)

    print("\nBenchmark completed.")
    print("Results saved to benchmark.md")