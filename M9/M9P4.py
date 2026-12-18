def get_pay_rate(job_code):
    if job_code == "L":
        rate = 25.00
    elif job_code == "A":
        rate = 30.00
    elif job_code == "J":
        rate = 50.00
    else:
        rate = 0
    return rate


def main():
    total_gross = 0

    answer = input("Do you want to enter an employee? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter the employee's last name: ")
        job_code = input("Enter the job code (L, A or J): ").upper()
        hours = float(input("Enter hours worked: "))

        rate = get_pay_rate(job_code)

        if hours > 40:
            gross_pay = (40 * rate) + ((hours - 40) * rate * 1.5)
        else:
            gross_pay = hours * rate

        total_gross = total_gross + gross_pay

        print("Last name:", last_name)
        print(f"Gross pay: ${gross_pay:,.2f}")
        print()

        answer = input("Do you want to enter another employee? (Yes or No): ")

    print()
    print(f"Total gross pay: ${total_gross:,.2f}")


main()
