#
# A complete program to manage a vehicle rental system,
# demonstrating all four core OOP principles in a single solution.
#

from abc import ABC, abstractmethod

# 1. ABSTRACTION
# We define an abstract 'Vehicle' class. It serves as a blueprint for all vehicles,
# ensuring they have a common interface (methods) but hiding the complex
# implementation details of how each specific vehicle calculates its rental fee.
# You cannot create an object of this class directly.
class Vehicle(ABC):
    """
    Abstract Base Class for all vehicles in the rental system.
    This demonstrates ABSTRACTION.
    """
    def __init__(self, make, model, year):
        # 4. ENCAPSULATION: Attributes are 'protected' (single underscore) or
        # 'private' (double underscore) to prevent direct outside access.
        self._make = make
        self._model = model
        self._year = year
        self.__is_rented = False # Private attribute

    @abstractmethod
    def calculate_rental_fee(self, days: int) -> float:
        """
        Abstract method. Each subclass MUST provide its own implementation
        for calculating the rental fee.
        """
        pass

    @abstractmethod
    def display_details(self):
        """Abstract method to display vehicle-specific details."""
        pass

    # 4. ENCAPSULATION: Public methods provide controlled access to private data.
    def rent(self):
        """Rents the vehicle if it is available."""
        if not self.__is_rented:
            self.__is_rented = True
            print(f"Thank you for renting the {self._make} {self._model}.")
            return True
        else:
            print(f"Sorry, the {self._make} {self._model} is already rented.")
            return False

    def return_vehicle(self):
        """Returns the vehicle."""
        if self.__is_rented:
            self.__is_rented = False
            print(f"The {self._make} {self._model} has been returned.")
        else:
            print("This vehicle was not rented out.")

    def is_available(self) -> bool:
        """Checks if the vehicle is available for rent."""
        return not self.__is_rented

# 2. INHERITANCE
# The Car, Motorcycle, and Truck classes inherit from the Vehicle class.
# They reuse the common attributes and methods (__init__, rent, return_vehicle)
# while providing their own specific implementations for the abstract methods.

class Car(Vehicle):
    """A Car available for rent. Inherits from Vehicle."""
    def __init__(self, make, model, year, num_seats):
        super().__init__(make, model, year)
        self._num_seats = num_seats
        self._daily_rate = 50.0

    def calculate_rental_fee(self, days: int) -> float:
        # Car-specific rental calculation
        return self._daily_rate * days

    def display_details(self):
        availability = "Available" if self.is_available() else "Rented"
        print(f"--- Car Details ---\n"
              f"Make/Model: {self._make} {self._model} ({self._year})\n"
              f"Seats: {self._num_seats}\n"
              f"Daily Rate: ${self._daily_rate:.2f}\n"
              f"Status: {availability}")

class Motorcycle(Vehicle):
    """A Motorcycle available for rent. Inherits from Vehicle."""
    def __init__(self, make, model, year, engine_cc):
        super().__init__(make, model, year)
        self._engine_cc = engine_cc
        self._daily_rate = 30.0

    def calculate_rental_fee(self, days: int) -> float:
        # Motorcycle-specific rental calculation
        return self._daily_rate * days

    def display_details(self):
        availability = "Available" if self.is_available() else "Rented"
        print(f"--- Motorcycle Details ---\n"
              f"Make/Model: {self._make} {self._model} ({self._year})\n"
              f"Engine: {self._engine_cc}cc\n"
              f"Daily Rate: ${self._daily_rate:.2f}\n"
              f"Status: {availability}")

class Truck(Vehicle):
    """A Truck available for rent. Inherits from Vehicle."""
    def __init__(self, make, model, year, cargo_capacity_tons):
        super().__init__(make, model, year)
        self._cargo_capacity = cargo_capacity_tons
        self._base_rate = 100.0

    def calculate_rental_fee(self, days: int) -> float:
        # Truck-specific calculation (rate increases with capacity)
        return (self._base_rate + self._cargo_capacity * 10) * days

    def display_details(self):
        availability = "Available" if self.is_available() else "Rented"
        print(f"--- Truck Details ---\n"
              f"Make/Model: {self._make} {self._model} ({self._year})\n"
              f"Cargo Capacity: {self._cargo_capacity} tons\n"
              f"Daily Rate (base): ${self._base_rate:.2f}\n"
              f"Status: {availability}")


# Main execution block to demonstrate the system
if __name__ == "__main__":
    # 3. CLASSES and OBJECTS
    # We create concrete objects (instances) of our classes.
    car = Car("Toyota", "Camry", 2023, 5)
    motorcycle = Motorcycle("Harley-Davidson", "Street 750", 2022, 750)
    truck = Truck("Ford", "F-150", 2021, 2)

    # A list of different vehicle objects
    fleet = [car, motorcycle, truck]

    # 5. POLYMORPHISM
    # We can treat all vehicle objects the same way, even though they are
    # different types (Car, Motorcycle, Truck). The correct version of the
    # display_details() and calculate_rental_fee() methods is called automatically
    # for each object.
    print("===== Vehicle Fleet Details =====")
    for vehicle in fleet:
        vehicle.display_details()
        rental_days = 7
        fee = vehicle.calculate_rental_fee(rental_days)
        print(f"Rental fee for {rental_days} days: ${fee:.2f}")
        print("-" * 25)

    print("\n===== Rental Process Demonstration =====")
    # Demonstrate Encapsulation by interacting through public methods
    car.display_details()
    car.rent()
    car.rent() # Try to rent again
    car.display_details()
    car.return_vehicle()
    car.display_details()