# Task 02.7.B — Drill Trace

## Code

```python
def mystery(n: int) -> str:
    out = ""
    while n > 0:
        d = n % 3
        out = str(d) + out
        n //= 3
    return out or "0"


for k in (0, 5, 9, 26):
    print(k, mystery(k))
```

## Trace table for k = 26


| Step | n before loop | d | out  | n after n // 3 |
|---|---|---|---|---|
| 1 | 26 | 2 | `"2"` | 8 |
| 2 | 8 | 2 | `"22"` | 2 |
| 3 | 2 | 2 | `"222"` | 0 |

When `n` becomes 0, the loop stops and the function returns `"222"`.

## Predicted output

```text
0 0
5 12
9 100
26 222
```

## What does `mystery` do?

`mystery` converts a non-negative decimal integer to its base-3 representation
as a string. It repeatedly finds the remainder after division by 3 and places
each remainder at the beginning of the result. The special expression
`out or "0"` makes the function return `"0"` when the input is zero.

