def compute_discount(quantity, price, discount_rate):
    discount_amount = quantity * price * discount_rate
    discounted_price = (quantity * price) - discount_amount
    return discount_amount, discounted_price


def main():
    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        quantity = int(input("Enter the quantity: "))
        price = float(input("Enter the price: "))
        discount_rate = float(input("Enter the discount rate as a decimal (ex. 0.10): "))

        discount_amount, discounted_price = compute_discount(quantity, price, discount_rate)

        print("Quantity:", quantity)
        print(f"Price: ${price:,.2f}")
        print(f"Discount amount: ${discount_amount:,.2f}")
        print(f"Discounted price: ${discounted_price:,.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")


main()
