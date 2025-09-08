# Single Inheritance

class Animal:
    def __init__(self,name):
        self.name = name

    def speak(self):
        pass

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

my_cat = Cat("Whiskers")
print(my_cat.speak())

# Multi Level Inheritance

class Flyer:
    def __init__(self,support):
        self.support = support
        
    def fly(self):
        return "I can fly!"

class Swimmer:
    def swim(self):
        return "I can swim!"

class Duck(Flyer,Swimmer):
    def __init__(self,support,another):
        # Extending the inherited parent classes constructor method and adding other attributes in this child/sub class
        super().__init__(support)
        self.another = another

my_duck = Duck("Wings","Webbed")
print(my_duck.fly())
print(my_duck.swim())
print(my_duck.another)