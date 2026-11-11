# Task 03.4.C — Benchmark Results

- Random Seed: 42
- Number of Runs: 3
- Measurement: Median
- Time Unit: milliseconds

| Input Size | sorted() | counting_sort | merge_sort | insertion_sort | bubble_sort |
|---|---|---|---|---|---|
| 500 | 0.062 | 0.167 | 1.067 | 6.732 | 13.001 |
| 1000 | 0.142 | 0.223 | 3.126 | 27.727 | 56.106 |
| 2000 | 0.296 | 0.432 | 5.256 | 115.569 | 236.812 |
| 4000 | 0.615 | 0.845 | 12.586 | 453.153 | 955.798 |

All algorithms were tested using the same input for each input size.
Each measurement was repeated three times, and the median was recorded.

## Analysis

Bubble Sort and Insertion Sort have O(n^2) worst-case time complexity. Their execution time increases significantly as input size grows.

Merge Sort has O(n log n) time complexity and performs better than quadratic algorithms on large inputs.

Counting Sort has O(n + k) time complexity. Since the score range is fixed from 0 to 100, it can sort these scores efficiently.

Python's sorted() uses Timsort, an optimized implementation written in C. This explains why it can be faster than a pure Python Merge Sort, even though both have O(n log n) worst-case complexity.

Actual performance depends on the input data and the Python environment.
