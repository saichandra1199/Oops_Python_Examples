from abc import ABC , abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

class Bike(Vehicle):
    def start_engine(self):
        print("Bike engine started.")

car = Car()
bike = Bike()

# vehicle = Vehicle() # raises error as Vehicle is an abstract class

print("Car:",car.start_engine())
print("Bike:",bike.start_engine())