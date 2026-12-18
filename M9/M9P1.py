def compute_total(qty, unit_price):
    ext_price = qty * unit_price
    if ext_price > 10000.00:
        ext_price = ext_price * 0.90
    return ext_price


def main():
    total_ext_price = 0

    answer = input("Do you want to enter an item? (Yes or No): ")

    while answer.lower() == "yes":
        qty = int(input("Enter the quantity: "))
        price = float(input("Enter the price: "))

        ext_price = compute_total(qty, price)
        total_ext_price = total_ext_price + ext_price

        print("Quantity:", qty)
        print(f"Price: ${price:,.2f}")
        print(f"Total: ${ext_price:,.2f}")
        print()

        answer = input("Do you want to enter another item? (Yes or No): ")

    print()
    print(f"Total extended price: ${total_ext_price:,.2f}")


main()
