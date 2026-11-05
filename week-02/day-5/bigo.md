# Task 02.5.B – FizzBuzz and Big-O

### Part 1: Custom FizzBuzz

I created a function called `fizz_custom()` that accepts custom numbers and words.

I tested the function with these parameters:

- `a = 2`
- `b = 7`
- `word_a = "Hip"`
- `word_b = "Hop"`

The function returns `HipHop` when a number is divisible by both numbers.

I also used assertions to test the default FizzBuzz rules and the custom function.

### Part 2: Prime Number Performance

I implemented two functions to check whether a number is prime.

**Version 1 – O(n)**

This function checks all possible divisors from 2 to n-1. Its time complexity is O(n).

**Optimized Version – O(√n)**

This function only checks divisors up to the square root of n. This reduces the number of operations.

### Benchmark Results

I used `time.perf_counter()` to measure the execution time of both functions. Each function was tested three times, and the average time was calculated.

| Number | O(n) Time (s) | O(√n) Time (s) | Ratio |
|---|---|---|---|
| 10,007 | 0.002520 | 0.000034 | 73.12 |
| 100,003 | 0.014306 | 0.000031 | 462.98 |
| 1,000,003 | 0.075828 | 0.000105 | 720.34 |
| 10,000,019 | 0.770247 | 0.000344 | 2239.31 |

### Analysis

The benchmark results show a clear difference between the two algorithms.

As the input number increases, the O(n) version takes more time to finish.

The optimized O(√n) version is much faster because it checks divisors only up to the square root of the number.

For the largest number (10,000,019), the O(n) version was about 2239 times slower than the optimized version.

These results demonstrate why choosing an efficient algorithm is important when working with large numbers.

**Conclusion:** O(√n) is significantly more efficient than O(n) for this prime number test.