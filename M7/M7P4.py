total_gross = 0
count = 0

answer = input("Do you want to enter employee data? (Yes or No): ")

while answer.lower() == "yes":
    last_name = input("Enter the employee's last name: ")
    hours = float(input("Enter hours worked: "))
    rate = float(input("Enter rate of pay: "))

    if hours > 40:
        gross_pay = (40 * rate) + ((hours - 40) * rate * 1.5)
    else:
        gross_pay = hours * rate

    total_gross = total_gross + gross_pay
    count = count + 1

    print("Last name:", last_name)
    print(f"Gross pay: ${gross_pay:,.2f}")
    print()

    answer = input("Do you want to enter another employee? (Yes or No): ")

print()
print(f"Total gross pay: ${total_gross:,.2f}")
print("Number of employees:", count)

if count > 0:
    average_pay = total_gross / count
    print(f"Average pay: ${average_pay:,.2f}")
