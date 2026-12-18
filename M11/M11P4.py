def compute_averages(game1, game2, game3, handicap):
    average = (game1 + game2 + game3) / 3
    average_with_handicap = average + handicap
    return average, average_with_handicap


def main():
    answer = input("Do you want to do the program? (Yes or No): ")

    while answer.lower() == "yes":
        last_name = input("Enter bowler's last name: ")
        game1 = int(input("Enter game 1 score: "))
        game2 = int(input("Enter game 2 score: "))
        game3 = int(input("Enter game 3 score: "))
        handicap = int(input("Enter handicap: "))

        average, average_with_handicap = compute_averages(game1, game2, game3, handicap)

        print("Bowler:", last_name)
        print(f"Average score: {average:.2f}")
        print(f"Average score with handicap: {average_with_handicap:.2f}")
        print()

        answer = input("Do you want to do the program again? (Yes or No): ")


main()
