class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_sticker_price(self):
        return self.sticker_price

    def get_discount_price(self):
        return self.sticker_price * 0.90

    def display(self):
        print(self.make, self.model)
        print(f"Sticker price: ${self.get_sticker_price():,.2f}")
        print(f"Discount price: ${self.get_discount_price():,.2f}")


class Sportcar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self.wheels = "N"
        self.engine = "N"
        self.interior = "N"

    def sport_wheels(self, choice):
        self.wheels = choice

    def sport_engine(self, choice):
        self.engine = choice

    def sport_interior(self, choice):
        self.interior = choice

    def updated_price(self):
        price = self.get_discount_price()
        if self.wheels == "Y":
            price = price + 1000.00
        if self.engine == "Y":
            price = price + 3000.00
        if self.interior == "Y":
            price = price + 2000.00
        return price


def main():
    car1 = Car("Honda", "Civic", 26000)
    car2 = Car("Toyota", "Camry", 31000)

    car1.display()
    print()
    car2.display()
    print()

    sport1 = Sportcar("Ford", "Mustang GT", 45000)
    sport2 = Sportcar("Chevrolet", "Camaro SS", 48000)

    combos = [["N", "N", "N"], ["Y", "N", "N"], ["N", "Y", "N"], ["N", "N", "Y"],
              ["Y", "Y", "N"], ["Y", "N", "Y"], ["N", "Y", "Y"], ["Y", "Y", "Y"]]

    for car in [sport1, sport2]:
        car.display()
        print(f"{'Wheels':<8}{'Engine':<8}{'Interior':<10}{'Updated Price':>15}")
        for combo in combos:
            car.sport_wheels(combo[0])
            car.sport_engine(combo[1])
            car.sport_interior(combo[2])
            print(f"{combo[0]:<8}{combo[1]:<8}{combo[2]:<10}{car.updated_price():>15,.2f}")
        print()


main()
