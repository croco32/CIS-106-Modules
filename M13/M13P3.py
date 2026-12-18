def load_players(filename):
    players = {}
    player_file = open(filename, "r")
    name = player_file.readline()
    while name != "":
        average = float(player_file.readline())
        players[name.rstrip("\n")] = average
        name = player_file.readline()
    player_file.close()
    return players


def print_players(players):
    print(f"{'Player':<12}{'Average':>10}")
    print("-" * 22)
    for name in players:
        print(f"{name:<12}{players[name]:>10.3f}")


def main():
    players = load_players("players.txt")
    print_players(players)


main()
