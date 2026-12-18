def compute_tuition(credit_hours, district_code):
    if district_code == "I":
        tuition = credit_hours * 250.00
    else:
        tuition = credit_hours * 550.00
    return tuition


def main():
    total_tuition = 0

    answer = input("Do you want to enter a student? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter the student's last name: ")
        credit_hours = int(input("Enter credit hours: "))
        district_code = input("Enter district code (I or O): ").upper()

        tuition = compute_tuition(credit_hours, district_code)
        total_tuition = total_tuition + tuition

        print("Student:", last_name)
        print(f"Tuition owed: ${tuition:,.2f}")
        print()

        answer = input("Do you want to enter another student? (Yes or No): ")

    print()
    print(f"Total tuition owed: ${total_tuition:,.2f}")


main()
