def compute_commission(sales):
    if sales > 100000:
        commission = sales * 0.10
    else:
        commission = sales * 0.05

    next_target = sales * 1.05
    return commission, next_target


def main():
    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter salesperson last name: ")
        sales = float(input("Enter sales: "))

        commission, next_target = compute_commission(sales)

        print("Salesperson:", last_name)
        print(f"Commission: ${commission:,.2f}")
        print(f"Next year's target: ${next_target:,.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")


main()
