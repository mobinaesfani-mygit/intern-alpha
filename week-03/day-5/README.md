# Week 03 - Day 05

## What I Built

I implemented a Postfix Expression Evaluator using Stack. It supports addition, subtraction, multiplication, and division. I also added error handling for invalid expressions, missing operands, extra operands, and division by zero.

I also built a Support Queue Simulator with two queues: VIP and Normal. The system handles customer arrivals, service requests, leaving customers, and queue status. VIP customers have priority, but after three consecutive VIP services, one Normal customer must be served if the queue is not empty. This prevents starvation.

Finally, I created a JSON Explorer to process store data. It can collect products, find available products, count tags, calculate category inventory values, and search for products by ID.

I also implemented three algorithm patterns:

- Anagram checking using Counter
- Removing duplicates from a sorted list using Two Pointers
- Finding the longest substring without repeating characters using Sliding Window and a dictionary

## How It Works

The main concepts used in these tasks were:

- Stack: Processing expressions using Push and Pop operations.
- Deque: Managing customer queues efficiently.
- Counter: Counting repeated elements and characters.
- Two Pointers: Processing sorted lists without using a set.
- Sliding Window: Finding unique substrings efficiently.
- Dictionary: Storing and accessing data using keys.

## Algorithm Complexity

|Operation| Time Complexity|
|---|---|
|RPN Evaluation| O(n)|
|Queue Arrival| O(1)|
|Queue Service| O(1)|
|Queue Leave| O(n)|
|Queue Status| O(n)|
|JSON Product Exploration| O(n)|
|Anagram Checking| O(n)|
|Remove Duplicates| O(n)|
|Longest Unique Substring| O(n)|

## Task Outputs

### 1. Postfix Stack Trace (Task A)

Expression:

5 1 2 + 4 * + 3 -

|Token| Operation| Stack|
|---|---|---|
|5| Push 5| [5]|
|1| Push 1| [5, 1]|
|2| Push 2| [5, 1, 2]|
|+| 1 + 2 = 3| [5, 3]|
|4| Push 4| [5, 3, 4]|
|*| 3 * 4 = 12| [5, 12]|
|+| 5 + 12 = 17| [17]|
|3| Push 3| [17, 3]|
|-| 17 - 3 = 14| [14]|

Final Result: "14.0"

### 2. Support Queue Flowchart (Task B)

```text
flowchart TD
    A[Serve Event] --> B{VIP streak >= 3?}
    B -->|Yes| C{Normal available?}
    C -->|Yes| D[Serve Normal]
    C -->|No| E{VIP available?}
    B -->|No| E
    E -->|Yes| F[Serve VIP]
    E -->|No| G{Normal available?}
    G -->|Yes| D
    G -->|No| H[Idle]
    D --> I[Reset counter]
    F --> J[Increase counter]
```
### 3. Category Value JSON Output (Task C)

The inventory value is calculated by multiplying product price by stock quantity in each category.
```bash
import json

result = category_value(STORE)

print(json.dumps(
    result,
    indent=2,
    ensure_ascii=False
))
```
Expected output:
```bash
{
  "IELTS": 1800000,
  "Python": 6240000,
  "Empty": 0
}
```
## Testing

Tests were written using assert statements to check normal cases, edge cases, and invalid inputs.

The tests cover:

- Valid and invalid Postfix expressions
- Different queue scenarios and starvation prevention
- Empty and missing JSON data
- Product searches and inventory calculations
- Anagram edge cases
- Empty lists and repeated elements
- Different Sliding Window scenarios


To run tests:
```bash
uv run pytest 
```

## AI Used

AI was used to review code, discuss edge cases, improve test coverage.

