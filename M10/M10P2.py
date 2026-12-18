def wall_square_footage(length, width, height):
    return (2 * length * height) + (2 * width * height)


def ceiling_area(length, width):
    return length * width


def main():
    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        length = float(input("Enter the length of the room: "))
        width = float(input("Enter the width of the room: "))
        height = float(input("Enter the height of the room: "))

        wall_sqft = wall_square_footage(length, width, height)
        wall_gallons = wall_sqft / 50

        ceiling_sqft = ceiling_area(length, width)
        ceiling_gallons = ceiling_sqft / 50

        print(f"Wall square footage: {wall_sqft:,.2f}")
        print(f"Gallons needed for the walls: {wall_gallons:.2f}")
        print(f"Ceiling square footage: {ceiling_sqft:,.2f}")
        print(f"Gallons needed for the ceiling: {ceiling_gallons:.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")


main()
