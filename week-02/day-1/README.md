# Week 02 · Day 1 — Python Logic and Validation

## What I built

Today, I worked on three tasks:

### Task 1: BMI Classification and Guards

- Updated "bmi_class.py" to calculate BMI.
- Added four BMI categories: Underweight, Normal, Overweight, and Obese.
- Added input validation for invalid weight and height values.
- Prevented division by zero.
- Updated "terminal-toolkit" to version "0.2.0".
- Updated the test table in "TESTING.md".

### Test Cases

| Height | weight | BMI | Category |
|---|---|---|---|
| 170 | 53.5 | 18.5 | Normal|
| 170 | Menu | 25 | overweight|
| 170 | 86.7 | 30 | obese |

### Task 2: Calendar Rules

- Created a Python program to check leap years.
- Calculated the number of days in a month.
- Identified the season based on the month.
- Used "match/case" and conditional statements.

### Test Cases

| Year | Month | Leap Year | Days | Season | Expected Result |
|---|---:|---|---:|---|---|
| 2024 | 2 | True | 29 | winter | Valid |
| 1900 | 2 | False | 28 | winter | Valid |
| 2000 | 2 | True | 29 | winter | Valid |
| 2026 | 10 | False | 31 | autumn | Valid |
| 2026 | 13 | - | - | - | Invalid month error |


### Task 3: Robot Simulator

- Created a text-based robot simulator.
- Added commands like "move", "turn right", "turn left", "status", "teleport", and "quit".
- Used loops, lists, and "match/case".

## Manual Test Cases

| # |  Input | Result | 
|---|---|---|
| 1 |  `status` | at (0, 0) facing north |
| 2 |  `move 3` | at (0, 3) facing north |
| 3 |  `turn right` | at (0, 3) facing east |
| 4 |  `move 2` | at (2, 3) facing east |
| 5 |  `turn left` | at (2, 3) facing north |
| 6 |  `teleport -5 10` | at (-5, 10) facing north |
| 7 |  `move abc` |  unknown command |
| 8 |  `teleport 1` | unknown command |
| 9 |  `fly` | unknown command |
| 10 | `quit` | Program exits |

## How to run

Run each Python file from the project root:
```bash
uv run python week-02/day-1/calendar_rules.py

uv run python week-02/day-1/robot.py

uv run python week-02/day-1/bmi_class.py
```
## What was hard

The hardest part today was the Robot Simulator project. Honestly, I got help with about 80% of it, either from my notes or from AI.


## What I learned

- How to use "match/case".
- How to work with "while" loops.
- How to validate user inputs.
- How to use guards before calculations.
- How to prevent "ZeroDivisionError".
- How to test boundary values.

## AI usage (honest)

I used AI to understand the task requirements, review my code, and solve some problems during development.