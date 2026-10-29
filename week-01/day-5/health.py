# TASK 01.50.A  :this program take your name,height,weight then comput your BMI

name = input("Name: ").split()

weight = float(input("Weight (kg): "))

height = int(input("Height (cm): "))
height_m = height / 100

water = weight * 0.033

BMI = float(weight / (height_m ** 2))

line = "-" * 30

###############################

print(line)
print(f"Hi {name}!")
print(f"{'BMI ':<20}{BMI:>10.1f}")
print(f"{'Water/day':<20}{water:>10.2f}")
print(line)
