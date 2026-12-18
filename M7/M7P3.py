count = 0

answer = input("Do you want to enter student data? (Yes or No): ")

while answer.lower() == "yes":
    last_name = input("Enter the student's last name: ")
    exam1 = float(input("Enter exam score 1: "))
    exam2 = float(input("Enter exam score 2: "))

    average = (exam1 + exam2) / 2
    count = count + 1

    print("Last name:", last_name)
    print(f"Average: {average:.2f}")
    print()

    answer = input("Do you want to enter another student? (Yes or No): ")

print()
print("Number of students entered:", count)
