# toolkit.py - terminal-toolkit: a tiny multi-tool CLI

APP_NAME = "terminal-toolkit"
VERSION = "0.1.0"
LINE = "=" * 40


print(LINE)
print(f"{APP_NAME + 'v' + VERSION:^40}")
print(LINE)

while True:
    print()
    print("[1] Unit converter")
    print("[2] Tip calculator")
    print("[3] Text states")
    print("[q] Quit ")

    choice = input("> ").strip().lower()

    # tool 1 : Unit converter

    if choice == "1":
        print("-- Unit converter --")
        print("options: c2f, f2c, km2mi, mi2km, kg2lb, lb2kg")

        kind = input("conversion: ").strip().lower()
        value = float(input("value: "))

        if kind == "c2f":
            result = value * 9 / 5 + 32
            print(f"{value:.2f} C = {result:.2f} F")

        elif kind == "f2c":
            result = (value - 32) * 5 / 9
            print(f"{value:.2f} F = {result:.2f} C")

        elif kind == "km2mi":
            result = value * 0.621371
            print(f"{value:.2f} Km = {result:.2f} Mi")

        elif kind == "mi2km":
            result = value / 0.621371
            print(f"{value:.2f} Mi = {result:.2f} Km")

        elif kind == "kg2lb":
            result = value * 2.20462
            print(f"{value:.2f} Kg = {result:.2f} Lb")

        elif kind == "lb2kg":
            result = value / 2.20462
            print(f"{value:.2f} Lb = {result:.2f} Kg")

        else:
            print(f"Unknown conversion: {kind}")

    # tool 2 : Tip calculator

    elif choice == "2":
        print("-- Tip calculator --")

        bill = float(input("Bill amount: "))
        tip_percent = float(input("Tip percentage: "))
        people = int(input("Number of people: "))

        tip = bill * tip_percent / 100
        total = bill + tip
        per_person = total / people

        print(f"Tip: {tip:,.2f}")
        print(f"Total: {total:,.2f}")
        print(f"Per person: {per_person:,.2f}")

        # tool 3 : text states
    
    elif choice == "3":
        print("-- text state --")




    elif choice == "q":
        print("Goodbye from terminal-toolkit. keep shipping!")
        break

    else:
        print(f"'{choise}' is not a valid option.")    