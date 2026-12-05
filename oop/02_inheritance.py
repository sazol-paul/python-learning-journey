# =================================================
# Inheritance
# =================================================

"""
Inheritance is a fundamental concept in Object-
Oriented Programming (OOP) that allows a class to
inherit attributes and methods from another class.
"""

# -------------------------------------------------
# Parent class
# -------------------------------------------------

class Car:
    def __init__(self, windows, doors, engine_type):
        self.windows = windows
        self.doors = doors
        self.engine_type = engine_type

    def drive(self):
        print(f"The person will drive the {self.engine_type} car.")

car1 = Car(4, 2, "petrol")
car1.drive()

# -------------------------------------------------
# Single Inheritance
# -------------------------------------------------

class Tesla(Car):
    def __init__(self, windows, doors, engine_type, is_self_driving):
        super().__init__(windows, doors, engine_type)
        self.is_self_driving = is_self_driving

    def check_self_driving(self):
        print(f"Tesla supports self driving: {self.is_self_driving}")

tesla1 = Tesla(4, 2, "electric", True)
tesla1.check_self_driving()
tesla1.drive()

# -------------------------------------------------
# Multiple Inheritance
# -------------------------------------------------

# Base class 1
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Subclass must implement the method."

# Base class 2
class Pet:
    def __init__(self, owner):
        self.owner = owner

# Derived class
class Dog(Animal, Pet):
    def __init__(self, name, owner):
        Animal.__init__(self, name)
        Pet.__init__(self, owner)

    def speak(self):
        return f"{self.name} says woof!"

# Create an object
dog = Dog("Luchi", "Sazol")
print(dog.speak())
print(f"Owner: {dog.owner}")
