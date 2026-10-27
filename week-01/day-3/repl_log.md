# Task 01.3.B — REPL Detective

Expression:
10 / 3
Output:
3.3333333333333335

Expression:
10 // 3
Output:
3

Expression:
10 % 3
Output:
1

Expression:
2 ** 10
Output:
1024

Expression:
"5" + "5"
Output:
'55'

Expression:
"5" * 3
Output:
'555'

Expression:
len("INTERN.EXE")
Output:
10

Expression:
type(3.0)
Output:
<class 'float'>

Expression:
type("3")
Output:
<class 'str'>

Expression:
round(2.675, 2)
Output:
2.67

Explanation:
Decimal numbers such as 2.675 cannot always be represented exactly in binary floating-point. The stored value is slightly smaller than 2.675, so the result is 2.67.

Expression:
0.1 + 0.2
Output:
0.30000000000000004

Explanation:
The numbers 0.1 and 0.2 cannot be represented exactly in binary floating-point, causing a small precision difference.

Expression:
"HeLLo".upper()
Output:
'HELLO'

Extra Experiments

Expression:
10 / 2
Output:
5.0

Expression:
10 // 4
Output:
2

Expression:
10 % 4
Output:
2
