class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code
        self.credits = credits

    def compute_tuition(self):
        if self.district_code == "I":
            return self.credits * 250.00
        else:
            return self.credits * 500.00

    def display(self):
        print("Student:", self.first_name, self.last_name)
        print("District code:", self.district_code)
        print("Credits:", self.credits)
        print(f"Tuition owed: ${self.compute_tuition():,.2f}")


def main():
    student1 = Student("Maria", "Lopez", "I", 12)
    student2 = Student("James", "Carter", "O", 15)

    student1.display()
    print()
    student2.display()
    print()

    first_name = input("Enter student first name: ")
    last_name = input("Enter student last name: ")
    district_code = input("Enter district code (I or O): ").upper()
    credits = int(input("Enter enrolled credits: "))

    student3 = Student(first_name, last_name, district_code, credits)
    print()
    student3.display()


main()
