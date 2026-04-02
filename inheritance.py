class Vechile:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"vechile Info: {self.year} {self.make} {self.model}")

class Car(Vechile):
    def __init__(self, make, model, year, doors):
        super().__init__(make, model, year)
        self.doors = doors

    def display_info(self):
        super().display_info()
        print(f"Car with {self.doors} doors")   

my_car = Car("Toyota","Camry", 2023, 4)
my_car.display_info()

class Motorcycle(Vechile):
    def __init__(self, make, model, year):
        super().__init__(make, model, year)
        self.wheels = 2
    
    def display_info(self):
        super().display_info()
        print(f"This is a motorcycle with {self.wheels} wheels  ")

my_motorcycle = Motorcycle("Kawasaki" , "Ninja", 2025)
my_motorcycle.display_info()