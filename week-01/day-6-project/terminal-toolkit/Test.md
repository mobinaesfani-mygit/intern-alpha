# Manual Test Plan

This file contains the manual tests for the terminal-toolkit project.

## Test Cases

| No. | Tool | Input | Expected Result | Actual Result | Pass |
|---|---|---|---|---|---|
| 0 | Menu | "x" | Invalid option message | "'x' is not a valid option." | Yes |
| 1 | Menu | "q" | Exit with goodbye message | Goodbye message displayed | Yes |
| 2 | Converter | "c2f, 100" | "212.00 F" | "212.00 F" | Yes |
| 3 | Converter | "f2c, -40" | "-40.00 C" | "-40.00 C" | Yes |
| 4 | Converter | "km2mi, 42.195" | "26.22 Mi" | "26.22 Mi" | Yes |
| 5 | Converter | "kg2lb, 0" | "0.00 Lb" | "0.00 Lb" | Yes |
| 6 | Tip | "100000, 15, 3" | "38,333.33" per person | "38,333.33" | Yes |
| 7 | Tip | "50000, 0, 1" | "Tip: 0.00" | "Tip: 0.00" | Yes |
| 8 | Text Stats | "Hello world" | 2 words, 11 characters | 2 words, 11 characters | Yes |
| 9 | Text Stats | Persian sentence | Count words without crashing | Words counted | Yes |
| 10 | Converter | "c2f, abc" | Handel invalid number | "no crash" | Yes |
| 11 | Text Stats | crtl+D(end of input) | Handel unexpected end of input | Input ended unexpectedly, no crash | Yes |

## Test Results

- The menu works with valid and invalid options.
- The unit converter gives correct results for valid numbers.
- The tip calculator calculates the tip and each person's share.
- The text stats tool counts words and characters.
- Some invalid inputs are not handled yet.

