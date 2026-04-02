class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def get_descriptive_name(self):
        long_name = f"{self.year} {self.make} {self.model}"
        return long_name.title()
    
    def read_odomoter(self):
        print(f"This car has {self.odometer_reading} kms on it.")

    def drive(self, kms):
        if kms>0:
            self.odometer_reading += kms
            print(f"Drove {kms} kms.")
        else:
            print("Cannot drive negative kms!")


my_car = Car('Porsche', '911 Carrera GT3RS ', 2021)
print(my_car.get_descriptive_name())
my_car.drive(100)
my_car.read_odomoter()
my_car.drive(100)
my_car.read_odomoter()