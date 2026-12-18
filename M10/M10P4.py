def ticket_price(miles):
    if miles >= 30:
        price = 12.00
    elif miles >= 20:
        price = 10.00
    elif miles >= 10:
        price = 8.00
    else:
        price = 5.00
    return price


def main():
    total_tickets = 0

    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter last name: ")
        miles = float(input("Enter miles from downtown Chicago: "))

        price = ticket_price(miles)
        total_tickets = total_tickets + price

        print("Last name:", last_name)
        print(f"Ticket price: ${price:,.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")

    print()
    print(f"Sum of all tickets: ${total_tickets:,.2f}")


main()
