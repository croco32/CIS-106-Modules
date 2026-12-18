def compute_scores(exam1, exam2, exam3):
    total = exam1 + exam2 + exam3
    average = total / 3
    return total, average


def main():
    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter the student's last name: ")
        exam1 = float(input("Enter exam score 1: "))
        exam2 = float(input("Enter exam score 2: "))
        exam3 = float(input("Enter exam score 3: "))

        total, average = compute_scores(exam1, exam2, exam3)

        print("Last name:", last_name)
        print(f"Total points: {total:.2f}")
        print(f"Average exam score: {average:.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")


main()
