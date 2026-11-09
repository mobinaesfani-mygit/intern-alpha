# Week 03 - Day 02

## What I Built

Today, I completed three Python tasks:

- Task A - Text Analyzer: Built functions to analyze text, count word frequencies, find unique and repeated words, and group words by length.

- Task B - Enrollment System: Created a system to compare three student classes using Set operations. I also calculated Jaccard Similarity between classes.

- Task C - Inventory Management: Built an inventory system to add, restock, and sell products, calculate total value, find low-stock items, and generate reports.



## Set Operations vs Nested Loops

If each class has 10,000 students, comparing two classes with nested loops requires up to 100 million comparisons.

Using Set operations is much faster because checking and comparing elements in sets takes O(1) average time per lookup.

|Method| Time Complexity|
|Nested Loops| O(n × m)|
|Set Operations| O(n + m) average|

For two classes with 10,000 students each:

- Nested Loops: Up to 100 million comparisons.
- Set Operations: Approximately 20,000 expected operations.

This shows why Set operations are a better choice for comparing large collections of data.

## How to Run

Run all tests from the "day-2" directory:

```bash
.venv/bin/python -m pytest -v
```

## What Was Difficult

One challenge was understanding how to work with nested dictionaries without changing the original data.

I learned how "deepcopy()" creates independent copies and why pure functions are useful for testing.

Another challenge was choosing the correct Set operations for comparing student classes and calculating their similarity.

I also practiced writing test cases for normal inputs, empty data, invalid values, and edge cases.

## AI Used

I used AI as a learning assistant to understand task requirements, review my code, and understand Python concepts.

I also used it to analyze errors and improve my solutions.