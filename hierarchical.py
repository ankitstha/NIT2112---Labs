class Vehicle():
    def __init__(self, make, model):
        self.make = make
        self.model = model
    
    def display_info(self):
        print(f"Vehicle: {self.make} {self.model}") 
        
class Car(Vehicle):
    def display_info(self):
        super().display_info()
        print("This is a car.")

class Truck(Vehicle):
    def display_info(self):
        super().display_info()
        print("This is a truck.")
    
my_car = Car("Toyota","Camry" )
my_truck = Truck("Ford", "F-150")

my_car.display_info()
my_truck.display_info()