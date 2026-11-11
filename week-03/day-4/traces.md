# Task 03.4.B — Algorithm Tracing

## 1. Bubble Sort Trace

Initial List:

`[6, 3, 8, 2, 5]`

Bubble Sort compares adjacent elements and swaps them when they are in the wrong order.

### Pass 1

| Comparison | Operation | List |
|---|---|---|
| 6 > 3 | Swap | [3, 6, 8, 2, 5] |
| 6 < 8 | No swap | [3, 6, 8, 2, 5] |
| 8 > 2 | Swap | [3, 6, 2, 8, 5] |
| 8 > 5 | Swap | [3, 6, 2, 5, 8] |

### Pass 2

| Comparison | Operation | List |
|---|---|---|
| 3 < 6 | No swap | [3, 6, 2, 5, 8] |
| 6 > 2 | Swap | [3, 2, 6, 5, 8] |
| 6 > 5 | Swap | [3, 2, 5, 6, 8] |

### Pass 3

| Comparison | Operation | List |
|---|---|---|
| 3 > 2 | Swap | [2, 3, 5, 6, 8] |
| 3 < 5 | No swap | [2, 3, 5, 6, 8] |

### Pass 4

| Comparison | Operation | List |
|---|---|---|
| 2 < 3 | No swap | [2, 3, 5, 6, 8] |

**Final Result:** `[2, 3, 5, 6, 8]`

- Total Passes: 4
- Total Comparisons: 10
- Total Swaps: 6

---

## 2. Selection Sort Trace

Initial List:

`[6, 3, 8, 2, 5]`

Selection Sort finds the smallest element in the unsorted part and places it at the beginning.

| Pass | Comparisons | Minimum | Operation | Result |
|---|---|---|---|---|
| 1 | 4 | 2 | Swap 6 and 2 | [2, 3, 8, 6, 5] |
| 2 | 3 | 3 | No swap | [2, 3, 8, 6, 5] |
| 3 | 2 | 5 | Swap 8 and 5 | [2, 3, 5, 6, 8] |
| 4 | 1 | 6 | No swap | [2, 3, 5, 6, 8] |

**Final Result:** `[2, 3, 5, 6, 8]`

- Total Passes: 4
- Total Comparisons: 10
- Total Swaps: 2

---

## 3. Insertion Sort Trace

Initial List:

`[6, 3, 8, 2, 5]`

Insertion Sort takes one element at a time and inserts it into its correct position in the sorted part.

| Pass | Key | Comparisons | Shifts | Result |
|---|---|---:|---:|---|
| 1 | 3 | 1 | 1 | [3, 6, 8, 2, 5] |
| 2 | 8 | 1 | 0 | [3, 6, 8, 2, 5] |
| 3 | 2 | 3 | 3 | [2, 3, 6, 8, 5] |
| 4 | 5 | 3 | 2 | [2, 3, 5, 6, 8] |

**Final Result:** `[2, 3, 5, 6, 8]`

- Total Passes: 4
- Total Comparisons: 8
- Total Shifts: 6

Note: Insertion Sort uses shifts instead of direct swaps.

---

## 4. Binary Search Trace

Sorted List:

`[2, 5, 8, 12, 16, 23, 37]`

Index:

`[0, 1, 2, 3, 4, 5, 6]`

Formula:

`mid = (lo + hi) // 2`

### Search Target: 37

| Step | lo | hi | mid | items[mid] | Action |
|---|---:|---:|---:|---:|---|
| 1 | 0 | 6 | 3 | 12 | Go right |
| 2 | 4 | 6 | 5 | 23 | Go right |
| 3 | 6 | 6 | 6 | 37 | Found |

Result: `Index 6`

### Search Target: 40

| Step | lo | hi | mid | items[mid] | Action |
|---|---:|---:|---:|---:|---|
| 1 | 0 | 6 | 3 | 12 | Go right |
| 2 | 4 | 6 | 5 | 23 | Go right |
| 3 | 6 | 6 | 6 | 37 | Go right |
| 4 | 7 | 6 | - | - | Not found |

Result: `-1`

### Additional Targets: 41, 56, 72

All three targets follow the same search path:

| Step | lo | hi | mid | items[mid] |
|---|---:|---:|---:|---:|
| 1 | 0 | 6 | 3 | 12 |
| 2 | 4 | 6 | 5 | 23 |
| 3 | 6 | 6 | 6 | 37 |
| 4 | 7 | 6 | - | - |

Results:

- 41 → Not found (-1)
- 56 → Not found (-1)
- 72 → Not found (-1)

---

## 5. Merge Using Two Pointers

Left List:

`[1, 4, 9, 10]`

Right List:

`[2, 3, 11]`

Two pointers are used:

- `i` points to the current element in the left list.
- `j` points to the current element in the right list.

At each step, the smaller element is added to the result.

| Step | Left[i] | Right[j] | Selected | Result |
|---|---:|---:|---:|---|
| 1 | 1 | 2 | 1 | [1] |
| 2 | 4 | 2 | 2 | [1, 2] |
| 3 | 4 | 3 | 3 | [1, 2, 3] |
| 4 | 4 | 11 | 4 | [1, 2, 3, 4] |
| 5 | 9 | 11 | 9 | [1, 2, 3, 4, 9] |
| 6 | 10 | 11 | 10 | [1, 2, 3, 4, 9, 10] |

The remaining element 11 is appended to the result.

**Final Result:**

`[1, 2, 3, 4, 9, 10, 11]`

- Total Comparisons: 6

---

## 6. Instrumented Bubble Sort Comparison

The instrumented Bubble Sort output is compared with the manual paper trace.

| Pass | Manual Comparisons | Instrumented Comparisons | Manual Swaps | Instrumented Swaps |
|---|---:|---:|---:|---:|
| 1 | 4 | 4 | 3 | 3 |
| 2 | 3 | 3 | 2 | 2 |
| 3 | 2 | 2 | 1 | 1 |
| 4 | 1 | 1 | 0 | 0 |
| **Total** | **10** | **10** | **6** | **6** |

Both methods produce the same final list:

`[2, 3, 5, 6, 8]`

**Conclusion:** The instrumented output matches the manual trace. The number of comparisons and swaps is identical.

---

## 7. Final Algorithm Comparison

| Algorithm | Comparisons | Swaps / Shifts |
|---|---:|---:|
| Bubble Sort | 10 | 6 swaps |
| Selection Sort | 10 | 2 swaps |
| Insertion Sort | 8 | 6 shifts |

**Conclusion:**

- Insertion Sort has the fewest comparisons for this input.
- Selection Sort performs the fewest actual swaps.
- Bubble Sort performs 10 comparisons and 6 swaps.

These results are specific to the given input list.

## 8. Paper Traces

### Page 1 
![trace-page](paper/trace_page_1.jpg)

### Page 2
![trace-page](paper/trace_page_2.jpg)
