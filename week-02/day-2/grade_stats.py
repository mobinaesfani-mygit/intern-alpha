# TASK 02.2.B
count = 0
total = 0
passed = 0
maximum = None
minimum = None

while True:
    score = input("score (or done): ").strip()

    if score.lower() == "done":
        break

    if not score.isdigit():
        print("invalid input, try again")
        continue

    score = int(score)

    if score < 0 or score > 100:
        print("invalid input, try again")
        continue

    count += 1
    total += score

    if maximum is None or score > maximum:
        maximum = score

    if minimum is None or score < minimum:
        minimum = score

    if score >= 50:
        passed += 1

if count == 0:
    print("no scores entered")

else:
    average = total / count
    pass_percentage = (passed / count) * 100

    print(f"count: {count} | sum: {total} | avg: {average:.1f}")
    print(f"max: {maximum} | min: {minimum}")
    print(f"passed: {passed} ({pass_percentage:.1f}%)")