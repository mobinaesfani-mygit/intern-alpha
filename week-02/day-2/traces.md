# Trace Tables


## Task A - Trace 1

**Code:**

```python
x = 1

for i in range(4):
    x = x * 2 + i

print(x)
```

**Trace Table:**

| Step | i | Calculation | x |
|---|---|---|---|
| Initial | - | - | 1 |
| 1 | 0 | 1 * 2 + 0 | 2 |
| 2 | 1 | 2 * 2 + 1 | 5 |
| 3 | 2 | 5 * 2 + 2 | 12 |
| 4 | 3 | 12 * 2 + 3 | 27 |

**Expected Output:**

```text
27
```

## Task A - Trace 2

**Code:**

```python
n = 37
steps = 0

while n != 1:
    n = n // 2 if n % 2 == 0 else 3 * n + 1
    steps += 1

    if steps > 5:
        break

print(n, steps)
```

**Trace Table:**

| Step | n | Calculation | steps |
|---|---|---|---|
| Initial | 37 | - | 0 |
| 1 | 112 | 3 * 37 + 1 | 1 |
| 2 | 56 | 112 // 2 | 2 |
| 3 | 28 | 56 // 2 | 3 |
| 4 | 14 | 28 // 2 | 4 |
| 5 | 7 | 14 // 2 | 5 |
| 6 | 22 | 3 * 7 + 1 | 6 |


**Expected Output:**

```text
22 6
```

## Task A - Trace 3

**Code:**

```python
s = ""

for i in range(3):
    for j in range(i + 1):
        s += str(j)

    s += "|"

print(s)
```

**Trace Table:**

| i | j | Operation | s |
|---|---|---|---|
| - | - | Initial value | `""` |
| 0 | 0 | Add 0 | `"0"` |
| 0 | - | Add `\|` | `"0\|"` |
| 1 | 0 | Add 0 | `"0\|0"` |
| 1 | 1 | Add 1 | `"0\|01"` |
| 1 | - | Add `\|` | `"0\|01\|"` |
| 2 | 0 | Add 0 | `"0\|01\|0"` |
| 2 | 1 | Add 1 | `"0\|01\|01"` |
| 2 | 2 | Add 2 | `"0\|01\|012"` |
| 2 | - | Add `\|` | `"0\|01\|012\|"` |
**Expected Output:**

```text
0|01|012|
```

## Task A - Trace 4

**Code:**

```python
count = 0

for ch in "mississippi":
    if ch == "s":
        continue

    if ch == "p":
        break

    count += 1

else:
    count = -1

print(count)
```

**Trace Table:**

| Character | Action | count |
|---|---|---|
| Initial | Start | 0 |
| m | count += 1 | 1 |
| i | count += 1 | 2 |
| s | continue | 2 |
| s | continue | 2 |
| i | count += 1 | 3 |
| s | continue | 3 |
| s | continue | 3 |
| i | count += 1 | 4 |
| p | break | 4 |

The loop stops at `p`. Therefore, the `else` block does not run.

**Expected Output:**

```text
4
```

