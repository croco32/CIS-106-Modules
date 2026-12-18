def miles_per_gallon(miles, gallons):
    return miles / gallons


def main():
    count = 0

    answer = input("Do you want to enter a trip? (Yes or No): ")

    while answer.lower() == "yes":
        city = input("Enter the destination city: ")
        miles = float(input("Enter miles travelled: "))
        gallons = float(input("Enter gallons used: "))

        mpg = miles_per_gallon(miles, gallons)
        count = count + 1

        print("Destination:", city)
        print(f"Miles: {miles:,.1f}")
        print(f"MPG: {mpg:.2f}")
        print()

        answer = input("Do you want to enter another trip? (Yes or No): ")

    print()
    print("Number of trips entered:", count)


main()
