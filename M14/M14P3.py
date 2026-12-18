class Student:
    rates = {"I": 250.00, "O": 500.00, "X": 800.00, "G": 250.00}

    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def compute_tuition(self):
        return self.credits * Student.rates[self.district_code]

    def display(self):
        print(f"{self.first_name + ' ' + self.last_name:<18}{self.district_code:^6}"
              f"{self.credits:>8}{self.compute_tuition():>14,.2f}")


def main():
    students = [
        Student("Maria", "Lopez", "I", 12),
        Student("James", "Carter", "O", 15),
        Student("Aiko", "Tanaka", "X", 12),
        Student("Daniel", "Novak", "G", 9),
    ]

    print(f"{'Student':<18}{'Code':^6}{'Credits':>8}{'Tuition':>14}")
    print("-" * 46)
    for s in students:
        s.display()


main()
