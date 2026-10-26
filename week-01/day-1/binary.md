#Binary to Decimal

1) 11111111

128 64  32  16  8 4 2 1
1   1   1   1  1 1 1 1

128 + 64 + 32 + 16 + 8 + 4 + 2 + 1 = 255
Decimal = 255

2) 01100001

128 64 32   16 8 4 2 1  
0   1   1   0  0 0 0 1

64 + 32 + 1 = 97
Decimal = 97

3) 00101010

128 64  32 16  8 4 2 1
0   0   1   0  1 0 1 0

32 + 8 + 2 = 42
Decimal = 42

4) 00000101

128 64 32   16 8 4 2 1
0   0   0   0  0 1 0 1

4 + 1 = 5
Decimal = 5
--------------------------
Decimal to Binary

200 = 11001000
100 = 01100100
65 = 01000001
7 = 00000111

STEP2:

printf 'hi' | xxd

6869

h = 1 byte
i = 1 byte

Total = 2 bytes ( in english every single alphabet has a one bytes)

printf 'سلام' | xxd

d8b3 d984 d8a7 d985

س = 2 bytes
ل = 2 bytes
ا = 2 bytes
م = 2 bytes

Total = 8 bytes (in farsi every single alphabet has a two bytes)

printf 'سلام' | wc -c

8

Total string = 8 bytes