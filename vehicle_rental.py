class Vehicle:
    def __init__(self, number, brand, price):
        self.number = number
        self.brand = brand
        self.price = price

    def display(self):
        print("Vehicle Number:", self.number)
        print("Brand:", self.brand)
        print("Rental Price:", self.price)


class Car(Vehicle):
    def __init__(self, number, brand, price, seats):
        super().__init__(number, brand, price)
        self.seats = seats

    def display(self):
        super().display()
        print("Seats:", self.seats)

    def rent(self, days):
        return self.price * days


class Bike(Vehicle):
    def __init__(self, number, brand, price, engine):
        super().__init__(number, brand, price)
        self.engine = engine

    def display(self):
        super().display()
        print("Engine Capacity:", self.engine)

    def rent(self, days):
        return self.price * days


car = Car("TN01AB1234", "Toyota", 2000, 5)

bike = Bike("TN02XY5678", "Yamaha", 800, 150)


print("Car Details")
car.display()
print("Rent for 2 days:", car.rent(2))

print()

print("Bike Details")
bike.display()
print("Rent for 3 days:", bike.rent(3))