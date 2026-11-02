# Week 02 · Day 2 — Loops and Python Logic

## What I built

Today, I worked on three tasks:

### Task A — Trace Tables

- Created manual trace tables for four Python code examples.
- Tracked variable changes during each loop.
- Predicted the outputs before running the code.
- Compared the predicted outputs with the actual outputs.
- Practiced "for", "while", nested loops, "break", "continue", and "else".
- Saved the trace tables in "traces.md".

### Task B — Grade Stats

Created a program to receive scores between 0 and 100 and calculate statistics without using a list.

The program calculates:

- Number of scores
- Sum of scores
- Average score
- Maximum score
- Minimum score
- Number of passed scores
- Pass percentage



Trace Table — Scores: 78, 45, 92

|Step|Score|Count|Total|Passed|Maximum|Minimum|
|---|---|---|---|---|---|---|
|Initial|-|0|0|0|None|None|
|1|78|1|78|1|78|78|
|2|45|2|123|1|78|45|
|3|92|3|215|2|92|45|

Expected Output

count: 3 | sum: 215 | avg: 71.7
max: 92 | min: 45
passed: 2 (66.7%)

### Task C — ASCII Patterns

Created four patterns using loops:

1. Right Triangle
2. Number Triangle
3. Hollow Square
4. Diamond


Pattern Output Examples — n = 4

Pattern 1 — Right Triangle
```bash
*
**
***
****
```

Pattern 2 — Number Triangle
```bash
1
12
123
1234
```
Pattern 3 — Hollow Square
```bash
****
*  *
*  *
****
```
Pattern 4 — Diamond
```bash
   *
  ***
 *****
*******
 *****
  ***
   *
```
Diamond Pattern Logic

- The upper part uses a loop from 1 to n.
- The lower part uses a loop from n - 1 down to 1.
- The number of stars in each row is calculated using "2 * k - 1".
- The number of spaces is calculated using "n - k".
- Inner loops print spaces and stars separately.
- No string multiplication is used.


## How to run

Run each Python file from the terminal:
```bash
uv run python grade_stats.py

uv run python patterns.py
```

## What was hard

Understanding nested loops and tracking variable changes was challenging.

The Diamond pattern was also difficult because I had to calculate the number of spaces and stars for each row using loops.

## What I learned

- How to trace code manually.
- How to use accumulators.
- How to validate user input.
- How to use "None" for initial values.
- How nested loops work.
- The difference between "break" and "continue".
- How the "else" block works with loops.
- How to create ASCII patterns using loops.