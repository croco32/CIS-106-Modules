first_name = input("Enter your first name: ")
steps = int(input("Enter the number of steps walked today: "))

calories = steps * 0.25

print()
print("Name:", first_name)
print(f"Calories burned: {calories:,.2f}")
