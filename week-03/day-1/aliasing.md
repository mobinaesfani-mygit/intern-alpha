# Task 03.1.B – Aliasing


## A.

### Code
```python
x = [1, 2, 3]
y = x
x = x + [4]
print(x, y)
```
### Memory Diagram

Befor :
```text
      x
      |
      v
+-----------+
| [1, 2, 3] |
+-----------+
      ^
      |
      y
```
After :
```text

      x
      |
      v
+--------------+
| [1, 2, 3, 4] |
+--------------+


      y
      |
      v
+-----------+
| [1, 2, 3] |
+-----------+
```
### Output
```text
[1, 2, 3, 4] [1, 2, 3]
```
### Analysis

First, "x" references a list containing "[1, 2, 3]".

Then, "y = x" makes both variables reference the same list.

The expression "x + [4]" creates a new list. After reassignment, "x" references the new list, but "y" still references the original list.

Conclusion: List concatenation with "+" creates a new list and does not modify the original list.

---

## B. 

### Code
```python
x = [1, 2, 3]
y = x
x += [4]
print(x, y)
```
### Memory Diagram

Before :
```text
      x       y
      |       |
      v       v
   +-----------+
   | [1, 2, 3] |
   +-----------+
```
### After:
```text
      x       y
      |       |
      v       v
 +--------------+
 | [1, 2, 3, 4] |
 +--------------+
```
### Output
```text
[1, 2, 3, 4] [1, 2, 3, 4]
```
### Analysis

First, "x" and "y" reference the same list.

The "+=" operator modifies the existing list in place.

Because both variables reference the same object, the change is visible through both variables.

Conclusion: Unlike "+", the "+=" operator modifies the existing list in this example.

---

## C. 

### Code
```python
row = [0, 0]
grid = [row, row]
grid[0][1] = 5
print(grid)
```
### Memory Diagram

Before :
```text
       row
        |
        v
    +-------+
    | [0, 0]|
    +-------+
        ^
        |
   +----------+
   |          |
   v          v
 grid[0]    grid[1]
```
After :
```text
       row
        |
        v
    +-------+
    | [0, 5]|
    +-------+
        ^
        |
   +----------+
   |          |
   v          v
 grid[0]    grid[1]
```
### Output
```text
[[0, 5], [0, 5]]
```
### Analysis

The variable "row" references one list.

Both elements of "grid" reference the same "row" object.

When I change "grid[0][1]", I modify the shared inner list.

As a result, both rows show the updated value.

Conclusion: Repeating the same list reference does not create independent copies.

---

## D.

### Code
```python
import copy

team = [["sara", 90], ["ali", 75]]

backup = team[:]
deep = copy.deepcopy(team)

team[0][1] = 100
team.append(["mina", 88])

print(len(backup), backup[0][1], deep[0][1])
```
### Memory Diagram

Before:
```text
team
  |
  v
+-----------------------+
|       Outer List      |
|                       |
|  [0] ----------+      |
|  [1] ------+   |      |
+------------|---|------+
             |   |
             v   v
         +--------+  +--------+
         |sara, 90|  |ali, 75 |
         +--------+  +--------+

backup
  |
  v
+-----------------------+
|       Outer List      |
|  [0] ----------+      |
|  [1] ------+   |      |
+------------|---|------+
             |   |
             +---+
             Same inner lists


deep
  |
  v
+-----------------------+
|       Outer List      |
|  [0] ----------+      |
|  [1] ------+   |      |
+------------|---|------+
             |   |
             v   v
         +--------+  +--------+
         |sara, 90|  |ali, 75 |
         +--------+  +--------+
         Independent objects
```
After:

```text
team:
[["sara", 100], ["ali", 75], ["mina", 88]]

backup:
[["sara", 100], ["ali", 75]]

deep:
[["sara", 90], ["ali", 75]]
```
### Output
```text
2 100 90
```
### Analysis

"backup = team[:]" creates a shallow copy.

The outer list is new, but the inner lists are shared.

"copy.deepcopy(team)" creates a deep copy. The outer and inner lists are independent.

After changing Sara's score:

- "team" shows 100.
- "backup" also shows 100 because the inner list is shared.
- "deep" still shows 90.

After adding Mina:

- "team" has three elements.
- "backup" and "deep" still have two elements.

Conclusion: A shallow copy shares nested objects, while a deep copy creates independent nested objects.

---

## E.

### Code
```python
def reset(lst):
    lst = []
    return lst


def clear_all(lst):
    lst.clear()


a = [1, 2]

reset(a)
print(a)

clear_all(a)
print(a)
```
### Memory Diagram

Before :
```text
     a
     |
     v
 +--------+
 | [1, 2] |
 +--------+

Inside reset():

     a
     |
     v
 +--------+
 | [1, 2] |
 +--------+


    lst
     |
     v
 +------+
 |  []  |
 +------+
```
The local variable "lst" references a new list. The original list is unchanged.

After :
```text
     a
     |
     v
 +------+
 |  []  |
 +------+
```
The "clear()" method modifies the original list.

### Output
```text
[1, 2]
[]
```
### Analysis

In "reset()", the statement "lst = []" makes the local variable "lst" reference a new list.

It does not change the original list referenced by "a".

Also, the returned list is not assigned to "a".

In "clear_all()", the "clear()" method removes all elements from the existing list.

Because "lst" and "a" reference the same object, the original list becomes empty.

Conclusion: Reassignment changes a variable's reference, while "clear()" modifies the existing list.

---
## Python Tutor Screenshots

### Screenshot 1 – Code C: 

![code_C](docs/code_C.png )

### Screenshot 2 – Code D: 
![code_D](docs/code_D.png )

