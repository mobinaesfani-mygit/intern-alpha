# Week 03 - Day 4

## What I Built

Today, I worked on searching and sorting algorithms and learned how to analyze their performance.

- Implemented Linear Search and Binary Search.
- Implemented Bubble Sort, Selection Sort, Insertion Sort, and Merge Sort.
- Fixed bugs and added support for finding the first occurrence in Binary Search.
- Wrote pytest tests using "parametrize" to check different input cases.
- Created algorithm traces to understand how each algorithm works step by step.
- Implemented Counting Sort for integer scores between 0 and 100.
- Created a benchmark script to compare five sorting methods using different input sizes.

## How to Run

Run the tests:
```bash
uv run pytest 
```

Run the benchmark:
```bash
python benchmark.py
```
The benchmark measures execution time using "time.perf_counter()" and calculates the median of three runs.

## What Was Hard

Understanding the differences between sorting algorithms was challenging.

I also learned how to trace each algorithm manually, count comparisons and swaps, and compare manual results with program output.

Another challenge was understanding how "pytest.mark.parametrize" works and how to use it to test multiple cases with less code.

Benchmarking helped me understand the difference between theoretical time complexity and actual execution time.

## What I Learned

- How Binary Search finds the first occurrence of a value.
- How different sorting algorithms work internally.
- How to write parameterized tests with pytest.
- How Counting Sort uses frequency counting instead of comparisons.
- How to measure execution time and calculate the median.
- How to compare algorithms with different time complexities.

## AI Used

I used AI to understand algorithm concepts, review my code, identify bugs, and improve my understanding of time complexity and benchmarking.


