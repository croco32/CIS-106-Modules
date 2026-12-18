name = input("Enter the name of the appliance: ")
cost = float(input("Enter the cost of the appliance: "))

if cost > 1000:
    warranty = cost * 0.10
else:
    warranty = cost * 0.05

total = cost + warranty

print()
print("Appliance:", name)
print(f"Cost: ${cost:,.2f}")
print(f"Warranty cost: ${warranty:,.2f}")
print(f"Total: ${total:,.2f}")
