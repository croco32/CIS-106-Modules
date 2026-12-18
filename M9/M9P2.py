def batting_average(hits, at_bats):
    if at_bats == 0:
        return 0
    return hits / at_bats


def main():
    count = 0

    answer = input("Do you want to enter a player? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter the player's last name: ")
        hits = int(input("Enter number of hits: "))
        at_bats = int(input("Enter number of at bats: "))

        average = batting_average(hits, at_bats)
        count = count + 1

        print("Last name:", last_name)
        print(f"Batting average: {average:.3f}")
        print()

        answer = input("Do you want to enter another player? (Yes or No): ")

    print()
    print("Number of players entered:", count)


main()
