name = input("Name: ").strip()

weight = float(input("Weight (kg): "))
height = float(input("Height (cm): "))

# Input guards
if weight <= 0:
    print("Error: Weight must be greater than zero")

elif height <= 0:
    print("Error: Height must be greater than zero")

else:
    
    height_m = height / 100
    bmi = weight / (height_m ** 2)


    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    line = "-" * 30

    print(line)
    print(f"Hi {name}!")
    print(f"{'BMI':<20}{bmi:>10.1f}")
    print(f"{'Category':<20}{category:>10}")
    print(line)
