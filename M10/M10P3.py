def out_the_door_price(msrp, make, model, electric):
    if electric == "Y":
        percent_off = 0.30
    elif make.lower() == "honda" and model.lower() == "accord":
        percent_off = 0.10
    elif make.lower() == "toyota" and model.lower() == "rav4":
        percent_off = 0.15
    else:
        percent_off = 0.05

    discount = msrp * percent_off
    new_msrp = msrp - discount
    total = new_msrp + (new_msrp * 0.07)
    return total


def main():
    total_msrp = 0
    total_sales = 0

    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        make = input("Enter the make: ")
        model = input("Enter the model: ")
        electric = input("Is it an electric vehicle? (Y or N): ").upper()
        msrp = float(input("Enter the MSRP: "))

        total = out_the_door_price(msrp, make, model, electric)

        total_msrp = total_msrp + msrp
        total_sales = total_sales + total

        print(f"Out the door price: ${total:,.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")

    print()
    print(f"Sum of all MSRPs: ${total_msrp:,.2f}")
    print(f"Sum of all sales prices: ${total_sales:,.2f}")


main()
