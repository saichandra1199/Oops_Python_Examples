
class Dog:

    species = "Canis familiaris"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}, Age: {self.age}")
        print(f"Species: {self.species}")
        
    
    def bark(self):
        return f"{self.name} says Woof!"

# Creating objects of the Dog class
dog1 = Dog("Buddy", 3)
dog2 = Dog("Lucy", 5)

# Accessing attributes and calling methods
dog1.display_info()
print(dog1.bark())
dog2.display_info()
print(dog2.bark())

print(f"{dog1.name} is {dog1.age} years old.")
print(f"{dog2.name} is a {dog2.species}.")