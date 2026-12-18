total_tuition = 0
count = 0

student_file = open("students.txt", "r")

last_name = student_file.readline()

print(f"{'Last Name':<12}{'Credits':>10}{'Tuition':>14}")

while last_name != "":
    last_name = last_name.rstrip("\n")
    district = student_file.readline().rstrip("\n")
    credits = int(student_file.readline())

    if district == "I":
        cost_per_credit = 250.00
    else:
        cost_per_credit = 500.00

    tuition = credits * cost_per_credit
    total_tuition = total_tuition + tuition
    count = count + 1

    print(f"{last_name:<12}{credits:>10}{tuition:>14,.2f}")

    last_name = student_file.readline()

student_file.close()

print()
print(f"Total tuition owed: ${total_tuition:,.2f}")
print("Number of students:", count)
