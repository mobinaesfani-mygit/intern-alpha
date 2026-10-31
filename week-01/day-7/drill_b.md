# Week 01 · Day 7 — Pipeline Drill

## Task B: Visits Log

1. Most Popular Page

Command:
```bash
grep -o 'page=[^ ]*' visits.log | sort | uniq -c | sort -rn | head -1
```
Output:
```bash
4 page=/home
```
The most popular page is "/home" with 4 visits.


2. Count Visits by Sara

Command:
```bash
grep -o 'user=sara' visits.log | wc -l
```
Output:
```bash
3
```
Sara visited the website 3 times.


3. Pages Other Than Home

Command:
```bash
grep -v 'page=/home' visits.log > others.txt
```
To see the result:
```bash
cat others.txt
```
This command saves all lines that do not contain "/home" in "others.txt".


## What I Learned

- "grep" searches for text in a file.
- "sort" sorts lines.
- "uniq -c" counts repeated lines.
- "wc -l" counts lines.
- "head" shows the first lines.
- ">" saves command output in a file.
- A pipeline ("|") sends the output of one command to another command.