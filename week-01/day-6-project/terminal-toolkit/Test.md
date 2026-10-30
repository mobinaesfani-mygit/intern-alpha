# Manual Test Plan

This file contains the manual tests for the terminal-toolkit project.

## Test Cases

0| Tool| Input| Expected Result| Actual Result| Pass
1| Menu| "x"| Invalid option message| "'x' is not a valid option."| Yes
2| Menu| "q"| Exit with goodbye message| Goodbye message displayed| Yes
3| Converter| "c2f, 100"| "212.00 F"| "212.00 F"| Yes
4| Converter| "f2c, -40"| "-40.00 C"| "-40.00 C"| Yes
5| Converter| "km2mi, 42.195"| "26.22 Mi"| "26.22 Mi"| Yes
6| Converter| "kg2lb, 0"| "0.00 Lb"| "0.00 Lb"| Yes
7| Tip| "100000, 15, 3"| "38,333.33" per person| "38,333.33"| Yes
8| Tip| "50000, 0, 1"| "Tip: 0.00"| "Tip: 0.00"| Yes
9| Text Stats| "Hello world"| 2 words, 11 characters| 2 words, 11 characters| Yes
10| Text Stats| Persian sentence| Count words without crashing| Words counted| Yes
11| Converter| "c2f, abc"| Handle invalid number| ValueError occurs| No
12| Tip| People = 0| Handle division by zero| ZeroDivisionError occurs| No

## Test Results

- The menu works with valid and invalid options.
- The unit converter gives correct results for valid numbers.
- The tip calculator calculates the tip and each person's share.
- The text stats tool counts words and characters.
- Some invalid inputs are not handled yet.

## Known Limitations

- Non-numeric input may cause a ValueError.
- Entering zero people causes a ZeroDivisionError.
- Error handling can be improved in a future version.