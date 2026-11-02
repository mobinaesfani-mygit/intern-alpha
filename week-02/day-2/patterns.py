# TASK 02.2.C
while True:
    n = input("Enter n (2-15): ").strip()

    if not n.isdigit():
        print("Invalid input, try again.")
        continue

    n = int(n)

    if n < 2 or n > 15:
        print("Invalid input, try again.")
        continue

    break


print("\nPattern 1: Right Triangle")

for i in range(1, n + 1):
    j = 0
    while j < i:
        print("*", end="")
        j += 1
    print()


print("\nPattern 2: Number Triangle")

for i in range(1, n + 1):
    j = 1
    while j <= i:
        print(j, end="")
        j += 1
    print()


print("\nPattern 3: Hollow Square")

for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()


print("\nPattern 4: Diamond")

for k in range(1, n + 1):

    spaces = n - k

    for j in range(spaces):
        print(" ", end="")

    for j in range(2 * k - 1):
        print("*", end="")

    print()


for k in range(n - 1, 0, -1):

    spaces = n - k

    for j in range(spaces):
        print(" ", end="")

    for j in range(2 * k - 1):
        print("*", end="")

    print()