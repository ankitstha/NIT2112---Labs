class Car:
    MAX_SPEED = 150  # km/h

    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.current_speed = 0

    def accelerate(self, amount):
        """
        Increases the car's speed by the given amount,
        but not exceeding a max speed of 150 km/h.
        """
        if amount > 0:
            self.current_speed = min(self.current_speed + amount, self.MAX_SPEED)
            print(f"Accelerating... Speed is now {self.current_speed} km/h")
        else:
            print("Acceleration amount must be positive.")

    def brake(self, amount):
        """Decreases the car's speed by the given amount, but not below 0 km/h."""
        if amount > 0:
            self.current_speed = max(0, self.current_speed - amount)
            print(f"Braking... Speed is now {self.current_speed} km/h")
        else:
            print("Brake amount must be positive.")

    def get_speed(self):
        """Returns the current speed of the car."""
        return self.current_speed

    def __str__(self):
        return f"{self.year} {self.make} {self.model}"

my_car = Car("Honda", "Civic", 2023)

my_car.accelerate(100)   # Accelerating... Speed is now 100 km/h
my_car.accelerate(80)    # Accelerating... Speed is now 150 km/h  ← capped at 150
my_car.accelerate(20)    # Accelerating... Speed is now 150 km/h  ← no change
print(my_car.get_speed()) 