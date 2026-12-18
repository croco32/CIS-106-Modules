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


class Manager(Employee):
    def __init__(self, first_name, last_name, salary):
        super().__init__(first_name, last_name, salary)

    def long_term_bonus(self):
        return self.salary * 0.40

    def display(self):
        super().display()
        print(f"Long term bonus: ${self.long_term_bonus():,.2f}")


def main():
    emp1 = Employee("Maria", "Lopez", 52000)
    emp2 = Employee("James", "Carter", 61000)
    mgr1 = Manager("Linda", "Park", 95000)
    mgr2 = Manager("Robert", "Hill", 120000)

    print("Employees")
    print("---------")
    for emp in [emp1, emp2]:
        emp.display()
        print(f"Bonus at 5%: ${emp.compute_bonus(0.05):,.2f}")
        print()

    print("Managers")
    print("--------")
    for mgr in [mgr1, mgr2]:
        mgr.display()
        print(f"Bonus at 5%: ${mgr.compute_bonus(0.05):,.2f}")
        print()


main()
