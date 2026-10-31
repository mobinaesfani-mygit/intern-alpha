

destination = input("Destination: ").strip().title()
distance = int(input("Distance (km): "))
consumption = float(input("Consumption (L/100km): "))
fuel_price = int(input("Fuel price: "))
passengers = int(input("Passengers: "))
line = "-" * 32

fuel_used = (distance / 100) * consumption
total_cost = fuel_used * fuel_price
per_person = total_cost / passengers
distance_miles = distance * 0.621371


print(line)
print(f"Trip to {destination}")
print(f"Fuel used       : {fuel_used:.1f} L")
print(f"Total cost      : {total_cost:,.0f}")
print(f"Per person      : {per_person:,.0f}")
print(f"Distance        : {distance_miles:.2f} mi")
print(line)