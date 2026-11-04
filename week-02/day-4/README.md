# Week 02 - Day 04

Tasks A & B

Today, I worked on two tasks: Password Design and Debugger / Bug Hunt. I focused on designing a password validator, writing tests, and finding and fixing bugs in an existing Python program.

## 1. What I Built

### Task A – Password Design

I created two files:

- "password_design.md"
- "password.py"

First, I designed the password validator and documented its rules and logic in Markdown. Then, I implemented the "check_password()" function.

The password validator checks these rules:

- At least 10 characters.
- At least one uppercase letter.
- At least one lowercase letter.
- At least one digit.
- At least one special character.
- No spaces.
- It must not contain the word "password".

I also wrote helper functions and used loops to check the password rules. Finally, I added 10 assertions to test different cases, including an empty string.

### Task B – Debugger / Bug Hunt

I worked with two files:

- "bug_hunt.py"
- "bug_hunt.md"

I investigated the existing code and found four bugs in three functions:

- "drop_lowest_average()"
- "letter()"
- "final_report()"

I used debugging techniques to understand the problems, checked the expected outputs, and fixed the bugs.

The main problems were incorrect comparisons, a wrong division value, reversed grade conditions, and a bonus calculation that was not used in the final result.

I documented each bug, including its symptom, hypothesis, verification, and fix. I also added five assertions to test the corrected code.

## 2. How It Works

For Task A, the program checks each password condition using helper functions. If the password does not follow the rules, it returns the problems as a string. If all rules are correct, it returns ""strong"".

For Task B, I tested the functions with different inputs and compared the actual results with the expected results.
After fixing the bugs, I ran the tests again to make sure the functions returned the correct results.

## 3. What Was Difficult

One of the main challenges today was that VS Code was not connecting to WSL. Because of this, I could not use my usual WSL workflow.

To continue working, I used Windows VS Code and the Windows terminal instead of waiting for the connection problem to be fixed.

Debugging was also challenging because some errors did not directly show where the main problem was. I had to check the variables, follow the program logic, and compare the actual output with the expected output.

I also needed to review my debugging documentation and screenshots more than once to make sure the evidence was complete.

## 4. What I Learned

Today, I learned more about:

- Breaking a problem into smaller functions.
- Writing password validation rules.
- Using helper functions and loops.
- Writing assertions to test different cases.
- Finding logical errors in Python code.
- Comparing expected and actual outputs.
- Writing clear documentation for bugs and their fixes.

Debugging Tools:

I used different debugging methods during the Bug Hunt task:

- Bug 1: I used the VS Code Debugger, including Breakpoints and Watch, to follow the code and check variable values.
- Bug 2: I used Python's "pdb" module to debug the code step by step and understand the problem.

This helped me understand how to choose the right debugging tool for different problems.

## 5. AI Used

I used AI to help with documentation writing and the correct Mermaid flowchart structure in Task A.