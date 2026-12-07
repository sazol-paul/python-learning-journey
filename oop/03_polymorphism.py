# ==========================================
# Polymorphism
# ==========================================

"""
Polymorphism is a core concept in Object-Oriented
Programming (OOP) that allows objects of different
classes to be treated as objects of a common
superclass. It provides a way to perform a single
action in different forms. Polymorphism is typically
achieved through method overriding and interfaces.
"""

import math
from abc import ABC, abstractmethod

# -----------------------------------------
# Method overriding
# -----------------------------------------

# Base class
class Animal:
    def speak(self):
        return "Sound of the animal"

# Derived class 1
class Dog(Animal):
    def speak(self):
        return "woof!"

# Derived class 2
class Cat(Animal):
    def speak(self):
        return "meow!"

# Function that demonstrates polymorphism
def animal_speak(animal):
    print(animal.speak())

dog = Dog()
cat = Cat()

print(dog.speak())
print(cat.speak())
animal_speak(dog)

# -------------------------------------------
# Polymorphism with function and method
# -------------------------------------------

# Base class
class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement area()")

# Derived class 1
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Derived class 2
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * (self.radius ** 2)

# Function that demonstrates polymorphism
def print_area(shape):
    print(f"The area is {shape.area()}")

rectangle = Rectangle(4, 5)
circle = Circle(5)

print_area(rectangle)
print_area(circle)

# ------------------------------------------------
# Polymorphism with abstract base classes
# ------------------------------------------------

# Define an abstract class
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

# Derived class 1
class Car(Vehicle):
    def start_engine(self):
        return "Car engine started."

# Derived class 2
class Motorcycle(Vehicle):
    def start_engine(self):
        return "Motorcycle engine started."

# Function that demonstrates polymorphism
def start_vehicle(vehicle):
    print(vehicle.start_engine())

# Create objects of Car and Motorcycle
car = Car()
motorcycle = Motorcycle()

start_vehicle(car)
start_vehicle(motorcycle)