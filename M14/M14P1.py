class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def get_full_name(self):
        return self.first_name + " " + self.last_name

    def get_salary(self):
        return self.salary

    def set_salary(self, salary):
        self.salary = salary

    def display(self):
        print("Employee:", self.get_full_name())
        print(f"Salary: ${self.salary:,.2f}")

    def compute_bonus(self, bonus_rate):
        return self.salary * bonus_rate


def main():
    first_name = input("Enter employee first name: ")
    last_name = input("Enter employee last name: ")
    salary = float(input("Enter employee salary: "))

    emp = Employee(first_name, last_name, salary)

    print()
    emp.display()

    print()
    bonus_rate = float(input("Enter the bonus rate as a decimal (ex. 0.10): "))
    bonus = emp.compute_bonus(bonus_rate)

    print(f"Bonus for {emp.get_full_name()}: ${bonus:,.2f}")


main()
