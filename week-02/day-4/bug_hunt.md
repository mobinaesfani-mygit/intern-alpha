# Task B: Debugger & Bug Hunt

### Environment Note

My VS Code is not connected to WSL. Because of this, I used a copy of the project on Windows to run the Python Debugger and test the code. I used the VS Code Debugger and Python pdb in the Windows terminal.

## 1. Expected Output (Manual Calculation)

Before debugging, I calculated the correct results manually.

Test 1:

final_report(90, 80, 50)

- Lowest score: 50
- Remaining scores: 90 and 80
- Average: (90 + 80) / 2 = 85

Expected output:
```text
85.0 B
```
Test 2:

final_report(70, 95, 85, bonus=5)

- Lowest score: 70
- Remaining scores: 95 and 85
- Average: 90
- Bonus: 5
- Final score: 95

Expected output:
```text
95.0 A
```

## 2. Bug Reports

### Bug 1: Wrong Lowest Score Selection

- Symptom: The function selected the wrong lowest score.
- Hypothesis: The variable "lowest" was updated with "b" instead of "c".
- Verification: I used the VS Code Debugger with a Breakpoint and Watch. I checked the values of "a", "b", "c", and "lowest". The values were 90, 80, 50, and 80. The correct lowest value was 50.
- Fix: I changed "lowest = b" to "lowest = c".

VS Code Debugger Screenshot:

![variables-panel](Screenshot/bug_1_variables.png)



### Bug 2: Wrong Average Divisor

- Symptom: The average was lower than expected.
- Hypothesis: The function divided the remaining total by 3 instead of 2.
- Verification: I used "breakpoint()" and pdb in the terminal. I checked the variables and continued the program. The first result was 56.7, but the correct result was 85.

PDB Session Log:
```bash
> c:\users\mobina\desktop\bug_hunt.py(10)drop_lowest_average()
-> breakpoint()
(Pdb) p a
90
(Pdb) p b
80
(Pdb) p c
50
(Pdb) p lowest
50
(Pdb) n
> c:\users\mobina\desktop\bug_hunt.py(12)drop_lowest_average()
-> return (a + b + c - lowest) / 3
(Pdb) c
56.7 F
60.0 D
```

- Fix: I changed the divisor from 3 to 2.

### Bug 3: Wrong Order of Grade Conditions

- Symptom: A high score received the wrong letter grade.
- Hypothesis: The conditions were checked from the lowest score to the highest score.
- Verification: I tested "letter(95)". The first condition, "score >= 60", was true, so the function returned D instead of A. My assertion also failed before I corrected the conditions.
- Fix: I reordered the conditions from the highest score to the lowest score.

Additional Note:
‌
I made two commits for this bug. In the first commit, I did not correctly reorder the grade conditions from A to F. I forgot to change the order of the letter grades. After running the assertions, I found the mistake and corrected the conditions. Then, I made a second commit to complete the fix.

### Bug 4: Bonus Was Not Saved

- Symptom: The bonus was not added to the final average.
- Hypothesis: The expression "avg + bonus" calculated a value but did not save it.
- Verification: I checked the calculation with "avg = 90" and "bonus = 5". The result should be 95, but the value of "avg" remained 90 because the result was not assigned to the variable.
- Fix: I changed "avg + bonus" to "avg += bonus".

## 3. Final Assertions

After fixing the bugs, I added five assertions to test the functions.

assert drop_lowest_average(90, 80, 50) == 85.0

assert drop_lowest_average(70, 95, 85) == 90.0

assert letter(95) == "A"

assert letter(65) == "D"

assert final_report(70, 95, 85, bonus=5) == "95.0 A"

All five assertions passed after the corrections.

