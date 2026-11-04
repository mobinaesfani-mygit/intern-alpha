# Week 02 — Day 3

## What I Built

Today, I completed three tasks:

### Task A — Unit Conversion Library

- Created "units.py".
- Wrote six functions for temperature, distance, and weight conversions.
- Created a "convert()" function using "match/case".
- Added type hints and Google-style docstrings.
- Wrote 12 "assert" tests to check the conversion functions.
- Tested unknown conversion types and checked that they return "None".

### Task B — Refactoring terminal-toolkit

- Refactored the existing "terminal-toolkit" project from Week 01, Day 6.
- Updated "toolkit.py" (version 0.3.0).
- Organized the program into separate functions.
- Worked with pure functions such as "tip_breakdown()" and "text_stats()".
- Changed "text_stats()" to return values instead of printing them.
- Created "checks.py" to test the pure functions.
- Reviewed the manual test results in "TESTING.md".

### Task C — Scope and Arguments Lab

- Created "args_lab.py" and "args_lab.md".
- Practiced local and global scope.
- Learned about positional, default, and keyword-only arguments.
- Practiced "*args" and "**kwargs".
- Explored how functions return "None".
- Created the "format_receipt()" function.
- Added type hints, a docstring, and at least four assert tests.
- Compared predicted outputs with actual results.

## How to Run

Run the unit conversion tests:
```bash
uv run python units.py
```
Run the terminal toolkit:
```bash
cd week-01/day-6-project/terminal-toolkit
uv run python toolkit.py
```
Run the toolkit checks:
```bash
cd week-01/day-6-project/terminal-toolkit
uv run python checks.py
```
Run the arguments lab:
```bash
uv run python args_lab.py
```

## What Was Difficult

- Understanding the difference between local and global variables.
- Learning how "*args" and "**kwargs" work.
- Understanding why some arguments must be passed by keyword.
- Refactoring the project without changing its behavior.
- Writing tests for functions that return tuples or "None".

## AI Used

- ChatGPT: Used for understanding Python concepts, reviewing code, debugging, writing tests, and improving documentation.

## Part 2 — format_receipt

The function uses "*items" to receive any number of prices.

The "tax_rate" and "currency" parameters are keyword-only.

Example:
```bash
format_receipt(1000, 2000, tax_rate=0.1)
```
If we call:
```bash
format_receipt(1000, 2000, 0.1)
```
The result is valid but incorrect for our intention because "0.1" is treated as another item price, not as the tax rate.

To set the tax rate correctly, we must use "tax_rate=0.1".