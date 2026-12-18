total_bonus = 0

emp_file = open("employees.txt", "r")

last_name = emp_file.readline()

print(f"{'Last Name':<12}{'Salary':>14}{'Bonus':>12}")

while last_name != "":
    last_name = last_name.rstrip("\n")
    salary = float(emp_file.readline())

    if salary >= 100000.00:
        bonus_rate = 0.20
    elif salary >= 50000.00:
        bonus_rate = 0.15
    else:
        bonus_rate = 0.10

    bonus = salary * bonus_rate
    total_bonus = total_bonus + bonus

    print(f"{last_name:<12}{salary:>14,.2f}{bonus:>12,.2f}")

    last_name = emp_file.readline()

emp_file.close()

print()
print(f"Total bonuses paid: ${total_bonus:,.2f}")
