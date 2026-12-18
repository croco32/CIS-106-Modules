tickets = int(input("Enter the number of concert tickets: "))

if tickets >= 25:
    price = 50.00
elif tickets >= 10:
    price = 60.00
elif tickets >= 5:
    price = 70.00
else:
    price = 75.00

total_cost = tickets * price

print()
print(f"{'Number of tickets:':<20}{tickets:>12}")
print(f"{'Price per ticket:':<20}{price:>12,.2f}")
print(f"{'Total cost:':<20}{total_cost:>12,.2f}")
