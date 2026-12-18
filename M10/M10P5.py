def assessed_value(county, market_value):
    county = county.title()

    if county == "Cook":
        percent = 0.90
    elif county == "Dupage":
        percent = 0.80
    elif county == "Mchenry":
        percent = 0.75
    elif county == "Kane":
        percent = 0.60
    else:
        percent = 0.70

    return market_value * percent


def main():
    total_market = 0
    total_assessed = 0

    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        county = input("Enter the county: ")
        market_value = float(input("Enter the market value of the home: "))

        assessed = assessed_value(county, market_value)

        total_market = total_market + market_value
        total_assessed = total_assessed + assessed

        print(f"Assessed value: ${assessed:,.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")

    print()
    print(f"Sum of all market values: ${total_market:,.2f}")
    print(f"Sum of all assessed values: ${total_assessed:,.2f}")


main()
